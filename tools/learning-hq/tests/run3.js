const { chromium } = require('/tmp/pw/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args:['--no-sandbox'] });
  const errs=[];
  for (const [name,vp] of [['desk',{width:1280,height:900}],['phone',{width:390,height:844}]]) {
    const ctx = await b.newContext({viewport:vp}); const p = await ctx.newPage();
    p.on('pageerror', e=>errs.push(name+' '+e.message));
    p.on('console', m=>{ if(m.type()==='error') errs.push(name+' console '+m.text()); });
    const U='http://127.0.0.1:8765/index.html';
    await p.goto(U+'#course-praxis5358'); await p.waitForTimeout(700);
    console.log(name,'course h1:', await p.$eval('h1',e=>e.textContent));
    console.log(name,'units:', await p.$$eval('#lessons details', ds=>ds.length));
    console.log(name,'lesson links:', await p.$$eval('.lessons a', a=>a.length));
    await p.screenshot({path:`/home/user/tests/shots/${name}-5358.png`, fullPage:name==='desk'});
    if (name==='desk') {
      await p.goto(U+'#lesson-praxis5358-0'); await p.waitForTimeout(600);
      console.log('lesson h1:', await p.$eval('h1',e=>e.textContent));
      console.log('has example:', await p.$('.ok h2')? 'yes':'no', '| quick check:', await p.$$eval('#qc .opts', d=>d.length));
      await p.click('#qc .opt'); await p.waitForTimeout(200);
      console.log('after answer, feedback:', await p.$$eval('#qc .fb', f=>f.length));
      await p.fill('#ap','my applied work'); await p.click('[data-act=saveApply]'); await p.waitForTimeout(200);
      await p.click('[data-act=toggleLesson]'); await p.waitForTimeout(200);
      await p.screenshot({path:'/home/user/tests/shots/desk-5358-lesson.png', fullPage:true});
      await p.goto(U+'#course-praxis5358'); await p.waitForTimeout(400);
      console.log('progress:', await p.$eval('.facts dd', e=>e.textContent));
      // final test
      await p.click('[data-act=startSet][data-n="60"]'); await p.waitForTimeout(400);
      console.log('final test:', await p.$eval('.muted.small', e=>e.textContent));
      // bank sanity via page data
      const info = await p.evaluate(async ()=>{ const d = await (await fetch('courses/praxis5358.json')).json();
        const bad = d.questions.filter(q=>!q.q||!q.choices||q.choices.length<2||q.answer==null||q.answer>=q.choices.length||!q.explanation);
        const lq = d.units.flatMap(u=>u.lessons).flatMap(l=>l.quiz||[]);
        const badl = lq.filter(q=>q.answer>=q.choices.length||!q.explanation);
        const dupes = d.questions.length - new Set(d.questions.map(q=>q.q)).size;
        return {bank:d.questions.length, bad:bad.length, lessonQ:lq.length, badl:badl.length, dupes};
      });
      console.log('data check:', JSON.stringify(info));
      await p.goto(U+'#preferences'); await p.waitForTimeout(200);
      await p.goto(U+'#learning'); await p.waitForTimeout(200);
      console.log('learning ok:', await p.$eval('h1',e=>e.textContent));
    } else {
      const w = await p.evaluate(()=>document.documentElement.scrollWidth); console.log('phone scrollWidth', w);
      await p.goto(U+'#lesson-praxis5358-3'); await p.waitForTimeout(600);
      await p.screenshot({path:'/home/user/tests/shots/phone-5358-lesson.png'});
      console.log('phone lesson width', await p.evaluate(()=>document.documentElement.scrollWidth));
    }
    await ctx.close();
  }
  console.log('ERRORS:', errs.length?errs.join('\n'):'none');
  await b.close();
})();
