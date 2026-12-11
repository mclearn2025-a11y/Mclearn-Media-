// End-to-end checks for study groups (shared library, challenges, sessions, team goal, moderation, under-13 rules),
// run against a real local D1 database. Needs wrangler (npm i wrangler). Run from the repository root:
//   WRANGLER=/path/to/node_modules/wrangler node tools/learning-hq/tests/api-groups.mjs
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

const A = (await signup('lead')).j, B = (await signup('mate')).j, C = (await signup('pal')).j, K = (await signup('kid', { age: 'under13' })).j, T = (await signup('teach', { role: 'teacher' })).j;
const g = (await call('POST', '/groups', { token: A.token, body: { name: 'Praxis buddies' } })).j;
check('leader creates a study group', g && g.id && g.code, g);
await call('POST', '/groups/join', { token: B.token, body: { code: g.code } });
await call('POST', '/groups/join', { token: C.token, body: { code: g.code } });
const G = '/groups/' + g.id;

// Under-13
check('under-13 cannot create a study group', (await call('POST', '/groups', { token: K.token, body: { name: 'Kids' } })).s === 403);
check('under-13 cannot join a study group', (await call('POST', '/groups/join', { token: K.token, body: { code: g.code } })).s === 403);
await DB.prepare('INSERT INTO members (group_id, user_id, role, joined) VALUES (?, ?, ?, ?)').bind(g.id, K.user.id, 'member', Date.now()).run();
check('under-13 already inside a study group cannot read it', (await call('GET', G, { token: K.token })).s === 403);
check('under-13 can still leave it', (await call('POST', G + '/leave', { token: K.token })).s === 200);
const cls = (await call('POST', '/groups', { token: T.token, body: { kind: 'class', name: 'Period 2' } })).j;
check('under-13 can join a teacher class', (await call('POST', '/groups/join', { token: K.token, body: { code: cls.code } })).s === 200);

// Moderation filter
const bad = async (text, why) => { const r = await call('POST', G + '/posts', { token: B.token, body: { text } }); check('filter blocks ' + why, r.s === 400 && r.j.error, r.j); };
await bad('text me at 601-555-1234', 'a phone number');
await bad('email me: someone@example.com', 'an email');
await bad('add me on snap my handle is cool', 'moving to other apps');
await bad('check out www.example.com for answers', 'outside links');
await bad('this is shit', 'profanity');
await bad('I want to kill myself', 'self-harm (with a 988 message)');
check('self-harm reply points to help', /988/.test((await call('POST', G + '/posts', { token: B.token, body: { text: 'i want to die' } })).j.error || ''));
check('a normal post goes through', (await call('POST', G + '/posts', { token: B.token, body: { text: 'Who wants to review unit 3 tonight?' } })).s === 200);
check('group names are filtered too', (await call('POST', '/groups', { token: B.token, body: { name: 'shit club' } })).s === 400);

// Library
const note = await call('POST', G + '/shares', { token: B.token, body: { kind: 'note', title: 'Phonics cheat sheet', course: 'praxis5205', text: 'Phonemic awareness is about sounds only, no print.' } });
check('member shares a note', note.s === 200 && note.j.id, note.j);
const deck = await call('POST', G + '/shares', { token: C.token, body: { kind: 'deck', title: 'Unit 1 terms', cards: [{ f: 'Phoneme', b: 'Smallest unit of sound' }, { f: 'Morpheme', b: 'Smallest unit of meaning' }] } });
check('member shares a flashcard deck', deck.s === 200, deck.j);
check('a deck needs 2 cards', (await call('POST', G + '/shares', { token: C.token, body: { kind: 'deck', title: 'x', cards: [{ f: 'a', b: 'b' }] } })).s === 400);
check('notes are filtered', (await call('POST', G + '/shares', { token: C.token, body: { kind: 'note', title: 'Call me', text: 'my number is 601 555 1234 ok' } })).s === 400);
const set = await call('POST', G + '/shares', { token: A.token, body: { kind: 'set', title: 'Friday challenge', course: 'praxis5205', items: [0, 1, 2, 3, 4], sigs: ['a', 'b', 'c', 'd', 'e'], due: '2027-01-15' } });
check('leader shares a question set challenge', set.s === 200, set.j);
check('a set needs 3 questions', (await call('POST', G + '/shares', { token: A.token, body: { kind: 'set', title: 'x', course: 'act', items: [1] } })).s === 400);
check('score is saved', (await call('POST', G + '/shares/' + set.j.id + '/score', { token: B.token, body: { score: 4, total: 5 } })).j.first === true);
check('only the first try counts', (await call('POST', G + '/shares/' + set.j.id + '/score', { token: B.token, body: { score: 5, total: 5 } })).j.first === false);
check('impossible score refused', (await call('POST', G + '/shares/' + set.j.id + '/score', { token: C.token, body: { score: 9, total: 5 } })).s === 400);
await call('POST', G + '/shares/' + set.j.id + '/score', { token: C.token, body: { score: 5, total: 5 } });
const one = await call('GET', G + '/shares/' + set.j.id, { token: B.token });
check('set opens with its questions and a scoreboard', one.j.share.data.items.length === 5 && one.j.scores.length === 2 && one.j.scores[0].score === 5 && one.j.scores[1].score === 4, one.j);
check('someone else cannot delete my note', (await call('DELETE', G + '/shares/' + note.j.id, { token: C.token })).s === 403);

