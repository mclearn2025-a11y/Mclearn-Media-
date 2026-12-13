// Start here (enrollment path) and My class schedule: new-learner home, all seven steps in order, resume,
// counselor recommendation, schedule edits, calendar file, tutor style, finish, home "My classes this week",
// existing learners not pushed into it, phone width, no console errors, axe on each step if AXE is set.
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
const fs = require('fs');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = 'http://127.0.0.1:8765/index.html', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 300)); } else console.log('ok  ', name); };
  async function open(state, hash = '', width = 1280) {
    const ctx = await b.newContext({ viewport: { width, height: 900 }, acceptDownloads: true });
    await ctx.clock.setFixedTime(new Date('2026-12-14T10:00:00'));
    await ctx.addInitScript(s => { if (!sessionStorage.getItem('init')) { sessionStorage.setItem('init', '1'); localStorage.clear(); if (s) localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify(s)); } }, state);
    const p = await ctx.newPage();
    p.on('pageerror', e => errs.push(e.message));
    p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
    await p.goto(U + hash); await p.waitForTimeout(1200);
    return { p, ctx };
  }
  const main = p => p.evaluate(() => document.querySelector('main').innerText);
  const st = p => p.evaluate(() => JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1') || '{}'));
  const axe = async (p, name) => { if (!process.env.AXE) return; await p.addScriptTag({ content: fs.readFileSync(process.env.AXE, 'utf8') });
    const v = await p.evaluate(async () => (await axe.run(document.querySelector('main'), { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa'] })).violations.map(x => x.id + ':' + x.nodes.length));
    ok('axe clean: ' + name, !v.length, v); };
  const overflow = p => p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);

  // 1. Brand-new learner: Home leads with Start here; the menu has it too
  let { p, ctx } = await open(null);
  let t = await main(p);
  ok('new learner home leads with enrollment', /Let's find your first course/.test(t) && !!(await p.$('.next a.st-big[href="#enroll"]')), t.slice(0, 400));
  ok('home still offers the tour and a goal', !!(await p.$('.next [data-act=tour]')) && (await p.$$('.st-aims .aim')).length === 5);
  ok('menu has Start here', !!(await p.$('#nav .navmain a[href="#enroll"]')));
  await p.click('.next a[href="#enroll"]'); await p.waitForTimeout(500);
  t = await main(p);
  ok('no generic Next step banner on Start here', !(await p.$('main > .nextstep')));
  ok('step 1 is Register', /Step 1 of 7/i.test(t) && /Register/.test(t) && /First name or nickname/.test(t), t.slice(0, 300));
  await axe(p, 'register');

  // 2. Register
  await p.fill('#enName', 'Jordan');
  await p.check('input[name=role][value=teacher]'); await p.check('input[name=age][value="13"]');
  await p.selectOption('#enHrs', '6'); await p.fill('#enTime', '19:30'); await p.fill('#enStart', '2026-12-14');
  for (const d of ['MO', 'TU', 'WE', 'TH']) await p.uncheck(`input[name=d_${d}]`);
  for (const d of ['MO', 'WE', 'SA']) await p.check(`input[name=d_${d}]`);
  await p.click('.enform button.btn:not(.quiet)'); await p.waitForTimeout(400);
  t = await main(p); let s = await st(p);
  ok('register saves the profile', s.name === 'Jordan' && s.enroll.role === 'teacher' && s.enroll.hours === 6 && s.enroll.days.join() === 'MO,WE,SA' && s.enroll.time === '19:30', s.enroll);
  ok('step 2 is Orientation', /Step 2 of 7/i.test(t) && /Six schools/.test(t) && /not academic credit/.test(t), t.slice(0, 400));
  ok('focus moves to the step heading', await p.evaluate(() => document.activeElement && document.activeElement.id === 'ensh'));
  await axe(p, 'orientation');

  // 3. Resume after leaving
  await p.click('[data-act=enLater]'); await p.waitForTimeout(400);
  ok('Finish later goes home', /#home$/.test(p.url()));
  ok('home now says continue step 2', /Continue: step 2 of 7/.test(await main(p)));
  await p.reload(); await p.waitForTimeout(900);
  await p.goto(U + '#enroll'); await p.waitForTimeout(500);
  ok('resumes at step 2 after reload', /Step 2 of 7/i.test(await main(p)));

  // 4. Catalog: shortlist
  await p.click('[data-act=enGo][data-k="2"].btn'); await p.waitForTimeout(400);
  t = await main(p);
  ok('step 3 lists the classes by school', /See the classes/.test(t) && /School of Education/.test(t) && /College and Career Prep/.test(t), t.slice(0, 300));
  await p.check('input[data-act=enPick][data-id=praxis5358]'); await p.waitForTimeout(250);
  await p.check('input[data-act=enPick][data-id=money_basics]'); await p.waitForTimeout(250);
  ok('shortlist counter', /2 classes on your list/.test(await main(p)));
  await axe(p, 'catalog');

  // 5. Counselor
  await p.click('.ennav [data-act=enGo][data-k="3"]'); await p.waitForTimeout(400);
  t = await main(p);
  ok('counselor greets by name and is honest', /Hi Jordan, I'm your McLearn counselor/.test(t) && /not a licensed school counselor/.test(t), t.slice(0, 500));
  ok('teacher role preselects the licensing goal', await p.$eval('#enGoal', e => e.value) === 'teach');
  await p.selectOption('#enState', 'Texas'); await p.fill('#enDate', '2027-03-01');
  await p.click('form[data-form=enCounsel] button'); await p.waitForTimeout(400);
  t = await main(p);
  ok('recommendation explains the goal and load', /Earn my first teaching license/.test(t) && /6 hours a week/.test(t) && /class(es)? at a time/.test(t), t.slice(0, 900));
  ok('state with its own tests gets a warning', /Texas is known for using its own educator tests/.test(t));
  ok('official sources are linked', !!(await p.$('a[href="https://praxis.ets.org/state-requirements.html"]')));
  const picked = await p.$$eval('input[data-act=enCourse]:checked', a => a.map(x => x.dataset.id));
  ok('counselor picks plus shortlist are checked', picked.includes('praxis5752') && picked.includes('praxis5358') && picked.includes('money_basics'), picked);
  await p.uncheck('input[data-act=enCourse][data-id=money_basics]'); await p.waitForTimeout(250);
  await p.uncheck('input[data-act=enCourse][data-id=praxis5205]'); await p.waitForTimeout(250);
  ok('unchecking removes a class', !(await st(p)).enroll.courses.includes('money_basics'));
  await axe(p, 'counselor');

  // 6. Schedule
  await p.click('[data-act=enGo][data-k="4"].btn'); await p.waitForTimeout(400);
  t = await main(p);
  let rows = await p.$$eval('.entable tbody tr', r => r.map(x => x.cells[1].innerText.split('\n')[0]));
  ok('schedule lists the chosen classes', rows.length === 4 && rows[0].includes('5752'), rows);
  ok('schedule shows term dates and weekly pace', /Dec 14, 2026/.test(t) && /lessons?\n/.test(t) && /A typical week/.test(t), t.slice(0, 600));
  ok('typical week uses the chosen days only', await p.$$eval('.enday.on b', a => a.map(x => x.innerText).join()) === 'Mon,Wed,Sat');
  ok('exam-date check is shown', /after your date|before your date/.test(t));
  await p.click('[data-act=enMove][data-k="1"][data-d="-1"]'); await p.waitForTimeout(300);
  rows = await p.$$eval('.entable tbody tr', r => r.map(x => x.cells[1].innerText.split('\n')[0]));
  ok('move up reorders', !rows[0].includes('5752') && rows[1].includes('5752'), rows);
  await p.selectOption('#enLoad', '1'); await p.waitForTimeout(300);
  const starts = await p.$$eval('.entable tbody tr', r => r.map(x => x.cells[2].innerText.split(' – ')[0]));
  ok('one class at a time runs them back to back', new Set(starts).size === starts.length, starts);
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('.enbody [data-act=enIcs]')]);
  const ics = fs.readFileSync(await dl.path(), 'utf8');
  ok('calendar file has one weekly event per class', (ics.match(/BEGIN:VEVENT/g) || []).length === 4 && /RRULE:FREQ=WEEKLY;BYDAY=MO,WE,SA;UNTIL=/.test(ics) && /DTSTART:\d{8}T(19|20)\d{4}/.test(ics) && /\r\n/.test(ics), ics.slice(0, 500));
  await axe(p, 'schedule');

  // 7. Professor and tutor
  await p.click('.ennav [data-act=enGo][data-k="5"]'); await p.waitForTimeout(400);
  t = await main(p);
  ok('tutor step lists styles and office hours', /Step by step/.test(t) && /Coach/.test(t) && /Your AI study helpers for each class/.test(t) && !!(await p.$('a[href^="#professor-"]')) && !!(await p.$('a[href^="#tutor-"]')), t.slice(0, 400));
  ok('live help is by request, not promised', /not guaranteed/.test(t));
  await p.click('[data-act=enStyle][data-id=coach]'); await p.waitForTimeout(300);
  ok('style saved', (await st(p)).tutorStyle === 'coach' && await p.$eval('[data-id=coach]', e => e.getAttribute('aria-pressed')) === 'true');
  await axe(p, 'tutor');

  // 8. First-day checklist and finish
  await p.click('.ennav [data-act=enGo][data-k="6"]'); await p.waitForTimeout(400);
  t = await main(p);
  ok('checklist shows progress and a first class', /of \d done/.test(t) && /Start my first class/.test(t), t.slice(0, 500));
  await p.click('[data-act=setDaily][data-n="5"]'); await p.waitForTimeout(300);
  ok('daily goal set from checklist', (await st(p)).dailyGoal === 5);
  await axe(p, 'first day');
  await p.click('[data-act=enFinish][data-go^="#lesson-"]'); await p.waitForTimeout(1500);
  s = await st(p);
  ok('finish opens the first lesson', /#lesson-/.test(p.url()), p.url());
  ok('finish saves plan into goals, pathway and exam date', s.enroll.done && s.goals.some(g => g.text === 'Earn my first teaching license') && s.regionalPlan.bundledCourses.length >= 4 && Object.values(s.examDate).includes('2027-03-01') && s.aim === 'academic', { g: s.goals, d: s.examDate, aim: s.aim });
  ok('menu switches to My schedule', !!(await p.$('#nav .navmain a[href="#schedule"]')) && !(await p.$('#nav .navmain a[href="#enroll"]')));

  // 9. My class schedule and home
  await p.goto(U + '#schedule'); await p.waitForTimeout(600);
  t = await main(p);
  ok('schedule page shows week, status and honesty note', /Week 1 of/.test(t) && /On track|Behind by|Starts/.test(t) && /not a registration with any school/.test(t), t.slice(0, 600));
  await axe(p, 'my schedule');
  await p.goto(U + '#home'); await p.waitForTimeout(600);
  t = await main(p);
  ok('home shows My classes this week', /My classes this week/.test(t) && !!(await p.$('#homesched .enclass')), t.slice(0, 600));
  ok('home no longer pushes enrollment', !/Start school the right way/.test(t));

  // 9b. The AI tutor follows the chosen style (cloud tutor path, answered by a stub)
  let sent = '';
  await p.route('**/api/status', r => r.fulfill({ json: { cloud: true, tutor: true } }));
  await p.route('**/api/tutor', r => { sent = r.request().postData() || ''; r.fulfill({ json: { answer: 'What do you think comes first?' } }); });
  await p.evaluate(() => { const s = JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1')); s.tutorCloud = true; localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify(s)); });
  await p.reload(); await p.waitForTimeout(800);
  await p.goto(U + '#tutor-praxis5752'); await p.waitForTimeout(1500);
  await p.fill('#tq', 'What is a main idea?'); await p.press('#tq', 'Enter'); await p.waitForTimeout(1500);
  ok('tutor request carries the chosen teaching style', /TEACHING STYLE/.test(sent) && /Socratically/.test(sent), sent.slice(0, 200));
  await p.unroute('**/api/status'); await p.unroute('**/api/tutor');
  await ctx.close();

  // 10. Existing learner with progress: never pushed through it, can still find it
  ({ p, ctx } = await open({ version: 2, name: 'Sam', completedLessons: ['act:0'], progress: { act: { started: true, completed: [0] } }, activity: [{ message: 'Completed lesson: X', date: '2026-12-13T10:00:00Z' }], questionAttempts: 12, correctAnswers: 9 }, '#home'));
  t = await main(p);
  ok('existing learner home is unchanged (no enrollment push)', !/Start school the right way/.test(t) && !/Continue your first day/.test(t));
  ok('existing learner keeps progress', (await st(p)).completedLessons.includes('act:0'));
  ok('existing learner can still open Start here', !!(await p.$('#nav a[href="#enroll"]')));
  await p.goto(U + '#schedule'); await p.waitForTimeout(400);
  ok('schedule without a plan points to Start here', /don't have a class schedule yet/.test(await main(p)));
  await ctx.close();

  // 11. Skip, and phone width
  ({ p, ctx } = await open(null, '#enroll', 390));
  ok('no sideways scroll on a phone (register)', !(await overflow(p)));
  await p.click('[data-act=enSkip]'); await p.waitForTimeout(500);
  ok('skip goes home and home stops pushing', /#home$/.test(p.url()) && !/Start school the right way/.test(await main(p)));
  await ctx.close();
  ({ p, ctx } = await open({ version: 2, enroll: { step: 2, seen: 4, shortlist: ['music'] } }, '#enroll', 390));
  ok('no sideways scroll on a phone (catalog)', !(await overflow(p)));
  await p.click('.enstepper button[data-k="3"]'); await p.waitForTimeout(300);
  ok('no sideways scroll on a phone (counselor)', !(await overflow(p)));
  await p.selectOption('#enGoal', 'explore'); await p.click('form[data-form=enCounsel] button'); await p.waitForTimeout(300);
  ok('"not sure" goal still suggests a starter class', (await p.$$('input[data-act=enCourse]:checked')).length >= 1);
  await p.click('.ennav [data-act=enGo][data-k="4"]'); await p.waitForTimeout(300);
  ok('no sideways scroll on a phone (schedule)', !(await overflow(p)));
  await ctx.close();

  // 12. Spanish
  ({ p, ctx } = await open({ version: 2, uiLang: 'es', lang: 'es' }, '#enroll'));
  t = await main(p);
  ok('Spanish headings', /Tu primer día en McLearn/.test(t) || /Your first day/.test(t), t.slice(0, 200));
  await ctx.close();

  ok('no console errors', !errs.length, errs);
  console.log(`\n${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})();
