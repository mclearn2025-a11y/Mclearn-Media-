const { chromium } = require('/tmp/pw/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args:['--no-sandbox'] });
  const errs = [];
  const shot = process.argv[2] || '/home/user/tests/shots';
  for (const [name, vp] of [['desk',{width:1280,height:860}],['phone',{width:390,height:844}]]) {
    const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    p.on('pageerror', e => errs.push(name+' pageerror: '+e.message));
    p.on('console', m => { if (m.type()==='error') errs.push(name+' console: '+m.text()); });
    await p.goto('http://127.0.0.1:8765/index.html');
    await p.waitForTimeout(300);
    await p.screenshot({ path: `${shot}/${name}-home.png`, fullPage: false });
    if (name === 'desk') {
      await p.fill('#nm', 'Michael'); await p.click('form[data-form=name] button');
      for (const h of ['explore','academic','original','learning','practice','pathway','portfolio','preferences','course-praxis5358','lesson-praxis5358-0','course-praxis-plt','practice-act','practice-mixed']) {
        await p.goto('http://127.0.0.1:8765/index.html#'+h); await p.waitForTimeout(150);
        const t = await p.$eval('h1', e=>e.textContent).catch(()=> 'NO H1'); console.log(h, '=>', t.trim().slice(0,60));
      }
      // lesson complete
      await p.goto('http://127.0.0.1:8765/index.html#lesson-praxis5358-0'); await p.click('[data-act=toggleLesson]');
      // practice full run
      await p.goto('http://127.0.0.1:8765/index.html#practice-sat');
      for (let i=0;i<20;i++){ const o = await p.$('.opt:not([disabled])'); if(!o) break; await o.click(); await p.click('#nextq'); }
      console.log('result:', await p.$eval('.score', e=>e.textContent).catch(()=>'none'));
      await p.screenshot({ path: `${shot}/desk-results.png` });
      // goals
      await p.goto('http://127.0.0.1:8765/index.html#pathway'); await p.fill('#gText','Pass Praxis 5358'); await p.click('form[data-form=goal] button');
      await p.click('[data-act=setPath][data-id=educator]');
      await p.screenshot({ path: `${shot}/desk-pathway.png`, fullPage:true });
      await p.goto('http://127.0.0.1:8765/index.html#course-act'); await p.click('[data-act=jump][data-id=projects]'); await p.fill('#pj0','My timed set notes'); await p.click('[data-act=saveProject][data-i="0"]');
      await p.goto('http://127.0.0.1:8765/index.html#portfolio'); await p.screenshot({ path: `${shot}/desk-portfolio.png`, fullPage:true });
      await p.goto('http://127.0.0.1:8765/index.html#home'); await p.waitForTimeout(100); await p.screenshot({ path: `${shot}/desk-home2.png`, fullPage:true });
      const st = await p.evaluate(()=>JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1')));
      console.log('state: lessons',st.completedLessons.length,'q',st.questionAttempts,'goals',st.goals.length,'proj',st.projects.length,'path',st.path,'hist',st.practiceHistory.length);
      // dark mode
      await p.click('#themeBtn'); await p.screenshot({ path: `${shot}/desk-dark.png` });
    } else {
      for (const h of ['course-music','practice-music','explore']) { await p.goto('http://127.0.0.1:8765/index.html#'+h); await p.waitForTimeout(150); await p.screenshot({ path: `${shot}/phone-${h}.png`, fullPage:false }); }
      const w = await p.evaluate(()=>document.documentElement.scrollWidth); console.log('phone scrollWidth', w);
    }
    await ctx.close();
  }
  console.log('ERRORS:', errs.length ? errs.join('\n') : 'none');
  await b.close();
})();
