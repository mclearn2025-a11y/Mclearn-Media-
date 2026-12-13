const { chromium } = require('/tmp/pw/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args:['--no-sandbox'] });
  const errs=[]; const U='http://127.0.0.1:8765/index.html';
  const ctx = await b.newContext({viewport:{width:1280,height:900}}); const p = await ctx.newPage();
  p.on('pageerror', e=>errs.push(e.message)); p.on('console', m=>{ if(m.type()==='error') errs.push('console '+m.text()); });
  const go = async h => { await p.goto(U+'#'+h); await p.waitForTimeout(1200); };
  const t = async s => (await p.$eval(s, e=>e.textContent.replace(/\s+/g,' ').trim().slice(0,200)).catch(e=>'MISSING '+s));
  await go('lesson-praxis5358-2'); console.log('preview:', await t('.preview'));
  await p.click('.preview [data-act=jump]'); await p.waitForTimeout(300);
  await p.fill('#rc','Renzulli says gifted behavior is ability, creativity and task commitment. Gagne separates gifts from talents.');
  await p.click('[data-act=recallCheck]'); await p.waitForTimeout(200); await p.check('[data-act=recallTick] >> nth=0'); await p.waitForTimeout(100);
  console.log('recall:', await t('#recall .ok'));
  console.log('speak blocks:', await p.evaluate(()=>document.querySelectorAll('#main article.reading :is(h1, .objective, h2, p, li)').length));
  await p.screenshot({path:'/home/user/tests/shots/lesson.png', fullPage:true});
  await go('course-praxis5412'); console.log('tools:', await t('section.tools'));
  await p.click('.ch-grid [data-s=practice]').catch(() => {}); await p.click('[data-act=practiceMix]'); await p.waitForTimeout(300); console.log('mix:', await t('.qbox .muted.small'));
  // wrong answer -> why chips
  for (let k=0;k<4;k++){ await p.click('.opt >> nth='+k); await p.waitForTimeout(150); if (await p.$('.fb.bad')) break; if (await p.$('#nextq')) { await p.click('#nextq'); await p.waitForTimeout(150);} }
  console.log('why:', await t('.why')); await p.click('.why [data-r=two]'); console.log('tip:', await t('.why .tip'));
  await go('course-praxis5412'); await p.click('.ch-grid [data-s=practice]').catch(() => {}); await p.click('[data-act=unitQuiz][data-u="2"]'); await p.waitForTimeout(400); console.log('unit quiz:', await t('h1'), await t('.qbox .muted.small'));
  await go('guide-praxis5358'); console.log('guide units:', await p.$$eval('.guide', g=>g.length), 'terms', await p.$$eval('.gloss dt', g=>g.length));
  await p.screenshot({path:'/home/user/tests/shots/guide.png'});
  await go('certificate-praxis5358'); console.log('cert:', await t('h1'));
  // finish all lessons for cert
  await p.evaluate(()=>{const k='mclearn_learning_headquarters_v1';const s=JSON.parse(localStorage.getItem(k));s.name='Ada';s.progress.praxis5358={started:true,completed:[...Array(34).keys()],startedAt:new Date().toISOString()};localStorage.setItem(k,JSON.stringify(s));});
  await p.reload(); await p.waitForTimeout(1200); console.log('cert2:', await t('.cert'));
  await p.screenshot({path:'/home/user/tests/shots/cert.png'});
  await go('insights'); console.log('ins2:', await t('section.sec.two'));
  await go('practice-praxis5358'); await p.click('.conf [data-v=sure]'); await p.click('.opt'); console.log('conf saved', await p.evaluate(()=>JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1')).conf.length));
  // timed exam must not show conf/why
  await go('course-praxis5358'); await p.click('.ch-grid [data-s=exam]').catch(() => {}); await p.click('[data-act=startExam][data-half]'); await p.click('.modal [data-y]'); await p.waitForTimeout(400);
  console.log('exam conf/why:', await p.$$eval('.conf,.why,.askai', x=>x.length));
  const m = await b.newContext({viewport:{width:390,height:844}, isMobile:true}); const q = await m.newPage(); q.on('pageerror', e=>errs.push('m '+e.message));
  for (const h of ['lesson-praxis5358-0','professor-praxis5358','counselor','insights','testday']) { await q.goto(U+'#'+h); await q.waitForTimeout(1000); console.log('m', h, await q.evaluate(()=>document.documentElement.scrollWidth)); }
  await q.screenshot({path:'/home/user/tests/shots/m-last.png', fullPage:true});
  console.log('errors:', errs); await b.close();
})();
