/* ===================== Streaks, badges, study groups and classes =====================
   Badges and streaks are computed from the learner's own saved data, so they work offline.
   Study groups and classes need a free account (cloud.js). A study group shares only weekly effort
   (lessons, questions, days active, streak, badges). In a class, the teacher also sees course progress. */
I.achievements = '<circle cx="12" cy="9" r="6"/><path d="M9 14l-2 8 5-3 5 3-2-8"/>';
I.groups = '<circle cx="8" cy="9" r="3"/><circle cx="16" cy="9" r="3"/><path d="M2 20c.8-3 3.2-5 6-5s5.2 2 6 5M14 15.3c.6-.2 1.3-.3 2-.3 2.8 0 5.2 2 6 5"/>';
NAV.push(['achievements', 'Streaks and badges'], ['groups', 'Groups and classes']);

/* ---------- Streaks ---------- */
const activeDays = () => new Set([...S.activity.map(a => localDay(a.date)), ...(S.reviewDays || []), ...(S.shieldDays || [])]);
function bestStreak(){ const ds = [...activeDays()].sort(); let best = 0, run = 0, prev = null;
  ds.forEach(d => { const t = +new Date(d + 'T12:00'); run = prev !== null && Math.round((t - prev) / 864e5) === 1 ? run + 1 : 1; prev = t; best = Math.max(best, run); }); return best; }
const todayCount = () => S.activity.filter(a => localDay(a.date) === localDay()).length;
const dailyGoal = () => [3, 5, 10].includes(+S.dailyGoal) ? +S.dailyGoal : 3;

/* ---------- Badges: [id, name, how to earn, test] ---------- */
const nRecall = () => Object.values(S.recall || {}).filter(r => r && r.checked).length;
const fullExams = () => S.examHistory.filter(h => !h.half && !h.sub);
const BADGES = [
  ['first-step', 'First step', 'Complete your first lesson.', () => S.completedLessons.length >= 1],
  ['lessons-10', 'Ten down', 'Complete 10 lessons.', () => S.completedLessons.length >= 10],
  ['lessons-50', 'Deep diver', 'Complete 50 lessons.', () => S.completedLessons.length >= 50],
  ['lessons-100', 'Century', 'Complete 100 lessons.', () => S.completedLessons.length >= 100],
  ['course-1', 'Course finisher', 'Finish every lesson in a course.', () => courses.some(isDone)],
  ['course-3', 'Triple threat', 'Finish three courses.', () => courses.filter(isDone).length >= 3],
  ['q-100', 'Practice habit', 'Answer 100 practice questions.', () => S.questionAttempts >= 100],
  ['q-500', 'Question crusher', 'Answer 500 practice questions.', () => S.questionAttempts >= 500],
  ['q-1000', 'Thousand club', 'Answer 1,000 practice questions.', () => S.questionAttempts >= 1000],
  ['sharp-80', 'Sharpshooter', 'Keep 80% accuracy over at least 100 answers.', () => S.questionAttempts >= 100 && accuracy() >= 80],
  ['streak-3', 'Warming up', 'Study 3 days in a row.', () => bestStreak() >= 3],
  ['streak-7', 'One-week streak', 'Study 7 days in a row.', () => bestStreak() >= 7],
  ['streak-30', 'Unstoppable', 'Study 30 days in a row.', () => bestStreak() >= 30],
  ['exam-1', 'Test drive', 'Finish a full-length timed practice exam.', () => fullExams().length >= 1],
  ['exam-80', 'Exam ready', 'Score 80% or higher on a full-length practice exam.', () => fullExams().some(h => pct(h.score, h.total) >= 80)],
  ['review-7', 'Memory builder', 'Do spaced review on 7 different days.', () => (S.reviewDays || []).length >= 7],
  ['recall-10', 'Explainer', 'Use "Explain it back" in 10 lessons.', () => nRecall() >= 10],
  ['tutor', 'Curious mind', 'Ask the AI tutor a question.', () => S.activity.some(a => /^Asked the (tutor|professor)/.test(a.message))],
  ['voice', 'Hands-free', 'Finish a voice quiz.', () => S.activity.some(a => /^Voice quiz/.test(a.message))],
  ['builder', 'Builder', 'Save a project to your portfolio.', () => S.projects.length >= 1],
  ['goal', 'Goal getter', 'Complete a learning goal.', () => S.goals.some(g => g.done)],
  ['team', 'Team player', 'Join or start a study group or class.', () => !!S.joinedGroup]
];
const earnedBadges = () => BADGES.filter(b => { try { return b[3](); } catch (e) { return false; } }).map(b => ({id:b[0], name:b[1]}));
const BADGE_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="9" r="6"/><path d="M9 14l-2 8 5-3 5 3-2-8"/></svg>';
AFTER.push(() => {
  const got = earnedBadges().map(b => b.id);
  if (!Array.isArray(S.badgesSeen)) { S.badgesSeen = got; realSave(); return; }
  const fresh = got.filter(id => !S.badgesSeen.includes(id)); if (!fresh.length) return;
  S.badgesSeen = [...S.badgesSeen, ...fresh]; fresh.forEach(id => { const b = BADGES.find(x => x[0] === id); log(`Earned the badge: ${b[1]}`); }); save();
  const b = BADGES.find(x => x[0] === fresh[0]); toast(`New badge: ${b[1]}! ${fresh.length > 1 ? `(+${fresh.length - 1} more) ` : ''}See it in Streaks and badges.`);
  if (S.vibrate && DEV.vibrate && navigator.userActivation && navigator.userActivation.hasBeenActive) try { navigator.vibrate([30, 40, 30]); } catch (e) {}
});

