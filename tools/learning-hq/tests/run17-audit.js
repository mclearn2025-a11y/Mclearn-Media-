// Audit fixes: goal-first home, five-area navigation, honest counts and test lengths, completion-record wording,
// Help/Privacy/Terms agreement, recovery-code screens, verification stamps, offline-on-demand, CSP and axe.
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs   (optional: AXE=/path/to/axe.min.js)
const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
const fs = require('fs');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = 'http://127.0.0.1:8765/index.html', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 300)); } else console.log('ok  ', name); };
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } }); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(e.message));
  p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
  await ctx.addInitScript(() => { if (!sessionStorage.getItem('seeded')) { localStorage.clear(); localStorage.setItem('mclearn_tour_v1', '1'); sessionStorage.setItem('seeded', '1'); } });
  const noTour = () => p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  const txt = () => p.evaluate(() => document.querySelector('main').innerText);

  // Home: goal first, both divisions, no empty counters, recommendations from both divisions
  await p.goto(U); await p.waitForTimeout(1200); await noTour();
  let t = await txt();
  ok('home leads with one clear start, then the goal', /Let's find your first course/.test(t) && /Or pick a goal/.test(t) && t.indexOf("Let's find") < t.indexOf('Or pick a goal'));
  ok('home shows the five goals', await p.$$eval('.aim', l => l.length) === 5);
  ok('home is big icon buttons, not the old divisions', await p.$$eval('.divs .div', l => l.length) === 0 && await p.$$eval('.st-grid a.st-tile .st-ico svg', l => l.length) >= 6 && !!(await p.$('.st-tile[href="#schools"]')));
  ok('no zero counters for a new learner', await p.$$eval('.stats .stat', l => l.length) === 0);
  ok('new learner home stays short', (await txt()).split(/\s+/).length < 140, (await txt()).split(/\s+/).length);
  ok('no Praxis default start for a new learner', !/Start Praxis Gifted/.test(t));
  await p.click('.aim[data-k=creative]'); await p.waitForTimeout(500);
  t = await txt();
  ok('choosing a goal points to a matching course', /Your goal: Creative development/.test(t) && /(Film|Music|Writing)/.test(await p.$eval('.next', e => e.textContent)) && !!(await p.$('.next a.st-big[href^="#lesson-"]')), await p.$eval('.next', e => e.textContent));

  // Navigation: five areas + instructor workspace
  // 2028 campus menu: a short main menu, the five learner areas kept whole under More
  const mainNav = await p.$$eval('#nav .navmain > a', l => l.map(x => x.textContent.trim()));
  ok('main menu is short and names the schools', JSON.stringify(mainNav) === JSON.stringify(['Home', 'Start here', 'Schools', 'Course catalog', 'Practice', 'Study help', 'My progress', 'My account']), mainNav);
  const heads = await p.$$eval('#nav .navmore > div.navh', l => l.map(x => x.textContent));
  ok('More keeps all five learner areas (plus Jobs and careers)', JSON.stringify(heads) === JSON.stringify(['Home', 'Learn', 'Practice', 'Jobs and careers', 'My progress', 'My account']), heads);
  ok('six school links in the menu', await p.$$eval('#nav .navsub a', l => l.length) === 6);
  ok('instructor workspace is separate and collapsed', await p.$eval('#nav details.navx', d => !d.open && /Instructor workspace/.test(d.querySelector('summary').textContent) && !!d.querySelector('a[href="#instructor"]')));
  ok('mobile tabs are the five areas', JSON.stringify(await p.$$eval('#tabs a', l => l.map(a => a.textContent))) === JSON.stringify(['Home', 'Learn', 'Practice', 'My progress', 'My account']));
  await p.goto(U + '#instructor'); await p.waitForTimeout(600); await p.reload(); await p.waitForTimeout(900);
  ok('instructor workspace opens when you are in it', await p.$eval('#nav details.navx', d => d.open));

  // Counts on the dashboard come from the full courses
  await p.evaluate(() => { const s = JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1')); s.questionAttempts = 3; s.correctAnswers = 2; localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify(s)); });
  await p.goto(U + '#home'); await p.reload(); await p.waitForTimeout(900); await noTour();
  const avail = await p.$eval('.st-tile[href="#schools"] small', e => e.textContent);
  const CDIR = __dirname + '/../../../learn/courses/';
  const expect = fs.readdirSync(CDIR).filter(f => f.endsWith('.json') && !f.endsWith('.es.json')).length;
  ok('course count on Home = full course files', avail.includes(String(expect)) && expect > 20, { avail, expect });

  // Test length: labeled honestly
  await p.goto(U + '#course-praxis5358'); await p.waitForTimeout(2500); await noTour();
  await p.click('.ch-grid [data-s=exam]'); await p.waitForTimeout(300);
  t = await txt();
  ok('course home opens the Exam area with big start buttons', /Full-length exam\s*120 questions/.test(t) && /Half-length exam\s*60 questions, shorter than the real test/.test(t), t.slice(0, 400));
  await p.evaluate(() => { document.querySelectorAll('.ch-pane').forEach(x => x.hidden = false); document.querySelectorAll('details.wf-fold, details.ch-fold').forEach(d => d.open = true); });   // structure.js areas and folds
  t = await txt();
  ok('no 60-question "full-length" anywhere', !/full-length[^.]{0,40}60 questions|60-question practice test/i.test(t));
  ok('verification stamp shows spec, date and next review', /Verification status/.test(t) && /Aligned to: ETS Praxis Gifted Education \(5358\) Study Companion/.test(t) && /Next review:/.test(t) && /Not yet reviewed by an outside subject-matter expert/.test(t));
  ok('course status is Preview while no review is recorded', /Course status: Preview/.test(t) && !/Verified Alignment\s*Checked line by line/.test(t) && /still needs for the next level/.test(t));
  await p.goto(U + '#course-filmmaking'); await p.waitForTimeout(2000); await noTour();
  await p.evaluate(() => { document.querySelectorAll('.ch-pane').forEach(x => x.hidden = false); document.querySelectorAll('details.wf-fold, details.ch-fold').forEach(d => d.open = true); });
  ok('original course stamp says it has its own syllabus', /Original McLearn Media course, written to its own published syllabus/.test(await txt()));

  // Help, Privacy, Terms agree
  await p.goto(U + '#help'); await p.waitForTimeout(700); t = await txt();
  ok('help discloses the cloud tutor exception', /exception is the optional cloud tutor/.test(t) && !/nothing you do is sent to a server/.test(t));
  ok('help no longer promises every exam copies the real time limit', /half-length version, clearly labeled as shorter/.test(t));
  await p.goto(U + '#privacy'); await p.waitForTimeout(500); t = await txt();
  ok('privacy describes tutor safety and under-13 rule', /removes personal details/.test(t) && /ages 13 and up/.test(t) && /recovery codes as one-way hashes/.test(t));
  await p.goto(U + '#terms'); await p.waitForTimeout(500); t = await txt();
  ok('terms allow classroom use, no non-commercial contradiction', !/non-commercial/.test(t) && /schools, districts/.test(t));
  ok('terms: completion records not accredited', /Course Completion Records/.test(t) && /not an accredited institution/.test(t));
  ok('terms: neutral name note', /not affiliated with other similarly named services or apps/.test(t));

  // No "certificate" wording for McLearn records (ACT's real NCRC excepted)
  let allText = '';
  for (const r of ['#home', '#portfolio', '#achievements', '#terms', '#privacy', '#help', '#account', '#record', '#classkit']) { await p.goto(U + r); await p.waitForTimeout(500); allText += ' ' + await txt(); }
  const certs = (allText.match(/[^.]{0,40}\bcertificates?\b[^.]{0,40}/gi) || []).filter(s => !/Readiness Certificate|NCRC|WorkKeys/i.test(s));
  ok('no McLearn "certificate" wording left', certs.length === 0, certs);

  // Account: signup asks age, sign-in offers recovery
  await p.goto(U + '#account'); await p.waitForTimeout(700);
  await p.click('[data-act=acTab][data-t=up]'); await p.waitForTimeout(300);
  ok('signup asks 13+ or under 13', await p.$$eval('input[name=age]', l => l.map(x => x.value).join()) === '13plus,under13');
  await p.click('[data-act=acTab][data-t=in]'); await p.waitForTimeout(300);
  await p.click('[data-act=acTab][data-t=rec]'); await p.waitForTimeout(300);
  ok('forgot-password form takes username, code and new password', await p.$$eval('form[data-form=recover] input', l => l.map(x => x.name).join()) === 'handle,code,newPassword');

  // Settings: offline on demand
  await p.goto(U + '#preferences'); await p.waitForTimeout(600);
  ok('settings offers saving every course offline', !!await p.$('[data-act=saveAllOffline]'));
  const sw = fs.readFileSync(__dirname + '/../../../learn/sw.js', 'utf8');
  ok('service worker no longer installs every course', !/courses\/[a-z0-9_]+\.json/.test(sw.match(/const CORE = \[.*?\];/s)[0]));

  // Brand
  ok('page title uses the full brand name', (await p.title()).endsWith('McLearn Media Learning Headquarters'));
  ok('crawler text has no bare "Offline" badge', !/>Offline</.test(fs.readFileSync(__dirname + '/../../../learn/index.html', 'utf8')));

  // Accessibility scan on the changed screens (when axe is available)
  if (process.env.AXE && fs.existsSync(process.env.AXE)) {
    const axe = fs.readFileSync(process.env.AXE, 'utf8');
    for (const r of ['#home', '#account', '#course-praxis5358', '#terms', '#preferences']) {
      await p.goto(U + r); await p.waitForTimeout(r.startsWith('#course') ? 2500 : 800); await noTour();
      await p.evaluate(axe);
      const v = await p.evaluate(async () => (await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa'] })).violations.map(x => x.id + ':' + x.nodes.length));
      ok('axe WCAG 2.2 AA clean: ' + r, v.length === 0, v);
    }
  }
  // Phone layout
  const m = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true }); const mp = await m.newPage();
  await m.addInitScript(() => localStorage.setItem('mclearn_tour_v1', '1'));
  await mp.goto(U); await mp.waitForTimeout(1200);
  ok('phone: goal buttons fit the screen', await mp.$$eval('.aim', l => l.every(x => x.getBoundingClientRect().right <= innerWidth + 1)));
  ok('phone: no sideways scrolling', await mp.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  await mp.screenshot({ path: '/tmp/audit-phone-home.png', fullPage: false });
  await p.goto(U); await p.waitForTimeout(800); await p.screenshot({ path: '/tmp/audit-home.png', fullPage: true });

  ok('no page errors (CSP included)', errs.length === 0, errs);
  console.log(`\n${n - fails.length} of ${n} audit checks passed.`);
  await b.close(); process.exit(fails.length ? 1 : 0);
})();
