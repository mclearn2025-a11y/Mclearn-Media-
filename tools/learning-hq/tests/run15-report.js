const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args:['--no-sandbox'] });
  const errs = [], U = 'http://127.0.0.1:8765/index.html', K = 'mclearn_learning_headquarters_v1';
  const ctx = await b.newContext({viewport:{width:1280,height:900}}); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/api\/|404/.test(m.text())) errs.push('console ' + m.text()); });
  const noTour = () => p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  const ids = {praxis5358:'praxis5358', act:'act', sat:'sat', 'praxis-plt':'praxis_plt', for890:'for890', praxis5752:'praxis5752', workkeys:'workkeys', praxis5412:'praxis5412'};
  const st = {tourDone:true, name:'Ada', qLast:{}, examHistory:[], passScore:{praxis5358:{state:'Mississippi', score:157}}};
  for (const id of Object.values(ids)) { const r = require('../../../learn/courses/' + id + '.json'); const cats = [...new Set(r.questions.map(q => q.rc || q.category))];
    r.questions.forEach((q, i) => { if (i % 3 === 2) return; const ci = cats.indexOf(q.rc || q.category); st.qLast[id + ':' + i] = (i * 7 + ci * 13) % 100 < 40 + ci * 9 ? 1 : 0; });
    st.examHistory.push({course:id, date:new Date().toISOString(), score:70, total:100, used:3600}); }
  await ctx.addInitScript(s => { if (!sessionStorage.getItem('seeded')) { localStorage.setItem('mclearn_learning_headquarters_v1', s); localStorage.setItem('mclearn_tour_v1', '1'); sessionStorage.setItem('seeded', '1'); } }, JSON.stringify(st));
  await p.goto(U); await p.waitForTimeout(800);
  for (const slug of Object.keys(ids)) {
    await p.goto(U + '#course-' + slug); await p.waitForTimeout(1300); await noTour();
    const teaser = await p.$$eval('#rp-where ~ ol.rp-rank > li', l => l.length), est = await p.$$eval('.rp-est', l => l.length);
    await p.goto(U + '#report-' + slug); await p.waitForTimeout(900); await noTour();
    const info = await p.evaluate(() => ({h1:document.querySelector('h1').textContent, rows:[...document.querySelectorAll('table.stack')[0].querySelectorAll('tbody tr')].map(r => [...r.cells].map(c => c.textContent).join(' | ')), links:document.querySelectorAll('.rp-rank a[href*=lesson]').length, overall:document.querySelector('dl.facts').textContent}));
    console.log('\n==', slug, '| teaser items', teaser, '| est labels', est, '|', info.h1, '| lesson links', info.links, '\n', info.overall, '\n ', info.rows.join('\n  '));
  }
  await p.goto(U + '#report-praxis5358'); await p.waitForTimeout(800); await noTour(); await p.screenshot({path:'/tmp/rp-5358.png', fullPage:true});
  await p.goto(U + '#course-praxis5358'); await p.waitForTimeout(900); await noTour(); await p.evaluate(() => document.getElementById('rp-where').scrollIntoView()); await p.screenshot({path:'/tmp/rp-teaser.png'});
  // copy + practice
  await p.goto(U + '#report-act'); await p.waitForTimeout(800); await noTour();
  await ctx.grantPermissions(['clipboard-read', 'clipboard-write']);
  await p.click('[data-act=copyReadyReport]'); await p.waitForTimeout(300); const txt = await p.evaluate(() => navigator.clipboard.readText()); console.log('\nCOPY:\n' + txt.split('\n').slice(0, 12).join('\n'));
  await p.click('[data-act=practiceRp] >> nth=0'); await p.waitForTimeout(600); console.log('practice hash', await p.evaluate(() => location.hash), await p.$$eval('.qbox, [data-act=pick], .choice', x => x.length));
  // Spanish
  await p.goto(U + '#report-praxis5358'); await p.waitForTimeout(800); await p.click('[data-act=toggleLang] >> nth=0'); await p.waitForTimeout(1200); await noTour(); console.log('ES h1/h2:', await p.$$eval('h1,h2', h => h.map(x => x.textContent).join(' / ')));
  // phone
  const m = await b.newContext({viewport:{width:390,height:844}, isMobile:true}); const q = await m.newPage(); q.on('pageerror', e => errs.push(e.message));
  await q.goto(U); await q.evaluate(([k, s]) => localStorage.setItem(k, s), [K, await p.evaluate(k => localStorage.getItem(k), K)]);
  await q.goto(U + '#report-sat'); await q.waitForTimeout(1300); await q.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove())); await q.screenshot({path:'/tmp/rp-phone.png', fullPage:true});
  console.log('overflow on phone:', await q.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 2));
  console.log('ERRORS', errs); await b.close();
})();
