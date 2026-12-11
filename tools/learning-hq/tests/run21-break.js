// Take a break corner (source/rest.js): top-bar button, #break page, breathing timer, faith app link, 988 line,
// the offer after three missed answers in a row, reduced motion, phone layout and Spanish.
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = 'http://127.0.0.1:8765/index.html', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 300)); } else console.log('ok  ', name); };
  const mk = async (opts) => { const ctx = await b.newContext(opts); const p = await ctx.newPage();
    p.on('pageerror', e => errs.push(e.message));
    p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
    await ctx.addInitScript(() => { if (!sessionStorage.getItem('seeded')) { localStorage.clear(); localStorage.setItem('mclearn_tour_v1', '1'); sessionStorage.setItem('seeded', '1'); } });
    await p.goto(U); await p.waitForTimeout(1200); await noTour(p); return p; };
  const noTour = p => p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  const go = async (p, h) => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(900); await noTour(p); };
  const txt = p => p.evaluate(() => document.querySelector('main').innerText);

  let p = await mk({ viewport: { width: 1280, height: 900 } });
  ok('top-bar break button', await p.$eval('#breakBtn', e => e.getAttribute('href') === '#break' && /Take a break/.test(e.getAttribute('aria-label')) && e.offsetParent !== null));
  ok('menu has Take a break', await p.$$eval('#nav a[href="#break"]', a => a.length === 1));
  await go(p, '#course-praxis5358'); await p.click('#breakBtn'); await p.waitForTimeout(900);
  ok('break page opens', (await p.$eval('#main h1', e => e.textContent)) === 'Take a break');
  ok('back returns to the course', await p.$eval('#main a.btn.quiet', e => e.getAttribute('href')) === '#course-praxis5358');
  const fl = await p.$eval('.brk-faith a', a => ({ h: a.href, t: a.target, r: a.rel, x: a.textContent }));
  ok('faith app link', fl.h === 'https://faith-your-way.netlify.app/' && fl.t === '_blank' && /noopener/.test(fl.r) && /Faith, Your Way: faith-based meditation by McLearn Media/.test(fl.x), fl);
  const t = await txt(p);
  ok('988 crisis line', /Call or text 988/.test(t) && /911/.test(t) && /not counseling or mental-health care/.test(t));
  ok('stretch and water tips', /Stand and stretch/.test(t) && /Drink some water/.test(t));
  await p.click('[data-act=brkStart][data-r="4"]'); await p.waitForTimeout(1300);
  ok('breathing starts', (await p.$eval('#brkWord', e => e.textContent)) === 'Breathe in' && await p.$eval('#brkOrb', e => e.classList.contains('in')));
  await p.waitForTimeout(4200);
  ok('breathing moves to hold', (await p.$eval('#brkWord', e => e.textContent)) === 'Hold');
  ok('word is announced politely', await p.$eval('#brkWord', e => e.getAttribute('aria-live') === 'polite'));
  await p.click('[data-act=brkStop]'); await p.waitForTimeout(300);
  ok('breathing stops', await p.$$eval('[data-act=brkStart]', x => x.length === 2));

  /* Three missed answers in a row on a practice set */
  await go(p, '#course-praxis5358'); await p.waitForTimeout(600);
  await p.evaluate(() => { const b = document.createElement('button'); b.dataset.act = 'startSet'; b.dataset.k = 'praxis5358'; b.dataset.n = '6'; b.id = 'tst'; document.querySelector('#main').appendChild(b); });
  await p.click('#tst'); await p.waitForTimeout(1200); await noTour(p);
  const bank = await p.evaluate(() => fetch('courses/praxis5358.json').then(r => r.json()).then(c => c.questions.map(q => [q.q || q.question || q.text, q.answer])));
  const wrong = async () => { const qt = (await p.$eval('#main .qtext', e => e.textContent)).replace(/\s+/g, ' ').trim(); const hit = bank.find(([s]) => s && qt.startsWith(String(s).replace(/\s+/g, ' ').trim().slice(0, 50)));
    if (!hit) console.log('no match', qt.slice(0, 60)); const k = hit && hit[1] === 0 ? 1 : 0; await p.click(`[data-act=answer][data-k="${k}"]`); await p.waitForTimeout(300); };
  await wrong(); await p.click('#nextq'); await p.waitForTimeout(300); await wrong();
  ok('no offer after two misses', !(await p.$('.brk-offer')));
  await p.click('#nextq'); await p.waitForTimeout(300); await wrong();
  ok('offer after three misses', !!(await p.$('.brk-offer a[href="#break"]')));
  await p.click('[data-act=brkLater]'); await p.waitForTimeout(200);
  ok('Keep going hides it', !(await p.$('.brk-offer')));
  await p.click('#nextq'); await p.waitForTimeout(400);
  ok('stays hidden after Keep going', !(await p.$('.brk-offer')));

  /* Reduced motion, phone layout */
  p = await mk({ viewport: { width: 390, height: 800 }, reducedMotion: 'reduce' });
  await go(p, '#break');
  ok('reduced motion: orb still', await p.$eval('#brkOrb', e => e.classList.contains('still') && getComputedStyle(e).transform === 'none'));
  ok('phone: icon-only button fits', await p.$eval('#breakBtn', e => e.getBoundingClientRect().width <= 46 && getComputedStyle(e.querySelector('span')).display === 'none'));
  ok('phone: no sideways scroll', await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));

  /* Spanish */
  await p.evaluate(() => { const s = JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1')); s.lang = 'es'; localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify(s)); });
  await p.reload(); await p.waitForTimeout(1200); await noTour(p); await go(p, '#break');
  const es = await txt(p);
  ok('Spanish page', /Tómate un descanso/.test(es) && /Respiración cuadrada/.test(es) && /oprime 2/.test(es) && /meditación basada en la fe de McLearn Media/.test(es));
  ok('Spanish button label', await p.$eval('#breakBtn', e => e.getAttribute('aria-label') === 'Tómate un descanso'));

  ok('no page errors', !errs.length, errs);
  console.log(`\n${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})();
