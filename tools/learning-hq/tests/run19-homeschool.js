// Homeschool hub: children, plan, weekly lessons, log, grades, samples, PIN, printables with and without keys,
// report card, transcript, year record, Mississippi rules, coverage. Needs the app served on :8788 (or set U).
const { chromium } = require(process.env.PW || 'playwright');
const U = process.env.U || 'http://127.0.0.1:8788/learn/';
const ok = (c, m) => { console.log((c ? 'ok   ' : 'FAIL ') + m); if (!c) process.exitCode = 1; };
(async () => {
  const b = await chromium.launch(), ctx = await b.newContext({viewport:{width:1280, height:900}}), p = await ctx.newPage(), errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.addInitScript(() => {
    if (!localStorage.getItem('mclearn_learning_headquarters_v1')) localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify({tourDone:true, name:'Parent', aim:'academic'}));
    localStorage.setItem('mclearn_tour_v1', '1'); window.__docs = [];
    const d = Object.getOwnPropertyDescriptor(HTMLIFrameElement.prototype, 'srcdoc');
    Object.defineProperty(HTMLIFrameElement.prototype, 'srcdoc', {configurable:true, get(){ return d.get.call(this); }, set(v){ window.__docs.push(v); }});
  });
  const go = async h => { await p.goto(U + '#' + h); await p.waitForTimeout(1200); await p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(m => m.remove())); };
  const lastDoc = async sel => { const n = await p.evaluate(() => window.__docs.length); await p.click(sel); await p.waitForFunction(k => window.__docs.length > k, n, {timeout:8000}); return p.evaluate(() => window.__docs[window.__docs.length - 1]); };
  const clean = h => h.replace(/<style>[\s\S]*?<\/style>/g, '');

  await go('homeschool'); ok(/Homeschool/.test(await p.textContent('h1')), 'hub opens');
  ok(!!(await p.$('#nav a[href="#homeschool"]')), 'Homeschool is in the menu');
  await p.fill('#hsn', 'Oak Hill Home Academy'); await p.fill('#hsp', 'Pat Parent'); await p.fill('#hs1', '2026-08-10'); await p.fill('#hs2', '2027-05-21');
  await p.click('form[data-form=hsSchool] button'); await p.waitForTimeout(300);
  await p.fill('#hkn', 'Jo'); await p.selectOption('#hkg', '10'); await p.click('form[data-form=hsKid] button'); await p.waitForTimeout(1500);
  ok(/^#hs\//.test(await p.evaluate(() => location.hash)) && /Jo's home school/.test(await p.textContent('h1')), 'child added and opened');
  const kidHash = await p.evaluate(() => location.hash.slice(1));

  await p.selectOption('#hac', 'entrepreneurship'); await p.fill('#has', new Date(Date.now() - 14 * 864e5).toISOString().slice(0, 10)); await p.click('form[data-form=hsAddCourse] button');
  await p.waitForTimeout(2500);
  const wk = await p.textContent('#main');
  ok(/week 3 of 36/.test(wk), 'weekly plan shows week 3');
  ok((await p.$$eval('#main a[href^="#lesson-entrepreneurship-"]', a => a.length)) >= 1, 'this week lists lessons with links');
  await p.fill('#hot', 'Algebra I'); await p.selectOption('#hoa', 'Mathematics'); await p.fill('#hop', 'Library textbook'); await p.click('form[data-form=hsAddOwn] button'); await p.waitForTimeout(400);
  ok(/Algebra I/.test(await p.textContent('#main')), 'own subject added');

  await p.fill('#hlm', '50'); await p.fill('#hln', 'Lesson 1'); await p.click('form[data-form=hsLog] button[type=submit], form[data-form=hsLog] button:not([type])'); await p.waitForTimeout(400);
  ok(/Hours logged\s*0\.8/.test(await p.textContent('.stats')), 'log counts hours (' + (await p.textContent('.stats')).replace(/\s+/g, ' ').slice(0, 80) + ')');
  ok(/School days logged\s*1/.test(await p.textContent('.stats')), 'log counts a school day');
  await p.fill('#hgt', 'Unit 1 quiz'); await p.fill('#hgx', '17'); await p.fill('#hgm', '20'); await p.click('form[data-form=hsGrade] button'); await p.waitForTimeout(400);
  ok(/85%/.test(await p.textContent('.stats')), 'grade averages to 85%');
  await p.fill('#hwt', 'Business idea poster'); await p.click('form[data-form=hsSample] button'); await p.waitForTimeout(400);
  ok(/Business idea poster/.test(await p.textContent('#main')), 'work sample saved');

  // Printables before a PIN: student copy has no key; key copy has only the key
  let h = await lastDoc('[data-act=hsKit][data-d=worksheets]:not([data-key])');
  ok(/Worksheet/.test(h) && !/Answer key/.test(h) && /Oak Hill Home Academy/.test(h), 'student worksheets without key ' + [/Worksheet/.test(h), (h.match(/.{80}Answer key.{80}/) || [''])[0], /Oak Hill Home Academy/.test(h)]);
  h = await lastDoc('[data-act=hsKit][data-d=worksheets][data-key]'); ok(/Answer key/.test(h) && !/Vocabulary match/.test(clean(h).split('Answer key')[0] || ''), 'worksheet key copy');
  h = await lastDoc('[data-act=hsKit][data-d=quiz]:not([data-key])'); ok(/Unit quiz/.test(h) && !/Answer key/.test(h), 'student quiz without key');
  h = await lastDoc('[data-act=hsKit][data-d=final][data-key]'); ok(/Answer key/.test(h), 'final test key');
  for (const d of ['report', 'transcript', 'year', 'planner', 'attendance', 'hourlog']) { h = await lastDoc(`[data-act=hsDoc][data-d=${d}]`);
    ok(h.length > 1500 && !/undefined|NaN|\[object/.test(clean(h)), `${d} prints`); if (d === 'report') ok(/Entrepreneurship/i.test(h) && /85%/.test(h), 'report card has subject and grade');
    if (d === 'transcript') ok(/in progress/.test(h) && /Grade 10/.test(h), 'transcript shows the year in progress'); }

  // PIN locks keys and grade entry
  await p.fill('#hpn', '2468'); await p.click('form[data-form=hsPinSet] button'); await p.waitForTimeout(800);
  await p.click('[data-act=hsLock]'); await p.waitForTimeout(400);
  ok(!(await p.$('[data-act=hsKit][data-key]')) && !(await p.$('form[data-form=hsGrade]')), 'locked: no keys, no grade entry');
  ok(!!(await p.$('form[data-form=hsLog]')), 'locked: child can still log work');
  await p.fill('#hpu', '1111'); await p.click('form[data-form=hsPin] button'); await p.waitForTimeout(600); ok(!!(await p.$('form[data-form=hsPin]')), 'wrong PIN stays locked');
  await p.fill('#hpu', '2468'); await p.click('form[data-form=hsPin] button'); await p.waitForTimeout(600); ok(!!(await p.$('[data-act=hsKit][data-key]')), 'right PIN unlocks');
  const st = await p.evaluate(() => JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1')).home);
  ok(st && st.pinHash && !JSON.stringify(st).includes('2468'), 'PIN stored only as a hash');

  // Finish the year moves records to the transcript
  await p.evaluate(() => document.querySelectorAll('#main details').forEach(d => d.open = true)); await p.click('[data-act=hsFinish]'); await p.click('.modal [data-y]'); await p.waitForTimeout(500);
  const k2 = await p.evaluate(() => JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1')).home.kids[0]);
  ok(k2.grade === '11' && k2.record.length === 2 && k2.record.some(r => r.letter === 'B'), 'finish year: grade 11 and 2 transcript rows');

  // Since 2026-12-11 no state is assumed: a Mississippi family chooses Mississippi (Settings > My state).
  await go('preferences'); await p.selectOption('#setpl', 'MS'); await p.click('#setplace button.btn'); await p.waitForTimeout(400);
  await go('homelaw'); const law = await p.textContent('#main');
  ok(/August 15/.test(law) && /37-13-91/.test(law) && /not legal advice/i.test(law), 'Mississippi rules page');
  ok((await p.$$eval('#main a[href^="https://"]', a => a.length)) >= 3, 'official sources linked');
  await p.check('[data-act=hsFiled]'); await p.waitForTimeout(300); ok(/filed for\s*Jo\s*on/.test(await p.textContent('#main')), 'filing checklist saves');
  await go('homecover'); const cov = await p.textContent('#main');
  ok(/Not in McLearn yet/.test(cov) && /Algebra I/.test(cov) && /parent-teacher/i.test(cov), 'coverage and gaps page');
  await go('mississippi'); ok(!!(await p.$('#main a[href="#homelaw"]')), 'Mississippi page links home school rules');
  await go(kidHash); ok(/Jo's home school/.test(await p.textContent('h1')), 'child page reopens');
  await p.setViewportSize({width:390, height:844}); await go(kidHash); ok(await p.evaluate(() => document.documentElement.scrollWidth <= 392), 'no sideways scroll on a phone');
  ok(!errs.length, 'no page errors ' + errs.join(' | '));
  await b.close();
})();
