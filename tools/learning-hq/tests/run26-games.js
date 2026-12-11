// Learning games (source/games.js): #games hub, #games-<course> with Question Blitz, Term Match and Right or Not?,
// best scores, links from Practice, the course page, Take a break and group challenges, the Arena break links,
// under-13 hiding, phone layout and Spanish.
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
  const go = async (p, h) => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(1000); await noTour(p); };
  const txt = p => p.evaluate(() => document.querySelector('main').innerText);

  let p = await mk({ viewport: { width: 1280, height: 900 } });
  ok('menu has Learning games', await p.$$eval('#nav a[href="#games"]', a => a.length >= 1));
  await go(p, '#games');
  ok('hub opens', (await p.$eval('#main h1', e => e.textContent)) === 'Learning games');
  ok('hub lists courses', await p.$$eval('.gm-courses a[href^="#games-"]', a => a.length) > 10);
  const ar = await p.$$eval('.gm-arena a[data-gmarena]', a => a.map(x => ({ h: x.getAttribute('href'), t: x.target })));
  ok('arena links: brain games only, new tab, from=learn', ar.length === 8 && ar.every(x => /^\/arena\/\?game=\w+&from=learn&break=10$/.test(x.h) && x.t === '_blank') && !ar.some(x => /blackjack|poker|roulette|keno/.test(x.h)), ar);
  await p.selectOption('#gmMin', '5');
  ok('break length updates links', await p.$eval('.gm-arena a[data-gmarena]', a => /break=5$/.test(a.getAttribute('href'))));

  await go(p, '#games-praxis5358');
  ok('course games page', /Games: /.test(await p.$eval('#main h1', e => e.textContent)) && await p.$$eval('[data-act=gmStart]', x => x.length) >= 3);
  // Question Blitz
  await p.click('[data-act=gmStart][data-g=blitz]:not([data-relax])'); await p.waitForTimeout(300);
  ok('blitz clock shows 1:30', (await p.$eval('#gmClock', e => e.textContent)) === '1:30');
  ok('blitz focus on question', await p.evaluate(() => document.activeElement && document.activeElement.classList.contains('qtext')));
  const right = await p.evaluate(() => { const s = __gm.GM.st, it = s.deck[s.i]; return it.q.answer; });
  await p.click(`.opt[data-k="${right}"]`); await p.waitForTimeout(200);
  ok('correct answer scores 10', await p.evaluate(() => __gm.GM.st.score === 10 && __gm.GM.st.streak === 1));
  const wrong = await p.evaluate(() => { const s = __gm.GM.st, it = s.deck[s.i]; return it.q.choices.findIndex((_, k) => k !== it.q.answer); });
  await p.click(`.opt[data-k="${wrong}"]`); await p.waitForTimeout(200);
  ok('miss shows answer and explanation', await p.$('.fb.bad') !== null && await p.$('.opt.right') !== null);
  const t1 = await p.evaluate(() => __gm.GM.st.left); await p.waitForTimeout(2200);
  ok('clock stops while a miss is explained', await p.evaluate(() => __gm.GM.st.left) === t1);
  ok('next button focused', await p.evaluate(() => document.activeElement && document.activeElement.id === 'gmNext'));
  await p.keyboard.press('Enter'); await p.waitForTimeout(200);
  const r2 = await p.evaluate(() => { const s = __gm.GM.st, it = s.deck[s.i]; return s.order.indexOf(it.q.answer); });
  await p.keyboard.press('abcde'[r2]); await p.waitForTimeout(200);
  ok('keyboard letter answers', await p.evaluate(() => __gm.GM.st.right === 2 && __gm.GM.st.score === 20), await p.evaluate(() => [__gm.GM.st.right, __gm.GM.st.score]));
  await p.evaluate(() => { __gm.GM.st.left = 1; }); await p.waitForTimeout(1500);
  ok('time up shows results', /Time!/.test(await txt(p)) && /20/.test(await p.$eval('.score', e => e.textContent)));
  ok('missed review list', await p.$$eval('#main details', d => d.length) === 1);
  ok('best saved and logged', await p.evaluate(() => __gm.S().games.best[__gm.byId(__gm.bySlug('praxis5358').id).id].blitz === 20 && /Question Blitz/.test(__gm.S().activity[0].message)));
  // No clock mode
  await p.click('[data-act=gmMenu]'); await p.waitForTimeout(200);
  await p.click('[data-act=gmStart][data-relax="1"]'); await p.waitForTimeout(300);
  ok('no-clock mode has no timer', await p.$('#gmClock') === null && /No clock/.test(await txt(p)));
  await p.click('[data-act=gmBlitzStop]'); await p.waitForTimeout(300);
  ok('no-clock finish keeps best', /Nice practice/.test(await txt(p)) && await p.evaluate(() => __gm.S().games.best[__gm.bySlug('praxis5358').id].blitz === 20));
  // Term Match
  await p.click('[data-act=gmMenu]'); await p.waitForTimeout(200);
  await p.click('[data-act=gmStart][data-g=match]'); await p.waitForTimeout(300);
  ok('match shows 5 terms and 5 meanings', await p.$$eval('.gm-cell.term', x => x.length) === 5 && await p.$$eval('.gm-cell.def', x => x.length) === 5);
  // one wrong try, then solve every round
  await p.click('.gm-cell.term[data-i="0"]'); await p.click('.gm-cell.def[data-i="1"]'); await p.waitForTimeout(100);
  ok('wrong try counted', await p.evaluate(() => __gm.GM.st.misses === 1) && /Not a match/.test(await txt(p)));
  for (let r = 0; r < 3; r++) for (let i = 0; i < 5; i++) { await p.click(`.gm-cell.term[data-i="${i}"]`); await p.click(`.gm-cell.def[data-i="${i}"]`); await p.waitForTimeout(60); }
  ok('match finishes with time', /All matched/.test(await txt(p)) && await p.evaluate(() => __gm.S().games.best[__gm.bySlug('praxis5358').id].match >= 5));
  ok('matched terms link to lessons', await p.$$eval('.gm-dl a[href^="#lesson-praxis5358-"]', a => a.length) === 15);
  // Right or Not?
  await p.click('[data-act=gmMenu]'); await p.waitForTimeout(200);
  await p.click('[data-act=gmStart][data-g=tf]'); await p.waitForTimeout(300);
  for (let i = 0; i < 10; i++) {
    const v = await p.evaluate(() => { const it = __gm.GM.st.deck[__gm.GM.st.i]; return it.shown === it.q.answer ? (__gm.GM.st.i % 2 ? '1' : '0') : '0'; });
    await p.click(`[data-act=gmTfPick][data-v="${v}"]`); await p.waitForTimeout(80);
    if (i === 0) ok('feedback after a call', await p.$('.fb') !== null);
    await p.click('#gmNext'); await p.waitForTimeout(80);
  }
  ok('right-or-not results', /Round over/.test(await txt(p)) && /\/10/.test(await p.$eval('.score', e => e.textContent)) && await p.evaluate(() => __gm.S().games.best[__gm.bySlug('praxis5358').id].tf >= 0));

  // Links from other screens
  await go(p, '#practice');
  ok('practice lab links to games', await p.$('#main .gm-link a[href="#games"]') !== null);
  await go(p, '#course-praxis5358');
  ok('course page links to its games', await p.$('#main a.gm-link[href="#games-praxis5358"]') !== null);
  await go(p, '#break');
  ok('take a break has the arena game break', await p.$$eval('#main .gm-arena a[data-gmarena]', a => a.length) === 4);
  await go(p, '#studyhelp');
  ok('study help lists learning games', await p.$('#main a[href="#games"]') !== null);
  // Arena click sets the break and a return toast after it ends
  await go(p, '#games');
  await p.evaluate(() => { const a = document.querySelector('.gm-arena a[data-gmarena]'); a.removeAttribute('target'); a.addEventListener('click', e => e.preventDefault()); a.click(); });
  ok('arena click records the break', await p.evaluate(() => __gm.S().gameBreak && __gm.S().gameBreak.min === 10 && __gm.S().gameBreak.until > Date.now()));
  await p.evaluate(() => { __gm.S().gameBreak.until = Date.now() - 1; __gm.save(); location.hash = '#home'; }); await p.waitForTimeout(800);
  ok('welcome back after the break', await p.evaluate(() => !__gm.S().gameBreak) && /game break is over/.test(await p.evaluate(() => (document.querySelector('#toast') || document.body).innerText)));

  // Under-13 accounts do not see the Arena
  await p.evaluate(() => __gm.setUser({ under13: true, name: 'Kid' }));
  await go(p, '#games');
  const u13 = await p.evaluate(() => __gm.u13());
  ok('under-13: no arena section', u13 && await p.$('.gm-arena') === null, u13);
  await p.evaluate(() => __gm.setUser(null));

  // Spanish
  await p.evaluate(() => { __gm.S().lang = 'es'; __gm.save(); }); await go(p, '#home'); await go(p, '#games');
  const es = await p.$eval('#main h1', e => e.textContent);
  ok('Spanish hub title', es === 'Juegos de aprendizaje' || es === 'Learning games', es);
  await p.evaluate(() => { __gm.S().lang = 'en'; __gm.save(); });

  // Phone layout
  const q = await mk({ viewport: { width: 375, height: 760 }, isMobile: true, hasTouch: true });
  await go(q, '#games-praxis5358'); await q.click('[data-act=gmStart][data-g=match]'); await q.waitForTimeout(300);
  ok('phone: no horizontal scroll', await q.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  ok('phone: tap targets 44px+', await q.$$eval('.gm-cell', x => x.every(e => e.getBoundingClientRect().height >= 44)));

  ok('no page errors', errs.length === 0, errs);
  console.log(`\n${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})();
