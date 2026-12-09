const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args:['--no-sandbox'] });
  const errs = [], U = 'http://127.0.0.1:8765/index.html';
  const ctx = await b.newContext({viewport:{width:1280,height:900}}); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/api\/|404/.test(m.text())) errs.push('console ' + m.text()); });
  const noTour = () => p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  const ids = {praxis5358:'praxis5358', act:'act', sat:'sat', workkeys:'workkeys', for890:'for890', praxis5412:'praxis5412'};
  const st = {tourDone:true, name:'Ada', qLast:{}, examHistory:[], passScore:{praxis5358:{state:'Mississippi', score:157}}, examDate:{praxis5358:new Date(Date.now() + 40 * 864e5).toISOString().slice(0, 10)}, progress:{}};
  for (const id of Object.values(ids)) { if (id === 'praxis5412') continue; const r = require('../../../learn/courses/' + id + '.json'); const cats = [...new Set(r.questions.map(q => q.rc || q.category))];
    r.questions.forEach((q, i) => { if (i % 3 === 2) return; const ci = cats.indexOf(q.rc || q.category); st.qLast[id + ':' + i] = (i * 7 + ci * 13) % 100 < 40 + ci * 9 ? 1 : 0; });
    if (id !== 'for890') st.examHistory.push({course:id, date:new Date().toISOString(), score:70, total:100, used:3600}); }
  await ctx.addInitScript(s => { if (!sessionStorage.getItem('seeded')) { localStorage.setItem('mclearn_learning_headquarters_v1', s); localStorage.setItem('mclearn_tour_v1', '1'); sessionStorage.setItem('seeded', '1'); } }, JSON.stringify(st));
  await p.goto(U); await p.waitForTimeout(800);
  for (const slug of Object.keys(ids)) {
    await p.goto(U + '#roadmap-' + slug); await p.waitForTimeout(1300); await noTour();
    const info = await p.evaluate(() => ({h1:document.querySelector('h1').textContent, level:(document.querySelector('.rm-level')||{}).textContent, next:(document.querySelector('.rm-next p')||{}).textContent,
      weak:[...document.querySelectorAll('.two .band:first-child .rp-head b')].map(x => x.textContent), strong:[...document.querySelectorAll('.two .band:last-child .rp-head b')].map(x => x.textContent),
      weeks:[...document.querySelectorAll('.rm-weeks > li')].map(li => li.querySelector('b').textContent + ' [' + li.querySelectorAll('ul li').length + ']'), lv:[...document.querySelectorAll('.stack tbody tr')].map(r => r.textContent).slice(0, 4)}));
    console.log('\n==', slug, JSON.stringify(info, null, 1));
  }
  await p.goto(U + '#roadmap-praxis5358'); await p.waitForTimeout(800); await noTour(); await p.screenshot({path:'/tmp/rm-5358.png', fullPage:true});
  await p.selectOption('#rm-h', '10'); await p.waitForTimeout(500); console.log('hours change ->', await p.$eval('#rm-plan + p, .sech p', e => e.textContent).catch(() => '?'), await p.$$eval('.rm-weeks > li', l => l.length));
  await p.goto(U + '#roadmap-act'); await p.waitForTimeout(800); await p.selectOption('#rm-w', '4'); await p.waitForTimeout(500); console.log('ACT weeks:', await p.$$eval('.rm-weeks > li > b', l => l.map(x => x.textContent)));
  await p.goto(U + '#roadmap'); await p.waitForTimeout(1500); await noTour(); console.log('hub cards', await p.$$eval('.rm-grid .card', l => l.length), await p.$$eval('.rm-list li', l => l.length)); await p.screenshot({path:'/tmp/rm-hub.png', fullPage:true});
  await p.goto(U + '#course-praxis5358'); await p.waitForTimeout(1000); console.log('course links', await p.$$eval('a[href="#roadmap-praxis5358"]', l => l.length));
  await p.goto(U + '#pathway'); await p.waitForTimeout(500); console.log('pathway link', await p.$$eval('a[href="#roadmap"]', l => l.length));
  await p.goto(U + '#roadmap-workkeys'); await p.waitForTimeout(800); await p.click('.rm-next [data-act=practiceRp], .rm-next a.btn >> nth=0').catch(e => console.log('no next btn')); await p.waitForTimeout(600); console.log('next ->', await p.evaluate(() => location.hash));
  await p.goto(U + '#roadmap-praxis5358'); await p.waitForTimeout(800); await p.click('[data-act=toggleLang] >> nth=0'); await p.waitForTimeout(1200); await noTour(); console.log('ES:', await p.$$eval('h1,h2,.rm-level,.rm-weeks>li>b', h => h.map(x => x.textContent).join(' / ')));
  await p.screenshot({path:'/tmp/rm-es.png', fullPage:true}); await p.click('[data-act=toggleLang] >> nth=0'); await p.waitForTimeout(600);
  const m = await b.newContext({viewport:{width:390,height:844}, isMobile:true}); const q = await m.newPage(); q.on('pageerror', e => errs.push(e.message));
  await q.goto(U); await q.evaluate(([k, s]) => localStorage.setItem(k, s), ['mclearn_learning_headquarters_v1', await p.evaluate(() => localStorage.getItem('mclearn_learning_headquarters_v1'))]);
  await q.goto(U + '#roadmap-sat'); await q.waitForTimeout(1300); await q.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove())); await q.screenshot({path:'/tmp/rm-phone.png', fullPage:true});
  console.log('overflow on phone:', await q.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 2));
  // empty learner
  const e = await b.newContext(); const r = await e.newPage(); r.on('pageerror', x => errs.push(x.message)); await r.goto(U); await r.waitForTimeout(500); await r.goto(U + '#roadmap-praxis5355'); await r.waitForTimeout(1300);
  console.log('empty:', await r.evaluate(() => [document.querySelector('.rm-level').textContent, document.querySelector('.rm-next p').textContent, document.querySelectorAll('.rm-weeks>li').length].join(' | ')));
  console.log('ERRORS', errs); await b.close();
})();
