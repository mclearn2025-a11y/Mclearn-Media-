// McLearn AAC board links: Made by McLearn on #studyhelp and "From the McLearn catalog" boxes in autism, 5355 and nbpts_ens.
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const errs = [], fails = []; const ok = (n, c, i) => { if (!c) { fails.push(n); console.log('FAIL', n, JSON.stringify(i||'').slice(0,300)); } else console.log('ok  ', n); };
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } }); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(e.message));
  await ctx.addInitScript(() => { localStorage.setItem('mclearn_tour_v1', '1'); });
  await p.goto('http://127.0.0.1:8765/index.html'); await p.waitForTimeout(1200);
  const go = async h => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(1200); await p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove())); };
  await go('#studyhelp');
  const apps = await p.$$eval('section[aria-labelledby=madeby] a', a => a.map(x => [x.href, x.target, x.textContent]));
  ok('Made by McLearn lists the AAC board first', apps.length >= 2 && apps[0][0] === 'https://communara.mclearn2025.workers.dev/' && apps[0][1] === '_blank', apps);
  for (const [slug, title] of [['autism', 'AAC: every person has something to say'], ['praxis5355', 'Assistive technology'], ['nbpts_ens', 'Communication strategies and augmentative and alternative communication']]) {
    const sl = await p.evaluate(s => (courses.find(c => c.id === s || c.slug === s) || {}).slug, slug);
    await go('#course-' + sl); await p.waitForTimeout(1500);
    const idx = await p.evaluate(([s, t]) => { const c = courses.find(c => c.slug === s || c.id === s); return c ? c.lessons.findIndex(l => l && l.title === t) : -2; }, [slug, title]);
    await go(`#lesson-${sl}-${idx}`);
    const sm = await p.$$eval('a', a => a.filter(x => /^Show me/.test(x.textContent) || x.dataset.act === 'showme').length);
    // reveal everything
    await p.evaluate(() => document.querySelectorAll('[hidden]').forEach(e => e.hidden = false));
    const link = await p.$$eval('.mclearn-case a', a => a.map(x => [x.href, x.textContent]));
    ok(slug + ' case link', link.length >= 1 && link.some(l => /communara/.test(l[0]) && /Open McLearn's AAC board/.test(l[1])), { idx, link });
  }
  ok('no page errors', errs.length === 0, errs);
  await b.close(); process.exit(fails.length ? 1 : 0);
})();
