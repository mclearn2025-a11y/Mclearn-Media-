// Offline upgrade check: a learner on version N opens a course, the site releases version N+1
// (new app-<hash>.js, new sw VERSION), and the learner can still open that course with no network.
// Run from the repository root: node tools/learning-hq/tests/offline-upgrade.js
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright-core');
const fs = require('fs'), path = require('path'), http = require('http');
const SRC = path.join(__dirname, '../../../learn'), DIR = fs.mkdtempSync('/tmp/mclearn-offline-'), PORT = 8767;
fs.cpSync(SRC, DIR, { recursive: true });
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.woff2': 'font/woff2' };
const srv = http.createServer((req, res) => {
  const p = decodeURIComponent(new URL(req.url, 'http://x').pathname), f = path.join(DIR, p === '/' ? 'index.html' : p);
  if (!f.startsWith(DIR) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end('nf'); }
  res.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream', 'cache-control': 'no-cache' }); res.end(fs.readFileSync(f));
}).listen(PORT, '127.0.0.1');

function release(){ // what buildpage.py + a VERSION bump do on a real release
  const sw = path.join(DIR, 'sw.js'), idx = path.join(DIR, 'index.html'); let s = fs.readFileSync(sw, 'utf8'), h = fs.readFileSync(idx, 'utf8');
  const old = s.match(/app-[0-9a-f]+\.js/)[0], neu = 'app-0000aaaa1111.js';
  fs.renameSync(path.join(DIR, old), path.join(DIR, neu));
  fs.writeFileSync(sw, s.split(old).join(neu).replace(/const VERSION = "([^"]+)"/, 'const VERSION = "$1-next"'));
  fs.writeFileSync(idx, h.split(old).join(neu));
  return s.match(/const VERSION = "([^"]+)"/)[1] + '-next';
}

(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = `http://127.0.0.1:${PORT}/`, fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 300)); } else console.log('ok  ', name); };
  const ctx = await b.newContext(); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await ctx.addInitScript(() => { localStorage.setItem('mclearn_tour_v1', '1'); });
  const txt = () => p.evaluate(() => (document.querySelector('main') || document.body).innerText);
  const caches = () => p.evaluate(async () => { const out = {}; for (const k of await caches.keys()) out[k] = (await (await caches.open(k)).keys()).map(r => new URL(r.url).pathname); return out; });

  await p.goto(U); await p.evaluate(() => navigator.serviceWorker.ready); await p.reload(); await p.waitForTimeout(1200);
  ok('version N service worker controls the page', await p.evaluate(() => !!navigator.serviceWorker.controller));
  await p.goto(U + '#course-music'); await p.waitForTimeout(2500);
  const courseText = await txt();
  let c = await caches(), keys = Object.keys(c);
  ok('the opened course is cached on version N', keys.length === 1 && c[keys[0]].some(x => x.endsWith('/courses/music.json')), c);
  ok('unopened courses are not downloaded at install', !c[keys[0]].some(x => x.endsWith('/courses/act.json')));

  const next = release();
  await p.goto(U + '#home'); await p.evaluate(() => navigator.serviceWorker.getRegistration().then(r => r.update()));
  for (let i = 0; i < 40 && !Object.keys(await caches()).includes(next); i++) await p.waitForTimeout(250);
  for (let i = 0; i < 40 && Object.keys(await caches()).length > 1; i++) await p.waitForTimeout(250);
  c = await caches(); keys = Object.keys(c);
  ok('version N+1 replaces the old cache', keys.length === 1 && keys[0] === next, keys);
  ok('the course opened on version N is carried into N+1', (c[next] || []).some(x => x.endsWith('/courses/music.json')), c[next]);
  ok('N+1 caches the new app file', (c[next] || []).some(x => x.endsWith('/app-0000aaaa1111.js')));

  srv.close(); await ctx.setOffline(true);
  await p.goto(U + '#home').catch(() => {}); await p.reload().catch(() => {}); await p.waitForTimeout(1500);
  const home = await txt();
  ok('the app opens offline after the upgrade', home.length > 200 && /McLearn|Learn/.test(home), home.slice(0, 200));
  await p.goto(U + '#course-music').catch(() => {}); await p.waitForTimeout(2500);
  const off = await txt();
  ok('the cached course opens offline after the upgrade', off.length > 400 && off.slice(0, 300) === courseText.slice(0, 300), off.slice(0, 300));
  await p.goto(U + '#course-act').catch(() => {}); await p.waitForTimeout(2500);
  const miss = await txt();
  console.log('  [unopened course text]', miss.slice(0, 160).replace(/\n/g, ' '));
  ok('a course never opened shows an offline message, not a blank page', miss.length > 40 && /offline|connect|internet/i.test(miss), miss.slice(0, 300));
  ok('no script errors', errs.length === 0, errs);

  await b.close(); fs.rmSync(DIR, { recursive: true, force: true });
  console.log(`\n${n - fails.length}/${n} offline upgrade checks passed`); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
