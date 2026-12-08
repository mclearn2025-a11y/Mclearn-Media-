/* ===================== Optional accounts and cloud sync =====================
   The app never needs an account: everything works offline on the device. Signing in (free) adds:
   progress synced across devices, study groups, classes, verifiable certificates and a public portfolio.
   Server: functions/api/[[path]].js on Cloudflare Pages Functions + D1 (free tier).
   The sign-in token is kept apart from the learning data (key CLOUD_KEY), so backups never contain it. */
I.account = '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4.5-6 8-6s7 2 8 6"/><path d="M18 3l3 3-3 3"/>';
NAV.push(['account', 'Account and sync']);
const CLOUD_KEY = 'mclearn_cloud_v1';
const CL = (() => { try { return {token:null, user:null, base:0, dirty:false, last:null, ...JSON.parse(localStorage.getItem(CLOUD_KEY) || '{}')}; } catch (e) { return {token:null, user:null, base:0, dirty:false, last:null}; } })();
CL.busy = false; CL.err = ''; CL.avail = null;
const clSave = () => { try { const {busy, err, avail, ...k} = CL; localStorage.setItem(CLOUD_KEY, JSON.stringify(k)); } catch (e) {} };
const signedIn = () => !!(CL.token && CL.user);
apiStatus().then(s => { CL.avail = s.cloud; if (location.hash === '#account') redraw(); });

async function api(path, o){
  o = o || {}; if (!navigator.onLine) { const e = new Error('You are offline. Your progress is safe on this device and will sync when you are back online.'); e.status = 0; throw e; }
  let r; try { r = await fetch(API + path, {method:o.method || 'GET', cache:'no-store', headers:{'content-type':'application/json', ...(CL.token ? {authorization:'Bearer ' + CL.token} : {})}, body:o.body ? JSON.stringify(o.body) : undefined}); }
  catch (e) { const x = new Error('The McLearn server could not be reached. Your progress is safe on this device.'); x.status = 0; throw x; }
  const j = await r.json().catch(() => ({}));
  if (r.status === 401 && CL.token && !/^(login|signup)$/.test(path)) { Object.assign(CL, {token:null, user:null}); clSave(); toast('Please sign in again to keep syncing.'); }
  if (!r.ok && r.status !== 409) { const e = new Error(j.error || (r.status === 404 || r.status === 405 ? 'Cloud accounts are not available on this copy of the app.' : 'The server could not finish that. Try again.')); e.status = r.status; throw e; }
  j._status = r.status; return j;
}

/* ---------- What the server needs to show groups, classes and certificates ---------- */
function cloudSummary(){
  const wk = Date.now() - 7 * 864e5, cs = {};
  courses.forEach(c => { const p = prog(c.id); if (!p.started && !p.completed.length) return;
    const ex = S.examHistory.filter(h => h.course === c.id && !h.half).map(h => pct(h.score, h.total));
    cs[c.id] = {title:c.title, done:p.completed.length, total:nLessons(c), list:p.completed.slice(0, 200), best:bestScore(c.id), exam:ex.length ? Math.max(...ex) : null,
      sets:S.practiceHistory.filter(h => h.course === c.id).length, hours:Math.round((c.full ? c.readMin : nLessons(c) * 20) / 6) / 10}; });
  const recentL = Object.values(S.lessonDates).filter(d => +new Date(d) > wk).length, recentQ = S.practiceHistory.filter(h => +new Date(h.date) > wk).reduce((n, h) => n + h.total, 0);
  return {courses:cs, lessons:S.completedLessons.length, questions:S.questionAttempts, accuracy:S.questionAttempts ? accuracy() : null, minutes:Math.round(totalMin()), streak:streak(),
    week:{lessons:recentL, questions:recentQ, days:new Set(S.activity.filter(a => +new Date(a.date) > wk).map(a => localDay(a.date))).size},
    badges:typeof earnedBadges === 'function' ? earnedBadges().map(b => b.id) : [], lastActive:S.activity[0] ? S.activity[0].date : null};
}

