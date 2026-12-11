// Study groups in the browser, against the real API running in this process on a local D1 database:
// create a group, share a note, a flashcard deck and a question set, study the deck (with Previous),
// take the challenge in the practice flow and see the scoreboard, plan a session (calendar file, My schedule,
// Home), the post filter, a second member joining and reporting, the leader's review, under-13 accounts,
// phone width, no console errors, and axe on each tab if AXE is set.
// Serve learn/ first (node tools/learning-hq/tests/serve-learn.mjs), then from the repository root:
//   WRANGLER=/path/to/node_modules/wrangler node tools/learning-hq/tests/run23-groups.mjs
import { copyFileSync, mkdtempSync, writeFileSync, readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
const { getPlatformProxy } = require(process.env.WRANGLER || 'wrangler');
const dir = mkdtempSync(join(tmpdir(), 'mclearn-sg-'));
writeFileSync(join(dir, 'wrangler.toml'), 'name = "t"\ncompatibility_date = "2026-12-01"\n[[d1_databases]]\nbinding = "DB"\ndatabase_name = "t"\ndatabase_id = "00000000-0000-0000-0000-000000000000"\n');
copyFileSync(new URL('../../../functions/api/[[path]].js', import.meta.url), join(dir, 'api.mjs'));
const { onRequest } = await import(join(dir, 'api.mjs'));
const proxy = await getPlatformProxy({ configPath: join(dir, 'wrangler.toml'), persist: { path: join(dir, 'state') } });
const DB = proxy.env.DB;
async function api(method, path, token, body){
  const r = await onRequest({ request: new Request('https://x/api' + path, { method, headers: { 'content-type': 'application/json', ...(token ? { authorization: 'Bearer ' + token } : {}) }, body: body ? JSON.stringify(body) : undefined }), env: { DB }, params: { path: path.slice(1).split('/') } });
  return { s: r.status, j: await r.json().catch(() => null) };
}
const tag = Date.now().toString(36).slice(-5);
const signup = async (h, extra = {}) => (await api('POST', '/signup', null, { handle: h + tag, name: h[0].toUpperCase() + h.slice(1), password: 'longpassword1', agree: true, ...extra })).j;
const A = await signup('leader'), B = await signup('buddy'), K = await signup('kid', { age: 'under13' });

const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
const U = 'http://127.0.0.1:8765/index.html', errs = [], fails = []; let n = 0;
const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 400)); } else console.log('ok  ', name); };
async function open(who, hash = '#groups', width = 1280){
  const ctx = await b.newContext({ viewport: { width, height: 900 }, acceptDownloads: true });
  await ctx.route('**/api/**', async route => { const rq = route.request(), u = new URL(rq.url()), path = u.pathname.replace(/^\/api/, '');
    const r = await onRequest({ request: new Request('https://x' + u.pathname, { method: rq.method(), headers: rq.headers(), body: ['GET', 'HEAD'].includes(rq.method()) ? undefined : rq.postData() }), env: { DB }, params: { path: path.slice(1).split('/') } });
    await route.fulfill({ status: r.status, headers: { 'content-type': 'application/json' }, body: await r.text() }); });
  await ctx.addInitScript(([cl, st]) => { if (!sessionStorage.getItem('init')) { sessionStorage.setItem('init', '1'); localStorage.clear(); localStorage.setItem('mclearn_cloud_v1', JSON.stringify(cl)); localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify(st)); } },
    [{ token: who.token, user: who.user, base: 0 }, { name: who.user.name, tourDone: true, enroll: { skipped: true }, aim: 'teach', activity: [{ date: new Date().toISOString(), message: 'Opened the app' }] }]);
  const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(e.message));
  p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|404/.test(m.text())) errs.push('console ' + m.text()); });
  await p.goto(U + hash); await p.waitForTimeout(1200);
  return { p, ctx };
}
const main = p => p.evaluate(() => document.querySelector('main').innerText);
const go = async (p, h) => { await p.evaluate(x => { location.hash = x; }, h); await p.waitForTimeout(700); };
const toastText = p => p.evaluate(() => [...document.querySelectorAll('.toast')].map(t => t.textContent).join(' | '));
const axe = async (p, name) => { if (!process.env.AXE) return; await p.addScriptTag({ content: readFileSync(process.env.AXE, 'utf8') });
  const v = await p.evaluate(async () => (await axe.run(document.querySelector('main'), { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa'] })).violations.map(x => x.id + ':' + x.nodes.length));
  ok('axe clean: ' + name, !v.length, v);
  if (v.length && process.env.AXEDEBUG) console.log(await p.evaluate(async () => (await axe.run(document.querySelector('main'), { runOnly: ['wcag2aa'] })).violations.flatMap(x => x.nodes.map(n => n.html.slice(0, 160) + ' :: ' + n.failureSummary.slice(0, 200))))); };

// 1. Leader starts a group
let { p } = await open(A);
let t = await main(p);
ok('groups page explains what study groups do', /What you can do in a study group/.test(t) && /Challenge/.test(t), t.slice(0, 500));
await axe(p, 'groups list');
await p.fill('#gn', 'Praxis buddies'); await p.click('form[data-form=gNew] button'); await p.waitForTimeout(1200);
t = await main(p);
const gid = (await p.evaluate(() => location.hash)).split('/')[1];
ok('new group opens with tabs', /Praxis buddies/.test(t) && (await p.$$('.gtabs a')).length === 6, t.slice(0, 300));
ok('new group shows the getting-started steps', /Get your group going/.test(t));
ok('team goal: leader can set it', /Set the team goal/.test(t));
await p.click('summary:has-text("team goal")'); await p.fill('#sgl', '12'); await p.fill('#sgq', '150'); await p.click('form[data-form=sgGoal] button'); await p.waitForTimeout(900);
ok('team goal saved and shown', /of 12 lessons/.test(await main(p)) && /of 150 practice questions/.test(await main(p)));
await axe(p, 'overview');

// 2. Library: note, deck, question set
await p.click('.sgstart a[data-f=note]'); await p.waitForTimeout(700);
ok('Share opens the note form on the Library tab', /#group\/\w+\/library/.test(await p.evaluate(() => location.hash)) && !!(await p.$('form[data-k=note]')));
await p.fill('#sgt', 'Phonics cheat sheet'); await p.fill('#sgx', 'Phonemic awareness is about sounds only, no letters.'); await p.click('form[data-k=note] button:not([type=button])'); await p.waitForTimeout(1000);
t = await main(p);
ok('note is in the library', /Phonics cheat sheet/.test(t) && /Note/.test(t), t.slice(0, 600));
await p.click('button[data-f=note]'); await p.fill('#sgt', 'Call me'); await p.fill('#sgx', 'my number is 601-555-1234 text me');
await p.click('form[data-k=note] button:not([type=button])'); await p.waitForTimeout(800);
ok('personal info is refused with a clear message', /phone number/i.test(await toastText(p)), await toastText(p));
await p.click('form[data-k=note] button[type=button]'); await p.waitForTimeout(300);
await p.click('button[data-f=deck]'); await p.waitForTimeout(300);
await p.fill('#sgt', 'Unit 1 terms'); await p.fill('#sgx', 'Phoneme = smallest unit of sound\nMorpheme = smallest unit of meaning\nGrapheme = a letter or letters for one sound');
await axe(p, 'deck form');
await p.click('form[data-k=deck] button:not([type=button])'); await p.waitForTimeout(1000);
ok('deck is in the library', /Unit 1 terms/.test(await main(p)));
await p.click('button[data-f=set]'); await p.waitForTimeout(300);
const course = await p.$eval('#sgc', s => s.value);
await p.selectOption('#sgn', '5'); await p.fill('#sgt', 'Friday challenge');
await p.click('form[data-k=set] button:not([type=button])'); await p.waitForTimeout(2500);
t = await main(p);
ok('question set is in the library', /Friday challenge/.test(t) && /Question set/.test(t), { course, t: t.slice(0, 600), toast: await toastText(p) });
await p.click('button.chip[data-f=deck]'); await p.waitForTimeout(300);
ok('library filter shows only flashcards', /Unit 1 terms/.test(await main(p)) && !/Phonics cheat sheet/.test(await main(p)));
await axe(p, 'library');

// 3. Study the deck, with Previous
await p.click('a:has-text("Unit 1 terms")'); await p.waitForTimeout(1000);
ok('deck opens on card 1', /Card 1 of 3/.test(await main(p)));
await p.click('#sgflip'); await p.waitForTimeout(200);
ok('turning shows the back', /smallest unit of sound/.test(await main(p)));
await p.click('#sgknow'); await p.waitForTimeout(200);
ok('marking moves to card 2', /Card 2 of 3/.test(await main(p)));
await p.keyboard.press('p'); await p.waitForTimeout(200);
ok('P goes back to card 1 with the answer showing and the mark kept', /Card 1 of 3/.test(await main(p)) && /Marked: I knew it/.test(await main(p)));
await p.waitForTimeout(800); await axe(p, 'deck study');
for (let k = 0; k < 3; k++) { if (await p.$('#sgflip')) await p.click('#sgflip'); await p.click('button[data-d=learn]'); await p.waitForTimeout(150); }
ok('deck finish shows what to keep practicing', /Deck finished/.test(await main(p)) && /Still learning/.test(await main(p)), (await main(p)).slice(0, 400));

// 4. Take the challenge in the practice flow
await go(p, `group/${gid}/challenges`);
ok('challenges tab lists it under To do', /To do \(1\)/.test(await main(p)) && /Friday challenge/.test(await main(p)));
await p.click('a:has-text("Friday challenge")'); await p.waitForTimeout(1000);
await p.click('button[data-act=sgTake]'); await p.waitForTimeout(2500);
ok('challenge opens in the practice flow', /#practice-/.test(await p.evaluate(() => location.hash)) && /Question 1 of 5/.test(await main(p)) && /Group challenge: Friday challenge/.test(await main(p)), (await main(p)).slice(0, 300));
for (let k = 0; k < 5; k++) {
  if (await p.$('.spr input, input.spr')) { await p.fill('.spr input, input.spr', '1'); await p.click('[data-act=sprCheck]'); }
  else await p.click('.opts .opt >> nth=0');
  await p.waitForTimeout(250);
  if (k === 1) { await p.keyboard.press('p'); await p.waitForTimeout(250); ok('Previous works inside a challenge', /Question 1 of 5|Looking back|Revisando/.test(await main(p))); await p.keyboard.press('n'); await p.waitForTimeout(250); }
  await p.click('#nextq'); await p.waitForTimeout(300);
}
await p.waitForTimeout(1200);
t = await main(p);
ok('results say the score went on the scoreboard', /Practice set complete/.test(t) && /group scoreboard/.test(t), t.slice(0, 500));
const score = +(await p.$eval('.qbox .score', e => e.textContent)).split('/')[0];
await p.click('#sgback a'); await p.waitForTimeout(1200);
t = await main(p);
ok('scoreboard shows my first try', new RegExp(`Your first try: ${score}/5`).test(t) && /Scoreboard/.test(t), t.slice(0, 600));
await axe(p, 'scoreboard');
await go(p, 'achievements'); t = await main(p);
ok('Challenger and Generous badges earned', /Challenger\s*Finish a group challenge.\s*Earned/.test(t) && /Generous\s*Share a note, deck or question set with a study group.\s*Earned/.test(t), t.slice(-900));

// 5. Sessions
await go(p, `group/${gid}/sessions`);
await p.fill('#sst', 'Unit 3 review'); await p.fill('#ssp', 'https://evil.example.com/meet');
await p.click('form[data-form=sgSes] button'); await p.waitForTimeout(800);
ok('non-meeting links are refused', /Google Meet, Zoom/.test(await toastText(p)), await toastText(p));
await p.fill('#ssp', 'https://meet.google.com/abc-defg-hij'); await p.click('form[data-form=sgSes] button'); await p.waitForTimeout(1200);
t = await main(p);
ok('session listed with RSVP and video call', /Unit 3 review/.test(t) && /1 going/.test(t) && /Join the video call/.test(t) && /I'm going/.test(t), t.slice(0, 600));
const [dlf] = await Promise.all([p.waitForEvent('download'), p.click('button[data-act=sgIcs]')]);
const ics = readFileSync(await dlf.path(), 'utf8');
ok('calendar file is a valid event', /BEGIN:VEVENT/.test(ics) && /SUMMARY:Unit 3 review \(Praxis buddies\)/.test(ics) && /LOCATION:https:\/\/meet.google.com/.test(ics), ics);
await axe(p, 'sessions');
await go(p, 'schedule'); await p.waitForTimeout(800);
ok('My schedule lists group sessions', /Group study sessions/.test(await main(p)) && /Unit 3 review/.test(await main(p)), (await main(p)).slice(-500));

// 6. Wall and filter
await go(p, `group/${gid}/wall`);
await p.fill('#gp', 'this is shit'); await p.click('form[data-form=gPost] button'); await p.waitForTimeout(700);
ok('profanity is refused kindly', /kind and clean/.test(await toastText(p)));
await p.fill('#gp', 'Great job on the challenge everyone!'); await p.click('form[data-form=gPost] button'); await p.waitForTimeout(900);
ok('wall post shows, with group rules', /Great job on the challenge/.test(await main(p)) && /Group rules/.test(await main(p)));
await axe(p, 'wall');
const code = (await api('GET', '/groups/' + gid, A.token)).j.group.code;

// 7. A second member joins by link and reports
let { p: q } = await open(B, '#join/' + code);
await q.waitForTimeout(1500);
t = await main(q);
ok('invite link joins the group', /Praxis buddies/.test(t) && /Overview/.test(t), t.slice(0, 300));
await go(q, `group/${gid}/library`);
ok('member sees the shared library', /Phonics cheat sheet/.test(await main(q)) && /Friday challenge/.test(await main(q)));
await go(q, `group/${gid}/sessions`); await q.click('button[data-act=sgRsvp]'); await q.waitForTimeout(900);
ok('member RSVPs', /2 going/.test(await main(q)) && /✓ I'm going/.test(await main(q)));
await go(q, `group/${gid}/wall`);
await q.click('button[data-act=sgReport]'); await q.waitForTimeout(300);
ok('report dialog offers reasons', !!(await q.$('.modal input[value=unkind]')) && /hidden for you right away/.test(await q.evaluate(() => document.querySelector('.modal').innerText)));
await axe(q, 'report dialog');
await q.check('.modal input[value=spam]'); await q.click('.modal [data-y]'); await q.waitForTimeout(1200);
ok('reported post disappears for the reporter', !/Great job on the challenge/.test(await main(q)));
ok('member has no Members-and-safety review tab', !/Needs review/.test(await main(q)));
await go(q, 'home'); await q.waitForTimeout(1200);
ok('Home shows the next group session', /Next group session/.test(await main(q)) && /Unit 3 review/.test(await main(q)), (await main(q)).slice(0, 800));

// 8. Leader reviews it
await go(p, `group/${gid}/members`); await p.click('button[data-act=gRefresh]'); await p.waitForTimeout(1200);
t = await main(p);
ok('leader sees the report with its reason', /Needs review \(1\)/.test(t) && /Spam or off-topic/.test(t) && /Great job on the challenge/.test(t), t.slice(0, 600));
ok('the tab shows a count', (await p.$eval('.gtabs .gcount', e => e.textContent)) === '1');
await axe(p, 'members and review');
await p.click('button[data-a=restore]'); await p.waitForTimeout(1200);
ok('restore clears it', /Needs review \(0\)/.test(await main(p)));
await go(q, `group/${gid}/wall`); await q.click('button[data-act=gRefresh]'); await q.waitForTimeout(1000);
ok('restored post is back for the member', /Great job on the challenge/.test(await main(q)));

// 9. Phone width
let { p: ph } = await open(A, `#group/${gid}/sessions`, 390);
await ph.waitForTimeout(1200);
ok('no sideways scrolling on a phone (sessions)', !(await ph.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)));
await go(ph, `group/${gid}/overview`);
ok('no sideways scrolling on a phone (overview)', !(await ph.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)));

// 10. Under 13
let { p: kp } = await open(K);
t = await main(kp);
ok('under-13 sees why study groups are off', /Study groups are for learners 13 and older/.test(t) && !(await kp.$('form[data-form=gNew]')) && !/What you can do in a study group/.test(t), t.slice(0, 600));
ok('under-13 can still join a class with a code', !!(await kp.$('form[data-form=gJoin]')));
await go(kp, 'join/' + code); await kp.waitForTimeout(1200);
ok('under-13 invite link to a study group is refused kindly', /13 and older/.test(await main(kp)), (await main(kp)).slice(0, 300));
await axe(kp, 'under-13 groups');

ok('no console errors', !errs.length, errs);
await b.close(); await proxy.dispose();
console.log(`\n${n - fails.length}/${n} study group browser checks passed`);
process.exit(fails.length ? 1 : 0);
