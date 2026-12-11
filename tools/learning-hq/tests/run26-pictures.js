// Pictures, logo, section icons and slide videos (pictures.js, lessonvideo.js, pictures.css).
// Serve learn/ on :8765 first: node tools/learning-hq/tests/serve-learn.mjs
// Checks: every topic picture renders with a text description; sample lessons in every course show a key-ideas map,
// the slide-video card and section icons; the player plays (speech mocked), steps, closes; no sideways scroll on phones;
// the logo is in the sidebar; no page errors.
const PW = process.env.PW || 'playwright';
const { chromium } = require(PW);
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const fails = [], fail = m => fails.push(m);
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, serviceWorkers: 'block' });
  await ctx.addInitScript(() => { const ss = { speaking:false, pending:false, paused:false, getVoices:() => [{ name:'Mock', lang:'en-US', voiceURI:'mock', localService:true }], speak(u){ window.__said = (window.__said || 0) + 1; setTimeout(() => u.onend && u.onend(), 10); }, cancel(){}, pause(){}, resume(){}, addEventListener(){} };
    Object.defineProperty(window, 'speechSynthesis', { value:ss, configurable:true }); window.SpeechSynthesisUtterance = function(t){ this.text = t; }; });
  const p = await ctx.newPage();
  p.on('pageerror', e => fail('pageerror: ' + e.message)); p.on('console', m => { if (m.type() === 'error' && !/404|\/api\//.test(m.text())) fail('console: ' + m.text()); });
  await p.goto('http://127.0.0.1:8765/index.html#home'); await p.waitForTimeout(1200);
  const g = await p.evaluate(() => { const d = document.createElement('div'); d.innerHTML = pictureGallery(); document.body.appendChild(d);
    const figs = [...d.querySelectorAll('figure.pic')], bad = figs.filter(f => !f.querySelector('.pw svg[role=img]') || (f.querySelector('.pw svg').getAttribute('aria-label') || '').length < 20).map(f => f.querySelector('.pic-head b').textContent);
    const r = { n: figs.length, bad, errors: [...d.querySelectorAll('p')].filter(x => /^ERROR/.test(x.textContent)).map(x => x.textContent), logo: !!document.querySelector('.brand .mark.logo svg') }; d.remove(); return r; });
  console.log('gallery', g.n, 'pictures'); if (g.n < 140) fail('fewer than 140 pictures: ' + g.n); if (g.bad.length) fail('pictures without a description: ' + g.bad.join(', ')); if (g.errors.length) fail(g.errors.join('; ')); if (!g.logo) fail('logo missing from the sidebar');
  await p.goto('http://127.0.0.1:8765/index.html#explore'); await p.waitForTimeout(900);
  const slugs = await p.evaluate(() => [...new Set([...document.querySelectorAll('#main a[href^="#course-"]')].map(a => a.getAttribute('href').slice(8)))]);
  for (const slug of slugs) {
    await p.goto(`http://127.0.0.1:8765/index.html#lesson-${slug}-1`); await p.waitForTimeout(900);
    const r = await p.evaluate(() => ({ map: !!document.querySelector('figure.pic-map svg[role=img]'), card: !!document.querySelector('#svStart [data-act=svOpen]'), icons: document.querySelectorAll('#main .h-ico').length }));
    if (!r.map || !r.card || !r.icons) fail(`${slug}: map ${r.map}, video card ${r.card}, icons ${r.icons}`);
  }
  console.log('checked', slugs.length, 'courses');
  await p.goto('http://127.0.0.1:8765/index.html#lesson-sat-18'); await p.waitForTimeout(1000);
  await p.click('[data-act=svOpen]'); await p.waitForTimeout(2500);
  const v = await p.evaluate(() => ({ count: document.getElementById('svCount').textContent, said: window.__said || 0, cap: document.getElementById('svCap').textContent.length, prog: document.getElementById('svProg').getAttribute('aria-valuenow') }));
  console.log('player', JSON.stringify(v)); if (!v.said || +v.prog < 2 || !v.cap) fail('slide video did not advance with narration');
  await p.click('[data-act=svToggle]'); await p.keyboard.press('ArrowRight'); await p.click('[data-act=svClose]'); await p.waitForTimeout(200);
  if (!(await p.$('#svStart')) || (await p.$('#sv'))) fail('player did not close back to its card');
  const ph = await b.newContext({ viewport: { width: 360, height: 740 }, colorScheme: 'dark', reducedMotion: 'reduce', serviceWorkers: 'block' }), q = await ph.newPage();
  q.on('pageerror', e => fail('phone pageerror: ' + e.message));
  for (const h of ['#lesson-praxis5205-0', '#lesson-money-basics-13', '#lesson-black-history-29']) { await q.goto('http://127.0.0.1:8765/index.html' + h); await q.waitForTimeout(900);
    const w = await q.evaluate(() => ({ wide: document.documentElement.scrollWidth, narrow: [...document.querySelectorAll('figure.pic .pn')].filter(n => getComputedStyle(n).display !== 'none').length })); if (w.wide > 360) fail(h + ' scrolls sideways on a phone: ' + w.wide); }
  await b.close();
  if (fails.length) { console.log('FAIL\n' + fails.join('\n')); process.exit(1); } console.log('PASS');
})();