V.achievements = () => {
  const st = streak(), best = bestStreak(), days = activeDays(), got = new Set(earnedBadges().map(b => b.id)), tc = todayCount(), goal = dailyGoal();
  const cal = [...Array(35)].map((_, k) => { const d = new Date(); d.setDate(d.getDate() - (34 - k)); const ld = localDay(d); return `<i class="${days.has(ld) ? 'on' : ''}" title="${esc(d.toLocaleDateString())}${days.has(ld) ? ': studied' : ''}"></i>`; }).join('');
  return `<h1 tabindex="-1">Streaks and badges</h1><p class="muted reading">Small, steady study beats cramming. Study a little every day to grow your streak, and earn badges for the habits that help most.</p>
  <div class="stats"><div class="stat"><span>Current streak</span><b>${st} day${st === 1 ? '' : 's'}</b><small>${tc ? 'You studied today' : st ? 'Study today to keep it' : 'Start one today'}</small></div>
  <div class="stat"><span>Best streak</span><b>${best} day${best === 1 ? '' : 's'}</b><small>${days.size} study day${days.size === 1 ? '' : 's'} in all</small></div>
  <div class="stat"><span>Today</span><b>${Math.min(tc, goal)}/${goal}</b><small>learning actions toward your daily goal</small></div>
  <div class="stat"><span>Badges</span><b>${got.size}/${BADGES.length}</b><small>earned</small></div></div>
  <section class="sec two"><div class="band"><h2>Last 5 weeks</h2><div class="cal" role="img" aria-label="${days.size} study days. Filled squares are days you studied.">${cal}</div><p class="tiny muted">Each square is a day; filled squares are days you studied. Spaced review counts too.</p></div>
  <div class="band"><h2>Daily goal</h2><p class="small">A learning action is finishing a lesson, a practice set, a review session, asking the tutor and similar steps.</p>${meter(pct(Math.min(tc, goal), goal))}
    <div class="row" style="margin-top:10px">${[3, 5, 10].map(n => `<button class="chip" data-act="setDaily" data-n="${n}" aria-pressed="${goal === n}">${n} a day</button>`).join('')}</div>
    <p class="small" style="margin-top:10px">${tc >= goal ? 'Goal met today. Nice work.' : `Next step: <a href="#coach">open today's study plan</a>.`}</p></div></section>
  <section class="sec"><h2>Badges</h2><div class="badges">${BADGES.map(([id, name, how]) => `<div class="badge ${got.has(id) ? 'on' : ''}">${BADGE_ICON}<b>${esc(name)}</b><span>${esc(how)}</span><small>${got.has(id) ? 'Earned' : 'Not yet'}</small></div>`).join('')}</div></section>
  ${typeof certSection === 'function' ? certSection() : ''}`;
};
A.setDaily = b => { S.dailyGoal = +b.dataset.n; save(); redraw(); };

/* ---------- Groups and classes ---------- */
const G = {list:null, cur:null, err:'', busy:false};
async function loadGroups(){ try { G.list = (await api('groups')).groups; G.err = ''; if (G.list.length && !S.joinedGroup) { S.joinedGroup = true; save(); } } catch (e) { G.err = e.message; } }
async function loadGroup(id){ try { G.cur = await api('groups/' + id); G.err = ''; } catch (e) { G.cur = null; G.err = e.message; } }
const needSignIn = what => `<section class="band"><p>${what} need a free account, so everyone's progress can be shared safely.</p><div class="row"><a class="btn" href="#account">Sign in or create a free account</a></div><p class="tiny muted">Everything else in the app works without an account.</p></section>`;
V.groups = () => {
  if (!signedIn()) return `<h1 tabindex="-1">Groups and classes</h1><p class="muted reading">Study with friends in a study group, or join your teacher's class with a code.</p>${needSignIn('Study groups and classes')}`;
  if (G.list === null) { loadGroups().then(() => location.hash === '#groups' && redraw()); return `<h1 tabindex="-1">Groups and classes</h1><p class="muted" role="status">Loading your groups…</p>`; }
  const teacher = CL.user.role === 'teacher', cls = G.list.filter(g => g.kind === 'class'), grp = G.list.filter(g => g.kind === 'study');
  const item = g => `<li><a href="#group/${g.id}"><b>${esc(g.name)}</b></a> <span class="tag">${g.kind === 'class' ? (g.mine ? 'My class' : 'Class') : 'Study group'}</span><br><span class="muted small">${g.n} member${g.n === 1 ? '' : 's'}${g.mine ? ` · join code <b>${esc(g.code)}</b>` : ''}</span></li>`;
  return `<h1 tabindex="-1">Groups and classes</h1><p class="muted reading">Study groups keep friends on track together: see each other's weekly effort and cheer each other on. Classes let a teacher assign lessons and see progress.</p>
  ${G.err ? `<p class="note">${esc(G.err)}</p>` : ''}
  <section class="sec two"><div class="band"><h2>Join with a code</h2><form data-form="gJoin" class="row"><label class="sr" for="gc">Join code</label><input id="gc" name="code" maxlength="8" placeholder="For example K7M2QX" autocapitalize="characters" style="flex:1 1 140px;text-transform:uppercase"><button class="btn">Join</button></form>
    <p class="tiny muted">Get the code from your group leader or teacher.</p></div>
  <div class="band"><h2>Start a ${teacher ? 'class or study group' : 'study group'}</h2><form data-form="gNew" class="row"><label class="sr" for="gn">Name</label><input id="gn" name="name" maxlength="60" placeholder="${teacher ? 'For example: Period 3 ACT prep' : 'For example: Praxis study buddies'}" style="flex:2 1 180px">
    ${teacher ? `<label class="sr" for="gk">Type</label><select id="gk" name="kind" style="width:auto">${opt('class', 'class', 'Class')}${opt('study', '', 'Study group')}</select>` : ''}<button class="btn quiet">Create</button></form>
    ${teacher ? '' : '<p class="tiny muted">Teachers: switch to a teacher account on the <a href="#account">Account</a> page to create classes.</p>'}</div></section>
  ${cls.length ? `<section class="sec band"><h2>Classes</h2><ul class="list">${cls.map(item).join('')}</ul></section>` : ''}
  <section class="sec band"><h2>Study groups</h2>${grp.length ? `<ul class="list">${grp.map(item).join('')}</ul>` : '<p class="muted">You are not in a study group yet. Start one and share the code with a friend.</p>'}</section>`;
};
const ago = t => { if (!t) return 'not yet'; const d = Math.floor((Date.now() - +new Date(t)) / 864e5); return d <= 0 ? 'today' : d === 1 ? 'yesterday' : d + ' days ago'; };
function assignStatus(a, m){ const c = (m.courses || {})[a.course]; if (!c) return [false, 'Not started'];
  if (a.kind === 'lesson') return (c.list || []).includes(+a.target) ? [true, 'Done'] : [false, `${c.done}/${c.total} lessons`];
  if (a.kind === 'course') return c.done >= c.total ? [true, 'Done'] : [false, `${c.done}/${c.total} lessons`];
  if (a.kind === 'exam') return c.exam !== null && c.exam !== undefined ? [true, `Best ${c.exam}%`] : [false, 'No exam yet'];
  return c.sets ? [true, `${c.sets} set${c.sets === 1 ? '' : 's'}, best ${c.best ?? '–'}%`] : [false, 'No practice yet']; }
function assignLink(a){ const c = byId(a.course); if (!c) return ''; return a.kind === 'lesson' ? `#lesson-${c.slug}-${a.target}` : a.kind === 'practice' ? `#practice-${c.slug}` : `#course-${c.slug}`; }
PV.group = id => {
  if (!signedIn()) return `<h1 tabindex="-1">Group</h1>${needSignIn('Groups')}`;
  if (!G.cur || G.cur.group.id !== id) { loadGroup(id).then(() => location.hash === '#group/' + id && redraw()); return `<p class="small"><a href="#groups">Groups and classes</a></p><h1 tabindex="-1">Loading…</h1>${G.err ? `<p class="note">${esc(G.err)}</p>` : ''}`; }
  const {group:g, members, assignments:as, posts} = G.cur, cls = g.kind === 'class', me = members.find(m => m.me) || {};
  const link = `https://mclearn-media.pages.dev/learn/#join/${g.code}`;
  const board = members.slice().sort((a, b) => (b.week.lessons || 0) + (b.week.questions || 0) / 10 - (a.week.lessons || 0) - (a.week.questions || 0) / 10);
  return `<p class="small"><a href="#groups">Groups and classes</a></p><div class="sech"><div><h1 tabindex="-1">${esc(g.name)}</h1><p>${cls ? 'Class' : 'Study group'} · ${g.n} member${g.n === 1 ? '' : 's'}</p></div>
    <div class="row"><button class="btn sm quiet" data-act="gRefresh" data-id="${g.id}">Refresh</button>${g.owner ? `<button class="btn sm ghost" data-act="gDelete" data-id="${g.id}">Delete</button>` : `<button class="btn sm ghost" data-act="gLeave" data-id="${g.id}">Leave</button>`}</div></div>
  ${g.owner ? `<section class="band"><h2>Invite ${cls ? 'students' : 'friends'}</h2><p>Join code: <b class="code">${esc(g.code)}</b></p><div class="row"><button class="btn sm" data-act="gCopy" data-t="${esc(link)}">Copy invite link</button>${navigator.share ? `<button class="btn sm quiet" data-act="gShare" data-t="${esc(link)}" data-n="${esc(g.name)}">Share</button>` : ''}</div>
    <p class="tiny muted">Anyone with the code can join after creating a free account. ${cls ? 'Students should use a username, not their full name. Check your school\'s rules on student accounts before inviting students under 13.' : ''}</p></section>` : ''}
  ${cls ? classBody(g, members, as) : `<section class="band"><h2>This week</h2><table class="stack"><thead><tr><th>Member</th><th class="num">Lessons</th><th class="num">Questions</th><th class="num">Days active</th><th class="num">Streak</th><th class="num">Badges</th></tr></thead><tbody>
    ${board.map((m, k) => `<tr${m.me ? ' class="me"' : ''}><td>${k < 3 && (m.week.lessons || m.week.questions) ? ['🥇', '🥈', '🥉'][k] + ' ' : ''}${esc(m.name)}${m.me ? ' (you)' : ''}${m.role === 'owner' ? ' <span class="tag">Leader</span>' : ''}<br><span class="tiny muted">Last active ${ago(m.lastActive)}</span></td><td class="num" data-l="Lessons">${m.week.lessons || 0}</td><td class="num" data-l="Questions">${m.week.questions || 0}</td><td class="num" data-l="Days active">${m.week.days || 0}/7</td><td class="num" data-l="Streak">${m.streak}</td><td class="num" data-l="Badges">${m.badges}</td></tr>`).join('')}</tbody></table>
    <p class="tiny muted">Members see only weekly effort, streaks and badge counts. Numbers update when each member's app syncs.</p></section>`}
  <section class="band"><h2>${cls ? 'Announcements' : 'Message board'}</h2>${!cls || g.owner ? `<form data-form="gPost" data-id="${g.id}" class="row"><label class="sr" for="gp">Message</label><input id="gp" name="text" maxlength="500" placeholder="${cls ? 'Post an announcement for the class' : 'Cheer someone on, or plan a study session'}" style="flex:3 1 220px"><button class="btn quiet">Post</button></form>` : ''}
    ${posts.length ? `<ul class="list" style="margin-top:12px">${posts.map(p => `<li><b>${esc(p.name)}</b> <span class="tiny muted">${esc(new Date(p.created).toLocaleString())}</span>${p.mine || g.owner ? ` <button class="link tiny" data-act="gDelPost" data-id="${g.id}" data-p="${p.id}">Delete</button>` : ''}<br>${esc(p.text)}</li>`).join('')}</ul>` : '<p class="muted small">No messages yet.</p>'}
    <p class="tiny muted">Be kind. Don't share personal information such as phone numbers, addresses or full names.</p></section>`;
};
function classBody(g, members, as){
  const studs = members.filter(m => m.role !== 'owner');
  if (!g.owner) { const me = members.find(m => m.me) || {};
    return `<section class="band"><h2>My assignments</h2>${as.length ? `<ul class="list">${as.map(a => { const [ok, t] = assignStatus(a, me); return `<li><span aria-hidden="true">${ok ? '✓' : '○'}</span> <a href="${assignLink(a)}"><b>${esc(a.title)}</b></a>${a.due ? ` <span class="tag ${!ok && a.due < localDay() ? 'warn' : ''}">Due ${esc(fmtDate(a.due + 'T12:00'))}</span>` : ''}<br><span class="small muted">${esc((byId(a.course) || {title:a.course}).title)} · ${ok ? 'Done' : esc(t)}</span></li>`; }).join('')}</ul>` : '<p class="muted">No assignments yet.</p>'}
    <p class="tiny muted">Your teacher sees your progress in assigned courses after your app syncs. <button class="link ilink" data-act="syncNow">Sync now</button></p></section>${typeof writtenWork === 'function' ? writtenWork(g) : ''}`; }
  const full = courses.filter(c => FULL[c.id]);
  { const sc = byId(G.ac || full[0].id); if (FULL[sc.id] && !sc.full) ensureFull(sc).then(() => /^#group\//.test(location.hash) && redraw()).catch(() => {}); }
  return `<section class="band"><h2>Assign work</h2><form data-form="gAssign" data-id="${g.id}" class="form"><div><label for="ac">Course</label><select id="ac" name="course" data-act="gAssignCourse">${full.map(c => opt(c.id, G.ac || full[0].id, c.title)).join('')}</select></div>
    <div><label for="ak">What to do</label><select id="ak" name="kind" data-act="gAssignKind">${opt('lesson', G.ak || 'lesson', 'Read a lesson')}${opt('practice', G.ak, 'Do a practice set')}${opt('course', G.ak, 'Finish the whole course')}${EXAMS[G.ac || full[0].id] ? opt('exam', G.ak, 'Take a full practice exam') : ''}</select></div>
    ${(G.ak || 'lesson') === 'lesson' ? (() => { const c = byId(G.ac || full[0].id); return `<div style="grid-column:span 2"><label for="al">Lesson</label><select id="al" name="target">${c.full ? c.lessons.map((l, i) => opt(String(i), '', `${i + 1}. ${l.title}`)).join('') : [...Array(nLessons(c))].map((_, i) => opt(String(i), '', 'Lesson ' + (i + 1))).join('')}</select></div>`; })() : ''}
    <div><label for="ad">Due date (optional)</label><input id="ad" name="due" type="date"></div><div style="align-self:end"><button class="btn">Assign</button></div></form></section>
  <section class="band"><h2>Class progress</h2>${!studs.length ? '<p class="muted">No students yet. Share the join code above.</p>' : `<div class="tablewrap"><table class="matrix"><thead><tr><th>Student</th>${as.map(a => `<th title="${esc(a.title)}">${esc(a.title.length > 28 ? a.title.slice(0, 26) + '…' : a.title)}${a.due ? `<br><span class="tiny muted">due ${esc(a.due.slice(5))}</span>` : ''}<br><button class="link tiny" data-act="gUnassign" data-id="${g.id}" data-a="${a.id}">remove</button></th>`).join('')}<th class="num">Lessons</th><th class="num">Accuracy</th><th>Last active</th><th></th></tr></thead>
    <tbody>${studs.map(m => `<tr><td><b>${esc(m.name)}</b><br><span class="tiny muted">@${esc(m.handle)}</span></td>${as.map(a => { const [ok, t] = assignStatus(a, m); return `<td class="${ok ? 'done' : a.due && a.due < localDay() ? 'late' : ''}">${ok ? '✓ ' : ''}<span class="tiny">${esc(t)}</span></td>`; }).join('')}
      <td class="num">${m.lessons || 0}</td><td class="num">${m.accuracy === null || m.accuracy === undefined ? '–' : m.accuracy + '%'}</td><td class="small">${ago(m.lastActive)}</td><td><button class="link tiny" data-act="gRemove" data-id="${g.id}" data-u="${m.id}">Remove</button></td></tr>`).join('')}</tbody></table></div>
    <div class="row" style="margin-top:10px"><button class="btn sm quiet" data-act="gCsv">Download as a spreadsheet (CSV)</button></div>
    <p class="tiny muted">Progress comes from each student's synced app and is self-recorded (students mark lessons complete). Practice and exam scores are informal and not official.</p>`}</section>${typeof writtenWork === 'function' ? writtenWork(g) : ''}`;
}
document.addEventListener('submit', async e => { const f = e.target, d = f.dataset.form; if (!['gJoin', 'gNew', 'gPost', 'gAssign'].includes(d)) return; e.preventDefault(); const o = formObj(f);
  try {
    if (d === 'gJoin') { const j = await api('groups/join', {method:'POST', body:{code:o.code}}); S.joinedGroup = true; save(); G.list = null; toast(`You joined ${j.name}.`); location.hash = 'group/' + j.id; return; }
    if (d === 'gNew') { if (!String(o.name || '').trim()) { toast('Give it a name first.'); return; } const j = await api('groups', {method:'POST', body:{name:o.name, kind:o.kind || 'study'}}); S.joinedGroup = true; save(); G.list = null; location.hash = 'group/' + j.id; return; }
    if (d === 'gPost') { await api(`groups/${f.dataset.id}/posts`, {method:'POST', body:{text:o.text}}); }
    if (d === 'gAssign') { const c = byId(o.course), k = o.kind, i = +o.target || 0;
      const title = k === 'lesson' ? `${c.full ? c.lessons[i].title : 'Lesson ' + (i + 1)}` : k === 'practice' ? `Practice set: ${c.title}` : k === 'course' ? `Finish ${c.title}` : `Full practice exam: ${c.title}`;
      await api(`groups/${f.dataset.id}/assign`, {method:'POST', body:{course:c.id, kind:k, target:i, title, due:o.due}}); toast('Assigned.'); }
    await loadGroup(f.dataset.id); redraw();
  } catch (x) { toast(x.message); } });
Object.assign(A, {
  async gRefresh(b){ if (typeof SD !== 'undefined') delete SD.subs[b.dataset.id]; await loadGroup(b.dataset.id); redraw(); },
  gCopy(b){ copy(b.dataset.t, 'Invite link copied.'); },
  gShare(b){ navigator.share({title:'Join ' + b.dataset.n + ' on McLearn', text:'Join my group on McLearn Media Learning Headquarters:', url:b.dataset.t}).catch(() => {}); },
  gLeave(b){ ask('Leave this group? You can rejoin later with the code.', async () => { try { await api(`groups/${b.dataset.id}/leave`, {method:'POST'}); G.list = null; G.cur = null; location.hash = 'groups'; } catch (e) { toast(e.message); } }, 'Leave group'); },
  gDelete(b){ ask('Delete this group for everyone? Its members, assignments and messages are removed.', async () => { try { await api(`groups/${b.dataset.id}`, {method:'DELETE'}); G.list = null; G.cur = null; location.hash = 'groups'; } catch (e) { toast(e.message); } }, 'Delete'); },
  async gDelPost(b){ try { await api(`groups/${b.dataset.id}/posts/${b.dataset.p}`, {method:'DELETE'}); await loadGroup(b.dataset.id); redraw(); } catch (e) { toast(e.message); } },
  async gUnassign(b){ try { await api(`groups/${b.dataset.id}/assign/${b.dataset.a}`, {method:'DELETE'}); await loadGroup(b.dataset.id); redraw(); } catch (e) { toast(e.message); } },
  gRemove(b){ ask('Remove this student from the class?', async () => { try { await api(`groups/${b.dataset.id}/members/${b.dataset.u}`, {method:'DELETE'}); await loadGroup(b.dataset.id); redraw(); } catch (e) { toast(e.message); } }, 'Remove'); },
  gAssignCourse(t){ G.ac = t.value; const c = byId(t.value); if (FULL[c.id] && !c.full) ensureFull(c).then(redraw); else redraw(); },
  gAssignKind(t){ G.ak = t.value; redraw(); },
  gCsv(){ const {group:g, members, assignments:as} = G.cur, q = v => `"${String(v ?? '').replace(/"/g, '""')}"`;
    const rows = [['Student', 'Username', ...as.map(a => a.title), 'Lessons completed', 'Questions answered', 'Accuracy %', 'Last active'].map(q).join(',')];
    members.filter(m => m.role !== 'owner').forEach(m => rows.push([m.name, m.handle, ...as.map(a => assignStatus(a, m)[1]), m.lessons, m.questions, m.accuracy ?? '', m.lastActive ? localDay(m.lastActive) : ''].map(q).join(',')));
    dl(`${g.name.replace(/[^a-z0-9]+/gi, '-')}-progress-${localDay()}.csv`, rows.join('\n'), 'text/csv'); }
});
/* Invite links: #join/CODE */
PV.join = code => { if (!signedIn()) { sessionStorage.setItem('mclearn_join', code); return `<h1 tabindex="-1">Join a group</h1><p>You've been invited to join a McLearn study group or class with the code <b>${esc(code)}</b>.</p>${needSignIn('Groups')}`; }
  api('groups/join', {method:'POST', body:{code}}).then(j => { S.joinedGroup = true; save(); G.list = null; location.replace('#group/' + j.id); }).catch(e => { $('#main').innerHTML = `<div class="band"><h1 tabindex="-1">Join a group</h1><p class="note">${esc(e.message)}</p><a class="btn" href="#groups">Groups and classes</a></div>`; });
  return `<h1 tabindex="-1">Joining…</h1>`; };
AFTER.push(() => { const code = sessionStorage.getItem('mclearn_join'); if (code && signedIn()) { sessionStorage.removeItem('mclearn_join'); location.hash = 'join/' + code; } });

/* Home: assignments due from classes, and the streak */
const HOMECLS = {t:0, items:[]};
async function loadHomeAssignments(){ if (!signedIn() || Date.now() - HOMECLS.t < 120000) return; HOMECLS.t = Date.now();
  try { const gs = (await api('groups')).groups.filter(g => g.kind === 'class' && !g.mine); const items = [];
    for (const g of gs.slice(0, 5)) { const d = await api('groups/' + g.id), me = d.members.find(m => m.me) || {}; d.assignments.forEach(a => { if (!assignStatus(a, me)[0]) items.push({...a, cls:g.name}); }); }
    HOMECLS.items = items.sort((a, b) => (a.due || '9') < (b.due || '9') ? -1 : 1); if (location.hash === '#home' || !location.hash) redraw(); } catch (e) {} }
const _home2 = V.home;
V.home = () => { loadHomeAssignments(); const html = _home2(), st = streak(), tc = todayCount(), goal = dailyGoal();
  const asg = signedIn() && HOMECLS.items.length ? `<section class="band"><div class="sech"><div><h2>Class assignments</h2><p>${HOMECLS.items.length} to do</p></div><a class="link" href="#groups">My classes</a></div><ul class="list">${HOMECLS.items.slice(0, 4).map(a => `<li><a href="${assignLink(a)}"><b>${esc(a.title)}</b></a> <span class="muted small">· ${esc(a.cls)}${a.due ? ' · due ' + esc(fmtDate(a.due + 'T12:00')) : ''}</span></li>`).join('')}</ul></section>` : '';
  const strk = S.activity.length ? `<a class="streak" href="#achievements" aria-label="${st}-day streak. Today ${Math.min(tc, goal)} of ${goal} learning actions."><span aria-hidden="true">🔥</span> <b>${st}</b> day streak <span class="muted small">· today ${Math.min(tc, goal)}/${goal}</span></a>` : '';
  return html.replace('<div class="stats">', strk + asg + '<div class="stats">'); };
