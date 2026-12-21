// K-12 learning games (source/k12games.js, k12gamedata.js, k12spell.js): hub, all five games played to the end
// at several grades, every grade's math facts, every Sort It rule and Match set, best scores, phone layout.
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
      try { Object.defineProperty(window, 'speechSynthesis', {value:{getVoices:() => [], speak:u => { window.__said.push(u.text); }, cancel(){}, pause(){}, resume(){}, speaking:false, pending:false, addEventListener(){}, onvoiceschanged:null}}); } catch (_) {}
    });
    await p.goto(U); await p.waitForTimeout(1200); await p.evaluate(() => { S.soundEnabled = true; save(); }); return p; };
  const go = async (p, h) => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(400); await p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove())); };
  const txt = p => p.evaluate(() => document.querySelector('#main').innerText);
  const p = await mk({viewport:{width:1280, height:900}});

  // Content sweep
  const sweep = await p.evaluate(() => {
    const bad = [];
    for (const g of K12_GRADES) for (let i = 0; i < 200; i++) { const f = k12gFact(g); if (!f.q || !Number.isInteger(f.a) || /NaN|undefined/.test(f.q)) { bad.push(['fact', g, f]); break; } }
    K12_SORT.forEach((band, bi) => band.forEach(r => { for (let i = 0; i < 30; i++) { const d = r.gen ? r.gen() : r; if (!d.yes.length || !d.no.length || d.yes.some(x => d.no.map(String).includes(String(x)))) { bad.push(['sort', bi, r.t, d]); break; } if (!r.gen) break; } if (!K12_SUBJ[r.s]) bad.push(['subj', r.t]); }));
    K12_MATCH.forEach((band, bi) => band.forEach(m => { for (let i = 0; i < 20; i++) { const ps = m.gen ? m.gen() : m.p; const L = ps.map(x => x[0]), R = ps.map(x => x[1]);
      if (ps.length < 5 || new Set(L).size !== L.length || new Set(R).size !== R.length) { bad.push(['match', bi, m.t, ps.length]); break; } if (!m.gen) break; } }));
    for (const g of [...K12_GRADES]) { const l = k12SpellList(g); if (l.length < 20 || l.some(w => !w.sen.toLowerCase().includes(w.w.toLowerCase()) || k12Blank(w.sen, w.w).toLowerCase().includes(w.w.toLowerCase()))) bad.push(['spell', g]); }
    const subj = {}; K12_SORT.forEach((b, i) => b.forEach(r => subj[i + r.s] = 1)); K12_MATCH.forEach((b, i) => b.forEach(r => subj['m' + i + r.s] = 1));
    return {bad, subj:Object.keys(subj).length};
  });
  ok('every grade, rule, match set and spelling list is well formed', sweep.bad.length === 0, sweep.bad.slice(0, 5));
  ok('all four subjects in every band for Sort It and Memory Match', sweep.subj === 32, sweep.subj);

  await go(p, '#k12'); await p.click('.k12-grade[data-g="3"]'); await p.waitForTimeout(200);
  ok('K-12 hub shows five games for the grade', await p.locator('#main .k12g-card').count() === 5);
  await go(p, '#k12games');
  ok('games page opens', /Learning games/.test(await p.textContent('#main h1')) && await p.locator('.k12g-card').count() === 5);
  ok('games page in the menu', await p.locator('#nav a[href="#k12games"]').count() > 0);

  // Math Facts Race, grade 3, no clock: 20 correct answers using keypad and typing
  await go(p, '#k12play/race-3');
  await p.click('[data-act=k12gOpt][data-v="false"]'); await p.click('[data-act=k12gPlay]'); await p.waitForTimeout(100);
  ok('race shows a fact and number pad', await p.locator('.k12g-fact').count() === 1 && await p.locator('.k12g-key').count() === 12);
  await p.fill('#k12gIn', '99999'); await p.click('.k12g-ans .btn'); await p.waitForTimeout(60);
  ok('wrong answer: try again', /Try again/.test(await txt(p)));
  for (let i = 0; i < 20; i++) { const a = await p.evaluate(() => KG.q.a);
    if (i === 0) { for (const ch of String(a).replace('-', '−')) await p.click(`.k12g-key[data-k="${ch}"]`); } else await p.fill('#k12gIn', String(a));
    await p.click('.k12g-ans .btn'); await p.waitForTimeout(40); }
  ok('race ends at 20 facts with 3 stars', /20 math facts/.test(await txt(p)) && await p.locator('.k12g-end .k12-stars i.on').count() === 3);
  ok('race best saved', await p.evaluate(() => k12P().gm['race:3'].best === 20));
  // clock mode
  await p.click('[data-act=k12gAgain]'); await p.waitForTimeout(100);
  await p.evaluate(() => { KG.clock = true; KG.end = Date.now() + 1200; if (!KG_T) KG_T = setInterval(k12gTick, 250); }).catch(() => {});
  await p.evaluate(() => { const a = KG.q.a; document.querySelector('#k12gIn').value = a; }); await p.click('.k12g-ans .btn'); await p.waitForTimeout(1800);
  ok('clock runs out and ends the race', await p.locator('.k12g-end').count() === 1, await txt(p));
  // negative answers in grade 7
  const neg = await p.evaluate(() => { for (let i = 0; i < 200; i++) { const f = k12gFact('7'); if (f.a < 0) return k12Val('−' + Math.abs(f.a)) === f.a && k12Val('-' + Math.abs(f.a)) === f.a; } return true; });
  ok('negative answers accept - and −', neg);

  // Spelling Bee grade 2: first word right, second wrong twice, rest right
  await go(p, '#k12play/bee-2'); await p.click('[data-act=k12gPlay]'); await p.waitForTimeout(100);
  const w0 = await p.evaluate(() => KG.words[0].w);
  ok('bee reads the word and sentence on start', (await p.evaluate(() => window.__said.slice(-1)[0] || '')).startsWith(w0 + '.'));
  ok('bee clue hides the word', !(await p.textContent('.k12g-clue')).toLowerCase().includes(w0.toLowerCase()));
  for (let i = 0; i < 10; i++) { const w = await p.evaluate(() => KG.words[KG.i].w);
    if (i === 1) { await p.fill('#k12gIn', 'zzz'); await p.click('.k12g-ans .btn'); await p.waitForTimeout(40); ok('bee hint after a miss', /letters and starts with/.test(await txt(p))); await p.fill('#k12gIn', 'qqq'); await p.click('.k12g-ans .btn'); await p.waitForTimeout(40); ok('bee reveals after two misses', /The word is/.test(await txt(p))); }
    else { await p.fill('#k12gIn', i === 2 ? w.toUpperCase() : w); await p.click('.k12g-ans .btn'); await p.waitForTimeout(40); }
    await p.click('#k12gNext'); await p.waitForTimeout(40); }
  ok('bee ends with 18 of 20 points and lists the missed word', /18 points of 20/.test(await txt(p)) && await p.locator('.k12g-miss li').count() === 1);

  // Word Builder grade K: tap tiles, a wrong build, then keyboard
  await go(p, '#k12play/build-K'); await p.click('[data-act=k12gPlay]'); await p.waitForTimeout(100);
  for (let i = 0; i < 8; i++) { const w = await p.evaluate(() => KG.words[KG.i].w);
    const t0 = await p.evaluate(() => KG.tiles.join(''));
    if (i === 0 && t0.split('').reverse().join('') !== w) { for (const k of [...Array(w.length).keys()].reverse()) await p.click(`.k12g-tile[data-k="${k}"]`); await p.waitForTimeout(40);
      ok('wrong build says not yet', /Not yet/.test(await txt(p))); await p.click('[data-act=k12gClear]'); }
    if (i % 2) { await p.locator('body').click({position:{x:5, y:5}}).catch(() => {}); for (const ch of w) await p.keyboard.press(ch); }
    else { for (const ch of w) { const k = await p.evaluate(c => KG.tiles.findIndex((x, i) => x === c && !KG.used.includes(i)), ch); await p.click(`.k12g-tile[data-k="${k}"]`); } }
    await p.waitForTimeout(40); await p.click('#k12gNext'); await p.waitForTimeout(40); }
  ok('word builder ends', await p.locator('.k12g-end').count() === 1 && /points of 16/.test(await txt(p)), await txt(p));

  // Sort It grade 5 science: pick exactly the right items
  await go(p, '#k12play/sort-5'); await p.click('[data-act=k12gOpt][data-v="sci"]'); await p.click('[data-act=k12gPlay]'); await p.waitForTimeout(100);
  ok('sort shows science rule', /Science/.test(await p.textContent('.k12g-top')));
  const rounds = await p.evaluate(() => KG.rules.length);
  for (let r = 0; r < rounds; r++) { const ks = await p.evaluate(() => KG.items.map((x, i) => x.ok ? i : -1).filter(i => i >= 0));
    if (r === 0) { const no = await p.evaluate(() => KG.items.findIndex(x => !x.ok)); await p.click(`.k12g-bub[data-k="${no}"]`); await p.click(`.k12g-bub[data-k="${no}"]`); }
    for (const k of ks) await p.click(`.k12g-bub[data-k="${k}"]`);
    await p.click('[data-act=k12gSortCheck]'); await p.waitForTimeout(40); if (r === 0) ok('perfect round message', /Perfect round/.test(await txt(p)));
    await p.click('#k12gNext'); await p.waitForTimeout(40); }
  ok('sort ends with 3 stars', await p.locator('.k12g-end .k12-stars i.on').count() === 3);

  // Memory Match grade 9: perfect play = 6 flips
  await go(p, '#k12play/match-9'); await p.click('[data-act=k12gPlay]'); await p.waitForTimeout(100);
  ok('10 or 12 cards face down', await p.locator('.k12g-cardf').count() >= 10 && await p.locator('.k12g-cardf.up').count() === 0);
  const firstTwo = await p.evaluate(() => { const c = KG.cards; const i = 0, j = c.findIndex((x, k) => k !== 0 && x.k !== c[0].k); return [i, j]; });
  await p.click(`.k12g-cardf[data-k="${firstTwo[0]}"]`); await p.click(`.k12g-cardf[data-k="${firstTwo[1]}"]`); await p.waitForTimeout(40);
  ok('a non-pair stays open with a message', /Not a pair/.test(await txt(p)) && await p.locator('.k12g-cardf.up').count() === 2);
  const np = await p.evaluate(() => KG.cards.length / 2);
  for (let k = 0; k < np; k++) { const [i, j] = await p.evaluate(k => { const c = KG.cards; return [c.findIndex(x => x.k === k && x.side === 'a'), c.findIndex(x => x.k === k && x.side === 'b')]; }, k);
    await p.click(`.k12g-cardf[data-k="${i}"]`); await p.click(`.k12g-cardf[data-k="${j}"]`); await p.waitForTimeout(30); }
  ok('match ends: all pairs in one more flip than pairs', new RegExp(np + ' pairs in ' + (np + 1) + ' flips').test(await txt(p)));
  ok('activity log has a game line', await p.evaluate(() => S.activity.some(a => /Played Memory Match \(Grade 9\)/.test(a.message))));
  await go(p, '#k12games'); await p.click('.k12-grade[data-g="9"]'); await p.waitForTimeout(200);
  ok('best score shows on the game card', new RegExp('Best: ' + (np + 1) + ' flips').test(await txt(p)));

  // Phone
  const q = await mk({viewport:{width:375, height:740}, isMobile:true, hasTouch:true});
  for (const h of ['#k12games', '#k12play/race-4', '#k12play/match-2', '#k12play/build-8', '#k12play/sort-11']) { await go(q, h); if (h.includes('play')) { await q.click('[data-act=k12gPlay]'); await q.waitForTimeout(100); }
    const w = await q.evaluate(() => document.documentElement.scrollWidth); ok('phone: no sideways scroll on ' + h, w <= 380, w); }
  ok('no page errors', errs.length === 0, errs);
  console.log(`\n${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
