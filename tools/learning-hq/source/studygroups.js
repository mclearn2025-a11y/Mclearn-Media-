/* ===================== Study groups: share and study together (studygroups.js) =====================
   Built after social.js and enroll.js. A group page has tabs, reached as #group/<id>/<tab>:
     Overview   team weekly goal, next session, newest challenge, this week's board (study groups);
                assignments and class progress (classes, from social.js classBody)
     Library    notes, flashcard decks and question sets that members share (#group/<id>/item/<share id> opens one)
     Challenges question sets everyone takes; the first try goes on the group scoreboard
     Sessions   planned study times with RSVP, a calendar file, and an optional Meet, Zoom, Teams or Jitsi link
     Wall       the message board (Announcements in a class)
     Members    who is in the group; the leader removes members and reviews reported items here
   Safety: the server filters every post, note, card and session (no contact details, outside links, requests to move
   to other apps, profanity or unsafe content), any member can report anything, reported items are hidden, and
   study groups are closed to under-13 accounts (classes run by a teacher stay open). McLearn staff accounts get a
   site-wide review queue at #modqueue. In a class only the teacher shares, plans sessions and sees every score.
   Group challenges run in the normal practice flow (Previous, Mark for review, navigator), and the score is sent
   once, when the set is finished. */

const GX = {tab:'overview', filter:'all', form:null, item:null, itemErr:'', fc:null, up:{t:0, items:[], err:''}, q:null, draft:{}};
const isStaffAcct = () => signedIn() && ['owner', 'instructor'].includes(CL.user.role);
const gWhen = t => new Date(t).toLocaleString(undefined, {weekday:'short', month:'short', day:'numeric', hour:'numeric', minute:'2-digit'});
const gDay = t => new Date(t).toLocaleDateString(undefined, {weekday:'long', month:'long', day:'numeric'});
const gTime = t => new Date(t).toLocaleTimeString(undefined, {hour:'numeric', minute:'2-digit'});
const MEET_RE = /^https:\/\/((?:[a-z0-9-]+\.)?zoom\.us|meet\.google\.com|teams\.microsoft\.com|teams\.live\.com|meet\.jit\.si)\//i;
const KIND_LABEL = {note:'Note', deck:'Flashcards', set:'Question set'};
const REPORT_REASONS = [['unkind', 'Unkind or bullying'], ['personal', 'Shares personal information'], ['unsafe', 'Unsafe or upsetting'], ['spam', 'Spam or off-topic'], ['wrong', 'Wrong or misleading information'], ['other', 'Something else']];
const G_RULES = ['Keep it about learning, and be kind.', 'Never share phone numbers, emails, addresses, passwords or other apps\' usernames.', 'Outside links are blocked. Share study material in the Library.', 'Meet in a video call or a public place, like a library. Never meet a stranger alone.', 'See something wrong? Use Report. It is hidden right away and the leader reviews it.'];
const qSig = q => String(q || '').toLowerCase().replace(/[^a-z0-9]/g, '').slice(0, 12);
const studyBlocked = () => typeof isU13 === 'function' && isU13();
const U13_NOTE = `<section class="band"><h2>Study groups are for learners 13 and older</h2><p>To keep younger learners safe, open study groups are turned off for accounts under 13. If your teacher gives you a class code, you can still join the class below. Everything else in McLearn works as usual.</p></section>`;

/* ---------- Groups and classes list ---------- */
V.groups = () => {
  const head = `<h1 tabindex="-1">Groups and classes</h1><p class="muted reading">Study with friends in a study group, or join your teacher's class with a code. In a study group you share notes, flashcards and question sets, take challenges together, plan study sessions and cheer each other on.</p>`;
  if (!signedIn()) return head + sgWhat() + needSignIn('Study groups and classes');
  if (G.list === null) { loadGroups().then(() => location.hash === '#groups' && redraw()); return head + `<p class="muted" role="status">Loading your groups…</p>`; }
  loadUpcoming();
  const teacher = CL.user.role === 'teacher', u13 = studyBlocked(), cls = G.list.filter(g => g.kind === 'class'), grp = G.list.filter(g => g.kind === 'study');
  const item = g => `<li class="sgrow"><a href="#group/${g.id}"><b>${esc(g.name)}</b></a> <span class="tag">${g.kind === 'class' ? (g.mine ? 'My class' : 'Class') : g.mine ? 'I lead it' : 'Study group'}</span><br><span class="muted small">${g.n} member${g.n === 1 ? '' : 's'}${g.mine ? ` · join code <b>${esc(g.code)}</b>` : ''}</span></li>`;
  const up = GX.up.items.slice(0, 3);
  return `${head}${G.err ? `<p class="note">${esc(G.err)}</p>` : ''}
  ${isStaffAcct() ? `<p class="note">McLearn staff: <a href="#modqueue">open the site review queue</a> for reported posts and shared items.</p>` : ''}
  ${up.length ? `<section class="band"><div class="sech"><div><h2>Coming up</h2><p>Study sessions in your groups</p></div><a class="link" href="#schedule">My schedule</a></div><ul class="list">${up.map(sgUpLi).join('')}</ul></section>` : ''}
  ${u13 ? U13_NOTE : ''}
  <section class="sec two"><div class="band"><h2>Join with a code</h2><form data-form="gJoin" class="row"><label class="sr" for="gc">Join code</label><input id="gc" name="code" maxlength="8" placeholder="For example K7M2QX" autocapitalize="characters" autocomplete="off" style="flex:1 1 140px;text-transform:uppercase"><button class="btn">Join</button></form>
    <p class="tiny muted">Get the code from your group leader or teacher.${u13 ? ' Only class codes work for your account.' : ''}</p></div>
  ${u13 && !teacher ? '' : `<div class="band"><h2>Start a ${teacher ? 'class or study group' : 'study group'}</h2><form data-form="gNew" class="row"><label class="sr" for="gn">Name</label><input id="gn" name="name" maxlength="60" placeholder="${teacher ? 'For example: Period 3 ACT prep' : 'For example: Praxis study buddies'}" style="flex:2 1 180px">
    ${teacher ? `<label class="sr" for="gk">Type</label><select id="gk" name="kind" style="width:auto">${opt('class', 'class', 'Class')}${opt('study', '', 'Study group')}</select>` : ''}<button class="btn quiet">Create</button></form>
    <p class="tiny muted">${teacher ? 'Classes: you assign work and see progress. Study groups: everyone shares and studies together.' : 'You become the leader. Share the join code with friends. Teachers: switch to a teacher account on the <a href="#account">Account</a> page to create classes.'}</p></div>`}</section>
  ${cls.length ? `<section class="sec band"><h2>Classes</h2><ul class="list">${cls.map(item).join('')}</ul></section>` : ''}
  ${u13 ? '' : `<section class="sec band"><h2>Study groups</h2>${grp.length ? `<ul class="list">${grp.map(item).join('')}</ul>` : '<p class="muted">You are not in a study group yet. Start one and share the code with a friend, or join with a code.</p>'}</section>
  ${grp.length ? '' : sgWhat()}`}`;
};
function sgWhat(){
  const f = [['Share', 'Notes, flashcard decks and question sets from any McLearn course.'], ['Challenge', 'Everyone takes the same questions. Your first try goes on the group scoreboard.'], ['Meet', 'Plan study sessions, RSVP, and add them to your calendar and My schedule.'], ['Cheer', 'A team weekly goal, a progress board and a moderated message wall.']];
  return `<section class="sec"><h2>What you can do in a study group</h2><div class="sgfeat">${f.map(([h, t]) => `<div class="band"><b>${h}</b><p class="small muted">${t}</p></div>`).join('')}</div><p class="tiny muted">Study groups need a free account (username only, no email). Every post is checked for personal information and unkind language, and anything can be reported.</p></section>`;
}
function sgUpLi(s){ const soon = s.starts - Date.now() < 36e5 && s.starts + s.mins * 6e4 > Date.now();
  return `<li><b>${esc(s.title)}</b> <span class="tag${soon ? ' warn' : ''}">${soon ? 'Starting soon' : esc(gWhen(s.starts))}</span><br><span class="small muted"><a href="#group/${s.group_id}/sessions">${esc(s.gname)}</a> · ${s.mins} min${s.rsvp ? ' · you\'re going' : ''}</span>${s.place && MEET_RE.test(s.place) ? ` <a class="btn sm quiet" href="${esc(s.place)}" target="_blank" rel="noopener noreferrer">Join the video call</a>` : ''}</li>`; }
