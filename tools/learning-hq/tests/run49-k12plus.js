/* Find my starting point, daily warm-up, weekly report, trusted sources and movie version.
   Serve learn/ first: node serve-learn.mjs (port 8765) */
let pw; try { pw = require('playwright'); } catch (_) { pw = require('/opt/npm-tools/node_modules/playwright'); }
let good = 0, bad = 0; const T = (n, c, x) => { c ? good++ : bad++; console.log(c ? 'ok  ' : 'FAIL', n, c ? '' : JSON.stringify(x) || ''); };
(async () => {
  const b = await pw.chromium.launch({executablePath:process.env.CHROME || '/usr/bin/google-chrome', args:['--no-sandbox']}), c = await b.newContext({viewport:{width:390, height:844}, serviceWorkers:'block'}), p = await c.newPage(), errs = [];
  p.on('pageerror', e => errs.push(e.message)); await p.addInitScript(() => localStorage.setItem('mclearn_tour_v1', '1'));
  await p.goto('http://127.0.0.1:8765/index.html?k12test#k12'); await p.waitForSelector('.kp-hub'); T('quick starts show on the K-12 page', await p.locator('.kp-hub a').count() === 3);
  const go = async h => { await p.evaluate(h => { location.hash = h; }, h); await p.waitForTimeout(120); };
  const fits = () => p.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1);
  /* A learner who knows everything up to a grade should be placed just above it. */
  const place = async (sub, from, knows) => { await go('k12'); await go('k12place'); if (await p.locator('[data-act=kpAgain]').count()) await p.click('[data-act=kpAgain]'); await p.selectOption('#kpG', from); await p.click(`[data-act=kpPlaceGo][data-s=${sub}]`); let n = 0;
    while (n < 40 && await p.locator('.k12-qt').count()) { n++; const g = await p.evaluate(() => window.__kpq().g), k = await p.evaluate(g => K12_GRADES.indexOf(g), g), know = k <= knows; const it = await p.evaluate(() => { const q = window.__kpq(), it = q.items[q.i].it; return {typed:!!it.typed, ans:it.ans, a:it.a}; });
      if (!know) await p.click('[data-act=kpPlaceSkip]'); else if (it.typed) { await p.fill('#kpIn', String(it.ans)); await p.click('[data-kpform] .btn'); } else await p.click(`[data-act=kpPlacePick][data-j="${it.a}"]`); await p.waitForTimeout(30); }
    return {n, h:await p.textContent('#main h1')}; };
  for (const [sub, from, knows, want] of [['math', '4', 1, 'Grade 2'], ['math', '4', 5, 'Grade 6'], ['ela', '3', 3, 'Grade 4'], ['math', 'K', -1, 'Kindergarten'], ['math', '12', 12, 'Grade 12'], ['ela', '9', 7, 'Grade 8']]) { const r = await place(sub, from, knows); T(`${sub}: starts at ${from}, knows ${knows < 0 ? 'none yet' : 'up to ' + knows}, placed at ${want}`, r.h.includes(want) && r.n <= 24, r); }
  T('result fits a phone', await fits()); T('result is saved', await p.evaluate(() => S.k12.p.me.place.math.g === '12'));
  /* Practice, then the report */
  const set = async (cid, sid, right) => { await go(`k12/${cid}/${sid}`); await p.click('[data-act=k12Start]'); for (let i = 0; i < 30 && !(await p.locator('.k12-res').count()); i++) { await p.evaluate(ok => { const q = K12S, it = q.items[q.i]; if (it.typed) { const f = document.querySelector('[data-k12form]'); f.v.value = ok ? it.ans : 'zz9'; f.requestSubmit(); } else document.querySelector(`[data-act=k12Pick][data-j="${ok ? it.a : (it.a + 1) % it.ch.length}"]`).click(); }, right); await p.click('#k12next'); } };
  await set('1-math', 'm1_add20', true); await set('1-sci', 's1_sky', false); await go('k12report');
  const R = await p.textContent('.kp-report'); T('report shows what went well', /Going well[\s\S]*Add within 20/.test(R), R); T('report shows what needs practice, with the questions', /Needs more practice[\s\S]*Sun, moon and stars[\s\S]*Questions to look at together/.test(R)); T('report shows what to do next', /What to do next/.test(R)); T('report fits a phone', await fits());
  await p.screenshot({path:'/tmp/k-report.png', fullPage:true}); await p.click('[data-act=kpWk][data-d="1"]'); T('week before is empty', /No practice was recorded/.test(await p.textContent('.kp-report')));
  /* Warm-up */
  await go('k12warm'); T('nothing to review the same day', /caught up/.test(await p.textContent('#main')));
  await p.evaluate(() => { Object.values(S.k12.p.me.sk).forEach(r => { r.date = new Date(Date.now() - 864e5 * 2).toISOString(); }); }); await go('k12'); await go('k12warm'); await p.click('[data-act=kpWarmGo]');
  for (let i = 0; i < 8 && await p.locator('.k12-q').count(); i++) { await p.evaluate(i => { const q = window.__kpq(), it = q.items[q.i].it; if (it.typed) { const f = document.querySelector('[data-kpform]'); f.v.value = i ? 'zz9' : it.ans; f.requestSubmit(); } else document.querySelector(`[data-act=kpWarmPick][data-j="${i ? (it.a + 1) % it.ch.length : it.a}"]`).click(); }, i); await p.waitForTimeout(40); await p.click('#kpNext'); await p.waitForTimeout(40); }
  T('warm-up finishes', /Warm-up done: 1 of 2/.test(await p.textContent('#main')), await p.textContent('#main h1')); T('remembered skills wait longer', await p.evaluate(() => Object.values(S.k12.p.me.sk).map(r => r.rv).sort().join() === '0,1'));
  /* Trusted sources */
  await go('k12/5-sci/s5_sky'); const L = await p.$$eval('#main a[target=_blank]', a => a.map(x => [x.href, x.rel])); T('official sources show and open safely', L.length && L.every(x => /^https:\/\/[\w.-]+\.gov\//.test(x[0]) && /noopener/.test(x[1])), L); T('no movie or clip is promised before it exists', !(await p.locator('.kp-video').count()));
  await p.screenshot({path:'/tmp/k-skill.png', fullPage:true}); await go('k12place'); if (await p.locator('[data-act=kpAgain]').count()) await p.click('[data-act=kpAgain]'); await p.screenshot({path:'/tmp/k-place.png', fullPage:true});
  /* Movie version, with a pretend movie list */
  const q = await c.newPage(); await q.route('**/movies/index.json', r => r.fulfill({json:{lessons:{'K-math/mk_count':'Kindergarten_Math_01', 'K-math/mk_order':'../bad'}}})); await q.addInitScript(() => localStorage.setItem('mclearn_tour_v1', '1')); await q.goto('http://127.0.0.1:8765/index.html?k12test#k12/K-math/mk_count'); await q.waitForSelector('.kp-video'); T('a finished movie shows with captions and a save button', await q.locator('.kp-video track').count() === 1 && await q.locator('a[download]').count() === 1);
  T('no page errors', !errs.length, errs); console.log(`${good} passed, ${bad} failed`); await b.close(); process.exit(bad ? 1 : 0);
})();
