const { chromium } = require('/tmp/pw/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args:['--no-sandbox'] });
  const errs=[]; const U='http://127.0.0.1:8765/index.html';
  const ctx = await b.newContext({viewport:{width:1280,height:900}}); const p = await ctx.newPage();
  p.on('pageerror', e=>errs.push(e.message)); p.on('console', m=>{ if(m.type()==='error') errs.push('console '+m.text()); });
  await p.goto(U+'#course-praxis5412'); await p.waitForTimeout(800);
  console.log('exam section:', await p.$eval('#exam h2', e=>e.textContent));
  console.log('facts:', await p.$$eval('#exam .facts dd', d=>d.map(x=>x.textContent).join(' | ')));
  console.log('ready:', await p.$eval('.ready b', e=>e.textContent));
  console.log('plan weeks:', await p.$$eval('.plan>li', l=>l.length), await p.$eval('#plan p', e=>e.textContent));
  await p.screenshot({path:'/home/user/tests/shots/exam-course.png', fullPage:true});
  // full exam
  await p.click('.ch-grid [data-s=exam]').catch(() => {}); await p.click('[data-act=startExam]:not([data-half])'); await p.waitForTimeout(200); await p.click('.modal [data-y]'); await p.waitForTimeout(500);
  console.log('exam header:', await p.$eval('.exam .muted.small', e=>e.textContent), '| timer', await p.$eval('#timer', e=>e.textContent));
  console.log('q count text:', await p.$eval('.exam .row span.muted.small', e=>e.textContent));
  const live = await p.evaluate(()=>{const s=JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1'));const L=s.examLive;const c={};L.list.forEach(x=>c[x.cat]=(c[x.cat]||0)+1);return {n:L.list.length,min:L.exam.secs[0].minutes,cats:c,uniq:new Set(L.list.map(x=>x.qi)).size}});
  console.log('full exam:', JSON.stringify(live));
  // answer 5 using keyboard then next
  for (let i=0;i<5;i++){ await p.keyboard.press('b'); await p.waitForTimeout(80); await p.click('[data-act=examMove][data-d="1"]'); await p.waitForTimeout(80); }
  await p.click('[data-act=examFlag]'); await p.waitForTimeout(100);
  await p.click('.qgrid button[data-i="2"]'); await p.waitForTimeout(100);
  console.log('after grid jump:', await p.$eval('.exam .row span.muted.small', e=>e.textContent), 'selected:', await p.$$eval('.opt.sel', x=>x.length));
  await p.screenshot({path:'/home/user/tests/shots/exam-q.png', fullPage:true});
  // reload resumes
  await p.reload(); await p.waitForTimeout(800);
  console.log('after reload:', await p.$eval('h1', e=>e.textContent.slice(0,50)), '| timer', await p.$eval('#timer', e=>e.textContent));
  // go elsewhere and back via course page resume button
  await p.goto(U+'#course-praxis5412'); await p.waitForTimeout(500);
  console.log('resume btn:', await p.$eval('#exam .btn', e=>e.textContent));
  // force time expiry
  await p.evaluate(()=>{const k='mclearn_learning_headquarters_v1';const s=JSON.parse(localStorage.getItem(k));s.examLive.exam.secStart=Date.now()-170*60000;localStorage.setItem(k,JSON.stringify(s));});
  await p.reload(); await p.waitForTimeout(2500);
  console.log('after expiry hash:', await p.evaluate(()=>location.hash), '| h1', await p.$eval('h1', e=>e.textContent));
  await p.goto(U+'#course-praxis5412'); await p.waitForTimeout(500);
  console.log('history rows:', await p.$$eval('#exam table:last-of-type tbody tr', r=>r.map(x=>x.textContent)));
  console.log('checklist:', await p.$$eval('.checks li', l=>l.map(x=>x.className+':'+x.textContent.trim().slice(0,45))));
  console.log('ready after:', await p.$eval('.ready b', e=>e.textContent));
  // half exam, submit via dialog
  await p.click('.ch-grid [data-s=exam]').catch(() => {}); await p.click('[data-act=startExam][data-half]'); await p.click('.modal [data-y]'); await p.waitForTimeout(400);
  console.log('half:', await p.$eval('.exam .row span.muted.small', e=>e.textContent), await p.$eval('#timer', e=>e.textContent));
  await p.keyboard.press('a'); await p.waitForTimeout(80);
  await p.click('[data-act=examReview]'); await p.waitForTimeout(150); await p.click('[data-act=examEnd]'); await p.waitForTimeout(150); console.log('confirm:', await p.$eval('.modal p', e=>e.textContent)); await p.click('.modal [data-y]'); await p.waitForTimeout(400);
  console.log('result:', await p.$eval('h1', e=>e.textContent), await p.$eval('.score', e=>e.textContent), '| cats rows', await p.$$eval('.qbox table tbody tr', r=>r.length), '| misses', await p.$$eval('.sec.qbox details', d=>d.length));
  await p.screenshot({path:'/home/user/tests/shots/exam-result.png', fullPage:false});
  await p.click('[data-act=retrySet]'); await p.waitForTimeout(300); console.log('retry:', await p.$eval('.qbox .muted.small', e=>e.textContent));
  // plan checkbox
  await p.goto(U+'#course-praxis5412'); await p.waitForTimeout(400);
  await p.check('[data-act=planWeek][data-w="0"]'); await p.waitForTimeout(200);
  console.log('plan done:', await p.$$eval('.plan>li.done', l=>l.length));
  // 5358 full exam build and ACT unavailable
  await p.goto(U+'#course-praxis5358'); await p.waitForTimeout(800);
  console.log('5358 exam btn:', await p.$eval('#exam .btn', e=>e.textContent));
  await p.goto(U+'#course-act'); await p.waitForTimeout(400);
  console.log('ACT:', await p.$eval('#exam .btn', e=>e.textContent.slice(0,90)), '| sections rows', await p.$$eval('#exam table:first-of-type tbody tr', r=>r.length));
  await p.goto(U+'#course-sat'); await p.waitForTimeout(400);
  console.log('SAT facts:', await p.$$eval('#exam .facts dd', d=>d.map(x=>x.textContent).join(' | ')));
  // phone
  const ph = await b.newContext({viewport:{width:390,height:844}}); const q = await ph.newPage(); q.on('pageerror', e=>errs.push('phone '+e.message));
  await q.goto(U+'#course-praxis5412'); await q.waitForTimeout(800); console.log('phone width', await q.evaluate(()=>document.documentElement.scrollWidth));
  await q.click('.ch-grid [data-s=exam]').catch(() => {}); await q.click('[data-act=startExam][data-half]'); await q.click('.modal [data-y]'); await q.waitForTimeout(400); console.log('phone exam width', await q.evaluate(()=>document.documentElement.scrollWidth));
  await q.screenshot({path:'/home/user/tests/shots/phone-exam.png'});
  console.log('ERRORS:', errs.length?errs.join('\n'):'none'); await b.close();
})();
