// My state: picker (Home card, Settings, Start here), #mystate guide, ETS passing scores, state-aware homeschool rules,
// aid finder, counselor and lesson notes. Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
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
    await p.goto(U + hash); await p.waitForTimeout(1200);
    await p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
    return { p, ctx };
  }
  const go = async (p, h) => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(700); };
  const main = p => p.evaluate(() => document.querySelector('main').innerText);
  const st = p => p.evaluate(k => JSON.parse(localStorage.getItem(k) || '{}'), KEY);

  // 1. New learner: the one-time question shows on Home; "Not now" hides it for good, national view.
  let { p, ctx } = await open(null);
  ok('a brand-new learner is asked in Start here, not on Home', !(await p.$('.placecard')));
  await ctx.close(); ({ p, ctx } = await open({questionAttempts:3, correctAnswers:2}));
  ok('home asks for the state once', !!(await p.$('.placecard select[name=code]')));
  await p.click('.placecard [data-act=placeLater]'); await p.waitForTimeout(300);
  ok('Not now hides the card', !(await p.$('.placecard')));
  ok('Not now leaves the state unset', !(await st(p)).place.code);
  await go(p, 'mystate'); let t = await main(p);
  ok('unset = national view', /The national view/.test(t) && /assumes no state/.test(t), t.slice(0, 200));
  await go(p, 'aidfinder'); t = await main(p);
  ok('aid finder: no Mississippi assumption when unset', /2\. State aid/.test(t) && !/HELP grant/.test(t) && !/Mississippi Small Business/.test(t));
  await go(p, 'homelaw'); t = await main(p);
  ok('home school rules: by state when unset', /Home school rules by state/.test(t) && !/certificate of enrollment/.test(t));
  await ctx.close();

  // 2. Choose Mississippi on the Home card: Mississippi keeps its detailed pages.
  ({ p, ctx } = await open({questionAttempts:3, correctAnswers:2}));
  await p.selectOption('.placecard select', 'MS'); await p.click('.placecard button.btn:not(.quiet)'); await p.waitForTimeout(800);
  ok('saving goes to the state guide', (await p.evaluate(() => location.hash)) === '#mystate');
  t = await main(p);
  ok('guide titled for Mississippi', /My state: Mississippi/.test(t));
  ok('ETS passing score shown (5358 = 151 in MS)', /Gifted Education \(5358\)\s*151/.test(t), t.match(/Gifted[^\n]*/));
  ok('source and date for scores', /ETS Praxis Score Requirements/.test(t));
  await go(p, 'homelaw'); ok('MS home school rules kept', /Mississippi home school rules/.test(await main(p)));
  await go(p, 'aidfinder'); t = await main(p); ok('MS aid programs kept', /HELP grant/.test(t) && /MTAG/.test(t));
  await go(p, 'course-praxis5358'); await p.click('.ch-grid [data-s=exam]'); await p.waitForTimeout(300); t = await main(p);
  ok('course page shows ETS score for MS', /Mississippi, from ETS:[^\n]*151/.test(t), t.match(/from ETS[^\n]*/));
  await ctx.close();

  // 3. Texas set in Settings: everything follows Texas.
  ({ p, ctx } = await open({ name: 'Ana', place: { code: '', asked: true } }, '#preferences'));
  await p.selectOption('#setpl', 'TX'); await p.click('#setplace button.btn'); await p.waitForTimeout(500);
  ok('settings saved Texas', (await st(p)).place.code === 'TX');
  await go(p, 'mystate'); t = await main(p);
  ok('Texas guide', /My state: Texas/.test(t) && /TExES/.test(t) && /no broad state income tax/.test(t));
  ok('Texas: no ETS scores says so', /ETS does not list a passing score for Texas/.test(t));
  await go(p, 'homelaw'); t = await main(p);
  ok('Texas home school page: official sources, no MS law', /Home school rules in Texas/.test(t) && !/37-13-91/.test(t));
  await go(p, 'aidfinder'); t = await main(p);
  ok('Texas aid section', /2\. Texas state aid/.test(t) && /Texas Higher Education Coordinating Board/.test(t) && !/MTAG/.test(t));
  ok('local business help replaces MS SBDC', /find free local business help/.test(t) && !/Mississippi Development Authority/.test(t));
  await go(p, 'lesson-taxes101-0'); t = await main(p);
  ok('lesson with Mississippi example points to Texas', /You chose Texas/.test(t) && /Texas tax agency/.test(t), t.slice(0, 400));
  await go(p, 'counselor'); await p.selectOption('#cg', 'gifted'); await p.click('form[data-form=counsel] button'); await p.waitForTimeout(500); t = await main(p);
  ok('counselor starts from Texas', (await p.inputValue('#cst')) === 'Texas' && /Texas at a glance/.test(t));
  await go(p, 'homeschool'); t = await main(p);
  ok('homeschool hub links Texas rules', /home school rules in Texas/i.test(t));
  await ctx.close();

  // 4. Start here (Register) has the state picker and saves it.
  ({ p, ctx } = await open(null, '#enroll'));
  ok('register has the state picker', !!(await p.$('#enPlace')));
  await p.selectOption('#enPlace', 'OH'); await p.fill('#enName', 'Sam'); await p.check('input[name=role] >> nth=0'); await p.check('input[name=age][value="13"]');
  await p.click('form[data-form=enReg] button.btn:not(.quiet)'); await p.waitForTimeout(500);
  ok('register saved Ohio', (await st(p)).place.code === 'OH');
  await go(p, 'home'); ok('no card after choosing', !(await p.$('.placecard')));
  await ctx.close();

  // 5. Outside the U.S.
  ({ p, ctx } = await open({ place: { code: 'OUT', asked: true } }, '#mystate'));
  t = await main(p); ok('outside the U.S. view', /Learning from outside the U.S./.test(t));
  await ctx.close();

  ok('no page errors', !errs.length, errs);
  console.log(`${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})();
