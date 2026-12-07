const { chromium } = require('/tmp/pw/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args:['--no-sandbox'] });
  const errs=[]; const U='http://127.0.0.1:8765/index.html';
  const ctx = await b.newContext({viewport:{width:1280,height:900}}); const p = await ctx.newPage();
  p.on('pageerror', e=>errs.push(e.message)); p.on('console', m=>{ if(m.type()==='error') errs.push('console '+m.text()); });
  const go = async h => { await p.goto(U+'#'+h); await p.waitForTimeout(1200); };
  const t = async s => (await p.$eval(s, e=>e.textContent.replace(/\s+/g,' ').trim().slice(0,160)).catch(e=>'MISSING '+s));
  await go('home'); console.log('nav:', await p.$$eval('#nav a', a=>a.map(x=>x.textContent).join('|')));
  console.log('tabs:', await p.$$eval('#tabs a', a=>a.map(x=>x.textContent).join('|')));
  await go('course-praxis5358'); console.log('tools:', await t('.tools'));
  await p.screenshot({path:'/home/user/tests/shots/course.png'});
  // diagnostic
  await go('diagnostic-praxis5358'); await p.click('[data-act=dgStart]'); await p.waitForTimeout(200);
  let n=0; while (await p.$('[data-act=dgPick]') && n<40){ await p.click('[data-act=dgPick]'); await p.click('[data-act=dgNext]'); await p.waitForTimeout(60); n++; }
  console.log('diag answered', n, await t('h1'), await t('.score'));
  await p.screenshot({path:'/home/user/tests/shots/diag.png', fullPage:true});
  // practice with confidence
  await go('practice-praxis5358'); console.log('conf:', await t('.conf'));
  await p.click('.conf [data-v=sure]'); await p.click('.opt'); await p.waitForTimeout(200); console.log('fb:', await t('.fb b'));
  // review
  await go('review'); console.log('review:', await t('.qbox .muted.small'));
  for (let i=0;i<3;i++){ const o = await p.$('[data-act=rvPick]'); if (o){ await o.click(); await p.waitForTimeout(80); await p.click('#rvnext'); } else { const s=await p.$('#rvshow'); if (s){ await s.click(); await p.click('#rategood'); } } await p.waitForTimeout(80); }
  await p.screenshot({path:'/home/user/tests/shots/review.png', fullPage:true});
  // flashcards
  await go('cards-praxis5412'); console.log('cards:', await t('main p.muted'));
  await p.keyboard.press(' '); await p.waitForTimeout(100); console.log('back:', await t('.flash .back')); await p.keyboard.press('3'); await p.waitForTimeout(100);
  await p.click('[data-act=fcMode][data-m=quiz]'); await p.waitForTimeout(100); await p.click('[data-act=fcPick]'); console.log('quiz fb:', await t('.fb'));
  await p.screenshot({path:'/home/user/tests/shots/cards.png', fullPage:true});
  // coach
  await go('coach'); await p.fill('#ed-praxis5358', '2027-01-20'); await p.dispatchEvent('#ed-praxis5358','change'); await p.waitForTimeout(300);
  console.log('plan:', await t('.planbox p.small'));
  await p.click('[data-act=ftStart][data-m="25"]'); await p.waitForTimeout(1200); console.log('timer:', await t('#ft'));
  await p.screenshot({path:'/home/user/tests/shots/coach.png', fullPage:true});
  await go('home'); console.log('today:', await t('.today'));
  // professor
  await go('professor-praxis5358'); await p.fill('#pq','difference between acceleration and enrichment'); await p.press('#pq','Enter'); await p.waitForTimeout(300);
  console.log('prof:', await t('#profans .ans.top'), '| practice:', await t('[data-act=profPractice]'));
  await p.fill('#pq','how do I bake bread'); await p.press('#pq','Enter'); await p.waitForTimeout(300); console.log('prof off-topic:', await t('#profans .note'));
  await p.screenshot({path:'/home/user/tests/shots/prof.png', fullPage:true});
  // counselor
  await go('counselor'); await p.selectOption('#cg','gifted'); await p.selectOption('#cst','Texas'); await p.fill('#cdt','2027-03-01'); await p.click('form[data-form=counsel] .btn'); await p.waitForTimeout(300);
  console.log('counsel:', await t('#crec'));
  await p.click('[data-act=counselSave]'); await p.waitForTimeout(500); console.log('after save hash', await p.evaluate(()=>location.hash));
  await p.screenshot({path:'/home/user/tests/shots/counsel.png', fullPage:true});
  for (const h of ['testday','request','terms','privacy','insights','professor']) { await go(h); console.log(h+':', await t('h1')); }
  await go('request'); await p.fill('#rqt','Praxis 5205'); await p.click('form[data-form=request] .btn'); await p.waitForTimeout(200); console.log('req:', await t('.list li'));
  await go('insights'); await p.screenshot({path:'/home/user/tests/shots/insights.png', fullPage:true}); console.log('ins:', await t('main section.sec'));
  // mobile
  const m = await b.newContext({viewport:{width:390,height:844}, isMobile:true}); const q = await m.newPage(); q.on('pageerror', e=>errs.push('m '+e.message));
  await q.goto(U+'#coach'); await q.waitForTimeout(600); await q.screenshot({path:'/home/user/tests/shots/m-coach.png', fullPage:true});
  console.log('errors:', errs);
  await b.close();
})();
