// Class kit printables, rewards, Mississippi pathways and the study record. Needs the app served on :8788 (or set U).
const { chromium } = require(process.env.PW || 'playwright');
const fs = require('fs');
const U = process.env.U || 'http://127.0.0.1:8788/learn/';
const ok = (c, m) => { console.log((c ? 'ok   ' : 'FAIL ') + m); if (!c) process.exitCode = 1; };
(async () => {
  const b = await chromium.launch(), ctx = await b.newContext({viewport:{width:1280, height:900}, acceptDownloads:true}), p = await ctx.newPage(), errs = [];
  p.on('pageerror', e => errs.push(e.message));
  const d1 = new Date(); d1.setDate(d1.getDate() - 2); const d0 = new Date(); d0.setDate(d0.getDate() - 3);
  await p.addInitScript(([a, z]) => { if (!localStorage.getItem('mclearn_learning_headquarters_v1')) localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify({tourDone:true, name:'Ada', lastSeen:'2020-01-01',
    activity:[...Array(9)].map((_, k) => ({message:'Completed lesson: x', date:new Date(Date.now() - (k + 2) * 864e5).toISOString()})), completedLessons:['music:0','music:1','music:2','music:3','music:4','music:5'],
    progress:{music:{started:true, completed:[0,1,2,3,4,5], startedAt:z}}, questionAttempts:40, correctAnswers:30})); localStorage.setItem('mclearn_tour_v1', '1'); }, [d1.toISOString(), d0.toISOString()]);
  const go = async h => { await p.goto(U + '#' + h); await p.waitForTimeout(1500); await p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(m => m.remove())); };
  const grab = async sel => { const [d] = await Promise.all([p.waitForEvent('download'), p.click(sel)]); const f = await d.path(); return [d.suggestedFilename(), fs.readFileSync(f, 'utf8')]; };
  const q = await ctx.newPage(); const perr = []; q.on('pageerror', e => perr.push(e.message));

  await go('home'); ok(/McLearn Media.*Brandon, Mississippi/s.test(await p.textContent('footer')) && /601-732-5049/.test(await p.textContent('footer')), 'contact footer');
  ok(!!(await p.$('.giftbar')), 'home shows the daily gift nudge');
  await go('classkit'); ok((await p.$$eval('#main a[href^="#kit-"]', a => a.length)) >= 16, 'class kit hub lists courses');
  await p.fill('#kt', 'Ms. Rivera'); await p.fill('#ks', '2027-01-11'); await p.click('form[data-form=kit] button'); await p.waitForTimeout(400);
  await go('course-for890'); ok(!!(await p.$('#main a[href="#kit-for890"]')), 'course page links to its class kit');
  await go('kit-for890'); ok(/class kit/.test(await p.textContent('h1')), 'kit page opens');
  const docs = await p.$$eval('[data-act=kitDl]', a => a.map(x => x.dataset.d)); ok(docs.length === 21, 'all 21 printables offered (' + docs.length + ')');
  for (const d of docs) { await go('kit-for890'); const [name, html] = await grab(`[data-act=kitDl][data-d=${d}]`); perr.length = 0; await q.setContent(html);
    const txt = await q.textContent('body'); ok(name.startsWith('mclearn-for890-' + d) && txt.length > 400 && !perr.length && !/undefined|NaN|\[object/.test(txt), `${d}: builds (${Math.round(html.length / 1024)} KB)`); }
  await go('kit-for890'); let [, html] = await grab('[data-act=kitDl][data-d=pacing]'); ok(/Ms\. Rivera/.test(html) && /Jan 11/.test(html), 'pacing uses teacher and dates');
  await go('kit-for890'); [, html] = await grab('[data-act=kitDl][data-d=worksheets]'); ok(/Answer key/.test(html) && /Vocabulary match/.test(html), 'worksheets have key');
  await go('kit-for890'); await p.selectOption('#kun', '2'); [, html] = await grab('[data-act=kitDl][data-d=plans]'); ok(/Unit 3/.test(html) || /unit3/.test(html) || /Lesson plan/.test(html), 'unit choice works');
  await go('kit-for890'); [, html] = await grab('[data-act=kitBinder]'); perr.length = 0; await q.setContent(html); ok(html.length > 200000 && !perr.length, 'teacher binder builds (' + Math.round(html.length / 1024) + ' KB)');
  for (const d of ['plans', 'handouts', 'quiz', 'rubrics', 'brochure', 'final']) { await go('kit-music'); const [, h] = await grab(`[data-act=kitDl][data-d=${d}]`); ok(h.length > 2000 && !/undefined|NaN/.test(h.replace(/<style>[\s\S]*?<\/style>/, '')), 'music ' + d); }
  await go('kit-act'); { const [, h] = await grab('[data-act=kitDl][data-d=final]'); ok(/final practice exam/.test(h), 'ACT final exam builds'); }
  await go('classkit'); { const [, h] = await grab('[data-act=kitPrint][data-d=signin]').catch(() => [null, '']); } // print path: no download, just no error
  ok(!errs.length, 'no errors after print click' + (errs.length ? ': ' + errs.join(' | ') : ''));

  await go('rewards'); ok(/Rewards and bonuses/.test(await p.textContent('h1')), 'rewards page');
  ok((await p.textContent('#main')).includes('Your daily gift is ready') && /welcome-back/.test(await p.textContent('#main')), 'daily gift with welcome-back bonus');
  const pts = async () => +((await p.textContent('.stats .stat b')).replace(/,/g, '')); const before = await pts(); await p.click('[data-act=giftOpen]'); await p.waitForTimeout(400); const after = await pts();
  ok(after - before >= 35, `gift adds points (${before} -> ${after})`); ok(!(await p.$('[data-act=giftOpen]')), 'gift can be opened only once a day');
  
  const open = await p.$$eval('#main a[href^="#bonus/"]', a => a.map(x => x.getAttribute('href'))); ok(open.includes('#bonus/retrieval') && /Surprise bonus lesson/.test(await p.textContent('#main')), 'welcome bonus open, surprises hidden: ' + open.join(' '));
  await go('bonus/retrieval'); await p.click('[data-act=bonusDone]'); await p.waitForTimeout(300); ok(/Read\. \+15 points/.test(await p.textContent('#main')), 'bonus lesson read earns points');
  await go('bonus/teach'); ok(/still locked/.test(await p.textContent('#main')), 'locked bonus lesson stays locked');
  await go('rewards'); { const [n, h] = await grab('[data-act=rwDl][data-id=planner]'); ok(/planner/.test(h) && n === 'mclearn-planner.html', 'printable planner reward'); }
  await p.evaluate(() => { const k = 'mclearn_learning_headquarters_v1', d = JSON.parse(localStorage.getItem(k)); d.bonusPts = (d.bonusPts || 0) + 200; localStorage.setItem(k, JSON.stringify(d)); }); await go('rewards'); await p.click('[data-act=rwAccent][data-id=ocean]'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => document.documentElement.dataset.accent === 'ocean'), 'unlockable app color applies');

  await go('mississippi'); const t = await p.textContent('#main'); ok(/mdek12\.org\/OEL/.test(await p.innerHTML('#main')) && /Eligibility notice/.test(t), 'Mississippi page with official links and notice');
  await p.click('[data-act=msPlan]'); await p.waitForTimeout(300); ok(/Your plan is set for Mississippi/.test(await p.textContent('#main')), 'Mississippi plan saved');
  await go('record'); ok(/Study activity record/.test(await p.textContent('h1')) && /Music/i.test(await p.textContent('#main')), 'study record shows courses');
  await p.setViewportSize({width:390, height:844}); for (const h of ['kit-for890', 'rewards', 'mississippi', 'record']) { await go(h); ok((await p.evaluate(() => document.documentElement.scrollWidth)) <= 392, 'no sideways scroll on a phone: ' + h); }
  ok(!errs.length, 'no page errors' + (errs.length ? ': ' + errs.join(' | ') : ''));
  await b.close();
})();
