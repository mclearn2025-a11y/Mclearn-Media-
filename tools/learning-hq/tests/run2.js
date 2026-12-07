const { chromium } = require('/tmp/pw/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args:['--no-sandbox'] });
  const ctx = await b.newContext({ viewport:{width:1280,height:860} }); const p = await ctx.newPage(); const errs=[];
  p.on('pageerror', e => errs.push(e.message));
  // old prototype-format state preloaded
  await p.goto('http://127.0.0.1:8765/index.html');
  await p.evaluate(()=>{localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify({version:1,progress:{music:{started:true,completed:[0,1],startedAt:new Date().toISOString()}},completedLessons:['music:0','music:1'],questionAttempts:4,correctAnswers:3,estimatedMinutes:30,goals:[{id:1,text:'Old goal',done:false,created:'x'}],notes:[],lastCourse:'music',theme:'dark',activity:[{message:'a',date:new Date().toISOString()}],regionalPlan:{regionType:'us_state',jurisdictionName:'Mississippi',targetCredential:'',localBenchmark:'',bundledCourses:['act'],checked:{0:true}}}))});
  await p.reload(); await p.waitForTimeout(200);
  console.log('migrated next:', await p.$eval('.next', e=>e.textContent.trim().slice(0,90)));
  await p.screenshot({path:'/home/user/tests/shots/dark-home.png'});
  await p.click('[data-act=goal]'); // toggle old numeric id goal
  console.log('old goal done:', await p.evaluate(()=>JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1')).goals[0].done));
  await p.goto('http://127.0.0.1:8765/index.html#lesson-music-2'); await p.fill('#ln','Remember gain staging'); await p.waitForTimeout(600);
  await p.click('[data-act=startSet][data-n="3"]'); await p.waitForTimeout(150);
  console.log('quick check:', await p.$eval('.small.muted, .muted.small', e=>e.textContent));
  await p.goto('http://127.0.0.1:8765/index.html#practice'); await p.click('[data-act=startSet][data-n="20"]'); await p.waitForTimeout(150);
  console.log('mixed20:', await p.$eval('.muted.small', e=>e.textContent));
  await p.goto('http://127.0.0.1:8765/index.html#learning'); await p.screenshot({path:'/home/user/tests/shots/dark-learning.png', fullPage:true});
  await p.goto('http://127.0.0.1:8765/index.html#explore'); await p.fill('#fq','phonemic'); await p.waitForTimeout(100);
  console.log('search:', await p.$eval('#clist p', e=>e.textContent));
  // restore pasted backup
  await p.goto('http://127.0.0.1:8765/index.html#preferences');
  await p.fill('#rtxt', JSON.stringify({application:'x',data:{progress:{},completedLessons:[],goals:[{id:5,text:'restored goal'}]}}));
  await p.click('[data-act=restoreText]'); await p.click('.modal [data-y]'); await p.waitForTimeout(100);
  console.log('restored goals:', await p.evaluate(()=>JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1')).goals.map(g=>g.text)));
  // service worker offline
  const sw = await p.evaluate(async()=>{const r=await navigator.serviceWorker.ready; return !!r.active;});
  await p.waitForTimeout(500); await ctx.setOffline(true); await p.reload(); 
  console.log('sw active', sw, 'offline h1:', await p.$eval('h1', e=>e.textContent).catch(()=>'FAILED'));
  console.log('ERRORS:', errs.join('\n')||'none'); await b.close();
})();