// Sessions and goal
const when = Date.now() + 2 * 864e5;
check('bad video link refused', (await call('POST', G + '/sessions', { token: B.token, body: { title: 'Unit 3 review', starts: when, mins: 45, place: 'https://evil.example.com/x' } })).s === 400);
const ses = await call('POST', G + '/sessions', { token: B.token, body: { title: 'Unit 3 review', starts: when, mins: 45, place: 'https://meet.google.com/abc-defg-hij' } });
check('member plans a session with a Meet link', ses.s === 200, ses.j);
check('past sessions refused', (await call('POST', G + '/sessions', { token: B.token, body: { title: 'Old', starts: Date.now() - 5 * 864e5 } })).s === 400);
check('RSVP works', (await call('POST', G + '/sessions/' + ses.j.id + '/rsvp', { token: C.token, body: { going: true } })).s === 200);
check('member cannot set the team goal', (await call('POST', G + '/goal', { token: B.token, body: { lessons: 10 } })).s === 403);
check('leader sets the team goal', (await call('POST', G + '/goal', { token: A.token, body: { lessons: 12, questions: 200 } })).s === 200);
let view = (await call('GET', G, { token: C.token })).j;
check('group view carries library, sessions and goal', view.shares.length === 3 && view.sessions.length === 1 && view.sessions[0].going === 2 && view.sessions[0].rsvp === 1 && view.goal.lessons === 12, { s: view.shares.length, ses: view.sessions, goal: view.goal });
check('my challenge score shows in the list', view.shares.find(x => x.id === set.j.id).myScore === 5);
const up = (await call('GET', '/groups/upcoming', { token: C.token })).j;
check('upcoming sessions across my groups', up.sessions.length === 1 && up.sessions[0].gname === 'Praxis buddies', up);

// Reports
const post = view.posts[0];
check('cannot report your own post', (await call('POST', G + '/report', { token: B.token, body: { kind: 'post', id: post.id, reason: 'spam' } })).s === 400);
const r1 = await call('POST', G + '/report', { token: C.token, body: { kind: 'post', id: post.id, reason: 'spam' } });
check('one spam report hides it only for the reporter', r1.j.hidden === false && (await call('GET', G, { token: C.token })).j.posts.length === 0 && (await call('GET', G, { token: B.token })).j.posts.length === 1);
const lv = (await call('GET', G, { token: A.token })).j;
check('the leader sees it in review', lv.review.length === 1 && lv.review[0].id === post.id && lv.review[0].reasons[0] === 'Spam or off-topic', lv.review);
check('a member cannot moderate', (await call('POST', G + '/mod', { token: B.token, body: { kind: 'post', id: post.id, action: 'delete' } })).s === 403);
check('leader restores it', (await call('POST', G + '/mod', { token: A.token, body: { kind: 'post', id: post.id, action: 'restore' } })).j.done === 'restored');
check('restored post is back for everyone', (await call('GET', G, { token: C.token })).j.posts.length === 1);
const r2 = await call('POST', G + '/report', { token: C.token, body: { kind: 'share', id: deck.j.id === undefined ? note.j.id : note.j.id, reason: 'personal' } });
check('a personal-info report hides it for everyone at once', r2.j.hidden === true && !(await call('GET', G, { token: A.token })).j.shares.some(x => x.id === note.j.id));
check('staff queue refuses learners', (await call('GET', '/mod/reports', { token: B.token })).s === 403);
await DB.prepare("UPDATE users SET role = 'owner' WHERE id = ?").bind(T.user.id).run();
const q = (await call('GET', '/mod/reports', { token: T.token })).j;
check('staff see every open report', q.items.some(x => x.id === note.j.id && x.groupName === 'Praxis buddies'), q);
check('staff remove the author and the item', (await call('POST', '/mod/reports', { token: T.token, body: { kind: 'share', id: note.j.id, action: 'remove' } })).j.done === 'removed');
check('removed author is out of the group', (await call('GET', G, { token: B.token })).s === 404);

// Class rules
const CG = '/groups/' + cls.id;
check('students cannot share to a class library', (await call('POST', CG + '/shares', { token: K.token, body: { kind: 'note', title: 'Hi', text: 'some text here for class' } })).s === 403);
const cset = await call('POST', CG + '/shares', { token: T.token, body: { kind: 'set', title: 'Quiz', course: 'act', items: [1, 2, 3] } });
check('teacher shares a set to the class', cset.s === 200);
await call('POST', CG + '/shares/' + cset.j.id + '/score', { token: K.token, body: { score: 2, total: 3 } });
const ks = (await call('GET', CG + '/shares/' + cset.j.id, { token: K.token })).j;
check('in a class a student sees only their own score', ks.board === false && ks.scores.length === 1);

// Cleanup
const dl = await call('DELETE', G, { token: A.token });
const left = await DB.prepare('SELECT (SELECT COUNT(*) FROM shares WHERE group_id = ?1) + (SELECT COUNT(*) FROM gsessions WHERE group_id = ?1) + (SELECT COUNT(*) FROM reports WHERE group_id = ?1) + (SELECT COUNT(*) FROM gsettings WHERE group_id = ?1) AS n').bind(g.id).first();
check('deleting the group removes its library, sessions, reports and goal', dl.s === 200 && left.n === 0, left);
const dc = await call('DELETE', '/me', { token: C.token });
const cl = await DB.prepare('SELECT (SELECT COUNT(*) FROM shares WHERE user_id = ?1) + (SELECT COUNT(*) FROM share_scores WHERE user_id = ?1) + (SELECT COUNT(*) FROM rsvps WHERE user_id = ?1) + (SELECT COUNT(*) FROM reports WHERE user_id = ?1) AS n').bind(C.user.id).first();
check('deleting an account removes its shares, scores, RSVPs and reports', dc.s === 200 && cl.n === 0, cl);

await proxy.dispose();
console.log(`\n${n - fails}/${n} study group checks passed`);
process.exit(fails ? 1 : 0);
