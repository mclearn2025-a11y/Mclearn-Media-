// Needs `wrangler pages dev` serving learn/ under /learn/ and functions/ on :8788 with a local D1 (see README, Cloud features).
const { chromium } = require('/tmp/pw/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args:['--no-sandbox'] });
  const errs=[]; const U='http://127.0.0.1:8788/learn/';
  const ctx = await b.newContext({viewport:{width:1280,height:900}}); const p = await ctx.newPage();
  p.on('pageerror', e=>errs.push(e.message)); p.on('console', m=>{ if(m.type()==='error') errs.push('console '+m.text()); });
  const go = async h => { await p.goto(U+'#'+h); await p.waitForTimeout(1300); };
  const t = async s => (await p.$eval(s, e=>e.textContent.replace(/\s+/g,' ').trim().slice(0,220)).catch(e=>'MISSING '+s));
  await go('home'); console.log('tour:', await t('.modal.tour h2'));
  for (let k=0;k<6;k++){ await p.click('.modal.tour [data-t=next]'); await p.waitForTimeout(150); }
  console.log('tour closed:', !(await p.$('.modal.tour')), 'hash', await p.evaluate(()=>location.hash));
  console.log('next (explore):', await t('.nextstep'));
  await go('lesson-praxis5358-2'); console.log('next (lesson):', await t('.nextstep')); console.log('watch:', await t('#watch')); console.log('lesson tutor:', await t('#lessontutor h2'));
  await p.click('#lessontutor [data-act=lessonTutorAsk]'); await p.waitForTimeout(1800);
  console.log('tutor page:', await t('h1'), '|', await t('#tstat')); console.log('answer:', await t('#tlast'));
  await p.fill('#tq','What is task commitment?'); await p.click('form[data-form=tutor] button.btn:not([type=button])'); await p.waitForTimeout(800); console.log('answer2:', await t('#tlast'));
  await p.click('[data-act=tutorQuiz]'); await p.waitForTimeout(300); await p.click('.tquiz .opt >> nth=0'); await p.waitForTimeout(300); console.log('quiz reply:', await t('#tlast'));
  await p.screenshot({path:'/home/user/tests/shots/tutor.png', fullPage:true});
  await go('course-praxis5358'); console.log('next (course):', await t('.nextstep'));
  await go('practice-praxis5358');
  for (let k=0;k<4;k++){ await p.click('.opt >> nth='+k); await p.waitForTimeout(200); if (await p.$('.fb.bad')) break; await p.click('#nextq'); await p.waitForTimeout(200);}
  await p.click('[data-act=tutorExplain]'); await p.waitForTimeout(800); console.log('explain:', await t('.tutorbox'));
  await p.screenshot({path:'/home/user/tests/shots/explain.png', fullPage:true});
  await go('voicequiz-praxis5358'); console.log('vq:', await t('h1')); await p.click('[data-act=vqStart][data-n="5"]'); await p.waitForTimeout(500); await p.click('[data-act=vqStop]').catch(()=>{}); await p.waitForTimeout(200);
  await p.click('.opt >> nth=1'); await p.waitForTimeout(200); console.log('vq fb:', await t('.fb'));
  await go('studio'); console.log('studio:', await t('.band p.small')); await p.click('[data-act=studioScript][data-i="0"]'); await p.waitForTimeout(200); console.log('script:', (await t('pre.script')).slice(0,160));
  await p.fill('#yt1','https://www.youtube.com/watch?v=dQw4w9WgXcQ'); await p.click('[data-act=studioDlMedia]').catch(()=>{});
  await go('achievements'); console.log('ach:', await t('.stats')); console.log('badges on:', await p.$$eval('.badge.on', x=>x.length));
  // account
  await go('account'); await p.click('[data-act=acTab][data-t=up]'); await p.waitForTimeout(200);
  await p.fill('#nh','learner.ui'); await p.fill('#nn','Ada'); await p.fill('#np1','password123'); await p.check('input[name=agree]'); await p.click('form[data-form=signup] button'); await p.waitForTimeout(2500);
  console.log('signed in:', await t('#main section.band h2'), '|', await t('#main [role=status]'));
  // finish course + claim cert
  await p.waitForTimeout(5000);
  await p.evaluate(()=>{const k='mclearn_learning_headquarters_v1';const s=JSON.parse(localStorage.getItem(k)); s.progress.praxis5358={started:true,completed:[...Array(34).keys()],startedAt:new Date().toISOString()}; s.completedLessons=[...Array(34).keys()].map(i=>'praxis5358:'+i); localStorage.setItem(k,JSON.stringify(s)); const c=JSON.parse(localStorage.getItem('mclearn_cloud_v1')); c.dirty=true; localStorage.setItem('mclearn_cloud_v1',JSON.stringify(c)); });
  await p.reload(); await p.waitForTimeout(1500); await go('achievements'); await p.waitForTimeout(1200); console.log('certs:', await t('section.sec.band:last-of-type'));
  await p.click('[data-act=certClaim]'); await p.waitForTimeout(3000); console.log('cert page:', await p.evaluate(()=>location.hash), await t('.cert'));
  await p.screenshot({path:'/home/user/tests/shots/cert.png', fullPage:true});
  await go('portfolio'); await p.fill('#pfh','Future gifted ed teacher'); await p.click('form[data-form=pf] button'); await p.waitForTimeout(1500); console.log('pf:', await t('.ok.small'));
  // teacher in another context
  const c2 = await b.newContext({viewport:{width:1280,height:900}}); const q = await c2.newPage(); q.on('pageerror', e=>errs.push('T '+e.message));
  await q.goto(U+'#account'); await q.waitForTimeout(1200); if (await q.$('.modal.tour')) await q.click('.modal.tour [data-t=skip]');
  await q.click('[data-act=acTab][data-t=up]'); await q.fill('#nh','teacher.ui'); await q.fill('#np1','password123'); await q.selectOption('#nr','teacher'); await q.check('input[name=agree]'); await q.click('form[data-form=signup] button'); await q.waitForTimeout(2500);
  await q.goto(U+'#groups'); await q.waitForTimeout(1500); await q.fill('#gn','Period 3'); await q.click('form[data-form=gNew] button'); await q.waitForTimeout(2500);
  const code = await q.$eval('b.code', e=>e.textContent); console.log('class code', code);
  await q.waitForSelector('#ac'); await q.selectOption('#ak','lesson'); await q.waitForTimeout(800); await q.click('form[data-form=gAssign] button'); await q.waitForTimeout(1500);
  await q.fill('#gp','Welcome to class'); await q.click('form[data-form=gPost] button'); await q.waitForTimeout(1200);
  // student joins via invite link
  await go('join/'+code); await p.waitForTimeout(2500); console.log('student class:', await p.evaluate(()=>location.hash), await t('#main section.band'));
  await q.click('[data-act=gRefresh]'); await q.waitForTimeout(1500); console.log('teacher matrix:', await t('.matrix tbody'));
  await q.screenshot({path:'/home/user/tests/shots/class.png', fullPage:true});
  await go('home'); await p.waitForTimeout(2000); console.log('home streak/assign:', await t('.streak'), '|', await t('#main section.band'));
  // public cert in a fresh context
  const c3 = await b.newContext(); const r = await c3.newPage(); 
  await r.goto(U+'#p/learner.ui'); await r.waitForTimeout(2000); console.log('public pf:', await r.$eval('#main', e=>e.textContent.replace(/\s+/g,' ').slice(0,200)));
  const m = await b.newContext({viewport:{width:390,height:844}, isMobile:true}); const mm = await m.newPage(); mm.on('pageerror', e=>errs.push('m '+e.message));
  for (const h of ['home','tutor-praxis5358','achievements','groups','studio','account','lesson-praxis5358-0','voicequiz-act']) { await mm.goto(U+'#'+h); await mm.waitForTimeout(1200); console.log('m', h, await mm.evaluate(()=>document.documentElement.scrollWidth)); }
  await mm.screenshot({path:'/home/user/tests/shots/m-lesson.png', fullPage:false});
  console.log('errors:', errs); await b.close();
})();
