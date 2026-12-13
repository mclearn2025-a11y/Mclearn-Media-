// Civil Service Exam Prep (civil_service) and #govjobs: course page, a lesson, the practice exam setup, the
// Government jobs page with and without a state, and the My state section. Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = (process.env.U || 'http://127.0.0.1:8765/') + 'index.html', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 300)); } else console.log('ok  ', name); };
  const KEY = 'mclearn_learning_headquarters_v1';
  async function open(state, hash = '') {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
    await ctx.addInitScript(([k, s]) => { if (!sessionStorage.getItem('init')) { sessionStorage.setItem('init', '1'); localStorage.clear(); localStorage.setItem('mclearn_tour_v1', '1'); if (s) localStorage.setItem(k, JSON.stringify(s)); } }, [KEY, state]);
    const p = await ctx.newPage();
    p.on('pageerror', e => errs.push(e.message));
    p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
    await p.goto(U + hash); await p.waitForTimeout(1500);
    await p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
    return { p, ctx };
  }
  const go = async (p, h) => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(1200); };
  const pick = async (p, code) => { await p.selectOption('#gjpl', code); await p.click('form.placef button[type=submit], form.placef button'); await p.waitForTimeout(900); if (!/govjobs/.test(await p.evaluate(() => location.hash))) await go(p, 'govjobs'); };
  const main = p => p.evaluate(() => document.querySelector('main').innerText);
  let { p, ctx } = await open({questionAttempts:3, correctAnswers:2, place:{code:'', asked:true}});
  const slug = await p.evaluate(() => (courses.find(c => c.id === 'civil_service') || {}).slug);
  ok('course is in the catalog', !!slug);
  await go(p, 'course-' + slug); await p.waitForTimeout(1500);
  let t = await main(p);
  ok('course page opens with its title', /Civil Service Exam Prep/.test(t), t.slice(0, 200));
  ok('course page says independent / not affiliated', /independent|not affiliated/i.test(await p.evaluate(() => document.body.innerText)));
  await go(p, 'lesson-' + slug + '-0'); t = await main(p);
  ok('first lesson opens', /civil service/i.test(t), t.slice(0, 200));
  await go(p, 'govjobs'); t = await main(p);
  ok('govjobs national view lists every state', /Mississippi State Personnel Board/.test(t) && /CalCareers/.test(t) && /USAJOBS/.test(t), t.slice(0, 300));
  await pick(p, 'TX'); t = await main(p);
  ok('a state with no confirmed portal falls back to USA.gov', /Government jobs in Texas/.test(t) && /Texas on USA\.gov/.test(t), t.slice(0, 300));
  await pick(p, 'NY'); t = await main(p);
  ok('New York shows StateJobsNY and the civil service exams page', /StateJobsNY/.test(t) && /Department of Civil Service/.test(t), t.slice(0, 300));
  await go(p, 'mystate'); t = await main(p);
  ok('My state has a government jobs section', /Government jobs and civil service exams/.test(t));
  await go(p, 'course-' + slug); await p.waitForTimeout(800);
  const ex = await p.evaluate(() => (document.querySelector('#exam') || {}).innerText || '');
  ok('practice exam shows 100 questions and is labeled a general format', /100/.test(ex) && /McLearn general practice format/.test(ex), ex.slice(0, 400));
  ok('no script errors', !errs.length, errs);
  console.log(`${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})();