/* ---------- Merge two saved states without losing work ---------- */
function mergeState(a, b){
  a = normalize(a); b = normalize(b); const o = {...b, ...a};
  const uni = (x, y, key) => { const m = new Map(); [...(y || []), ...(x || [])].forEach(v => m.set(key ? key(v) : JSON.stringify(v), v)); return [...m.values()]; };
  o.completedLessons = uni(a.completedLessons, b.completedLessons, v => v);
  o.progress = {...b.progress}; Object.entries(a.progress).forEach(([k, p]) => { const q = o.progress[k]; o.progress[k] = q ? {...q, ...p, started:p.started || q.started, completed:[...new Set([...(q.completed || []), ...(p.completed || [])])].sort((x, y) => x - y), startedAt:[p.startedAt, q.startedAt].filter(Boolean).sort()[0] || null} : p; });
  o.lessonDates = {...b.lessonDates}; Object.entries(a.lessonDates).forEach(([k, d]) => { if (!o.lessonDates[k] || d < o.lessonDates[k]) o.lessonDates[k] = d; });
  ['questionAttempts', 'correctAnswers', 'estimatedMinutes'].forEach(k => o[k] = Math.max(a[k], b[k]));
  o.activity = uni(a.activity, b.activity, v => v.date + v.message).sort((x, y) => y.date < x.date ? -1 : 1).slice(0, 300);
  o.practiceHistory = uni(a.practiceHistory, b.practiceHistory, v => v.date + v.course).sort((x, y) => y.date < x.date ? -1 : 1).slice(0, 200);
  o.examHistory = uni(a.examHistory, b.examHistory, v => (v.date || '') + v.course + v.score).sort((x, y) => (y.date || '') < (x.date || '') ? -1 : 1);
  ['goals', 'projects', 'notes', 'requests'].forEach(k => o[k] = uni(a[k], b[k], v => v.id || JSON.stringify(v)));
  o.lessonNotes = {...b.lessonNotes}; Object.entries(a.lessonNotes).forEach(([k, v]) => { if (!o.lessonNotes[k] || String(v).length >= String(o.lessonNotes[k]).length) o.lessonNotes[k] = v; });
  ['qLast', 'srs', 'errs', 'recall', 'diag', 'examDate', 'passScore', 'plan', 'tdChecked', 'courseVersion'].forEach(k => o[k] = {...b[k], ...a[k]});
  if (Array.isArray(a.badgesSeen) || Array.isArray(b.badgesSeen)) o.badgesSeen = [...new Set([...(a.badgesSeen || []), ...(b.badgesSeen || [])])];
  o.since = [a.since, b.since].filter(Boolean).sort()[0]; o.name = a.name || b.name;
  return normalize(o);
}
const realSave = save;
const applyState = d => { S = normalize(d); realSave(); applyTheme(); applyTextSize(); };

/* ---------- Sync ---------- */
let syncTimer = null;
save = function(){ realSave(); if (signedIn()) { CL.dirty = true; clSave(); clearTimeout(syncTimer); syncTimer = setTimeout(() => syncNow(false), 4000); } };
async function syncNow(manual){
  if (!signedIn() || CL.busy) return; if (!navigator.onLine) { if (manual) toast('You are offline. Sync will run when you reconnect.'); return; }
  CL.busy = true; CL.err = '';
  try {
    if (CL.dirty) {
      let r = await api('sync', {method:'PUT', body:{data:S, base:CL.base, summary:cloudSummary()}});
      if (r._status === 409) { const srv = await api('sync'); if (srv.data) applyState(mergeState(S, srv.data)); r = await api('sync', {method:'PUT', body:{data:S, base:srv.at, summary:cloudSummary()}}); if (r._status === 409) throw new Error('Another device is syncing at the same moment. Try again in a minute.'); if (srv.data) redraw(); }
      CL.base = r.at; CL.dirty = false;
      if (S.pfOn && typeof portfolioPayload === 'function') api('portfolio', {method:'PUT', body:{on:true, portfolio:portfolioPayload()}}).catch(() => {});
    } else {
      const srv = await api('sync');
      if (srv.at > CL.base && srv.data) { applyState(srv.data); CL.base = srv.at; redraw(); if (manual) toast('Updated with your latest progress from the cloud.'); }
      else if (!srv.at) { const r = await api('sync', {method:'PUT', body:{data:S, base:0, summary:cloudSummary()}}); if (r.at) CL.base = r.at; }
    }
    CL.last = new Date().toISOString(); if (manual) toast('Synced. Your progress is saved in your account.');
  } catch (e) { CL.err = e.message; if (manual) toast(e.message); }
  CL.busy = false; clSave(); if (location.hash === '#account') redraw();
}
async function afterSignIn(j, isNew){
  Object.assign(CL, {token:j.token, user:j.user, base:0, dirty:false}); clSave();
  try { const srv = await api('sync');
    if (srv.data) { const merged = S.activity.length ? mergeState(S, srv.data) : normalize(srv.data); applyState(merged); CL.base = srv.at; CL.dirty = !!S.activity.length; }
    else CL.dirty = true;
  } catch (e) { CL.dirty = true; }
  clSave(); await syncNow(false); if (!S.name && CL.user.name) { S.name = CL.user.name; realSave(); }
  log(isNew ? 'Created a McLearn account' : 'Signed in to McLearn'); redraw(); toast(isNew ? 'Account created. Your progress now syncs.' : 'Signed in. Your progress is synced.');
}
addEventListener('online', () => signedIn() && syncNow(false));
document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible' && signedIn()) syncNow(false); else if (document.visibilityState === 'hidden' && signedIn() && CL.dirty) syncNow(false); });
if (signedIn()) setTimeout(() => syncNow(false), 800);

