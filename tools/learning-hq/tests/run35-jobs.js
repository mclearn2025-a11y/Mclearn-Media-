// Job Center (#jobs), career match score (#careermatch), Search any job (#jobsearch), applications (#jobtracker),
// jobs for a course (#jobsfor/<id>), the course page card, the résumé builder (#resume) and cover letter builder (#coverletter).
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = (process.env.U || 'http://127.0.0.1:8765/') + 'index.html', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 300)); } else console.log('ok  ', name); };
  const KEY = 'mclearn_learning_headquarters_v1';
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
  await ctx.addInitScript(([k, s]) => { if (!sessionStorage.getItem('init')) { sessionStorage.setItem('init', '1'); localStorage.clear(); localStorage.setItem('mclearn_tour_v1', '1'); localStorage.setItem(k, JSON.stringify(s)); } },
    [KEY, {questionAttempts:3, correctAnswers:2, place:{code:'MS', asked:true}, progress:{cna:{started:true, completed:[0, 1, 2], startedAt:new Date().toISOString()}}}]);
  const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(e.message));
  p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
  await p.goto(U.replace('index.html', 'index.html?jobtest') + '#jobs'); await p.waitForTimeout(1500);
  await p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  const go = async h => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(900); };
  const main = () => p.evaluate(() => document.querySelector('main').innerText);

  let t = await main();
  ok('Job Center opens', /Job Center/.test(t) && /Jobs that fit you best/.test(t), t.slice(0, 200));
  ok('menu has Jobs and careers', await p.evaluate(() => !!document.querySelector('#nav a[href="#jobs"]')));
  ok('matches show compatibility scores', await p.evaluate(() => document.querySelectorAll('.jb-card .jb-score').length >= 6));
  ok('free public job services listed', /CareerOneStop Job Finder/.test(t) && /USAJOBS/.test(t) && /American Job Center/.test(t) && /Apprenticeship\.gov/.test(t));
  ok('state government jobs site appears for Mississippi', await p.evaluate(() => [...document.querySelectorAll('a')].some(a => a.href.startsWith('https://www.mspb.ms.gov'))));
  ok('USAJOBS link carries the job and location', await p.evaluate(() => [...document.querySelectorAll('a')].some(a => /usajobs\.gov\/Search\/Results\?k=.+&l=Mississippi/.test(a.href))));
  // Profile
  await p.fill('#jbWhere', 'Jackson, MS'); await p.selectOption('#jbEdu', '1'); await p.selectOption('#jbTrain', '0'); await p.fill('#jbTitles', 'nurse aide');
  await p.click('form[data-jbform=profile] button'); await p.waitForTimeout(700);
  ok('profile saved', await p.evaluate(() => __jb.S().jobs.profile.where === 'Jackson, MS' && __jb.S().jobs.profile.edu === '1'));
  ok('in-progress CNA course lifts CNA match into the top list', await p.evaluate(() => [...document.querySelectorAll('.jb-card h3')].slice(0, 8).some(h => /CNA/.test(h.textContent))));
  ok('Indeed link uses the saved location', await p.evaluate(() => [...document.querySelectorAll('a')].some(a => /indeed\.com\/jobs\?q=.+&l=Jackson%2C%20MS/.test(a.href))));
  // Career match
  await go('careermatch');
  for (let i = 0; i < 36; i++) { await p.click(`[data-act=jbIp][data-k="${i % 6 === 3 ? 4 : i % 6 === 0 ? 3 : 1}"]`); }
  await p.waitForTimeout(500); t = await main();
  ok('interest code computed (Social first)', /Your interest code: S/.test(t), t.slice(0, 300));
  ok('every job scored table', await p.evaluate(() => document.querySelectorAll('#main table tbody tr').length === __jb.JB_JOBS.length));
  ok('top match is a Social-heavy job', await p.evaluate(() => /^S/.test(__jb.jbRanked()[0].j.code)));
  // Search any job
  await go('jobsearch'); await p.fill('#jbsq', 'pharmacy technician'); await p.click('form[data-jbform=search] button'); await p.waitForTimeout(600);
  ok('search builds links for boards and government', await p.evaluate(() => { const h = [...document.querySelectorAll('#jbsres a')].map(a => a.href).join(' '); return /linkedin\.com\/jobs/.test(h) && /usajobs/.test(h) && /ziprecruiter/.test(h) && /site%3A\.gov/.test(h); }));
  await p.click('[data-act=jbSaveSearch]'); await p.waitForTimeout(400);
  ok('search saved', await p.evaluate(() => __jb.S().jobs.searches.length === 1));
  // Tracker
  await go('jobtracker'); await p.fill('#jaT', 'CNA'); await p.fill('#jaO', 'Mercy Hospital'); await p.selectOption('#jaS', 'applied'); await p.click('form[data-jbform=app] button'); await p.waitForTimeout(500);
  t = await main(); ok('application added and counted this week', /Mercy Hospital/.test(t) && await p.evaluate(() => __jb.S().jobs.apps[0].applied === __jb.localDay()));
  // Course page + jobs for course
  const slug = await p.evaluate(() => __jb.byId('cna').slug); await go('course-' + slug); await p.waitForTimeout(1200);
  ok('course page shows jobs this course can lead to', await p.evaluate(() => !!document.querySelector('#jbcourse a[href="#jobsfor/cna"]')));
  await go('jobsfor/cna'); t = await main(); ok('jobs for a course page', /Jobs for Nurse Aide/.test(t) && /Certified nursing assistant/.test(t), t.slice(0, 200));
  ok('every course has at least three jobs', await p.evaluate(() => __jb.courses().filter(c => __jb.jbForCourse(c.id).length < 3).map(c => c.id)).then(x => x.length === 0 || (console.log(x), false)));
  ok('every job course id is real', await p.evaluate(() => __jb.JB_JOBS.flatMap(j => j.courses).filter(id => !__jb.byId(id))).then(x => x.length === 0 || (console.log(x), false)));
  // Résumé
  await go('resume');
  await p.fill('#rs_name', 'Jordan Smith'); await p.fill('#rs_email', 'jordan@example.com'); await p.fill('#rs_city', 'Jackson, MS');
  ok('live preview updates as you type', await p.evaluate(() => /Jordan Smith/.test(document.querySelector('#jbDoc').innerText)));
  await p.evaluate(() => { document.querySelector('#rs4').open = true; }); await p.click('[data-act=rsAdd][data-k=exp]'); await p.waitForTimeout(400);
  await p.fill('#rs_exp_0_title', 'Cashier'); await p.fill('#rs_exp_0_org', 'Kroger'); await p.fill('#rs_exp_0_bullets', 'Handled 200 transactions a day with zero shortages\nResponsible for opening the store');
  await p.waitForTimeout(300); t = await p.evaluate(() => document.querySelector('#rsCheck').innerText);
  ok('résumé check flags weak opener', /weak phrases/.test(t), t.slice(0, 300));
  await p.evaluate(() => { const d = document.querySelector('#rs3'); d.open = true; }); await p.click('#rs3 [data-act=rsAddSkill]'); await p.waitForTimeout(300);
  ok('skill idea adds to skills', await p.evaluate(() => __jb.rsSkills(__jb.S().jobs.resume).length === 1));
  await p.fill('#rsPost', 'Pharmacy technician needed. Customer service, inventory, cash handling, insurance billing. Customer service skills required.'); await p.waitForTimeout(300);
  t = await p.evaluate(() => document.querySelector('#rsPostRes').innerText);
  ok('job posting check lists missing key words', /Missing/.test(t) && /inventory/.test(t), t.slice(0, 300));
  await p.reload(); await p.waitForTimeout(1500);
  ok('résumé saved across reload', await p.evaluate(() => __jb.S().jobs.resume.name === 'Jordan Smith' && __jb.S().jobs.resume.exp[0].org === 'Kroger'));
  ok('plain text output', await p.evaluate(() => /JORDAN SMITH[\s\S]*EXPERIENCE[\s\S]*- Handled 200/.test(__jb.rsPlain(__jb.S().jobs.resume))));
  const dl = p.waitForEvent('download'); await p.click('[data-act=rsWord][data-k=resume]'); const d = await dl;
  ok('Word download', /Jordan-Smith-Resume\.doc$/.test(d.suggestedFilename()), d.suggestedFilename());
  // Cover letter
  await go('coverletter'); await p.fill('#cl_title', 'Pharmacy Technician'); await p.fill('#cl_company', 'Walgreens'); await p.click('[data-act=clBuild]'); await p.waitForTimeout(500);
  t = await p.evaluate(() => document.querySelector('#jbDoc').innerText);
  ok('cover letter drafted from résumé', /Pharmacy Technician position at Walgreens/.test(t) && /Cashier at Kroger/.test(t) && /Jordan Smith/.test(t), t.slice(0, 400));
  // Phone width
  await p.setViewportSize({ width: 390, height: 800 }); await go('resume');
  ok('no sideways scroll on phone (résumé)', await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  await go('jobs'); ok('no sideways scroll on phone (Job Center)', await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  ok('no script errors', !errs.length, errs);
  console.log(`${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})();
