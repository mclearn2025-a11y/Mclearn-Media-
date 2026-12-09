// End-to-end account checks for the audit fixes, run against a real local D1 database.
// Covers recovery codes, account deletion, under-13 rules, and group/class permissions.
// Needs wrangler (npm i wrangler). Run from the repository root:
//   WRANGLER=/path/to/node_modules/wrangler node tools/learning-hq/tests/api-audit.mjs
import { copyFileSync, mkdtempSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const require = createRequire(import.meta.url);
const { getPlatformProxy } = require(process.env.WRANGLER || 'wrangler');
const dir = mkdtempSync(join(tmpdir(), 'mclearn-api-'));
writeFileSync(join(dir, 'wrangler.toml'), 'name = "t"\ncompatibility_date = "2026-12-01"\n[[d1_databases]]\nbinding = "DB"\ndatabase_name = "t"\ndatabase_id = "00000000-0000-0000-0000-000000000000"\n');
const api = join(dir, 'api.mjs');
copyFileSync(new URL('../../../functions/api/[[path]].js', import.meta.url), api);
const { onRequest } = await import(api);
const proxy = await getPlatformProxy({ configPath: join(dir, 'wrangler.toml'), persist: { path: join(dir, 'state') } });
const DB = proxy.env.DB;
const AI = { run: async () => ({ response: 'A short answer from the lesson.' }) };

let ipN = 0, fails = 0, n = 0;
async function call(method, path, { token, body, ai } = {}){
  const headers = { 'content-type': 'application/json', 'cf-connecting-ip': '10.0.0.' + (++ipN % 250) };
  if (token) headers.authorization = 'Bearer ' + token;
  const request = new Request('https://x/api' + path, { method, headers, body: body ? JSON.stringify(body) : undefined });
  const r = await onRequest({ request, env: ai ? { DB, AI } : { DB }, params: { path: path.slice(1).split('/') } });
  let j = null; try { j = await r.json(); } catch {}
  return { s: r.status, j };
}
const check = (name, ok, info) => { n++; if (ok) console.log('ok  ', name); else { fails++; console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info)); } };
const tag = Date.now().toString(36).slice(-5);
const signup = (h, extra = {}) => call('POST', '/signup', { body: { handle: h + tag, name: h, password: 'longpassword1', agree: true, ...extra } });

// 1. Recovery codes
const a = await signup('adult');
check('signup works', a.s === 200 && a.j.token, a.j);
const codes = a.j.recoveryCodes || [];
check('signup returns 8 recovery codes', codes.length === 8 && codes.every(c => /^[A-Z0-9]{5}-[A-Z0-9]{5}$/.test(c)), codes);
let me = await call('GET', '/me', { token: a.j.token });
check('/me shows 8 codes left and not under 13', me.j.codesLeft === 8 && me.j.user.under13 === false, me.j);
const bad = await call('POST', '/recover', { body: { handle: 'adult' + tag, code: 'AAAAA-BBBBB', newPassword: 'newpassword2' } });
check('wrong recovery code is refused', bad.s === 401, bad);
const rec = await call('POST', '/recover', { body: { handle: 'adult' + tag, code: codes[0].toLowerCase().replace('-', ' '), newPassword: 'newpassword2' } });
check('recovery code works (any case, any separator)', rec.s === 200 && rec.j.token && rec.j.codesLeft === 7, rec.j);
check('old session ends after recovery', (await call('GET', '/me', { token: a.j.token })).s === 401);
check('new session works', (await call('GET', '/me', { token: rec.j.token })).s === 200);
check('used code cannot be reused', (await call('POST', '/recover', { body: { handle: 'adult' + tag, code: codes[0], newPassword: 'newpassword3' } })).s === 401);
check('old password no longer signs in', (await call('POST', '/login', { body: { handle: 'adult' + tag, password: 'longpassword1' } })).s === 401);
const li = await call('POST', '/login', { body: { handle: 'adult' + tag, password: 'newpassword2' } });
check('new password signs in', li.s === 200 && li.j.token, li.j);
check('new codes need the current password', (await call('POST', '/recovery', { token: li.j.token, body: { password: 'wrong-password' } })).s === 401);
const fresh = await call('POST', '/recovery', { token: li.j.token, body: { password: 'newpassword2' } });
check('new set of 8 codes', fresh.s === 200 && fresh.j.recoveryCodes.length === 8, fresh.j);
check('old unused codes stop working', (await call('POST', '/recover', { body: { handle: 'adult' + tag, code: codes[1], newPassword: 'newpassword4' } })).s === 401);
me = await call('GET', '/me', { token: li.j.token });
check('codes left back to 8', me.j.codesLeft === 8, me.j);
const raw = await DB.prepare('SELECT hash FROM recovery').all();
check('codes are stored only as hashes', raw.results.length >= 8 && raw.results.every(r => !fresh.j.recoveryCodes.some(c => r.hash.includes(c.replace('-', '')))));