/* ---------- Account page ---------- */
const AC = {tab:'in'};
V.account = () => {
  const off = CL.avail === false;
  if (!signedIn()) return `<h1 tabindex="-1">Account and sync</h1>
  <p class="muted reading">An account is free and optional. Everything in the app works without one, offline. With an account your progress syncs across your phone, tablet and computer, and you can join study groups and classes, earn certificates you can share and publish a portfolio.</p>
  ${off ? `<p class="note">${navigator.onLine ? 'Cloud accounts are not available on this copy of the app right now. Your progress keeps saving on this device.' : 'You are offline. Connect to sign in. Your progress keeps saving on this device.'}</p>` : ''}
  <section class="band" style="max-width:560px"><div class="row" role="tablist"><button class="btn ${AC.tab === 'in' ? '' : 'quiet'}" role="tab" aria-selected="${AC.tab === 'in'}" data-act="acTab" data-t="in">Sign in</button><button class="btn ${AC.tab === 'up' ? '' : 'quiet'}" role="tab" aria-selected="${AC.tab === 'up'}" data-act="acTab" data-t="up">Create a free account</button></div>
  ${AC.tab === 'in' ? `<form data-form="signin" class="form" style="margin-top:14px"><div><label for="ah">Username</label><input id="ah" name="handle" autocomplete="username" autocapitalize="none" spellcheck="false" required></div>
    <div><label for="ap1">Password</label><input id="ap1" name="password" type="password" autocomplete="current-password" required></div><div style="grid-column:1/-1"><button class="btn" ${CL.busy ? 'disabled' : ''}>Sign in</button></div></form>
    <p class="tiny muted">Forgot your password? Accounts have no email, so a teacher or McLearn cannot reset it. Make a new account and restore a backup file, or keep the password in your device's password manager.</p>`
  : `<form data-form="signup" class="form" style="margin-top:14px"><div><label for="nh">Username</label><input id="nh" name="handle" autocomplete="username" autocapitalize="none" spellcheck="false" pattern="[A-Za-z0-9_.\\-]{3,24}" maxlength="24" required><p class="tiny muted">3 to 24 letters, numbers, dots, dashes or underscores. Don't use your full name or email.</p></div>
    <div><label for="nn">Display name</label><input id="nn" name="name" maxlength="40" value="${esc(S.name)}" placeholder="First name or nickname"></div>
    <div><label for="np1">Password</label><input id="np1" name="password" type="password" minlength="8" autocomplete="new-password" required><p class="tiny muted">At least 8 characters.</p></div>
    <div><label for="nr">I am a</label><select id="nr" name="role">${opt('learner', 'learner', 'Learner')}${opt('teacher', 'learner', 'Teacher or group leader (can create classes)')}</select></div>
    <label class="check" style="grid-column:1/-1"><input type="checkbox" name="agree" required><span class="small">I am 13 or older, or my parent, guardian or teacher is setting this up with me with permission. I agree to the <a href="#terms">Terms of Use</a> and <a href="#privacy">Privacy notice</a>.</span></label>
    <div style="grid-column:1/-1"><button class="btn" ${CL.busy ? 'disabled' : ''}>Create my free account</button></div></form>`}
  ${CL.err ? `<p class="note small" role="alert">${esc(CL.err)}</p>` : ''}</section>
  <section class="band"><h2>What an account stores</h2><p class="small">Your username, display name, a scrambled (hashed) password and a copy of your learning data (progress, notes, projects and settings) so it can sync. No email, phone number, payment or advertising data. You can delete the account and everything in it at any time.</p></section>`;
  const u = CL.user;
  return `<h1 tabindex="-1">Account and sync</h1>
  <section class="band"><div class="sech"><div><h2>${esc(u.name)}</h2><p>@${esc(u.handle)} · ${u.role === 'teacher' ? 'Teacher account' : 'Learner account'}</p></div><button class="btn quiet" data-act="signOut">Sign out</button></div>
  <p class="small" role="status">${CL.busy ? 'Syncing…' : CL.err ? '<span class="note">' + esc(CL.err) + '</span>' : CL.last ? `Last synced ${esc(new Date(CL.last).toLocaleString())}.${CL.dirty ? ' Changes waiting to sync.' : ''}` : 'Not synced yet.'}</p>
  <div class="row"><button class="btn" data-act="syncNow" ${CL.busy ? 'disabled' : ''}>Sync now</button><a class="btn quiet" href="#groups">Study groups and classes</a><a class="btn quiet" href="#achievements">My badges and certificates</a></div></section>
  <section class="band"><h2>Profile</h2><form data-form="acName" class="row"><label class="sr" for="an">Display name</label><input id="an" name="name" maxlength="40" value="${esc(u.name)}" style="flex:2 1 200px"><button class="btn quiet">Save name</button></form>
  <p class="small" style="margin-top:12px">${u.role === 'teacher' ? 'Teacher accounts can create classes, assign lessons and see class progress.' : 'Are you a teacher or tutor? Switch to a teacher account to create classes.'} <button class="link ilink" data-act="acRole" data-r="${u.role === 'teacher' ? 'learner' : 'teacher'}">${u.role === 'teacher' ? 'Switch to a learner account' : 'Switch to a teacher account'}</button></p></section>
  <section class="band"><h2>Change password</h2><form data-form="acPw" class="form"><div><label for="op">Current password</label><input id="op" name="password" type="password" autocomplete="current-password" required></div><div><label for="npw">New password</label><input id="npw" name="newPassword" type="password" minlength="8" autocomplete="new-password" required></div><div style="align-self:end"><button class="btn quiet">Change password</button></div></form></section>
  <section class="band"><h2>Delete my account</h2><p class="muted small">Deletes your account, the cloud copy of your learning data, your certificates, your published portfolio and any groups or classes you lead. The progress saved on this device stays until you erase it in Settings.</p><button class="btn ghost" data-act="acDelete">Delete my account</button></section>`;
};
const formObj = f => Object.fromEntries(new FormData(f).entries());
document.addEventListener('submit', async e => { const f = e.target, d = f.dataset.form; if (!['signin', 'signup', 'acName', 'acPw'].includes(d)) return; e.preventDefault();
  const o = formObj(f); CL.err = '';
  try {
    if (d === 'signin' || d === 'signup') { CL.busy = true; redraw();
      const j = await api(d === 'signin' ? 'login' : 'signup', {method:'POST', body:d === 'signin' ? {handle:o.handle, password:o.password} : {handle:o.handle, name:o.name, password:o.password, role:o.role, agree:!!o.agree}});
      CL.busy = false; await afterSignIn(j, d === 'signup'); return; }
    if (d === 'acName') { const j = await api('me', {method:'PATCH', body:{name:o.name}}); CL.user = j.user; clSave(); toast('Name saved.'); }
    if (d === 'acPw') { await api('me', {method:'PATCH', body:{password:o.password, newPassword:o.newPassword}}); toast('Password changed.'); f.reset(); }
  } catch (x) { CL.err = x.message; toast(x.message); }
  CL.busy = false; redraw(); });
Object.assign(A, {
  acTab(b){ AC.tab = b.dataset.t; CL.err = ''; redraw(); },
  syncNow(){ CL.dirty = CL.dirty || !CL.base; syncNow(true); redraw(); },
  async signOut(){ if (CL.dirty) await syncNow(false); try { await api('logout', {method:'POST'}); } catch (e) {} Object.assign(CL, {token:null, user:null, base:0, dirty:false, last:null}); clSave(); toast('Signed out. Your progress stays on this device.'); redraw(); },
  async acRole(b){ try { const j = await api('me', {method:'PATCH', body:{role:b.dataset.r}}); CL.user = j.user; clSave(); redraw(); } catch (e) { toast(e.message); } },
  acDelete(){ ask('This permanently deletes your McLearn account, its cloud data, certificates, portfolio and the groups you lead. It cannot be undone.', async () => {
    try { await api('me', {method:'DELETE'}); Object.assign(CL, {token:null, user:null, base:0, dirty:false, last:null}); clSave(); toast('Your account was deleted.'); redraw(); } catch (e) { toast(e.message); } }, 'Delete my account'); }
});
/* Settings page: point to the account */
const _prefs = V.preferences;
V.preferences = () => _prefs().replace('<section class="band"><h2>Back up your progress</h2>', `<section class="band"><h2>Account and cloud sync</h2><p>${signedIn() ? `Signed in as <b>@${esc(CL.user.handle)}</b>. Your progress syncs across your devices.` : 'Optional and free: sign in to sync your progress across devices and join study groups and classes.'}</p><a class="btn quiet" href="#account">${signedIn() ? 'Manage account' : 'Sign in or create an account'}</a></section><section class="band"><h2>Back up your progress</h2>`)
  .replace('Everything runs in your browser; nothing is sent to a server.', 'Everything runs in your browser. Nothing is sent to a server unless you sign in to an account or turn on the cloud tutor.');
