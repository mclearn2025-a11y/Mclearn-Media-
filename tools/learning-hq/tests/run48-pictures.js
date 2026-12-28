/* Teaching pictures: photos, turning 3-D models and moving pictures in the lessons.
   Serve learn/ on port 8799, then: node run48-pictures.js */
const fs = require('fs'), path = require('path'); let pw; try { pw = require('playwright'); } catch (_) { pw = require('/opt/npm-tools/node_modules/playwright'); }
const L = path.join(__dirname, '../../../learn'), BASE = process.env.BASE || 'http://localhost:8799/'; let ok = 0, bad = 0; const T = (n, c, x) => { c ? ok++ : bad++; console.log(c ? 'ok  ' : 'FAIL', n, c ? '' : x || ''); };
(async () => {
  const b = await pw.chromium.launch({executablePath:process.env.CHROME || '/usr/bin/google-chrome', args:['--no-sandbox']});
  const open = async (o, u) => { const c = await b.newContext(Object.assign({viewport:{width:390, height:844}}, o)), p = await c.newPage(); p.errs = []; p.miss = []; p.on('pageerror', e => p.errs.push(e.message)); p.on('response', r => r.status() > 399 && /pics\//.test(r.url()) && p.miss.push(r.url())); await p.addInitScript(() => localStorage.setItem('mclearn_tour_v1', '1')); await p.goto(BASE + u); await p.waitForTimeout(700); return p; };
  /* Files */
  const src = fs.readFileSync(path.join(L, 'pics/px.js'), 'utf8'), MAP = JSON.parse(/const PX_MAP = (\{.*?\});\n/s.exec(src)[1]), gone = [];
  for (const [e, [m, , , d, ph]] of Object.entries(MAP)) for (const f of [m && `m/${m}.webp`, m && `s/${m}.webp`, d && `3d/${d}.webp`, ph && `photo/${ph}.jpg`]) if (f && !fs.existsSync(path.join(L, 'pics', f))) gone.push(e + f);
  T('every picture file is there', !gone.length, gone.join()); const big = fs.readdirSync(path.join(L, 'pics/3d')).filter(f => fs.statSync(path.join(L, 'pics/3d', f)).size > 420000); T('no model is over 420 KB', !big.length, big.join());
  const credit = fs.readFileSync(path.join(L, 'pics/CREDITS.txt'), 'utf8'); T('every photo has a credit', fs.readdirSync(path.join(L, 'pics/photo')).every(f => credit.includes(f)));
  /* Spelling words show side by side in the video class */
  const p = await open({}, 'index.html#kids'); T('Kids World tiles are pictures', await p.locator('#main .px').count() >= 4);
  const word = async (g, sub, q) => p.evaluate(([g, sub]) => { const e = document.createElement('div'); e.className = 'k12v-stage'; e.id = 'tst'; document.getElementById('main').append(e); e.innerHTML = '<div class="k12v-slide k12v-word"><div class="k12v-emo" aria-hidden="true">🐱</div><p>cat</p></div>'; return new Promise(r => setTimeout(() => r([...e.querySelectorAll('.px-lab')].map(x => x.textContent)), 60)); }, [g, sub]);
  const lab = await word('K', 'spell'); T('a word shows photo, 3-D model and moving picture', lab.join() === 'Photo,3-D model,Moving', lab.join());
  T('the model is really turning', await p.evaluate(async () => { const c = document.querySelector('#tst .px-3 .px-c'), r = c.parentNode, k = () => getComputedStyle(c).transform + getComputedStyle(r).transform, S = new Set(); for (let i = 0; i < 12; i++) { S.add(k()); await new Promise(z => setTimeout(z, 90)); } return S.size > 4; }));
  T('three pictures fit a phone', await p.evaluate(() => { const s = document.querySelector('#tst .px-set').getBoundingClientRect(); const st = document.querySelector('#tst').getBoundingClientRect(); return s.left >= st.left && s.right <= st.right && s.top >= st.top && s.bottom <= st.bottom; }));
  T('text and values are not changed', await p.evaluate(async () => { const d = document.createElement('div'); d.innerHTML = '<p id=a>I see a 🐶 dog</p><textarea id=b>🐶</textarea><button id=c>⏸ Pause</button>'; document.getElementById('main').append(d); await new Promise(z => setTimeout(z, 60)); return document.getElementById('a').textContent === 'I see a 🐶 dog' && !!document.querySelector('#a .px') && document.getElementById('b').value === '🐶' && !document.querySelector('#c .px'); }));
  T('a picture that will not load turns back into the emoji', await p.evaluate(async () => { const d = document.createElement('p'); d.innerHTML = '🦊 fox'; document.getElementById('main').append(d); await new Promise(z => setTimeout(z, 60)); const im = d.querySelector('image'); im.dispatchEvent(new Event('error')); return !d.querySelector('.px') && d.textContent === '🦊 fox'; }));
  T('no page errors', !p.errs.length && !p.miss.length, p.errs.concat(p.miss).join());
  /* Kids lessons: open every one */
  const k = await open({}, 'kids/index.html'), ids = await k.evaluate(() => LESSONS.map(l => l.id)); let none = 0; for (const id of ids) { await k.evaluate(i => { location.hash = i; }, id); await k.waitForTimeout(60); const flat = await k.evaluate(() => [...document.querySelectorAll('svg text')].filter(t => typeof pxOf === 'function' && pxOf(t.textContent.trim())).length); none += flat; }
  T(`all ${ids.length} Kids lessons open with no flat emoji on the board`, !none && !k.errs.length && !k.miss.length, none + ' ' + k.errs.concat(k.miss).join());
  /* Reduce motion */
  const q = await open({reducedMotion:'reduce'}, 'kids/index.html#k-math'); T('reduce motion holds pictures still', await q.evaluate(() => [...document.querySelectorAll('.px-c')].length > 0 && [...document.querySelectorAll('.px-c,.px-r')].every(x => getComputedStyle(x).animationName === 'none')));
  /* Offline */
  const c = await b.newContext({viewport:{width:390, height:844}}), o = await c.newPage(); await o.addInitScript(() => localStorage.setItem('mclearn_tour_v1', '1')); await o.goto(BASE + 'index.html#kids'); await o.evaluate(() => navigator.serviceWorker && navigator.serviceWorker.ready); await o.reload(); await o.waitForTimeout(1200); await c.setOffline(true); await o.reload(); await o.waitForTimeout(900);
  T('saved pictures still show with no internet', await o.evaluate(async () => { const L = [...document.querySelectorAll('#main .px-c')]; if (L.length < 4) return false; const R = await Promise.all(L.map(x => { const i = new Image(); i.src = x.href.baseVal; return i.decode().then(() => 1, () => 0); })); return R.every(Boolean); }));
  console.log(`${ok} passed, ${bad} failed`); await b.close(); process.exit(bad ? 1 : 0);
})();
