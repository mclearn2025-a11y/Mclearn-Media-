// Serves learn/ on http://127.0.0.1:8765 with the same security headers as _headers (including the
// Content-Security-Policy for /learn/*), so browser tests catch anything the policy would block.
// Run from the repository root: node tools/learning-hq/tests/serve-learn.mjs
import { createServer } from 'node:http';
import { readFileSync, existsSync, statSync } from 'node:fs';
import { join, extname, normalize } from 'node:path';
const ROOT = new URL('../../../', import.meta.url).pathname, LEARN = join(ROOT, 'learn');
const H = {}; let cur = null;
for (const line of readFileSync(join(ROOT, '_headers'), 'utf8').split('\n')) {
  if (/^\S/.test(line) && !line.startsWith('#')) { cur = line.trim(); H[cur] = H[cur] || {}; }
  else if (cur && /^\s+\S/.test(line)) { const i = line.indexOf(':'); H[cur][line.slice(0, i).trim()] = line.slice(i + 1).trim(); }
}
const headers = { ...H['/*'], ...H['/learn/*'] }; delete headers['Strict-Transport-Security'];
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.json': 'application/json', '.png': 'image/png', '.woff2': 'font/woff2', '.css': 'text/css', '.svg': 'image/svg+xml', '.m4a': 'audio/mp4', '.mp3': 'audio/mpeg' };
createServer((req, res) => {
  const p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  if (p.startsWith('/api/')) { res.writeHead(404, { 'content-type': 'application/json' }); return res.end('{"error":"no api in this test server"}'); }
  let f = normalize(join(LEARN, p === '/' ? 'index.html' : p));
  if (!f.startsWith(LEARN) || !existsSync(f) || statSync(f).isDirectory()) { res.writeHead(404); return res.end('not found'); }
  res.writeHead(200, { ...headers, 'content-type': TYPES[extname(f)] || 'application/octet-stream' }); res.end(readFileSync(f));
}).listen(+process.env.PORT || 8765, '127.0.0.1', () => console.log('serving learn/ with _headers on :' + (process.env.PORT || 8765)));
