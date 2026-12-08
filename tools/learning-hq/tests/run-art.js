// Visual layer checks (art.js, premium.css): every course has cover art, fonts load, charts render,
// no sideways scroll on phones, reduced motion shows content at once. Serve learn/ on :8765 first.
const { chromium } = require('/tmp/pw/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args:['--no-sandbox'] });
  const errs = [], fail = m => { errs.push(m); };
  for (const [name, vp, scheme, motion] of [['desk',{width:1366,height:900},'light','no-preference'],['dark',{width:1366,height:900},'dark','no-preference'],['phone',{width:360,height:740},'light','reduce']]) {
    const ctx = await b.newContext({ viewport: vp, colorScheme: scheme, reducedMotion: motion });
    const p = await ctx.newPage();
    const fonts = [];
    p.on('pageerror', e => fail(name + ' pageerror: ' + e.message));
    p.on('console', m => { if (m.type() === 'error' && !/404/.test(m.text())) fail(name + ' console: ' + m.text()); });
    p.on('response', r => { if (/\.woff2$/.test(r.url())) fonts.push(r.status()); else if (r.status() >= 400 && !/\/api\//.test(r.url())) fail(name + ' missing file: ' + r.url()); });
    await p.goto('http://127.0.0.1:8765/index.html?arttest#explore'); await p.waitForTimeout(900);
    const r = await p.evaluate(() => ({ cards: document.querySelectorAll('#main .card').length, covers: document.querySelectorAll('#main .card .cover svg').length,
      rings: document.querySelectorAll('#main .card .ring[role=img][aria-label]').length, hidden: [...document.querySelectorAll('.cover')].every(c => c.getAttribute('aria-hidden') === 'true'),
      wide: document.documentElement.scrollWidth, font: getComputedStyle(document.querySelector('h1')).fontFamily,
      op: getComputedStyle(document.querySelector('#main > *')).opacity }));
    console.log(name, JSON.stringify(r), 'fonts', fonts.join(','));
    if (!r.cards || r.cards !== r.covers) fail(name + ': a course card has no cover');
    if (r.cards !== r.rings) fail(name + ': a course card has no progress ring');
    if (!r.hidden) fail(name + ': cover art must be hidden from screen readers');
    if (r.wide > vp.width) fail(name + ': page scrolls sideways (' + r.wide + ')');
    if (!/Fraunces/.test(r.font)) fail(name + ': heading font not applied');
    if (fonts.some(s => s >= 400)) fail(name + ': a font failed to load');
    if (motion === 'reduce' && r.op !== '1') fail(name + ': content not fully visible with reduced motion');
    for (const h of ['home','course-act','course-music','insights','learning','academic','original']) {
      await p.goto('http://127.0.0.1:8765/index.html?arttest#' + h); await p.waitForTimeout(700);
      const w = await p.evaluate(() => document.documentElement.scrollWidth); if (w > vp.width) fail(`${name} ${h}: sideways scroll ${w}`);
    }
    const g = await p.evaluate(() => { const a = window.__art; return a ? [a.gauge(55, 72).includes('role="img"'), a.masteryChart([{label:'A', acc:80}]).includes('A: 80%')] : null; });
    if (!g || !g.every(Boolean)) fail(name + ': charts missing labels');
    await ctx.close();
  }
  console.log(errs.length ? 'ERRORS:\n' + errs.join('\n') : 'ERRORS: none');
  await b.close(); process.exit(errs.length ? 1 : 0);
})();