// 2. Under-13 accounts
const kid = await signup('kid', { age: 'under13', role: 'teacher' });
check('under-13 signup works and is flagged', kid.s === 200 && kid.j.user.under13 === true, kid.j);
check('under-13 signup cannot choose the teacher role', kid.j.user && kid.j.user.role === 'learner', kid.j.user);
const tut = await call('POST', '/tutor', { token: kid.j.token, ai: true, body: { context: 'x', messages: [{ role: 'user', content: 'What is a noun?' }] } });
check('under-13 learner is blocked from the cloud tutor', tut.s === 403, tut);
const tutA = await call('POST', '/tutor', { token: li.j.token, ai: true, body: { context: 'x', messages: [{ role: 'user', content: 'What is a noun?' }] } });
check('13+ learner can use the cloud tutor', tutA.s === 200, tutA);
check('under-13 cannot publish a public portfolio', (await call('PUT', '/portfolio', { token: kid.j.token, body: { on: true, portfolio: {} } })).s === 403);
check('under-13 can keep a private portfolio', (await call('PUT', '/portfolio', { token: kid.j.token, body: { on: false, portfolio: {} } })).s === 200);
check('under-13 cannot switch to a teacher account', (await call('PATCH', '/me', { token: kid.j.token, body: { role: 'teacher' } })).s === 403);
check('under-13 portfolio stays private', (await call('GET', '/portfolio/kid' + tag)).s === 404);

// 3. Groups, classes and staff permissions
const learner = await signup('stud');
const teacher = await signup('teach', { role: 'teacher' });
check('learner cannot create a class', (await call('POST', '/groups', { token: learner.j.token, body: { kind: 'class', name: 'Period 1' } })).s === 403);
check('learner cannot set up a school', (await call('POST', '/orgs', { token: learner.j.token, body: { name: 'School', kind: 'school' } })).s === 403);
const cls = await call('POST', '/groups', { token: teacher.j.token, body: { kind: 'class', name: 'Period 1' } });
check('teacher can create a class', cls.s === 200 && cls.j.code, cls.j);
check('non-member cannot read the class', (await call('GET', '/groups/' + cls.j.id, { token: learner.j.token })).s === 404);
check('wrong join code is refused', (await call('POST', '/groups/join', { token: learner.j.token, body: { code: 'ZZZZZZ' } })).s === 404);
check('learner joins with the code', (await call('POST', '/groups/join', { token: learner.j.token, body: { code: cls.j.code } })).s === 200);
await call('POST', '/groups/join', { token: li.j.token, body: { code: cls.j.code } });
const view = await call('GET', '/groups/' + cls.j.id, { token: learner.j.token });
const others = (view.j && view.j.members || []).filter(x => !x.me && x.role !== 'owner');
check('a student sees only themself and the teacher in a class', view.s === 200 && others.length === 0, view.j && view.j.members);
const tview = await call('GET', '/groups/' + cls.j.id, { token: teacher.j.token });
check('the teacher sees every student', tview.s === 200 && tview.j.members.length === 3, tview.j && tview.j.members);
check('signed-out request is refused', (await call('GET', '/groups')).s === 401);

// 4. Deletion
await DB.prepare('INSERT INTO certs (id, user_id, course, title, name, issued, lessons, hours) VALUES (?, ?, ?, ?, ?, ?, ?, ?)').bind('abcdef0123', kid.j.user.id, 'music', 'Music', 'Kid', '2026-12-09', 24, 10).run();
check('completion record link works before deletion', (await call('GET', '/certs/abcdef0123')).s === 200);
const del = await call('DELETE', '/me', { token: kid.j.token });
check('account deletion works', del.s === 200, del);
check('deleted account cannot sign in', (await call('POST', '/login', { body: { handle: 'kid' + tag, password: 'longpassword1' } })).s === 401);
const rl = await call('GET', '/certs/abcdef0123');
check('completion record link is gone after deletion', rl.s === 404 && /No completion record/.test(rl.j.error || rl.j.message || JSON.stringify(rl.j)), rl);
const left = await DB.prepare('SELECT (SELECT COUNT(*) FROM recovery WHERE user_id = ?1) + (SELECT COUNT(*) FROM user_flags WHERE user_id = ?1) + (SELECT COUNT(*) FROM sessions WHERE user_id = ?1) AS n').bind(kid.j.user.id).first();
check('recovery codes, flags and sessions are deleted too', left.n === 0, left);
const tdel = await call('DELETE', '/me', { token: teacher.j.token });
check('deleting a teacher removes their class', tdel.s === 200 && (await DB.prepare('SELECT COUNT(*) AS n FROM groups WHERE id = ?').bind(cls.j.id).first()).n === 0);

await proxy.dispose();
console.log(`\n${n - fails}/${n} account checks passed`);
process.exit(fails ? 1 : 0);
