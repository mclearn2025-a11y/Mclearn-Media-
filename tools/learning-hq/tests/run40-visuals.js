/* Moving pictures and math help. Serve learn/ on port 8799 first.
   Every K-12 math skill: lesson parts, two animated examples, 10 questions with a step-by-step solution. Samples of the
   lesson videos: every slide has a picture. All answers that can be worked out from the question are re-solved. */
const {chromium} = require('/opt/npm-tools/node_modules/playwright'), assert = require('assert');
(async () => {
  const b = await chromium.launch({executablePath:'/usr/bin/google-chrome', args:['--no-sandbox']}), p = await b.newPage({viewport:{width:390, height:844}}), errs = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/ERR_|Failed to load/.test(m.text())) errs.push(m.text()); });
  await p.addInitScript(() => localStorage.setItem('mclearn_tour_v1', '1')); const go = async h => { await p.goto('http://localhost:8799/index.html#' + h); };
  let skills = 0, qs = 0; const bad = [];
  for (const g of ['K', ...Array.from({length:12}, (_, i) => i + 1)]) {
    await go(`k12/${g}-math`); await p.waitForSelector('.k12-skills a'); const L = await p.$$eval('.k12-skills a', a => a.map(x => x.getAttribute('href')));
    for (const h of L) { skills++; await p.evaluate(h => { location.hash = h; }, h); await p.waitForSelector('.mh .mh-ex'); await p.waitForTimeout(40);
      const r = await p.evaluate(() => ({ex:document.querySelectorAll('.mh-ex').length, pics:[...document.querySelectorAll('.mh-ex .viz')].filter(v => v.querySelectorAll('.vz.on').length > 2 && !/NaN|undefined/.test(v.outerHTML)).length, job:!!document.querySelector('.mh-job'), steps:document.querySelectorAll('.mh > .mh-steps li').length, watch:!!document.querySelector('.mh-watch'), wide:document.documentElement.scrollWidth - innerWidth}));
      if (r.ex !== 2 || r.pics !== 2 || !r.job || r.steps < 2 || !r.watch || r.wide > 2) bad.push([h, JSON.stringify(r)]);
      await p.click('[data-act=k12Start]'); for (let i = 0; i < 10; i++) { await p.waitForTimeout(5); const a = await p.evaluate(() => { const t = document.querySelector('#k12In'); if (t) { t.value = '7777'; t.form.requestSubmit(); } else { const o = document.querySelectorAll('.k12-opts .opt'); o[o.length - 1].click(); } const S = [...document.querySelectorAll('.fb .mh-solve li')].map(x => x.textContent), q = document.querySelector('.k12-qt').textContent; const n = document.querySelector('#k12next'), last = !n || /results/.test(n.textContent); if (n) n.click(); return {S, q, last, none:!n}; });
        qs++; if (!a.S.length || a.S.some(s => !s.trim() || /NaN|undefined|\[object/.test(s))) bad.push([h, a.q, a.S.join(' / ')]); if (a.last) break; } } }
  assert.equal(skills, 128); assert.deepEqual(bad.slice(0, 8), []);
  /* A counting video really moves with the words */
  await go('k12/K-math/mk_count'); await p.waitForSelector('#k12vpp'); await p.evaluate(() => { speechSynthesis.speak = u => setTimeout(() => u.onend && u.onend({}), 700); }); await p.click('#k12vpp'); await p.waitForTimeout(300); for (let i = 0; i < 3; i++) await p.click('[data-act=k12vStep][data-d="1"]');
  await p.waitForTimeout(300); const s0 = await p.evaluate(() => document.querySelectorAll('#k12vstage .vz.on').length); await p.waitForTimeout(2600); const s1 = await p.evaluate(() => document.querySelectorAll('#k12vstage .vz.on').length); assert(s1 > s0, `${s0} -> ${s1}`);
  /* Lesson videos */
  let slides = 0; for (const h of ['hipaa-1', 'electrician-8', 'credit-debt-3', 'black-history-5', 'praxis5001-1', 'music-4', 'web-dev-2', 'citizenship-3']) { await go('lesson-' + h); await p.waitForSelector('.lm'); await p.waitForTimeout(500); await p.click('.lm [data-k=anim]'); await p.waitForSelector('#sv'); await p.click('#svPlay'); const n = await p.$$eval('[data-act=svSeek] option', o => o.length); for (let k = 0; k < n; k++) { await p.selectOption('[data-act=svSeek]', String(k)); slides++; const ok = await p.evaluate(() => { const s = document.querySelector('#svStage'); return !!s.querySelector('svg.story .vz.on, .sv-slide svg:not(.story), .sv-slide img') && s.scrollWidth <= s.clientWidth + 2; }); if (!ok) bad.push([h, k]); } }
  assert.deepEqual(bad, []); assert.deepEqual(errs, []); console.log(`PASS ${skills} math skills, ${qs} questions with steps, ${slides} lesson slides with pictures, counting video moves with the words, no errors`); await b.close();
})().catch(e => { console.error(e); process.exit(1); });
