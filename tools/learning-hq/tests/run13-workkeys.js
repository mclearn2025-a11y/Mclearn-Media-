// WorkKeys course: charts in passages, three-test timed exam, level and certificate estimate.
// Serve learn/ on :8765 first (python3 -m http.server 8765 -d learn). PW = path to playwright-core.
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args:['--no-sandbox'] });
  const errs = [], U = 'http://127.0.0.1:8765/index.html', K = 'mclearn_learning_headquarters_v1';
  const ctx = await b.newContext({viewport:{width:1280,height:900}}); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/api\/|404/.test(m.text())) errs.push('console ' + m.text()); });
  const noTour = () => p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  await p.goto(U + '#course-workkeys'); await p.waitForTimeout(1200); await noTour();
  console.log('title:', await p.$eval('h1', e => e.textContent));
  console.log('exam facts:', await p.$$eval('#exam .facts dd', d => d.map(x => x.textContent).join(' | ')));
  console.log('category buttons:', await p.$$eval('[data-act=practiceCat]', d => d.map(x => x.textContent).join(' | ')));
  const lessonLinks = await p.$$eval('a[href*="lesson"]', a => a.map(x => x.getAttribute('href')).filter(h => /workkeys/.test(h)));
  console.log('lesson links:', lessonLinks.length, lessonLinks.slice(15, 17));
  await p.screenshot({path:'/home/user/tests/shots/wk-course.png', fullPage:false});
  // the Graphic Literacy lesson on bar, line and pie charts (16th lesson)
  { await p.goto(U + '#lesson-workkeys-16'); await p.waitForTimeout(900); await noTour();
    console.log('lesson h1:', await p.$eval('h1', e => e.textContent), '| charts', await p.$$eval('figure.chartbox svg', x => x.length), '| tables', await p.$$eval('table.psgt', x => x.length));
    await p.screenshot({path:'/home/user/tests/shots/wk-lesson-charts.png', fullPage:true}); }
  // full exam
  await p.goto(U + '#course-workkeys'); await p.waitForTimeout(600); await noTour();
  await p.click('.ch-grid [data-s=exam]').catch(() => {}); await p.click('[data-act=startExam]:not([data-half])'); await p.waitForTimeout(200); await p.click('.modal [data-y]'); await p.waitForTimeout(500);
  const live = await p.evaluate(k => { const s = JSON.parse(localStorage.getItem(k)); const L = s.examLive, c = {}; L.list.forEach(x => c[x.cat] = (c[x.cat] || 0) + 1); return {n:L.list.length, secs:L.exam.secs.map(x => x.name + ' ' + (x.to - x.from) + 'q/' + x.minutes + 'm'), cats:c}; }, K);
  console.log('exam:', JSON.stringify(live), '| timer', await p.$eval('#timer', e => e.textContent));
  // jump to section 2 (Graphic Literacy) by expiring section 1
  await p.evaluate(k => { const s = JSON.parse(localStorage.getItem(k)); s.examLive.exam.secStart = Date.now() - 56 * 60000; localStorage.setItem(k, JSON.stringify(s)); }, K);
  await p.reload(); await p.waitForTimeout(2500);
  console.log('section now:', await p.$eval('.exam .muted.small', e => e.textContent));
  let g = 0; for (let i = 0; i < 12 && !g; i++) { g = (await p.$$('.exam figure.chartbox svg')).length + (await p.$$('.exam table.psgt')).length; if (!g) { await p.click('[data-act=examMove][data-d="1"]'); await p.waitForTimeout(80); } }
  console.log('graphic shown in a GL question:', g);
  await p.screenshot({path:'/home/user/tests/shots/wk-exam-gl.png', fullPage:false});
  // answer 4 of every 5 correctly by script, then submit the remaining sections
  await p.evaluate(async k => { const s = JSON.parse(localStorage.getItem(k)); const d = await (await fetch('courses/workkeys.json')).json(); s.examLive.answers = s.examLive.list.map((x, i) => i % 7 === 6 ? null : d.questions[x.qi].answer); localStorage.setItem(k, JSON.stringify(s)); }, K);
  await p.reload(); await p.waitForTimeout(1500);
  for (let i = 0; i < 4; i++) { const rv = await p.$('[data-act=examReview]'); if (rv) { await rv.click(); await p.waitForTimeout(250); } const btn = await p.$('[data-act=examEnd]'); if (!btn) break; await btn.click(); await p.waitForTimeout(250); const y = await p.$('.modal [data-y]'); if (y) await y.click(); await p.waitForTimeout(600); }
  console.log('result h1:', await p.$eval('h1', e => e.textContent), '| score', await p.$eval('.score', e => e.textContent));
  console.log('level rows:', await p.$$eval('table.stack', t => { const x = t.find(tb => /Estimate/.test(tb.textContent)); return x ? [...x.querySelectorAll('tbody tr')].map(r => r.textContent.replace(/\s+/g, ' ').trim()) : []; }));
  console.log('certificate:', await p.$$eval('p.small b', b => b.map(x => x.textContent).filter(t => /Certificate/.test(t)).join(' | ')));
  await p.screenshot({path:'/home/user/tests/shots/wk-result.png', fullPage:true});
  // course page after the exam: category groups cover all three tests
  await p.goto(U + '#course-workkeys'); await p.waitForTimeout(700);
  console.log('category buttons after:', await p.$$eval('[data-act=practiceCat]', d => d.length));
  await p.click('.ch-grid [data-s=practice]').catch(() => {}); await p.click('[data-act=practiceCat]'); await p.waitForTimeout(500);
  console.log('practice started:', await p.$eval('h1', e => e.textContent.slice(0, 80)));
  // Core still builds its exam after the multi-section category change
  await p.goto(U + '#course-praxis5752'); await p.waitForTimeout(800);
  console.log('Core exam button:', await p.$eval('#exam .btn', e => e.textContent.slice(0, 60)), '| Core category buttons', await p.$$eval('[data-act=practiceCat]', d => d.length));
  // phone layout
  const ph = await b.newContext({viewport:{width:390,height:844}}); const q = await ph.newPage(); q.on('pageerror', e => errs.push('phone ' + e.message));
  await q.goto(U + '#lesson-workkeys-16'); await q.waitForTimeout(900); console.log('phone width', await q.evaluate(() => document.documentElement.scrollWidth));
  await q.screenshot({path:'/home/user/tests/shots/wk-phone.png', fullPage:false});
  console.log('ERRORS:', errs.length ? errs : 'none');
  await b.close();
})();
