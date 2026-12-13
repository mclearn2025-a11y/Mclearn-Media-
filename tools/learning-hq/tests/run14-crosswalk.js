const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args:['--no-sandbox'] });
  const errs = [], U = 'http://127.0.0.1:8765/index.html', K = 'mclearn_learning_headquarters_v1';
  const ctx = await b.newContext({viewport:{width:1280,height:900}}); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/api\/|404/.test(m.text())) errs.push('console ' + m.text()); });
  const noTour = () => p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  for (const slug of ['praxis5358', 'act', 'sat', 'praxis-plt', 'for890']) {
    await p.goto(U + '#course-' + slug); await p.waitForTimeout(1300); await noTour();
    const rows = await p.$$eval('#crosswalk ~ div table tbody tr', r => r.length);
    const links = await p.$$eval('#crosswalk ~ div table a[href*=lesson]', a => a.length);
    console.log(slug, 'crosswalk rows', rows, 'lesson links', links, '| groups', await p.$$eval('h4', h => h.map(x => x.textContent).join(' / ')));
  }
  await p.goto(U + '#course-praxis5358'); await p.waitForTimeout(800); await noTour();
  await p.evaluate(() => document.getElementById('crosswalk').scrollIntoView());
  await p.screenshot({path:'/tmp/cw-5358.png'});
  // ACT exam proportions
  await p.goto(U + '#course-act'); await p.waitForTimeout(800); await noTour();
  await p.click('.ch-grid [data-s=exam]').catch(() => {}); await p.click('[data-act=startExam]:not([data-half])'); await p.waitForTimeout(200); await p.click('.modal [data-y]'); await p.waitForTimeout(600);
  const live = await p.evaluate(async k => { const s = JSON.parse(localStorage.getItem(k)); const L = s.examLive; const r = await fetch('courses/act.json').then(x => x.json()); const c = {};
    L.list.forEach(x => { const q = r.questions[x.qi]; c[q.rc] = (c[q.rc] || 0) + 1; }); return {n:L.list.length, secs:L.exam.secs.map(x => x.name + ' ' + (x.to - x.from)), rc:c}; }, K);
  console.log('ACT exam', JSON.stringify(live));
  // answer everything and submit to see reporting-category table
  for (let s = 0; s < 4; s++) {
    const n = await p.evaluate(k => { const s = JSON.parse(localStorage.getItem(k)); const L = s.examLive; const x = L.exam.secs[L.exam.sec]; return x.to - x.from; }, K);
    for (let i = 0; i < n; i++) { await p.click('[data-act=examPick] >> nth=0'); if (i + 1 < n) await p.click('[data-act=examMove][data-d="1"]'); }
    if (await p.$('[data-act=examReview]')) { await p.click('[data-act=examReview]'); await p.waitForTimeout(200); }
    await p.click('[data-act=examEnd]'); await p.waitForTimeout(250); const m = await p.$('.modal [data-y]'); if (m) { await m.click(); await p.waitForTimeout(300); }
  }
  await p.waitForTimeout(500);
  console.log('result h1:', await p.$eval('h1', e => e.textContent), '| rc rows', await p.$$eval('h2.h3 + p + table tbody tr', r => r.length));
  await p.screenshot({path:'/tmp/act-result.png', fullPage:true});
  // original course syllabus
  await p.goto(U + '#course-entrepreneurship'); await p.waitForTimeout(1200); await noTour();
  console.log('syllabus weeks', await p.$$eval('#syllabus table >> nth=0', t => t.length), await p.$$eval('#syllabus tbody tr', r => r.length), '| rubric header', await p.$$eval('#syllabus .tablewrap th', t => t.map(x => x.textContent).join(' | ')));
  await p.evaluate(() => document.getElementById('syllabus').scrollIntoView()); await p.screenshot({path:'/tmp/syllabus.png', fullPage:false});
  // phone
  const m = await b.newContext({viewport:{width:390,height:844}, isMobile:true}); const q = await m.newPage(); q.on('pageerror', e => errs.push(e.message));
  await q.goto(U + '#course-act'); await q.waitForTimeout(1300); await q.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  await q.evaluate(() => document.getElementById('crosswalk').scrollIntoView()); await q.screenshot({path:'/tmp/cw-phone.png'});
  console.log('overflow on phone:', await q.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 2));
  console.log('errors:', errs.length ? errs : 'none'); await b.close();
})();