async function loadUpcoming(force){ if (!signedIn() || (!force && Date.now() - GX.up.t < 120000)) return; GX.up.t = Date.now();
  try { GX.up.items = (await api('groups/upcoming')).sessions || []; GX.up.err = ''; if (['#groups', '#schedule', '#home', ''].includes(location.hash)) redraw(); } catch (e) { GX.up.err = e.message; } }

/* ---------- One group ---------- */
PV.group = arg => {
  const [id, tab0, sub] = String(arg).split('/');
  if (!signedIn()) return `<h1 tabindex="-1">Group</h1>${needSignIn('Groups')}`;
  if (!G.cur || G.cur.group.id !== id) { G.err = ''; loadGroup(id).then(() => /^#group\//.test(location.hash) && redraw()); return `<p class="small"><a href="#groups">Groups and classes</a></p><h1 tabindex="-1">${G.err ? 'This group could not be opened' : 'Loading…'}</h1>${G.err ? `<p class="note">${esc(G.err)}</p><a class="btn" href="#groups">Back to groups</a>` : ''}`; }
  const {group:g} = G.cur, cls = g.kind === 'class', tabs = sgTabs(g), tab = tab0 === 'item' ? 'library' : tabs.some(t => t[0] === tab0) ? tab0 : 'overview';
  const head = `<p class="small"><a href="#groups">Groups and classes</a></p><div class="sech"><div><h1 tabindex="-1">${esc(g.name)}</h1><p>${cls ? 'Class' : 'Study group'} · ${g.n} member${g.n === 1 ? '' : 's'}${g.owner ? ` · ${cls ? 'you teach it' : 'you lead it'}` : ''}</p></div>
    <div class="row"><button class="btn sm quiet" data-act="gRefresh" data-id="${g.id}">Refresh</button>${g.owner ? `<button class="btn sm ghost" data-act="gDelete" data-id="${g.id}">Delete</button>` : `<button class="btn sm ghost" data-act="gLeave" data-id="${g.id}">Leave</button>`}</div></div>
    <nav class="gtabs" aria-label="Group sections">${tabs.map(([k, label, n]) => `<a href="#group/${g.id}/${k}"${k === tab ? ' aria-current="page"' : ''}>${esc(label)}${n ? ` <span class="gcount" aria-label="${n} to review">${n}</span>` : ''}</a>`).join('')}</nav>`;
  let body;
  if (tab0 === 'item' && sub) body = sgItem(g, sub);
  else body = ({overview:sgOverview, library:sgLibrary, challenges:sgChallenges, sessions:sgSessions, wall:sgWall, members:sgMembers})[tab](g);
  return head + body;
};
function sgTabs(g){ const cls = g.kind === 'class', r = (G.cur.review || []).length;
  return [['overview', 'Overview'], ['library', 'Library'], ['challenges', 'Challenges'], ['sessions', 'Sessions'], ['wall', cls ? 'Announcements' : 'Wall'], ...(cls && !g.owner ? [] : [['members', g.owner ? 'Members and safety' : 'Members', g.owner ? r : 0]])]; }
const canShare = g => g.kind === 'study' || g.owner;

/* Overview */
function sgInvite(g){ const cls = g.kind === 'class', link = `https://mclearn-media.pages.dev/learn/#join/${g.code}`;
  return g.owner ? `<section class="band"><h2>Invite ${cls ? 'students' : 'friends'}</h2><p>Join code: <b class="code">${esc(g.code)}</b></p><div class="row"><button class="btn sm" data-act="gCopy" data-t="${esc(link)}">Copy invite link</button>${navigator.share ? `<button class="btn sm quiet" data-act="gShare" data-t="${esc(link)}" data-n="${esc(g.name)}">Share</button>` : ''}</div>
    <p class="tiny muted">Anyone with the code can join after creating a free account.${cls ? ' Students should use a username, not their full name. Check your school\'s rules on student accounts before inviting students under 13.' : ' Learners under 13 cannot join study groups.'}</p></section>` : ''; }
function sgOverview(g){
  const {members, shares, sessions, goal} = G.cur;
  if (g.kind === 'class') return sgInvite(g) + classBody(g, members, G.cur.assignments) + sgNextBits(g, sessions, shares);
  const tl = members.reduce((n, m) => n + (m.week.lessons || 0), 0), tq = members.reduce((n, m) => n + (m.week.questions || 0), 0);
  const board = members.slice().sort((a, b) => (b.week.lessons || 0) + (b.week.questions || 0) / 10 - (a.week.lessons || 0) - (a.week.questions || 0) / 10);
  const fresh = !shares.length && !sessions.length && G.cur.posts.length === 0;
  const gl = goal.lessons || 0, gq = goal.questions || 0;
  return `${sgInvite(g)}
  ${fresh ? `<section class="band sgstart"><h2>Get your group going</h2><ol class="steps">
    <li><span class="dot">1</span><span><b>Share something to study.</b> A note, a flashcard deck or a question set.</span><a class="btn sm" href="#group/${g.id}/library" data-act="sgForm" data-f="note">Share</a></li>
    <li><span class="dot">2</span><span><b>Plan your first session.</b> Pick a time; everyone can RSVP.</span><a class="btn sm quiet" href="#group/${g.id}/sessions">Plan</a></li>
    <li><span class="dot">3</span><span><b>Start a challenge.</b> Same questions for everyone, one scoreboard.</span><a class="btn sm quiet" href="#group/${g.id}/challenges">Challenge</a></li></ol></section>` : ''}
  <section class="sec two"><div class="band"><div class="sech"><div><h2>Team goal this week</h2><p>Everyone's effort adds up</p></div></div>
    ${gl || gq ? `${gl ? `<p class="small"><b>${tl}</b> of ${gl} lessons</p>${meter(pct(Math.min(tl, gl), gl))}` : ''}${gq ? `<p class="small" style="margin-top:10px"><b>${tq}</b> of ${gq} practice questions</p>${meter(pct(Math.min(tq, gq), gq))}` : ''}
      <p class="small" style="margin-top:10px">${(!gl || tl >= gl) && (!gq || tq >= gq) ? 'Goal met. Great teamwork!' : 'Every lesson and question each member does this week counts.'}</p>`
    : `<p class="muted small">${g.owner ? 'Set a weekly goal for the whole group below.' : 'Your leader has not set a team goal yet.'} This week the group has done <b>${tl}</b> lessons and <b>${tq}</b> questions.</p>`}
    ${g.owner ? `<details style="margin-top:8px"><summary>${gl || gq ? 'Change' : 'Set'} the team goal</summary><form data-form="sgGoal" data-id="${g.id}" class="row" style="margin-top:8px"><div><label for="sgl">Lessons a week</label><input id="sgl" name="lessons" type="number" min="0" max="1000" value="${gl || ''}" placeholder="e.g. ${Math.max(5, members.length * 3)}" style="width:8em"></div><div><label for="sgq">Questions a week</label><input id="sgq" name="questions" type="number" min="0" max="10000" value="${gq || ''}" placeholder="e.g. ${Math.max(50, members.length * 40)}" style="width:8em"></div><button class="btn sm" style="align-self:end">Save goal</button></form></details>` : ''}</div>
  <div class="band">${sgNextBits(g, sessions, shares, true)}</div></section>
  <section class="sec band"><h2>This week</h2><table class="stack"><thead><tr><th>Member</th><th class="num">Lessons</th><th class="num">Questions</th><th class="num">Days active</th><th class="num">Streak</th><th class="num">Badges</th></tr></thead><tbody>
    ${board.map((m, k) => `<tr${m.me ? ' class="me"' : ''}><td>${k < 3 && (m.week.lessons || m.week.questions) ? ['🥇', '🥈', '🥉'][k] + ' ' : ''}${esc(m.name)}${m.me ? ' (you)' : ''}${m.role === 'owner' ? ' <span class="tag">Leader</span>' : ''}<br><span class="tiny muted">Last active ${ago(m.lastActive)}</span></td><td class="num" data-l="Lessons">${m.week.lessons || 0}</td><td class="num" data-l="Questions">${m.week.questions || 0}</td><td class="num" data-l="Days active">${m.week.days || 0}/7</td><td class="num" data-l="Streak">${m.streak}</td><td class="num" data-l="Badges">${m.badges}</td></tr>`).join('')}</tbody></table>
    <p class="tiny muted">Members see only weekly effort, streaks and badge counts, never scores or answers. Numbers update when each member's app syncs. <button class="link ilink" data-act="syncNow">Sync mine now</button></p></section>`;
}
function sgNextBits(g, sessions, shares, inner){
  const nx = sessions.find(s => s.starts + s.mins * 6e4 > Date.now()), ch = shares.find(s => s.kind === 'set');
  const html = `<h2>Next up</h2>${nx ? `<p><b>${esc(nx.title)}</b><br><span class="small muted">${esc(gWhen(nx.starts))} · ${nx.mins} min · ${nx.going} going</span></p><div class="row"><a class="btn sm quiet" href="#group/${g.id}/sessions">See sessions</a></div>` : `<p class="muted small">No study session planned.${canShare(g) ? ` <a href="#group/${g.id}/sessions">Plan one</a>` : ''}</p>`}
    ${ch ? `<p style="margin-top:14px"><b>Newest challenge:</b> ${esc(ch.title)}<br><span class="small muted">${ch.tries} tr${ch.tries === 1 ? 'y' : 'ies'}${ch.due ? ' · due ' + esc(fmtDate(ch.due + 'T12:00')) : ''}${ch.myScore !== null && ch.myScore !== undefined ? ` · your score ${ch.myScore}/${ch.myTotal}` : ''}</span></p><a class="btn sm" href="#group/${g.id}/item/${ch.id}">${ch.myScore !== null && ch.myScore !== undefined ? 'See the scoreboard' : 'Take the challenge'}</a>` : ''}`;
  return inner ? html : (nx || ch ? `<section class="sec band">${html}</section>` : '');
}

/* Library */
function sgShareRow(g, s){
  const icon = {note:'📝', deck:'🗂️', set:'✅'}[s.kind];
  return `<li class="sgrow"><span aria-hidden="true">${icon}</span> <a href="#group/${g.id}/item/${s.id}"><b>${esc(s.title)}</b></a> <span class="tag">${KIND_LABEL[s.kind]}</span>${s.due ? ` <span class="tag ${s.due < localDay() ? '' : 'warn'}">Due ${esc(fmtDate(s.due + 'T12:00'))}</span>` : ''}
    <br><span class="small muted">${s.mine ? 'You' : esc(s.name)} · ${esc(fmtDate(new Date(s.created).toISOString()))}${s.course && byId(s.course) ? ' · ' + esc(byId(s.course).title) : ''}${s.kind === 'set' ? ` · ${s.tries} tr${s.tries === 1 ? 'y' : 'ies'}${s.myScore !== null && s.myScore !== undefined ? ` · you: ${s.myScore}/${s.myTotal}` : ''}` : ''}</span>
    <span class="sgacts">${s.mine || g.owner ? `<button class="link tiny" data-act="sgDelShare" data-id="${g.id}" data-s="${s.id}">Remove</button>` : `<button class="link tiny" data-act="sgReport" data-id="${g.id}" data-k="share" data-s="${s.id}">Report</button>`}</span></li>`; }
function sgLibrary(g){
  const sh = G.cur.shares, f = GX.filter, list = sh.filter(s => f === 'all' || s.kind === f);
  return `<section class="band"><div class="sech"><div><h2>Library</h2><p>${sh.length} shared item${sh.length === 1 ? '' : 's'}</p></div>
    ${canShare(g) ? `<div class="row"><button class="btn sm" data-act="sgForm" data-f="note">Share a note</button><button class="btn sm quiet" data-act="sgForm" data-f="deck">Share flashcards</button><button class="btn sm quiet" data-act="sgForm" data-f="set">Share a question set</button></div>` : ''}</div>
    ${GX.form && canShare(g) ? sgShareForm(g) : ''}
    <div class="row" role="group" aria-label="Show" style="margin:10px 0">${[['all', 'Everything'], ['note', 'Notes'], ['deck', 'Flashcards'], ['set', 'Question sets']].map(([k, l]) => `<button class="chip" data-act="sgFilter" data-f="${k}" aria-pressed="${f === k}">${l}</button>`).join('')}</div>
    ${list.length ? `<ul class="list">${list.map(s => sgShareRow(g, s)).join('')}</ul>` : `<p class="muted">${sh.length ? 'Nothing of this kind yet.' : canShare(g) ? 'Nothing shared yet. Be the first: share a note from a lesson, a flashcard deck, or a question set.' : 'Your teacher has not shared anything yet.'}</p>`}
    <p class="tiny muted">${g.kind === 'class' ? 'Your teacher shares study material here.' : 'Everything shared is checked for personal information and unkind language. Question sets use questions from McLearn courses.'}</p></section>`;
}
function sgCourseOpts(sel, need){ return courses.filter(c => !need || nQuestions(c) >= 3).map(c => opt(c.id, sel, c.title)).join(''); }
function sgShareForm(g){
  const k = GX.form, d = GX.draft, notes = Object.entries(S.lessonNotes).filter(([key, v]) => v && String(v).trim() && !key.startsWith('apply:') && byId(key.split(':')[0]));
  const close = `<button type="button" class="btn quiet" data-act="sgForm" data-f="">Cancel</button>`;
  if (k === 'note') return `<form data-form="sgShare" data-id="${g.id}" data-k="note" class="form sgform"><h3 style="grid-column:1/-1;margin:0">Share a note</h3>
    ${notes.length ? `<div style="grid-column:1/-1"><label for="sgfrom">Start from one of my lesson notes (optional)</label><select id="sgfrom" data-act="sgFromNote"><option value="">Write a new note</option>${notes.map(([key]) => { const [cid, i] = key.split(':'), c = byId(cid), l = c.lessons[+i]; return opt(key, d.from || '', `${c.title} · ${l ? l.title : 'Lesson ' + (+i + 1)}`); }).join('')}</select></div>` : ''}
    <div><label for="sgt">Title</label><input id="sgt" name="title" maxlength="80" required value="${esc(d.title || '')}" placeholder="For example: Unit 2 key ideas"></div>
    <div><label for="sgc">Course (optional)</label><select id="sgc" name="course"><option value="">No course</option>${sgCourseOpts(d.course || '')}</select></div>
    <div style="grid-column:1/-1"><label for="sgx">Note</label><textarea id="sgx" name="text" maxlength="4000" required rows="7" placeholder="What should the group remember? Summaries, memory tricks, worked examples…">${esc(d.text || '')}</textarea></div>
    <input type="hidden" name="lesson" value="${d.lesson ?? ''}"><div class="row" style="grid-column:1/-1"><button class="btn">Share with the group</button>${close}</div></form>`;
  if (k === 'deck') { const fill = courses.filter(c => c.lessons && c.lessons.some(l => (l.terms || []).length) || FULL[c.id]);
    return `<form data-form="sgShare" data-id="${g.id}" data-k="deck" class="form sgform"><h3 style="grid-column:1/-1;margin:0">Share flashcards</h3>
    <div><label for="sgt">Deck title</label><input id="sgt" name="title" maxlength="80" required value="${esc(d.title || '')}" placeholder="For example: ACT grammar rules"></div>
    <div><label for="sgc">Course (optional)</label><select id="sgc" name="course"><option value="">No course</option>${sgCourseOpts(d.course || '')}</select></div>
    <div style="grid-column:1/-1"><label for="sgx">Cards: one per line, with an equals sign between the front and the back</label><textarea id="sgx" name="cards" rows="9" maxlength="40000" required placeholder="Phoneme = the smallest unit of sound&#10;Morpheme = the smallest unit of meaning">${esc(d.cards || '')}</textarea>
    <p class="tiny muted">Up to 60 cards. Or fill it from a course's key terms, then edit: <select id="sgfill" aria-label="Course to take key terms from" style="width:auto;display:inline-block"><option value="">Choose a course</option>${fill.map(c => opt(c.id, '', c.title)).join('')}</select> <button type="button" class="btn sm quiet" data-act="sgFill">Fill from key terms</button></p></div>
    <div class="row" style="grid-column:1/-1"><button class="btn">Share the deck</button>${close}</div></form>`; }
  return `<form data-form="sgShare" data-id="${g.id}" data-k="set" class="form sgform"><h3 style="grid-column:1/-1;margin:0">Share a question set or challenge</h3>
    <div><label for="sgc">Course</label><select id="sgc" name="course" required>${sgCourseOpts(d.course || '', true)}</select></div>
    <div><label for="sgn">How many questions</label><select id="sgn" name="n">${[5, 10, 15, 20, 30].map(n => opt(String(n), d.n || '10', n + ' questions')).join('')}</select></div>
    <div><label for="sgsrc">Which questions</label><select id="sgsrc" name="src">${opt('random', d.src || 'random', 'A random mix from the course')}${opt('missed', d.src, 'Ones I missed (great for "help me with these")')}</select></div>
    <div><label for="sgdue">Due date (optional)</label><input id="sgdue" name="due" type="date" min="${localDay()}" value="${esc(d.due || '')}"></div>
    <div style="grid-column:1/-1"><label for="sgt">Title (optional)</label><input id="sgt" name="title" maxlength="80" value="${esc(d.title || '')}" placeholder="For example: Friday challenge"></div>
    <p class="tiny muted" style="grid-column:1/-1;margin:0">Everyone gets the same questions. Each person's first try goes on the group scoreboard; later tries are just practice.</p>
    <div class="row" style="grid-column:1/-1"><button class="btn">Share the set</button>${close}</div></form>`;
}
function sgChallenges(g){
  const sets = G.cur.shares.filter(s => s.kind === 'set'), open = sets.filter(s => s.myScore === null || s.myScore === undefined), done = sets.filter(s => !open.includes(s));
  return `<section class="band"><div class="sech"><div><h2>Challenges</h2><p>Same questions for everyone. ${g.kind === 'class' ? 'Your teacher sees every score.' : 'First tries go on the scoreboard.'}</p></div>${canShare(g) ? `<a class="btn sm" href="#group/${g.id}/library" data-act="sgForm" data-f="set">Start a challenge</a>` : ''}</div>
    <h3>To do (${open.length})</h3>${open.length ? `<ul class="list">${open.map(s => sgShareRow(g, s)).join('')}</ul>` : '<p class="muted small">You are all caught up.</p>'}
    ${done.length ? `<h3>Finished (${done.length})</h3><ul class="list">${done.map(s => sgShareRow(g, s)).join('')}</ul>` : ''}</section>`;
}

/* One shared item */
function sgItem(g, sid){
  if (!GX.item || GX.item.share.id !== sid) { if (!GX.itemErr && GX.loading !== sid) { GX.loading = sid; api(`groups/${g.id}/shares/${sid}`).then(j => { GX.loading = null; GX.item = j; GX.fc = null; redraw(); }).catch(e => { GX.loading = null; GX.itemErr = e.message; redraw(); }); }
    return GX.itemErr ? `<section class="band"><p class="note">${esc(GX.itemErr)}</p><a class="btn" href="#group/${g.id}/library" data-act="sgClearErr">Back to the library</a></section>` : '<p class="muted" role="status">Opening…</p>'; }
  const {share:s, scores, board} = GX.item, c = s.course && byId(s.course), back = `<p class="small"><a href="#group/${g.id}/${s.kind === 'set' ? 'challenges' : 'library'}">Back to ${s.kind === 'set' ? 'challenges' : 'the library'}</a></p>`;
  const meta = `<p class="small muted">${KIND_LABEL[s.kind]} shared by ${s.mine ? 'you' : esc(s.name)} · ${esc(fmtDate(new Date(s.created).toISOString()))}${c ? ` · <a href="#course-${c.slug}">${esc(c.title)}</a>` : ''}</p>`;
  const acts = `<div class="row sgitemacts">${s.mine || g.owner ? `<button class="btn sm ghost" data-act="sgDelShare" data-id="${g.id}" data-s="${s.id}">Remove from the library</button>` : `<button class="btn sm ghost" data-act="sgReport" data-id="${g.id}" data-k="share" data-s="${s.id}">Report</button>`}</div>`;
  if (s.kind === 'note') { const lk = c && s.data.lesson !== null && s.data.lesson !== undefined && c.lessons[s.data.lesson];
    return `${back}<article class="band reading"><h2>${esc(s.title)}</h2>${meta}<div class="sgnote">${esc(s.data.text)}</div>
      <div class="row" style="margin-top:14px"><button class="btn sm" data-act="sgCopyNote">Copy</button>${lk ? `<button class="btn sm quiet" data-act="sgKeepNote">Add to my notes for this lesson</button><a class="btn sm quiet" href="#lesson-${c.slug}-${s.data.lesson}">Open the lesson</a>` : ''}<button class="btn sm quiet" data-act="sgDlNote">Download</button></div></article>${acts}`; }
  if (s.kind === 'deck') return `${back}<section class="band"><h2>${esc(s.title)}</h2>${meta}${sgDeck(s)}</section>${acts}`;
  const n = s.data.items.length, mine = scores.find(x => x.me);
  return `${back}<section class="band"><h2>${esc(s.title)}</h2>${meta}<p>${n} questions${s.due ? ` · due ${esc(fmtDate(s.due + 'T12:00'))}` : ''}</p>
    ${mine ? `<p class="ok">Your first try: <b>${mine.score}/${mine.total}</b> (${pct(mine.score, mine.total)}%). You can practice it again; only your first try counts on the board.</p>` : '<p>Answer at your own pace. You get an explanation after each question, and you can go back to earlier questions.</p>'}
    ${c ? `<div class="row"><button class="btn" data-act="sgTake" data-id="${g.id}" data-s="${s.id}">${mine ? 'Practice it again' : 'Start the challenge'}</button></div>` : '<p class="note">This course is not in your copy of the app yet. Refresh the page to update.</p>'}</section>
  <section class="sec band"><h2>${board ? 'Scoreboard' : 'Your score'}</h2>${scores.length ? `<table class="stack"><thead><tr><th>${board ? 'Rank' : ''}</th><th>Member</th><th class="num">Score</th><th>When</th></tr></thead><tbody>${scores.map((x, k) => `<tr${x.me ? ' class="me"' : ''}><td>${board ? (k < 3 ? ['🥇', '🥈', '🥉'][k] : k + 1) : ''}</td><td>${esc(x.name)}${x.me ? ' (you)' : ''}</td><td class="num" data-l="Score">${x.score}/${x.total} (${pct(x.score, x.total)}%)</td><td class="small" data-l="When">${esc(ago(new Date(x.created).toISOString()))}</td></tr>`).join('')}</tbody></table>` : '<p class="muted">No one has finished it yet.</p>'}
    <p class="tiny muted">Informal practice results, not official scores.${board ? '' : ' In a class, only your teacher sees everyone\'s scores.'}</p></section>${acts}`;
}
function sgDeck(s){
  const cards = s.data.cards || []; if (!GX.fc || GX.fc.id !== s.id) GX.fc = {id:s.id, order:cards.map((_, i) => i), i:0, shown:false, mark:{}};
  const F = GX.fc;
  if (F.i >= cards.length) { const still = F.order.filter(i => F.mark[i] === 'learn'), known = F.order.filter(i => F.mark[i] === 'know').length;
    return `<div class="qbox"><h3>Deck finished</h3><div class="score">${known}/${cards.length}</div><p>${still.length ? `${still.length} card${still.length === 1 ? '' : 's'} to keep practicing.` : 'You knew every card you marked. Nice.'}</p>
    <div class="row">${still.length ? `<button class="btn" data-act="sgDeck" data-d="still">Practice the ${still.length} again</button>` : ''}<button class="btn quiet" data-act="sgDeck" data-d="shuffle">Shuffle and start over</button><button class="btn ghost" data-act="sgDeck" data-d="back">Go back through the cards</button></div>
    ${still.length ? `<h3 style="margin-top:16px">Still learning</h3><ul class="list">${still.map(i => `<li><b>${esc(cards[i].f)}</b> — ${esc(cards[i].b)}</li>`).join('')}</ul>` : ''}</div>`; }
  const k = F.order[F.i], x = cards[k];
  return `<div class="qbox sgdeck"><div class="row" style="justify-content:space-between"><span class="muted small">Card ${F.i + 1} of ${F.order.length}</span>${F.mark[k] ? `<span class="tag">${F.mark[k] === 'know' ? 'Marked: I knew it' : 'Marked: still learning'}</span>` : ''}</div>${meter(pct(F.i, F.order.length))}
    <div class="flash ${F.shown ? 'on' : ''}" style="margin-top:10px"><div class="front"><span class="tag">Front</span><p class="qtext" tabindex="-1" style="font-size:1.25rem;font-weight:700">${esc(x.f)}</p></div>${F.shown ? `<div class="back"><p>${esc(x.b)}</p></div>` : ''}</div>
    ${F.shown ? `<div class="row"><button class="btn" data-act="sgDeck" data-d="know" id="sgknow">I knew it</button><button class="btn quiet" data-act="sgDeck" data-d="learn">Still learning</button></div>` : `<button class="btn" data-act="sgDeck" data-d="flip" id="sgflip">Turn the card</button>`}
    <div class="row" style="margin-top:10px"><button class="btn sm ghost" data-act="sgDeck" data-d="prev" data-qb="prev" ${F.i ? '' : 'disabled'}>Previous card</button><button class="btn sm ghost" data-act="sgDeck" data-d="next" data-qb="next">${F.i + 1 === F.order.length ? 'Finish' : 'Skip to next'}</button><button class="btn sm ghost" data-act="sgDeck" data-d="shuffle">Shuffle</button></div>
    <p class="tiny muted">Say the answer out loud or in your head, then turn the card. Keyboard: P previous, N next.</p></div>`;
}

/* Sessions */
function sgSessions(g){
  const ss = G.cur.sessions, d = new Date(Date.now() + 864e5), dd = localDay(d);
  return `<section class="band"><div class="sech"><div><h2>Study sessions</h2><p>${ss.length ? ss.length + ' coming up' : 'Nothing planned yet'}</p></div></div>
    ${ss.length ? `<ul class="list">${ss.map(s => { const live = s.starts <= Date.now() + 9e5 && s.starts + s.mins * 6e4 > Date.now(), link = s.place && MEET_RE.test(s.place);
      return `<li class="sgrow sgses"><div class="sgdate" aria-hidden="true"><b>${esc(new Date(s.starts).toLocaleDateString(undefined, {month:'short'}))}</b><span>${new Date(s.starts).getDate()}</span></div><div style="flex:1"><b>${esc(s.title)}</b>${live ? ' <span class="tag warn">Happening now</span>' : ''}<br>
      <span class="small">${esc(gDay(s.starts))}, ${esc(gTime(s.starts))} · ${s.mins} min</span><br><span class="small muted">${s.place ? (link ? 'Video call' : esc(s.place)) + ' · ' : ''}${s.going} going · planned by ${s.mine ? 'you' : esc(s.name)}</span>
      <div class="row" style="margin-top:6px"><button class="btn sm ${s.rsvp ? 'quiet' : ''}" data-act="sgRsvp" data-id="${g.id}" data-s="${s.id}" data-go="${s.rsvp ? 0 : 1}" aria-pressed="${!!s.rsvp}">${s.rsvp ? '✓ I\'m going' : 'I\'m going'}</button>${link ? `<a class="btn sm quiet" href="${esc(s.place)}" target="_blank" rel="noopener noreferrer">Join the video call</a>` : ''}<button class="btn sm ghost" data-act="sgIcs" data-s="${s.id}">Add to calendar</button>
      ${s.mine || g.owner ? `<button class="link tiny" data-act="sgDelSes" data-id="${g.id}" data-s="${s.id}">Cancel session</button>` : `<button class="link tiny" data-act="sgReport" data-id="${g.id}" data-k="session" data-s="${s.id}">Report</button>`}</div></div></li>`; }).join('')}</ul>` : `<p class="muted">${canShare(g) ? 'Plan a time to study together. Everyone gets it in their schedule.' : 'Your teacher has not planned a session yet.'}</p>`}</section>
  ${canShare(g) ? `<section class="sec band"><h2>Plan a session</h2><form data-form="sgSes" data-id="${g.id}" class="form">
    <div style="grid-column:1/-1"><label for="sst">What will you study?</label><input id="sst" name="title" maxlength="80" required placeholder="For example: Unit 3 review and practice set"></div>
    <div><label for="ssd">Date</label><input id="ssd" name="date" type="date" required min="${localDay()}" value="${dd}"></div><div><label for="ssh">Start time</label><input id="ssh" name="time" type="time" required value="${esc((typeof EN === 'function' && EN().time) || '19:00')}"></div>
    <div><label for="ssm">Length</label><select id="ssm" name="mins">${[30, 45, 60, 90, 120].map(n => opt(String(n), '60', n < 60 ? n + ' minutes' : n === 60 ? '1 hour' : n / 60 + ' hours')).join('')}</select></div>
    <div><label for="ssp">Where (optional)</label><input id="ssp" name="place" maxlength="300" placeholder="A Meet, Zoom, Teams or Jitsi link, or a public place"></div>
    <div style="grid-column:1/-1" class="row"><button class="btn">Plan it</button></div></form>
    <p class="tiny muted">Times show in each member's own time zone. For safety, meet in a video call or a public place such as a library. Never share a home address.</p></section>` : ''}`;
}
function sgIcs(s){
  const z = t => new Date(t).toISOString().replace(/[-:]/g, '').replace(/\.\d+/, ''), e = t => String(t).replace(/[\\,;]/g, m => '\\' + m).replace(/\n/g, '\\n');
  const L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//McLearn Media//Learning HQ//EN', 'BEGIN:VEVENT', `UID:${s.id}@mclearn-learn`, `DTSTAMP:${z(Date.now())}`, `DTSTART:${z(s.starts)}`, `DTEND:${z(s.starts + s.mins * 6e4)}`,
    `SUMMARY:${e(s.title + ' (' + (s.gname || G.cur.group.name) + ')')}`, ...(s.place ? [`LOCATION:${e(s.place)}`] : []), `DESCRIPTION:${e('McLearn study group session. Open ' + location.origin + location.pathname + '#group/' + (s.group_id || G.cur.group.id) + '/sessions')}`, 'END:VEVENT', 'END:VCALENDAR'];
  dl('mclearn-study-session.ics', L.join('\r\n'), 'text/calendar');
}

/* Wall */
function sgWall(g){
  const cls = g.kind === 'class', posts = G.cur.posts;
  return `<section class="band"><h2>${cls ? 'Announcements' : 'Message wall'}</h2>${!cls || g.owner ? `<form data-form="gPost" data-id="${g.id}" class="row"><label class="sr" for="gp">Message</label><input id="gp" name="text" maxlength="500" autocomplete="off" placeholder="${cls ? 'Post an announcement for the class' : 'Cheer someone on, ask a question, or plan a session'}" style="flex:3 1 220px"><button class="btn quiet">Post</button></form>` : ''}
    ${posts.length ? `<ul class="list sgwall" style="margin-top:12px">${posts.map(p => `<li><b>${esc(p.name)}</b> <span class="tiny muted">${esc(new Date(p.created).toLocaleString())}</span><br>${esc(p.text)}<br>
      ${p.mine || g.owner ? `<button class="link tiny" data-act="gDelPost" data-id="${g.id}" data-p="${p.id}">Delete</button>` : ''}${!p.mine ? ` <button class="link tiny" data-act="sgReport" data-id="${g.id}" data-k="post" data-s="${p.id}">Report</button>` : ''}</li>`).join('')}</ul>` : '<p class="muted small">No messages yet.</p>'}</section>
  ${cls ? '' : `<section class="sec band sgrules"><h2>Group rules</h2><ul class="list small">${G_RULES.map(r => `<li>${esc(r)}</li>`).join('')}</ul></section>`}`;
}

/* Members and safety */
function sgMembers(g){
  const ms = G.cur.members, rv = G.cur.review || [];
  return `${g.owner ? `<section class="band"><h2>Needs review (${rv.length})</h2>${rv.length ? `<p class="small muted">Members reported these. Items reported for personal information or safety, or by two members, are already hidden from the group.</p><ul class="list">${rv.map(r => sgReviewLi(r, g.id)).join('')}</ul>` : '<p class="muted small">Nothing has been reported. 👍</p>'}</section>` : ''}
  <section class="sec band"><h2>Members (${ms.length})</h2><ul class="list">${ms.map(m => `<li><b>${esc(m.name)}</b>${m.me ? ' (you)' : ''} ${m.role === 'owner' ? `<span class="tag">${g.kind === 'class' ? 'Teacher' : 'Leader'}</span>` : ''}<br><span class="tiny muted">@${esc(m.handle)} · last active ${ago(m.lastActive)}</span>${g.owner && !m.me ? ` <button class="link tiny" data-act="gRemove" data-id="${g.id}" data-u="${m.id}">Remove from the group</button>` : ''}</li>`).join('')}</ul></section>
  ${g.kind === 'study' ? `<section class="sec band sgrules"><h2>Group rules</h2><ul class="list small">${G_RULES.map(r => `<li>${esc(r)}</li>`).join('')}</ul>${g.owner ? '<p class="tiny muted">As leader, you can remove posts and members. McLearn staff can also see reports.</p>' : ''}</section>` : ''}`;
}
function sgReviewLi(r, gid){ const site = !gid;
  return `<li><span class="tag">${({post:'Message', share:'Shared item', session:'Session'})[r.kind]}</span>${r.hidden ? ' <span class="tag warn">Hidden</span>' : ''} ${site ? `<span class="small muted">in ${esc(r.groupName)}</span>` : ''}<br>
    <span class="small">By <b>${esc(r.author)}</b> · ${r.n} report${r.n === 1 ? '' : 's'}: ${esc(r.reasons.join(', '))}</span><blockquote class="sgquote">${esc(r.text)}</blockquote>
    <div class="row"><button class="btn sm quiet" data-act="sgMod" data-id="${gid || ''}" data-k="${r.kind}" data-s="${r.id}" data-a="restore">It's fine, show it</button><button class="btn sm" data-act="sgMod" data-id="${gid || ''}" data-k="${r.kind}" data-s="${r.id}" data-a="delete">Delete it</button><button class="btn sm ghost" data-act="sgMod" data-id="${gid || ''}" data-k="${r.kind}" data-s="${r.id}" data-a="remove">Delete and remove ${esc(r.author)}</button></div></li>`; }

/* Site review queue for McLearn staff */
V.modqueue = () => {
  const h = `<p class="small"><a href="#groups">Groups and classes</a></p><h1 tabindex="-1">Review queue</h1><p class="muted reading">Everything members have reported in any study group or class. Restore items that are fine; delete what breaks the rules, and remove people who do it on purpose.</p>`;
  if (!isStaffAcct()) return h + '<p class="note">Only McLearn staff accounts can see this page.</p>';
  if (!GX.q) { GX.q = {items:null}; api('mod/reports').then(j => { GX.q.items = j.items; redraw(); }).catch(e => { GX.q.err = e.message; redraw(); }); }
  if (GX.q.err) return h + `<p class="note">${esc(GX.q.err)}</p>`;
  if (!GX.q.items) return h + '<p class="muted" role="status">Loading…</p>';
  return h + `<section class="band"><div class="sech"><div><h2>Open reports (${GX.q.items.length})</h2></div><button class="btn sm quiet" data-act="sgQReload">Refresh</button></div>${GX.q.items.length ? `<ul class="list">${GX.q.items.map(r => sgReviewLi(r, '')).join('')}</ul>` : '<p class="muted">Nothing to review.</p>'}</section>`;
};

/* Report dialog: choose a reason, then send */
function sgReportDialog(gid, kind, id){
  const m = document.createElement('div'); m.className = 'modal';
  m.innerHTML = `<div role="dialog" aria-modal="true" aria-labelledby="rpt"><h2 id="rpt">Report this</h2><p class="small">It is hidden for you right away. The group leader reviews it, and McLearn staff can see it too. The person is not told who reported it.</p>
    <fieldset style="border:0;padding:0;margin:0"><legend class="sr">Reason</legend>${REPORT_REASONS.map(([k, l], i) => `<label class="check"><input type="radio" name="rr" value="${k}" ${i ? '' : 'checked'}><span>${esc(l)}</span></label>`).join('')}</fieldset>
    <p class="tiny muted">If someone is in danger, tell a trusted adult right away or call 911. In the U.S., call or text 988 for support at any time.</p>
    <div class="row"><button class="btn" data-y>Send report</button><button class="btn quiet" data-n>Cancel</button></div></div>`;
  const from = document.activeElement, close = () => { m.remove(); document.removeEventListener('keydown', key); if (from && from.isConnected) from.focus(); }, key = e => { if (e.key === 'Escape') close(); };
  m.addEventListener('click', async e => { if (e.target === m || e.target.closest('[data-n]')) return close();
    if (e.target.closest('[data-y]')) { const reason = (m.querySelector('input[name=rr]:checked') || {}).value; close();
      try { const j = await api(`groups/${gid}/report`, {method:'POST', body:{kind, id, reason}}); toast(j.hidden ? 'Thank you. It is now hidden from the group while it is reviewed.' : 'Thank you. It is hidden for you, and the leader will review it.'); if (kind === 'share' && GX.item && GX.item.share.id === id) { GX.item = null; location.hash = `group/${gid}/library`; } await loadGroup(gid); redraw(); }
      catch (x) { toast(x.message); } } });
  document.addEventListener('keydown', key); document.body.appendChild(m); m.querySelector('input[name=rr]').focus();
}

/* ---------- Actions ---------- */
const sgReload = async gid => { await loadGroup(gid); redraw(); };
Object.assign(A, {
  sgForm(b){ GX.form = b.dataset.f || null; GX.draft = {}; if (b.tagName === 'A') { location.hash = b.getAttribute('href').slice(1); return; } redraw(); const f = $('.sgform input, .sgform select'); if (f) f.focus(); },
  sgFilter(b){ GX.filter = b.dataset.f; redraw(); },
  sgClearErr(b){ GX.itemErr = ''; location.hash = b.getAttribute('href').slice(1); },
  sgFromNote(t){ const key = t.value, d = GX.draft; d.from = key; if (key) { const [cid, i] = key.split(':'), c = byId(cid), l = c.lessons[+i]; Object.assign(d, {course:cid, lesson:+i, title:d.title || ('Notes: ' + (l ? l.title : 'Lesson ' + (+i + 1))).slice(0, 80), text:S.lessonNotes[key]}); } else Object.assign(d, {lesson:null, text:''}); redraw(); },
  sgFill(){ const id = ($('#sgfill') || {}).value; if (!id) { toast('Choose a course first.'); return; } const c = byId(id), go = () => { const ds = deck(c, 'all').slice(0, 60), ta = $('#sgx'), t = $('#sgt');
      if (!ds.length) { toast('That course has no key terms yet.'); return; } ta.value = ds.map(x => `${x.front} = ${x.back}`.replace(/\n/g, ' ')).join('\n'); if (t && !t.value) t.value = (c.title + ' key terms').slice(0, 80); const cs = $('#sgc'); if (cs) cs.value = c.id; toast(`Added ${ds.length} cards. Edit them before sharing.`); };
    const w = ensureFull(c); if (w) w.then(go, () => toast('That course could not be loaded. Check your connection.')); else go(); },
  async sgDelShare(b){ ask('Remove this from the group library? Scores on it are removed too.', async () => { try { await api(`groups/${b.dataset.id}/shares/${b.dataset.s}`, {method:'DELETE'}); GX.item = null; toast('Removed.'); location.hash = `group/${b.dataset.id}/library`; await sgReload(b.dataset.id); } catch (e) { toast(e.message); } }, 'Remove'); },
  sgReport(b){ sgReportDialog(b.dataset.id, b.dataset.k, b.dataset.s); },
  async sgMod(b){ const gid = b.dataset.id, a = b.dataset.a, go = async () => { try {
      const j = gid ? await api(`groups/${gid}/mod`, {method:'POST', body:{kind:b.dataset.k, id:b.dataset.s, action:a}}) : await api('mod/reports', {method:'POST', body:{kind:b.dataset.k, id:b.dataset.s, action:a}});
      toast(j.note || ({restored:'Shown again.', deleted:'Deleted.', removed:'Deleted, and the author was removed from the group.'})[j.done] || 'Done.'); if (gid) await sgReload(gid); else { GX.q = null; redraw(); } } catch (e) { toast(e.message); } };
    if (a === 'restore') go(); else ask(a === 'remove' ? 'Delete this item and remove its author from the group? They can only rejoin with the code.' : 'Delete this item for everyone?', go, a === 'remove' ? 'Delete and remove' : 'Delete'); },
  sgQReload(){ GX.q = null; redraw(); },
  async sgRsvp(b){ try { await api(`groups/${b.dataset.id}/sessions/${b.dataset.s}/rsvp`, {method:'POST', body:{going:b.dataset.go === '1'}}); GX.up.t = 0; await sgReload(b.dataset.id); } catch (e) { toast(e.message); } },
  sgIcs(b){ const s = G.cur.sessions.find(x => x.id === b.dataset.s) || GX.up.items.find(x => x.id === b.dataset.s); if (s) sgIcs(s); },
  sgDelSes(b){ ask('Cancel this session for everyone?', async () => { try { await api(`groups/${b.dataset.id}/sessions/${b.dataset.s}`, {method:'DELETE'}); GX.up.t = 0; toast('Session cancelled.'); await sgReload(b.dataset.id); } catch (e) { toast(e.message); } }, 'Cancel session'); },
  sgCopyNote(){ copy(GX.item.share.data.text, 'Note copied.'); },
  sgDlNote(){ const s = GX.item.share; dl(s.title.replace(/[^a-z0-9]+/gi, '-').slice(0, 60) + '.txt', `${s.title}\nShared by ${s.name} in a McLearn study group\n\n${s.data.text}\n`); },
  sgKeepNote(){ const s = GX.item.share, key = s.course + ':' + s.data.lesson, old = S.lessonNotes[key] || '';
    if (old.includes(s.data.text)) { toast('That note is already in your lesson notes.'); return; }
    S.lessonNotes[key] = (old ? old + '\n\n' : '') + `From ${s.name} (study group): ${s.data.text}`; save(); toast('Added to your notes for this lesson.'); },
  sgDeck(b){ const F = GX.fc, cards = GX.item.share.data.cards, d = b.dataset.d;
    if (d === 'flip') F.shown = true;
    else if (d === 'know' || d === 'learn') { F.mark[F.order[F.i]] = d; F.i++; F.shown = false; }
    else if (d === 'next') { F.i++; F.shown = false; }
    else if (d === 'prev') { F.i = Math.max(0, F.i - 1); F.shown = true; }
    else if (d === 'back') { F.i = 0; F.shown = true; }
    else if (d === 'shuffle') { Object.assign(F, {order:shuffle(cards.map((_, i) => i)), i:0, shown:false, mark:{}}); }
    else if (d === 'still') { Object.assign(F, {order:F.order.filter(i => F.mark[i] === 'learn'), i:0, shown:false, mark:{}}); }
    if (F.i >= F.order.length && d !== 'prev') log(`Studied a shared flashcard deck: ${GX.item.share.title}`);
    redraw(); const n = $(F.shown ? '#sgknow' : '#sgflip'); if (n) n.focus(); },
  sgTake(b){ const {share:s} = GX.item, c = byId(s.course); if (!c) return;
    const go = () => { const items = s.data.items.filter(qi => c.questions[qi]), sig = s.data.sigs || [], ok = items.filter(qi => { const k = s.data.items.indexOf(qi); return !sig[k] || sig[k] === qSig(c.questions[qi].q); });
      if (ok.length < 3) { toast('This set was made with an older version of the course. Ask for a new set.'); return; }
      P = newSession(c.slug, ok.map(qi => ({c:c.id, qi}))); const first = !GX.item.scores.some(x => x.me);
      P.challenge = {gid:b.dataset.id, sid:s.id, title:s.title, first, dropped:s.data.items.length - ok.length};
      if (P.challenge.dropped) toast(`${P.challenge.dropped} question${P.challenge.dropped === 1 ? ' was' : 's were'} updated in the course since this was shared, so ${P.challenge.dropped === 1 ? 'it is' : 'they are'} left out.`);
      location.hash = 'practice-' + c.slug; };
    const w = ensureFull(c); if (w) w.then(go, () => toast('This course could not be loaded. Check your connection and try again.')); else go(); }
});
/* Shared question sets: send the first score once the set is finished. */
{ const _nq = A.nextQ; A.nextQ = function(){ _nq.apply(this, arguments);
  if (P && P.challenge && P.done && !P.challenge.sent) { const ch = P.challenge; ch.sent = true;
    log(`Group challenge: ${P.score} of ${P.list.length}, ${ch.title}`); save();
    api(`groups/${ch.gid}/shares/${ch.sid}/score`, {method:'POST', body:{score:P.score, total:P.list.length}}).then(j => { ch.posted = j.first; toast(j.first ? 'Your score is on the group scoreboard.' : 'Practice round done. Your first try stays on the scoreboard.'); GX.item = null; if (G.cur) loadGroup(ch.gid); redraw(); })
      .catch(e => { ch.sent = false; ch.err = e.message; toast('Your score could not be sent: ' + e.message); redraw(); }); } }; }
AFTER.push(() => {
  const h = location.hash;
  if (/^#practice-/.test(h) && P && P.challenge && P.done && !$('#sgback')) { const box = $('#main .qbox'); if (box) box.insertAdjacentHTML('afterbegin', `<p id="sgback" class="ok small">Group challenge: <b>${esc(P.challenge.title)}</b>. ${P.challenge.err ? `Your score was not sent. <button class="link ilink" data-act="sgResend">Try again</button>` : P.challenge.first ? 'Your score goes on the group scoreboard.' : 'This was a practice round; your first try stays on the board.'} <a href="#group/${P.challenge.gid}/item/${P.challenge.sid}">See the scoreboard</a></p>`); }
  if (/^#practice-/.test(h) && P && P.challenge && !P.done && !$('#sgtag')) { const box = $('#main .qbox'); if (box) box.insertAdjacentHTML('afterbegin', `<p id="sgtag" class="tiny muted" style="margin:0 0 6px">Group challenge: ${esc(P.challenge.title)}</p>`); }
});
A.sgResend = () => { const ch = P && P.challenge; if (!ch) return; ch.err = ''; ch.sent = true; api(`groups/${ch.gid}/shares/${ch.sid}/score`, {method:'POST', body:{score:P.score, total:P.list.length}}).then(() => { toast('Score sent.'); redraw(); }).catch(e => { ch.sent = false; ch.err = e.message; toast(e.message); redraw(); }); };

/* Forms */
document.addEventListener('submit', async e => { const f = e.target, d = f.dataset.form; if (!['sgShare', 'sgSes', 'sgGoal'].includes(d)) return; e.preventDefault();
  const o = formObj(f), gid = f.dataset.id, btn = f.querySelector('button:not([type=button])'); if (btn) btn.disabled = true;
  try {
    if (d === 'sgGoal') { await api(`groups/${gid}/goal`, {method:'POST', body:{lessons:+o.lessons || 0, questions:+o.questions || 0}}); toast('Team goal saved.'); }
    if (d === 'sgSes') { const starts = +new Date(`${o.date}T${o.time}`); if (!(starts > Date.now() - 36e5)) { toast('Choose a time that has not passed.'); if (btn) btn.disabled = false; return; }
      await api(`groups/${gid}/sessions`, {method:'POST', body:{title:o.title, starts, mins:+o.mins, place:o.place}}); GX.up.t = 0; toast('Session planned. Members can RSVP now.'); }
    if (d === 'sgShare') { const k = f.dataset.k; let body;
      if (k === 'note') body = {kind:'note', title:o.title, course:o.course || null, text:o.text, lesson:o.lesson === '' || o.lesson === undefined ? null : +o.lesson};
      if (k === 'deck') { const cards = String(o.cards || '').split('\n').map(l => l.trim()).filter(Boolean).map(l => { const i = l.search(/\s*(=|\t|\s[-–—]\s)\s*/); if (i < 0) return null; const m = l.slice(i).match(/^\s*(=|\t|\s[-–—]\s)\s*/); return {f:l.slice(0, i).trim(), b:l.slice(i + m[0].length).trim()}; });
        if (cards.some(x => !x || !x.f || !x.b)) { toast('Each line needs a front and a back with an equals sign between them.'); if (btn) btn.disabled = false; return; }
        if (cards.length > 60) { toast('A deck can have up to 60 cards.'); if (btn) btn.disabled = false; return; }
        body = {kind:'deck', title:o.title, course:o.course || null, cards}; }
      if (k === 'set') { const c = byId(o.course), w = ensureFull(c); if (w) await w;
        const n = +o.n || 10, pool = o.src === 'missed' ? missedIn(c) : c.questions.map((_, i) => i);
        if (pool.length < 3) { toast(o.src === 'missed' ? 'You have fewer than 3 missed questions in this course. Choose "A random mix" instead.' : 'This course does not have enough questions yet.'); if (btn) btn.disabled = false; return; }
        const items = shuffle(pool.slice()).slice(0, n); body = {kind:'set', course:c.id, title:o.title || `${c.title}: ${items.length}-question ${o.src === 'missed' ? 'help set' : 'challenge'}`.slice(0, 80), items, sigs:items.map(qi => qSig(c.questions[qi].q)), due:o.due || null}; }
      await api(`groups/${gid}/shares`, {method:'POST', body}); GX.form = null; GX.draft = {}; log(`Shared ${k === 'note' ? 'a note' : k === 'deck' ? 'a flashcard deck' : 'a question set'} with a study group`); save(); toast('Shared with the group.'); }
    await sgReload(gid);
  } catch (x) { toast(x.message); if (btn) btn.disabled = false; } });

/* ---------- Badges for sharing and group challenges ---------- */
BADGES.push(['sharer', 'Generous', 'Share a note, deck or question set with a study group.', () => S.activity.some(a => /^Shared (a note|a flashcard deck|a question set) with a study group/.test(a.message))],
  ['challenger', 'Challenger', 'Finish a group challenge.', () => S.activity.some(a => /^Group challenge:/.test(a.message))]);

/* ---------- My schedule and Home: upcoming group sessions ---------- */
if (typeof V.schedule === 'function') { const _sch = V.schedule; V.schedule = () => { loadUpcoming(); return _sch() + sgSchedSection(); }; }
function sgSchedSection(){
  if (!signedIn()) return `<section class="sec band"><h2>Group study sessions</h2><p class="muted small">Sign in and join a study group to see group sessions here. <a href="#groups">Groups and classes</a></p></section>`;
  const it = GX.up.items;
  return `<section class="sec band"><div class="sech"><div><h2>Group study sessions</h2><p>Next three weeks</p></div><a class="link" href="#groups">My groups</a></div>${it.length ? `<ul class="list">${it.map(s => sgUpLi(s) .replace('</li>', ` <button class="link tiny" data-act="sgIcs" data-s="${s.id}">Add to calendar</button></li>`)).join('')}</ul>` : `<p class="muted small">No group sessions planned. ${studyBlocked() ? '' : 'Plan one from a study group\'s Sessions tab.'}</p>`}</section>`;
}
AFTER.push(() => {
  const h = location.hash.slice(1) || 'home';
  if (h !== 'home' || !signedIn() || $('#homegs')) return; loadUpcoming();
  const s = GX.up.items.find(x => x.starts - Date.now() < 7 * 864e5); if (!s) return;
  const anchor = $('#homesched') || $('#main .bento'); if (!anchor) return;
  anchor.insertAdjacentHTML('afterend', `<section class="sec band" id="homegs"><div class="sech"><div><h2>Next group session</h2><p>${esc(s.gname)}</p></div><a class="link" href="#schedule">My schedule</a></div><ul class="list">${sgUpLi(s)}</ul></section>`);
});
/* Leaving a group page resets the open item and any half-filled form. */
window.addEventListener('hashchange', () => { if (!/^#group\//.test(location.hash)) { GX.form = null; GX.item = null; GX.itemErr = ''; GX.draft = {}; } else if (!/\/item\//.test(location.hash)) { GX.itemErr = ''; } });
/* Keyboard in a shared deck, as in every other question flow: P previous card, N next card. */
document.addEventListener('keydown', e => {
  if (/INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || e.target.isContentEditable || e.altKey || e.ctrlKey || e.metaKey || document.querySelector('.modal') || !/^#group\/[^/]+\/item\//.test(location.hash)) return;
  const k = e.key.toLowerCase(), b = k === 'p' ? document.querySelector('#main [data-qb=prev]') : k === 'n' ? document.querySelector('#main [data-qb=next]') : null;
  if (b && !b.disabled) { e.preventDefault(); b.click(); }
});
