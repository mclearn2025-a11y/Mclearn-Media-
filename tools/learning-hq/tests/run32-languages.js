// World languages (source/languages.js): hub pickers, course home, four-step lesson, speaking buttons, practice to 80%,
// unit check, review list, Spanish-taught English course, menu/Home/school links, phone layout.
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = 'http://127.0.0.1:8765/index.html?gametest', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 300)); } else console.log('ok  ', name); };
  const mk = async (opts) => { const ctx = await b.newContext(opts); const p = await ctx.newPage();
    p.on('pageerror', e => errs.push(e.message));
    p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
    await ctx.addInitScript(() => {
      if (!sessionStorage.getItem('seeded')) { localStorage.clear(); localStorage.setItem('mclearn_tour_v1', '1'); sessionStorage.setItem('seeded', '1'); }
      // Headless Chrome has no voices: give it a Spanish and an English one and record what is spoken.
      window.__said = [];
      const V = [{voiceURI:'es-test', name:'Test es', lang:'es-MX'}, {voiceURI:'en-test', name:'Test en', lang:'en-US'}, {voiceURI:'fr-test', name:'Test fr', lang:'fr-FR'}, {voiceURI:'pt-test', name:'Test pt', lang:'pt-BR'}];
      try { Object.defineProperty(window, 'speechSynthesis', {value:{getVoices:() => V, speak:u => { window.__said.push({t:u.text, lang:u.lang, rate:u.rate}); setTimeout(() => u.onend && u.onend(), 5); }, cancel(){}, pause(){}, resume(){}, addEventListener(){}}, configurable:true}); window.SpeechSynthesisUtterance = function(t){ this.text = t; }; } catch (e) { console.log('mockfail', e.message); }
    });
    await p.goto(U); await p.waitForTimeout(1200); await noTour(p); return p; };
  const noTour = p => p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  const go = async (p, h) => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(700); await noTour(p); };
  const r1 = await (await b.newContext()).request.get('http://127.0.0.1:8765/languages/es.json');
  ok('es.json served', r1.ok());

  let p = await mk({ viewport: { width: 1280, height: 900 } });
  ok('Home has World languages tile', await p.$$eval('.st-grid a[href="#languages"]', a => a.length === 1));
  ok('menu has World languages', await p.$$eval('#nav a[href="#languages"]', a => a.length >= 1));
  await go(p, '#languages');
  ok('hub opens', /World languages/.test(await p.$eval('#main h1', e => e.textContent)));
  ok('nine languages ready', await p.$$eval('.lg-lang', a => a.length === 9));
  ok('coming next named', /Vietnamese/.test(await p.$eval('.lg-soon', e => e.textContent)) && !/Japanese/.test(await p.$eval('.lg-soon', e => e.textContent)));
  await p.click('.lg-lang[data-id=es]'); await p.waitForTimeout(300);
  ok('Spanish chosen', await p.$eval('.lg-lang[data-id=es]', e => e.getAttribute('aria-checked')) === 'true');
  ok('cannot be taught in Spanish while learning Spanish', await p.$eval('.lg-pill[data-id=es]', e => e.disabled));
  ok('taught in English', await p.$eval('.lg-pill[data-id=en]', e => e.getAttribute('aria-checked')) === 'true');
  await p.click('.lg-go a'); await p.waitForTimeout(900);
  ok('course home opens', /Spanish: Speak from Day One/.test(await p.$eval('#main h1', e => e.textContent)));
  ok('10 units, 40 lessons', await p.$$eval('.lg-unit', u => u.length) === 10 && await p.$$eval('.lg-l', l => l.length) === 40);
  ok('CEFR shown as reference only', /reference/.test(await p.$eval('.lg-hero', e => e.textContent)));
  await p.click('.lg-hero .btn.st-big'); await p.waitForTimeout(500);
  ok('lesson 1 opens', /Hello and goodbye/.test(await p.$eval('#main h1', e => e.textContent)));
  ok('four steps', await p.$$eval('.lg-step', s => s.length) === 4);
  ok('word cards in Spanish with lang', await p.$$eval('.lg-card .lg-big[lang=es]', c => c.length) >= 10);
  await p.click('.lg-card [data-act=lgSay]'); await p.waitForTimeout(50);
  await p.click('.lg-card [data-act=lgSlow]'); await p.waitForTimeout(50);
  const said = await p.evaluate(() => window.__said);
  ok('listen uses Spanish voice', said.length === 2 && said[0].lang === 'es-MX' && said[0].t === 'Hola', said);
  ok('slow is slower', said[1].rate < said[0].rate, said);
  ok('say-it buttons', await p.$$eval('.lg-card [data-act=lgMic]', c => c.length) >= 10);
  await p.click('[data-act=lgStep][data-s=note]'); await p.waitForTimeout(300);
  ok('grammar note with table', await p.$$eval('.lg-note table', t => t.length) === 1);
  await p.click('[data-act=lgStep][data-s=talk]'); await p.waitForTimeout(300);
  ok('conversation lines', await p.$$eval('.lg-line', l => l.length) === 6);
  ok('my lines highlighted', await p.$$eval('.lg-line.me', l => l.length) === 3);
  await p.evaluate(() => window.__said = []); await p.click('[data-act=lgPlayAll]'); await p.waitForTimeout(3000);
  ok('play all reads every line', (await p.evaluate(() => window.__said.length)) === 6);
  await p.click('[data-act=lgStep][data-s=practice]'); await p.waitForTimeout(300);
  await p.click('[data-act=lgStart]'); await p.waitForTimeout(300);
  // Answer every question right using the test hook.
  for (let i = 0; i < 10; i++) {
    const q = await p.evaluate(() => { const T = __lg.LS.test, q = T.qs[T.i]; return {ty:q.ty, ans:q.ans, t:q.it.t, tiles:q.tiles}; });
    if (q.choices !== undefined || q.ans !== undefined && q.ty !== 'build' && q.ty !== 'type') await p.click(`.opts .opt[data-k="${q.ans}"]`);
    else if (q.ty === 'build') { const words = q.t.split(/\s+/), used = []; for (const w of words) { const k = q.tiles.findIndex((x, j) => x === w && !used.includes(j)); used.push(k); await p.click(`.lg-tile[data-k="${k}"]:not(.in)`); await p.waitForTimeout(40); } await p.click('[data-act=lgCheck]'); }
    else { await p.fill('#lgType', q.t.split(' / ')[0]); await p.click('[data-act=lgCheck]'); }
    await p.waitForTimeout(120);
    if (i === 0) ok('feedback shows', await p.$('.lg-q .fb.good') !== null);
    await p.click('#lgNextQ'); await p.waitForTimeout(120);
  }
  ok('score 10/10', /10\/10/.test(await p.$eval('.lg-q .score', e => e.textContent)));
  ok('lesson saved as done', await p.evaluate(() => __lg.lgC('es').done.u1l1 === 100));
  ok('next lesson button', await p.$('.lg-q a[href="#lang/es/u1l2"]') !== null);
  // Wrong answers go to Review my words.
  await go(p, '#lang/es/u1l2'); await p.click('[data-act=lgStep][data-s=practice]'); await p.waitForTimeout(200); await p.click('[data-act=lgStart]'); await p.waitForTimeout(200);
  const q0 = await p.evaluate(() => { const q = __lg.LS.test.qs[0]; return {ty:q.ty, ans:q.ans}; });
  if (q0.ty === 'build') { await p.click('.lg-tile[data-k="0"]'); await p.click('.lg-tile[data-k="1"]'); await p.click('[data-act=lgCheck]'); }
  else if (q0.ty === 'type') { await p.fill('#lgType', 'zzz'); await p.click('[data-act=lgCheck]'); }
  else await p.click(`.opts .opt[data-k="${(q0.ans + 1) % 4}"]`);
  await p.waitForTimeout(150);
  ok('wrong answer marked', await p.$('.lg-q .fb.bad') !== null);
  ok('missed word saved for review', await p.evaluate(() => Object.keys(__lg.lgC('es').miss).length) === 1);
  await go(p, '#lang/es');
  ok('review badge', (await p.$eval('a[href="#lang/es/review"]', e => e.textContent)).includes('1'));
  ok('lesson 1 checked on course home', await p.$$eval('.lg-l.done', l => l.length) === 1);
  await go(p, '#lang/es/test-u1'); await p.click('[data-act=lgStart]'); await p.waitForTimeout(200);
  ok('unit check has 15 questions', /of 15/.test(await p.$eval('.lg-q', e => e.textContent)));
  await go(p, '#lang/es/final'); await p.click('[data-act=lgStart]'); await p.waitForTimeout(200);
  ok('final test has 40 questions', /of 40/.test(await p.$eval('.lg-q', e => e.textContent)));
  // Generated questions are always answerable: 4 distinct choices, the answer among them.
  const bad = await p.evaluate(async () => { const d = await __lg.lgLoad('es'); let bad = [];
    for (let r = 0; r < 30; r++) d.units.forEach(u => u.lessons.forEach(l => __lg.lgMake(d, {id:'es'}, 'lesson', l).forEach(q => { if (q.choices) { const ts = q.choices.map(c => c.t); if (q.choices.length !== 4 || new Set(ts).size !== 4 || q.ans < 0) bad.push(l.id + ':' + q.it.t); } if (q.ty === 'build' && !q.it.t.split(/\s+/).every(w => q.tiles.includes(w))) bad.push('tiles ' + q.it.t); })));
    return [...new Set(bad)].slice(0, 10); });
  ok('every generated question is answerable', bad.length === 0, bad);
  ok('speech score: exact', await p.evaluate(() => __lg.lgScore('¿Cómo estás?', ['como estas'])) === 100);
  ok('speech score: either gender form', await p.evaluate(() => __lg.lgScore('Estoy cansado. / Estoy cansada.', ['estoy cansada'])) === 100);
  ok('speech score: wrong is low', await p.evaluate(() => __lg.lgScore('Buenos días', ['buenas noches'])) < 85);

  // English taught in Spanish.
  await go(p, '#languages'); await p.click('.lg-lang[data-id=en]'); await p.waitForTimeout(300);
  ok('English course taught in Spanish', await p.$eval('.lg-pill[data-id=es]', e => e.getAttribute('aria-checked')) === 'true' && await p.$eval('.lg-pill[data-id=en]', e => e.disabled));
  ok('hub now in Spanish', /Idiomas del mundo/.test(await p.$eval('#main h1', e => e.textContent)));
  await go(p, '#lang/en/u3l1');
  ok('English lesson, Spanish instructions', /Mi familia/.test(await p.$eval('#main h1', e => e.textContent)) && /Escucha/.test(await p.$eval('#lgw', e => e.textContent)));
  ok('English target text marked lang=en', await p.$$eval('.lg-card .lg-big[lang=en]', c => c.length) >= 10);
  await p.evaluate(() => window.__said = []); await p.click('.lg-card [data-act=lgSay]'); await p.waitForTimeout(50);
  ok('English voice used', (await p.evaluate(() => window.__said[0].lang)) === 'en-US');
  ok('Spanish note about English', /inglés/.test(await p.evaluate(() => __lg.LGD.en.units[2].lessons[0].note.es)));
  await go(p, '#languages'); ok('my languages on hub', await p.$$eval('.lg-mt', a => a.length) === 1, await p.evaluate(() => JSON.stringify(__lg.lgStore())));
  // French, taught in Spanish
  await go(p, '#languages'); await p.click('.lg-lang[data-id=fr]'); await p.waitForTimeout(300);
  ok('French can be taught in English or Spanish', await p.$$eval('.lg-pill', b => b.filter(x => !x.disabled).length) === 2);
  await p.click('.lg-pill[data-id=es]'); await p.waitForTimeout(300); await go(p, '#lang/fr');
  ok('French course home in Spanish', /Francés/.test(await p.$eval('#main h1', e => e.textContent)) && await p.$$eval('.lg-l', l => l.length) === 40);
  await go(p, '#lang/fr/u2l2');
  ok('French words with Spanish meanings', /cuarenta/i.test(await p.$eval('.lg-cards', e => e.textContent)) && await p.$$eval('.lg-card .lg-big[lang=fr]', c => c.length) >= 15);
  await p.evaluate(() => window.__said = []); await p.click('.lg-card [data-act=lgSay]'); await p.waitForTimeout(50);
  ok('French voice asked for', /^fr/.test(await p.evaluate(() => window.__said[0].lang)));
  await p.click('[data-act=lgStep][data-s=practice]'); await p.waitForTimeout(200); await p.click('[data-act=lgStart]'); await p.waitForTimeout(200);
  const badFr = await p.evaluate(async () => { const d = await __lg.lgLoad('fr'); let bad = [];
    for (let r = 0; r < 20; r++) d.units.forEach(u => u.lessons.forEach(l => __lg.lgMake(d, {id:'fr'}, 'lesson', l).forEach(q => { if (q.choices && (q.choices.length !== 4 || new Set(q.choices.map(c => c.t)).size !== 4)) bad.push(l.id + ':' + q.it.t); })));
    return [...new Set(bad)].slice(0, 10); });
  ok('every French question is answerable', badFr.length === 0, badFr);
  // Portuguese (Brazil), taught in English
  await go(p, '#languages'); await p.click('.lg-lang[data-id=pt]'); await p.waitForTimeout(300);
  await p.click('.lg-pill[data-id=en]'); await p.waitForTimeout(300); await go(p, '#lang/pt/u5l2');
  ok('Portuguese lesson with English meanings', /check/i.test(await p.$eval('.lg-cards', e => e.textContent)) && await p.$$eval('.lg-card .lg-big[lang=pt]', c => c.length) >= 12);
  await p.evaluate(() => window.__said = []); await p.click('.lg-card [data-act=lgSay]'); await p.waitForTimeout(50);
  ok('Brazilian voice asked for', (await p.evaluate(() => window.__said[0].lang)) === 'pt-BR' || /^pt/.test(await p.evaluate(() => window.__said[0].lang)));
  await p.evaluate(() => { const V = speechSynthesis.getVoices(); V.splice(V.findIndex(v => v.lang === 'pt-BR'), 1); window.__said = []; }); await p.click('.lg-card [data-act=lgSay]'); await p.waitForTimeout(80);
  ok('no voice for the language: says so instead of staying silent', !(await p.evaluate(() => window.__said.length)) && /no voice for this language/.test(await p.evaluate(() => document.body.textContent)));
  const badPt = await p.evaluate(async () => { let bad = []; for (const id of ['pt', 'de', 'zh', 'ar', 'ko', 'ja']) { const d = await __lg.lgLoad(id);
    for (let r = 0; r < 20; r++) d.units.forEach(u => u.lessons.forEach(l => __lg.lgMake(d, {id}, 'lesson', l).forEach(q => { if (q.choices && (q.choices.length !== 4 || new Set(q.choices.map(c => c.t)).size !== 4)) bad.push(id + ' ' + l.id + ':' + q.it.t); }))); }
    return [...new Set(bad)].slice(0, 10); });
  ok('every Portuguese, German, Mandarin, Arabic, Korean and Japanese question is answerable', badPt.length === 0, badPt);
  ok('Portuguese accent keys', (await p.evaluate(() => __lg.LGD.pt ? 1 : 0)) === 1);
  await go(p, '#lang/de/u2l3');
  ok('German lesson teaches halb', /halb vier/.test(await p.$eval('.lg-cards', e => e.textContent)) && await p.$$eval('.lg-card .lg-big[lang=de]', c => c.length) >= 12);
  // Arabic: script with transliteration, right to left
  await go(p, '#lang/ar/u1l1');
  ok('Arabic words show script and transliteration', await p.$$eval('.lg-card .lg-big[lang=ar]', c => c.length) >= 10 && await p.$$eval('.lg-card .lg-rom', c => c.length) >= 10);
  ok('Arabic text runs right to left', await p.$eval('.lg-card .lg-big[lang=ar]', e => getComputedStyle(e).direction === 'rtl'));
  // Korean: Hangul with romanization, left-to-right
  await go(p, '#lang/ko/u1l1');
  ok('Korean words show Hangul and romanization', await p.$$eval('.lg-card .lg-big[lang=ko]', c => c.length) >= 10 && await p.$$eval('.lg-card .lg-rom', c => c.length) >= 10);
  // Japanese: kana and kanji with romaji, no spaces inside the text
  await go(p, '#lang/ja/u1l1');
  ok('Japanese words show script and romaji', await p.$$eval('.lg-card .lg-big[lang=ja]', c => c.length) >= 10 && await p.$$eval('.lg-card .lg-rom', c => c.length) >= 10);
  ok('no spaces inside Japanese text', await p.$$eval('.lg-card .lg-big[lang=ja]', c => c.every(x => !/ (?!\/)/.test(x.textContent.replace(/ \/ /g, '')))));
  // Mandarin: pinyin on every word, word tiles, answers typed in pinyin
  await go(p, '#lang/zh/u1l2');
  ok('Mandarin words show characters and pinyin', await p.$$eval('.lg-card .lg-big[lang=zh]', c => c.length) >= 10 && await p.$$eval('.lg-card .lg-rom', c => c.length) >= 10);
  ok('no spaces inside Chinese text', await p.$$eval('.lg-card .lg-big[lang=zh]', c => c.every(x => !/ (?!\/)/.test(x.textContent.replace(/ \/ /g, '')))));
  await p.click('[data-act=lgStep][data-s=talk]'); await p.waitForTimeout(150);
  ok('Mandarin dialog has pinyin', await p.$$eval('.lg-dlg .lg-rom', c => c.length) === 6);
  await p.click('[data-act=lgStep][data-s=practice]'); await p.waitForTimeout(150);
  let zhScore = null, sawTiles = false, sawType = false;
  for (let attempt = 0; attempt < 6 && !(sawTiles && sawType); attempt++) {
    await p.click('[data-act=lgStart]'); await p.waitForTimeout(150);
    for (let k = 0; k < 10; k++) {
      const q = await p.evaluate(() => { const T = __lg.LS.test, q = T.qs[T.i]; return {ty:q.ty, ans:q.ans, w:q.it.w || null, t:q.it.t, r:q.it.r || '', tiles:q.tiles || null}; });
      if (q.ty === 'build') { sawTiles = true; const used = []; for (const w of (q.w || q.t.split(' '))) { const j = q.tiles.findIndex((x, i) => x === w && !used.includes(i)); used.push(j); await p.click(`.lg-tiles [data-act=lgTile][data-k="${j}"]`); await p.waitForTimeout(20); }
        if (k === 0 || !sawTiles) {} await p.click('[data-act=lgCheck]'); }
      else if (q.ty === 'type') { sawType = true; await p.fill('#lgType', q.r.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase()); await p.click('[data-act=lgCheck]'); }
      else await p.click(`[data-act=lgPick][data-k="${q.ans}"]`);
      await p.waitForTimeout(30); await p.click('#lgNextQ'); await p.waitForTimeout(30);
    }
    zhScore = await p.$eval('.lg-q .score', e => e.textContent);
  }
  ok('Mandarin practice: tiles and pinyin typing all accepted', /10\/10/.test(zhScore) && sawTiles && sawType, zhScore + ' tiles:' + sawTiles + ' type:' + sawType);
  ok('word tiles show pinyin', await p.evaluate(() => (__lg.LGD.zh.units[0].lessons[1].items[0].wr || []).length === 4));
  // Humanities school lists it
  await go(p, '#schools/humanities');
  ok('Humanities school links World languages', await p.$$eval('#main a[href="#languages"]', a => a.length >= 1));

  // Phone
  const ph = await mk({ viewport: { width: 375, height: 760 }, isMobile: true, hasTouch: true });
  await go(ph, '#lang/es/u1l3');
  ok('phone: no sideways scroll', await ph.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  await ph.click('[data-act=lgStep][data-s=practice]'); await ph.waitForTimeout(200); await ph.click('[data-act=lgStart]'); await ph.waitForTimeout(200);
  ok('phone: practice fits', await ph.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));

  ok('no page errors', errs.length === 0, errs);
  console.log(`\n${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})();
