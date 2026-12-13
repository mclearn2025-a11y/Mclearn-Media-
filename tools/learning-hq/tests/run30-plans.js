// Plans and the 14-day reverse trial (source/plans.js): Plans page, trial line on Home and My account, day 10 / day 13 /
// ended reminders, extras lock only in the ended preview (PLANS.locks is off), lessons and practice never lock,
// one free timed exam per course, Spanish, phone layout.
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = 'http://127.0.0.1:8765/index.html?gametest', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 300)); } else console.log('ok  ', name); };
  const mk = async (opts) => { const ctx = await b.newContext(opts); const p = await ctx.newPage();
    p.on('pageerror', e => errs.push(e.message));
    p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
    await ctx.addInitScript(() => { if (!sessionStorage.getItem('seeded')) { localStorage.clear(); localStorage.setItem('mclearn_tour_v1', '1'); sessionStorage.setItem('seeded', '1'); } });
    await p.goto(U); await p.waitForTimeout(1200); await noTour(p); return p; };
  const noTour = p => p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  const go = async (p, h) => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(700); await noTour(p); };
  const pv = async (p, d) => { await p.evaluate(() => document.querySelector('.pl-owner').open = true); await p.click(`[data-act=planPreview][data-d="${d}"]`); };
  const text = p => p.$eval('#main', e => e.innerText);

  let p = await mk({ viewport: { width: 1280, height: 900 } });
  await go(p, '#home');
  ok('Home shows trial line', /All-Access trial · 14 days left/.test(await text(p)), await text(p).then(t => t.slice(0, 300)));
  ok('no reminder on day 1', await p.$('.pl-remind') === null);
  ok('menu has Plans', await p.$$eval('#nav a[href="#plans"]', a => a.length >= 1));
  await go(p, '#plans');
  const t = await text(p);
  ok('Plans page opens', /Plans/.test(await p.$eval('#main h1', e => e.textContent)));
  ok('14 days left shown', /14\s*days left/.test(t), t.slice(0, 300));
  ok('four plan cards', await p.$$eval('.pl-tier', x => x.length) === 4);
  ok('payments off note', /Paid plans are not open yet\. No one is charged\./.test(t));
  ok('paid buttons say Coming soon and are disabled', await p.$$eval('.pl-tier button[disabled]', x => x.length === 2 && x.every(b => /Coming soon/.test(b.textContent))));
  ok('no card text', /No card needed/.test(t));
  await go(p, '#account');
  ok('My account shows trial line', await p.$('#main .pl-chip') !== null);

  // Day 10 reminder
  await go(p, '#plans'); await pv(p, 10); await p.waitForTimeout(300);
  await go(p, '#home');
  ok('day 10 reminder', /trial ends in 5 days/.test(await p.$eval('.pl-remind', e => e.innerText).catch(() => '')));
  await p.click('.pl-remind button[data-act=planSeen]'); await p.waitForTimeout(200);
  ok('Got it hides reminder', await p.$('.pl-remind') === null);
  await go(p, '#explore'); ok('stays hidden after dismiss', await p.$('.pl-remind') === null);
  // Day 13
  await go(p, '#plans'); await pv(p, 13); await p.waitForTimeout(300); await go(p, '#home');
  ok('day 13 reminder', /trial ends in 2 days/.test(await p.$eval('.pl-remind', e => e.innerText).catch(() => '')));
  await p.click('.pl-remind button[data-act=planSeen]');
  // Ended + locks (preview)
  await go(p, '#plans'); await pv(p, 15); await p.waitForTimeout(300); await go(p, '#home');
  ok('ended reminder', /You are on the Free plan now/.test(await p.$eval('.pl-remind', e => e.innerText).catch(() => '')));
  await go(p, '#review');
  ok('daily review locked', await p.$('.pl-lock') !== null && /still yours/.test(await text(p)));
  await go(p, '#cards-praxis5358'); await p.waitForTimeout(800);
  ok('flashcards locked', await p.$('.pl-lock') !== null);
  await go(p, '#course-praxis5358'); await p.waitForTimeout(1500);
  ok('course page open', await p.$('.pl-lock') === null);
  await go(p, '#lesson-praxis5358-0'); await p.waitForTimeout(500);
  ok('lessons never lock', await p.$('.pl-lock') === null && (await text(p)).length > 500);
  await go(p, '#practice-praxis5358');
  ok('practice never locks', await p.$('.pl-lock') === null);
  // Exams: one free per course, then the plans dialog
  const hasStart = await p.evaluate(() => typeof __pl.A.startExam === 'function');
  ok('exam start wrapped', hasStart);
  await p.evaluate(() => { const b = document.createElement('button'); b.dataset.k = 'praxis5358'; __pl.A.startExam(b); });
  await p.waitForTimeout(200);
  ok('first exam allowed (confirm shown)', await p.$eval('.modal h2', e => e.textContent).catch(() => '') === 'Are you sure?');
  await p.evaluate(() => document.querySelectorAll('.modal').forEach(m => m.remove()));
  await p.evaluate(() => { __pl.S().examHistory.unshift({course:'praxis5358', date:new Date().toISOString(), score:1, total:2}); const b = document.createElement('button'); b.dataset.k = 'praxis5358'; __pl.A.startExam(b); });
  await p.waitForTimeout(200);
  ok('second exam shows plans dialog', /More timed practice exams/.test(await p.$eval('.modal', e => e.innerText).catch(() => '')));
  await p.evaluate(() => document.querySelectorAll('.modal').forEach(m => m.remove()));
  // Stop preview: locks are off for real learners (PLANS.locks false)
  await go(p, '#plans'); await pv(p, 0); await p.waitForTimeout(300);
  await go(p, '#review'); ok('no lock without preview', await p.$('.pl-lock') === null);
  // Real 15-day-old trial with locks off: ended banner says free launch, nothing locks
  await p.evaluate(() => { __pl.S().trial.start = new Date(Date.now() - 15 * 864e5).toISOString(); __pl.save(); });
  await go(p, '#home');
  ok('real ended trial: free launch message', /free launch, you keep every extra/.test(await p.$eval('.pl-remind', e => e.innerText).catch(() => '')));
  await go(p, '#review'); ok('real ended trial: extras open (locks off)', await p.$('.pl-lock') === null);

  // Spanish
  await p.evaluate(() => { __pl.S().lang = 'es'; __pl.save(); }); await p.reload(); await p.waitForTimeout(1000); await noTour(p);
  await go(p, '#plans');
  ok('Spanish plans page', /Planes/.test(await p.$eval('#main h1', e => e.textContent)) && /Gratis/.test(await text(p)), await text(p).then(t => t.slice(0, 200)));
  await p.context().close();

  // Phone
  p = await mk({ viewport: { width: 375, height: 760 }, isMobile: true, hasTouch: true });
  await go(p, '#plans');
  ok('phone: no sideways scroll', await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1));
  ok('phone: cards stack', await p.$$eval('.pl-tier', x => x.length > 1 && x[1].getBoundingClientRect().top > x[0].getBoundingClientRect().bottom - 2));
  await p.context().close();

  ok('no page errors', errs.length === 0, errs);
  console.log(`\n${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})();
