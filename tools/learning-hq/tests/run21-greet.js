// Greetings: home hello (time of day, day, holiday, name, streak), greeting toast on other screens,
// "Done for today" summary, Spanish, no console errors, axe on #goodbye if AXE is set.
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
const fs = require('fs');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = 'http://127.0.0.1:8765/index.html', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 300)); } else console.log('ok  ', name); };
  const day = (d, k) => new Date(d.getTime() - k * 864e5).toISOString();
  async function open(at, state, hash = '') {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
    await ctx.clock.setFixedTime(new Date(at));
    await ctx.addInitScript(s => { localStorage.clear(); localStorage.setItem('mclearn_tour_v1', '1'); if (s) localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify(s)); }, state);
    const p = await ctx.newPage();
    p.on('pageerror', e => errs.push(e.message));
    p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
    await p.goto(U + hash); await p.waitForTimeout(1300);
    await p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
    return { p, ctx };
  }
  const h1 = p => p.evaluate(() => document.querySelector('main h1').innerText);
  const main = p => p.evaluate(() => document.querySelector('main').innerText);

  // New learner, no name: plain welcome, no streak line
  let { p, ctx } = await open('2026-12-10T09:00:00', null);
  ok('new learner sees the welcome', /Welcome to your learning headquarters/.test(await h1(p)), await h1(p));
  ok('new learner has no Done for today button', !(await p.$('main a[href="#goodbye"]')));
  await ctx.close();

  // Returning learner with a 3-day streak (studied the last 3 days, not today), Thursday morning
  const now = new Date('2026-12-10T09:30:00');
  const base = { version: 2, name: 'Jordan', since: day(now, 30), activity: [1, 2, 3].map(k => ({ message: 'Completed lesson: X', date: day(now, k) })), lastSeen: '2026-12-09' };
  const heads = new Set(), subs = new Set();
  for (let i = 0; i < 8; i++) {
    ({ p, ctx } = await open(now.toISOString(), base));
    const t = await h1(p); heads.add(t);
    subs.add(await p.evaluate(() => (document.querySelector('.greet-sub') || {}).innerText || ''));
    await ctx.close();
  }
  ok('greeting uses the name', [...heads].every(h => /Jordan/.test(h)), [...heads]);
  ok('greetings rotate (time of day, weekday, how are you)', heads.size >= 2 && [...heads].some(h => /Good morning|Happy Thursday|how are you/.test(h)), [...heads]);
  ok('streak nod under the greeting', [...subs].every(s => /3-day streak/.test(s)), [...subs]);

  // Away 5 days: welcome back line
  ({ p, ctx } = await open(now.toISOString(), { ...base, activity: [{ message: 'Completed lesson: X', date: day(now, 5) }], lastSeen: '2026-12-05' }));
  ok('welcome back after days away', /good to see you again/i.test(await main(p)), await main(p));
  await ctx.close();

  // Thanksgiving
  ({ p, ctx } = await open('2026-11-26T15:00:00', base));
  ok('holiday greeting', /Happy Thanksgiving, Jordan\./.test(await h1(p)), await h1(p));
  await ctx.close();

  // Toast when opening on another screen
  ({ p, ctx } = await open(now.toISOString(), base, '#explore'));
  const toastTxt = await p.evaluate(() => [...document.querySelectorAll('.toast')].map(x => x.innerText).join(' '));
  ok('greeting toast on other screens', /Jordan/.test(toastTxt), toastTxt);
  await ctx.close();

  // Done for today: work done today, evening -> See you tomorrow
  const eve = new Date('2026-12-10T19:00:00');
  const did = { ...base, activity: [{ message: 'Completed lesson: Fractions', date: eve.toISOString() }, ...base.activity], lessonDates: { 'x:0': eve.toISOString() },
    daySnap: { day: '2026-12-10', q: 0, c: 0, min: 0, sets: 0, pts: 0 }, questionAttempts: 12, correctAnswers: 9 };
  ({ p, ctx } = await open(eve.toISOString(), did, '#home'));
  ok('Done for today button on home', !!(await p.$('main a[href="#goodbye"]')));
  ok('Done for today in the menu', !!(await p.$('#nav a[href="#goodbye"]')));
  await p.click('main a[href="#goodbye"]'); await p.waitForTimeout(400);
  let t = await main(p);
  ok('goodbye says see you tomorrow', /See you tomorrow, Jordan\./.test(t), t);
  ok('goodbye shows today\'s work', /Great work today/.test(t) && /Lessons finished today\s*1/.test(t) && /Questions answered\s*12/.test(t) && /75% correct/.test(t), t);
  ok('goodbye streak line', /Your streak: 4 days\. Come back tomorrow to make it 5\./.test(t), t);
  ok('goodbye lists today\'s activity', /Completed lesson: Fractions/.test(t));
  if (process.env.AXE) {
    await p.addScriptTag({ content: fs.readFileSync(process.env.AXE, 'utf8') });
    const v = await p.evaluate(async () => (await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa'] })).violations.map(x => x.id));
    ok('axe clean on #goodbye', !v.length, v);
  }
  await p.goto(U + '#home'); await p.waitForTimeout(500);
  ok('home after done says back again', /Back again today/.test(await main(p)));
  await ctx.close();

  // Friday afternoon, nothing done today -> weekend line + gentle streak note
  ({ p, ctx } = await open('2026-12-11T14:00:00', { ...base, activity: [1, 2].map(k => ({ message: 'Completed lesson: X', date: day(new Date('2026-12-11T14:00:00'), k) })) }, '#goodbye'));
  t = await main(p);
  ok('Friday goodbye', /Have a great weekend, Jordan\./.test(t), t);
  ok('no-work goodbye is gentle', /Thanks for stopping by/.test(t) && /2-day streak is still going/.test(t), t);
  await ctx.close();

  // Spanish
  ({ p, ctx } = await open('2026-12-10T19:00:00', { ...did, lang: 'es' }, '#goodbye'));
  t = await main(p);
  ok('Spanish goodbye', /Nos vemos mañana, Jordan\./.test(t) && /Buen trabajo hoy/.test(t), t);
  ok('Spanish menu label', /Terminé por hoy/.test(await p.evaluate(() => document.querySelector('#nav').innerText)));
  await p.goto(U + '#home'); await p.waitForTimeout(500);
  ok('Spanish home greeting', /Jordan/.test(await h1(p)) && !/Good |Happy |Welcome|Hi /.test(await h1(p)), await h1(p));
  await ctx.close();

  // Reduced motion turns the fade off
  ({ p, ctx } = await open(now.toISOString(), base));
  await p.emulateMedia({ reducedMotion: 'reduce' });
  ok('reduced motion: no animation', (await p.evaluate(() => getComputedStyle(document.querySelector('.greet')).animationName)) === 'none');
  await ctx.close();

  ok('no page errors', !errs.length, errs);
  console.log(`\n${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})();
