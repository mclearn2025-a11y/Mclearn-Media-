// K-12 Practice Center (source/k12.js + k12math*.js + k12ela*.js): hub, grade picker, every skill's practice set,
// answering, hints, read-aloud, Previous, results, typed answers, mastery, certificate of completion, kid profiles,
// menu and Family school links, phone layout.
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
let pw; try { pw = require('playwright'); } catch (_) { pw = require(process.env.PW || '/opt/node-tools/node_modules/playwright-core'); }
(async () => {
  const b = await pw.chromium.launch(process.env.CHROME ? {executablePath:process.env.CHROME, args:['--no-sandbox']} : {});
  const U = 'http://127.0.0.1:8765/index.html?k12test', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 400)); } else console.log('ok  ', name); };
  const mk = async opts => { const ctx = await b.newContext(opts); const p = await ctx.newPage();
    p.on('pageerror', e => errs.push(e.message));
    p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
    await ctx.addInitScript(() => {
      if (!sessionStorage.getItem('seeded')) { localStorage.clear(); localStorage.setItem('mclearn_tour_v1', '1'); sessionStorage.setItem('seeded', '1'); }
      window.__said = [];
      const V = [];
      try { Object.defineProperty(window, 'speechSynthesis', {value:{getVoices:() => V, speak:u => { window.__said.push(u.text); }, cancel(){}, pause(){}, resume(){}, speaking:false, pending:false, addEventListener(){}, onvoiceschanged:null}}); } catch (_) {}
    });
    await p.goto(U); await p.waitForTimeout(1200); await noTour(p); return p; };
  const noTour = p => p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  const go = async (p, h) => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(500); await noTour(p); };
  const txt = p => p.evaluate(() => document.querySelector('#main').innerText);

  let p = await mk({viewport:{width:1280, height:900}});
  if (/welcome/.test(p.url())) { await p.goto(U + '#home'); await p.waitForTimeout(1000); }
  await p.evaluate(() => { S.soundEnabled = true; save(); });
  await go(p, '#k12');
  ok('hub opens', (await p.textContent('#main h1')).includes('K-12 Practice'));
  ok('13 grade buttons', await p.locator('.k12-grade').count() === 13);
  ok('menu has K-12 practice', await p.locator('#nav a[href="#k12"]').count() > 0);
  ok('parent notes: standards differ by state and not school credit', /States set their own standards/.test(await txt(p)) && /not school credit/.test(await txt(p)));
  await p.click('.k12-grade[data-g="3"]'); await p.waitForTimeout(300);
  ok('grade 3 shows math, reading and spelling courses', await p.locator('.k12-course').count() >= 3 && /Grade 3 Spelling/.test(await txt(p)) && /Grade 3 Math/.test(await txt(p)) && /Grade 3 Reading and English/.test(await txt(p)));
  await go(p, '#schools/family');
  ok('Family and Homeschool school links K-12 practice', await p.locator('#main a[href="#k12"]').count() > 0);
  await go(p, '#homeschool');
  ok('Homeschool hub links K-12 practice', await p.locator('#main a[href="#k12"]').count() > 0);

  // Every skill in every grade: 4 practice sets each, every question well formed and every screen renders.
  const sweep = await p.evaluate(() => {
    const bad = [], seen = {skills:0, items:0, typed:0, read:0, hear:0, pic:0};
    for (const g of K12_GRADES) for (const sub of k12Subs(g)) { const sks = k12Skills(g, sub); if (sks.length < 5) bad.push(['few skills', g, sub, sks.length]);
      const ids = new Set();
      for (const sk of sks) { seen.skills++; if (ids.has(sk.id)) bad.push(['dup id', sk.id]); ids.add(sk.id);
        if (!sk.t || !sk.std || !sk.learn) bad.push(['skill fields', sk.id]);
        for (let r = 0; r < 4; r++) { const items = k12Set(sk); if (items.length < (sk.read ? 3 : 8)) bad.push(['short set', sk.id, items.length]);
          items.forEach(it => { seen.items++; if (it.typed) seen.typed++; if (it.passage) seen.read++; if (it.hear) seen.hear++; if (it.pic) seen.pic++;
            const s = JSON.stringify([it.q, it.ch, it.ans, it.why, it.hint]);
            if (!it.q || /undefined|NaN|\[object|Infinity/.test(s)) bad.push(['text', sk.id, s.slice(0, 160)]);
            if (it.typed) { if (!k12TypedOK(it, it.ans)) bad.push(['typed self', sk.id, it.ans]); }
            else { if (!(it.ch.length >= 2 && it.a >= 0 && it.a < it.ch.length)) bad.push(['choices', sk.id, it.ch]);
              if (new Set(it.ch.map(x => String(x).trim())).size !== it.ch.length) bad.push(['dup choice', sk.id, it.ch]); } });
          K12S = {key:`${g}-${sub}/${sk.id}`, cid:`${g}-${sub}`, sid:sk.id, items, i:0, view:null, picks:[], ok:[], hints:[1], typed:'', show:false, done:false};
          const h = PV.k12(`${g}-${sub}/${sk.id}`); if (!/k12-q/.test(h) || /undefined|NaN/.test(h.replace(/<svg[\s\S]*?<\/svg>/g, ''))) bad.push(['render', sk.id, h.slice(0, 120)]);
        }
        K12S = null; const l = PV.k12(`${g}-${sub}/${sk.id}`); if (!/Learn it/.test(l)) bad.push(['learn page', sk.id]);
      }
      const ch = PV.k12(`${g}-${sub}`); if (!/Skills/.test(ch)) bad.push(['course page', g, sub]); }
    K12S = null; return {bad, seen};
  });
  ok('every skill makes good practice sets', sweep.bad.length === 0, sweep.bad.slice(0, 8));
  ok('skill count (at least 338)', sweep.seen.skills >= 338, sweep.seen);
  ok('sets include typed, passage, hear and picture questions', sweep.seen.typed > 50 && sweep.seen.read > 50 && sweep.seen.hear > 0 && sweep.seen.pic > 50, sweep.seen);

  // Play Grade 3 math, first skill: answer everything right with the mouse.
  const first = await p.evaluate(() => k12Skills('3', 'math')[0].id);
  await go(p, '#k12/3-math/' + first);
  ok('learn page has Learn it and example', /Learn it/.test(await txt(p)) && /Example/.test(await txt(p)));
  await p.click('.k12-learn [data-act=k12Read]'); await p.waitForTimeout(100);
  const said0 = await p.evaluate(() => window.__said.length);
  await p.click('[data-act=k12Start]'); await p.waitForTimeout(200);
  ok('question 1 of 10', /Question 1 of 10/.test(await txt(p)));
  await p.click('[data-act=k12Hint]'); await p.waitForTimeout(100);
  ok('hint shows', await p.locator('.k12-hinttext').count() === 1);
  for (let i = 0; i < 10; i++) {
    const t = await p.evaluate(() => { const it = K12S.items[K12S.i]; return it.typed ? {typed:it.ans} : {a:it.a}; });
    if (t.typed != null) { await p.fill('#k12In', t.typed); await p.click('.k12-type button'); }
    else await p.click(`.k12-opts .opt[data-j="${t.a}"]`);
    await p.waitForTimeout(80);
    if (i === 2) { await p.click('[data-act=k12Prev]'); await p.waitForTimeout(80); ok('Previous shows the earlier question read-only', /Question 2 of 10 · looking back/.test(await txt(p)) && await p.locator('.k12-opts .opt:not([disabled]), #k12In:not([disabled])').count() === 0);
      await p.click('[data-act=k12Fwd]'); await p.waitForTimeout(80); ok('back to my question', /Question 3 of 10/.test(await txt(p))); }
    await p.click('#k12next'); await p.waitForTimeout(80);
  }
  ok('results 10/10 with 3 stars', /10\/10/.test(await txt(p)) && /Perfect practice/.test(await txt(p)) && await p.locator('.k12-res .k12-stars i.on').count() === 3);
  const rec = await p.evaluate(f => S.k12.p.me.sk['3-math:' + f], first);
  ok('mastery saved', rec && rec.best === 100 && rec.stars === 3 && rec.tries === 1, rec);
  ok('a read-aloud spoke', said0 > 0);
  await p.click('.k12-revlist [data-act=k12Review]'); await p.waitForTimeout(80);
  ok('results list opens a question', /looking back/.test(await txt(p)));
  await go(p, '#k12/3-math');
  ok('practice alone does not pass the class; its test does', /0 of \d+\b/.test(await txt(p)) && /best practice 100%/.test(await txt(p)) && await p.locator('.k12-skills li.ok').count() === 0);

  // Wrong answer and typed answer with a hyphen minus
  const typedSkill = await p.evaluate(() => { for (const g of ['6', '7']) for (const sk of k12Skills(g, 'math')) for (let r = 0; r < 6; r++) { const q = sk.gen(); if (q.typed && /^-/.test(q.ans)) return [g, sk.id]; } return null; });
  ok('found a skill with negative typed answers', !!typedSkill);
  if (typedSkill) {
    await go(p, `#k12/${typedSkill[0]}-math/${typedSkill[1]}`); await p.click('[data-act=k12Start]'); await p.waitForTimeout(100);
    const v = await p.evaluate(() => { const it = K12S.items.find(x => x.typed && /^-/.test(x.ans)); if (!it) return null; return {v:it.ans, ok:k12TypedOK(it, it.ans.replace('-', '−')) && k12TypedOK(it, ' ' + it.ans + ' ') && !k12TypedOK(it, it.ans.slice(1))}; });
    ok('typed answers accept - and − and reject the wrong sign', !v || v.ok, v);
  }
  await go(p, '#k12/4-ela/' + await p.evaluate(() => k12Skills('4', 'ela')[0].id)); await p.click('[data-act=k12Start]'); await p.waitForTimeout(100);
  const wrongJ = await p.evaluate(() => { const it = K12S.items[0]; return it.typed ? null : (it.a + 1) % it.ch.length; });
  if (wrongJ != null) { await p.click(`.k12-opts .opt[data-j="${wrongJ}"]`); await p.waitForTimeout(80); ok('wrong answer shows the right one and why', /Not quite/.test(await txt(p)) && /The answer is/.test(await txt(p))); }
  await p.keyboard.press('n'); await p.waitForTimeout(80);
  ok('N key goes to the next question', /Question 2 of/.test(await txt(p)));
  await p.keyboard.press('b'); await p.waitForTimeout(80);
  ok('B key answers', await p.locator('.k12-q .fb.good, .k12-q .fb.bad').count() === 1);

  // Spelling list: hear the word, typed spelling, pick the right spelling
  await go(p, '#k12/2-spell/sp2_1'); await p.click('[data-act=k12Start]'); await p.waitForTimeout(100);
  const spl = await p.evaluate(() => K12S.items.map(it => ({typed:!!it.typed, ans:it.ans, a:it.a, ch:it.ch, w:it.spell && it.spell.w})));
  ok('spelling set: 5 typed and 5 pick-the-spelling questions', spl.filter(x => x.typed).length === 5 && spl.filter(x => !x.typed).length === 5, spl);
  ok('misspellings differ from the word', spl.filter(x => !x.typed).every(x => new Set(x.ch).size === x.ch.length && x.ch.length >= 3));
  for (let i = 0; i < spl.length; i++) { const it = spl[i];
    if (it.typed) { if (i === 0 || spl.findIndex(x => x.typed) === i) { await p.click('.k12-hear [data-act=k12Read]'); await p.waitForTimeout(30); ok('spelling reads the word and sentence', (await p.evaluate(() => window.__said.slice(-1)[0] || '')).startsWith(it.w + '.'));
        ok('spelling clue hides the word', !(await p.textContent('.k12-sen.big')).toLowerCase().includes(it.w.toLowerCase())); }
      await p.fill('#k12In', it.ans.toUpperCase()); await p.click('.k12-type button'); }
    else await p.click(`.k12-opts .opt[data-j="${it.a}"]`);
    await p.waitForTimeout(40); await p.click('#k12next'); await p.waitForTimeout(40); }
  ok('spelling list: 10/10', /10\/10/.test(await txt(p)));

  // Science: hands-on activity and a practice set
  await go(p, '#k12/9-sci');
  ok('high school science course is named for its subject', /Grade 9 Science: Biology/.test(await txt(p)) && /NGSS/.test(await txt(p)));
  await go(p, '#k12/4-sci/s4_waves');
  ok('science skill has a try-it-at-home activity', /Try it at home/.test(await txt(p)) && /4-PS4-1/.test(await txt(p)));
  await p.click('[data-act=k12Start]'); await p.waitForTimeout(80);
  for (let i = 0; i < 8; i++) { const a = await p.evaluate(() => K12S.items[K12S.i].a); await p.click(`.k12-opts .opt[data-j="${a}"]`); await p.waitForTimeout(30); await p.click('#k12next'); await p.waitForTimeout(30); }
  ok('science set: 8/8', /8\/8/.test(await txt(p)));
  ok('every grade has a science course', await p.evaluate(() => K12_GRADES.every(g => k12Subs(g).includes('sci'))));

  // Social studies: named course, activity, practice set
  await go(p, '#k12/11-soc');
  ok('high school social studies course is named for its subject', /Grade 11 Social Studies: U\.S\. Government and Civics/.test(await txt(p)));
  await go(p, '#k12/2-soc/o2_continents');
  ok('social studies skill has a try-it-at-home activity', /Try it at home/.test(await txt(p)) && /seven continents/.test(await txt(p)));
  await p.click('[data-act=k12Start]'); await p.waitForTimeout(80);
  for (let i = 0; i < 8; i++) { const a = await p.evaluate(() => K12S.items[K12S.i].a); await p.click(`.k12-opts .opt[data-j="${a}"]`); await p.waitForTimeout(30); await p.click('#k12next'); await p.waitForTimeout(30); }
  ok('social studies set: 8/8', /8\/8/.test(await txt(p)));
  ok('every grade has a social studies course', await p.evaluate(() => K12_GRADES.every(g => k12Subs(g).includes('soc'))));

  // Sight words: hear the word, or show it
  await go(p, '#k12/K-ela/ek_sight'); await p.click('[data-act=k12Start]'); await p.waitForTimeout(100);
  await p.click('.k12-hear [data-act=k12Read]'); await p.waitForTimeout(50);
  const word = await p.evaluate(() => K12S.items[0].hear);
  ok('Hear the word speaks the hidden word', (await p.evaluate(() => window.__said.slice(-1)[0])) === word);
  ok('the word is hidden until asked', !(await p.textContent('.k12-hear')).includes('The word is'));
  await p.click('[data-act=k12Show]'); await p.waitForTimeout(50);
  ok('show the word fallback', (await p.textContent('.k12-hear')).includes(word));

  // Certificate of completion: master all but one Kindergarten reading skill, then finish the last one in the app.
  await p.evaluate(() => { const sks = k12Skills('K', 'ela'), P = k12P('me'); sks.slice(1).forEach(x => (P.ct = P.ct || {})['K-ela:' + x.id] = {best:100, n:1, date:new Date().toISOString()}); S.name = 'Jordan'; save(); });
  await go(p, '#k12/K-ela/cert');
  ok('certificate locked until every skill is mastered', /to earn your McLearn Media certificate of completion/.test(await txt(p)));
  const k0 = await p.evaluate(() => k12Skills('K', 'ela')[0].id);
  await go(p, '#k12t/K-ela/' + k0); await p.evaluate(() => { const K = __kt.cur(); if (K.act) K.as.got = (K.act.k === 's' ? K.as.I : K.act.g).map((_, i) => i); document.querySelector('#ktgo').disabled = false; });
  await p.click('#ktgo'); await p.waitForTimeout(100); await p.evaluate(() => { const K = __kt.cur(); K.picks = K.items.map(x => x.typed ? String(x.ans) : x.a); K.i = 3; }); await p.click('[data-act=ktMove][data-d="1"]'); await p.waitForTimeout(60); await p.click('#ktnext'); await p.waitForTimeout(150);
  ok('finishing the course announces the certificate', /You finished the whole course/.test(await txt(p)));
  ok('activity log line', await p.evaluate(() => S.activity.some(a => /certificate of completion: Kindergarten Reading and English/.test(a.message))));
  await p.click('.kt-end a[href$="/cert"]'); await p.waitForTimeout(400);
  const ct = await p.textContent('.k12-cert');
  ok('certificate shows title, name, course, date and number', /Certificate of Completion/.test(ct) && /Jordan/.test(ct) && /Kindergarten Reading and English/.test(ct) && /K12-K-ELA-\d{8}/.test(ct) && /McLearn Media/.test(ct));
  ok('certificate says it is not school credit or accredited', /not school credit/.test(ct) && /not an accredited school/.test(ct));
  await p.fill('#k12nm', 'Jordan Lee'); await p.click('.k12-namef button'); await p.waitForTimeout(150);
  ok('name on certificate can be changed', (await p.textContent('.k12-cert-name')) === 'Jordan Lee');
  await p.emulateMedia({media:'print'});
  ok('print shows only the certificate', await p.locator('.k12-cert').isVisible() && !(await p.locator('.k12-namef').isVisible()));
  await p.emulateMedia({media:'screen'});
  await go(p, '#k12');
  ok('hub parent table shows earned certificate', /Earned/.test(await txt(p)));

  // Child profiles from Homeschool keep separate progress.
  await p.evaluate(() => { hsSet().kids.push({id:'kid1', name:'Ava', grade:'2', subjects:[], record:[]}); save(); }); await go(p, '#home'); await go(p, '#k12');
  await p.click('.k12-pill[data-w="kid1"]'); await p.waitForTimeout(200);
  ok('child profile picks their homeschool grade', await p.locator('.k12-grade.on[data-g="2"]').count() === 1 && /Which grade is Ava in/.test(await txt(p)));
  ok('child progress is separate', await p.evaluate(() => Object.keys(k12P('kid1').sk).length === 0));

  // Phone layout
  const q = await mk({viewport:{width:375, height:740}, isMobile:true, hasTouch:true});
  for (const h of ['#k12', '#k12/9-math', '#k12/7-ela/' + await q.evaluate(() => k12Skills('7', 'ela').find(x => x.read).id)]) {
    await go(q, h); if (h.split('/').length === 3) { await q.click('[data-act=k12Start]'); await q.waitForTimeout(100); }
    const w = await q.evaluate(() => document.documentElement.scrollWidth); ok('phone: no sideways scroll on ' + h, w <= 380, w);
  }
  const pq = await q.evaluate(() => !!document.querySelector('.k12-passage'));
  ok('reading skill shows the passage above the question', pq);
  ok('no page errors', errs.length === 0, errs);
  console.log(`\n${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
