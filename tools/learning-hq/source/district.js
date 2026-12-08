/* ===================== Schools and districts, and written work for teachers =====================
   School or district: a teacher sets it up and shares a staff code. Teachers join with the code and link
   their own classes. Everyone on the staff sees totals across all linked classes; an admin also sees every
   class's row; a teacher sees only their own rows. The school view never shows student names: those stay
   inside each class, where only that class's teacher sees them.
   Written work: in a course's "Written-response practice", a student can send a response to a class
   teacher, who scores it with the course's scoring guide and writes feedback the student then sees.
   Server routes: /api/orgs/* and /api/groups/<id>/submissions in functions/api/[[path]].js. */
I.school = '<path d="M3 21h18M5 21V10l7-5 7 5v11M9 21v-5h6v5M12 5V2l4 1.5L12 5"/>';
NAV.push(['school', 'School and district']);
const SD = {list:null, cur:null, at:0, err:'', subs:{}, subAt:{}, subErr:{}, loading:{}};
const isStaff = () => signedIn() && ['teacher', 'owner', 'instructor'].includes(CL.user.role);
async function loadOrgs(){ try { SD.list = (await api('orgs')).orgs; SD.err = ''; } catch (e) { SD.list = []; SD.err = e.message; } }
async function loadOrg(id){ try { SD.cur = await api('orgs/' + id); SD.at = Date.now(); SD.err = ''; } catch (e) { SD.cur = null; SD.err = e.message; } }
/* Shown data older than a few seconds is refreshed in the background, so coming back to a page shows current numbers. */
const stale = t => Date.now() - (t || 0) > 5000;
const pctCell = v => v === null || v === undefined ? '–' : v + '%';

V.school = () => {
  const head = `<h1 tabindex="-1">School and district</h1><p class="muted reading">Bring several classes together. A school or district shares one staff code: teachers join, link their classes, and see totals across every class. Admins also see each class's numbers. Student names never leave a class.</p>`;
  if (!signedIn()) return head + needSignIn('Schools and districts');
  if (!isStaff()) return head + `<section class="band"><p>Schools and districts are for teacher accounts. If you teach, switch your account type on the <a href="#account">Account</a> page.</p><p class="small muted">Students: join your teacher's class on <a href="#groups">Groups and classes</a>. Your school's view counts your class progress without showing your name.</p></section>`;
  if (SD.list === null) { loadOrgs().then(() => location.hash === '#school' && redraw()); return head + '<p class="muted" role="status">Loading…</p>'; }
  return head + `${SD.err ? `<p class="note">${esc(SD.err)}</p>` : ''}
  <section class="sec two"><div class="band"><h2>Join with a staff code</h2><form data-form="orgJoin" class="row"><label class="sr" for="oc">Staff code</label><input id="oc" name="code" maxlength="8" placeholder="For example Q4WN7R" autocapitalize="characters" style="flex:1 1 140px;text-transform:uppercase"><button class="btn">Join</button></form>
    <p class="tiny muted">Your school or district administrator shares this code. It is different from a class join code.</p></div>
  <div class="band"><h2>Set one up</h2><form data-form="orgNew" class="row"><label class="sr" for="on">Name</label><input id="on" name="name" maxlength="80" placeholder="For example: Lincoln Elementary" style="flex:2 1 180px">
    <label class="sr" for="ok">Type</label><select id="ok" name="kind" style="width:auto">${opt('school', 'school', 'School')}${opt('district', '', 'District')}</select><button class="btn quiet">Create</button></form>
    <p class="tiny muted">You become its admin. Share the staff code with other teachers. Free plan: up to 60 linked classes and 300 staff.</p></div></section>
  <section class="sec band"><h2>Your schools and districts</h2>${SD.list.length ? `<ul class="list">${SD.list.map(o => `<li><a href="#org/${o.id}"><b>${esc(o.name)}</b></a> <span class="tag">${o.kind === 'district' ? 'District' : 'School'}</span> <span class="tag">${o.role === 'admin' ? 'Admin' : 'Teacher'}</span><br><span class="muted small">${o.staff} staff · ${o.classes} linked class${o.classes === 1 ? '' : 'es'}</span></li>`).join('')}</ul>` : '<p class="muted">None yet. Join with a staff code, or set one up.</p>'}</section>
  <section class="sec band"><h2>How it works</h2><ol class="reading"><li>An admin sets up the school or district and shares the staff code.</li><li>Teachers join with the code, then link the classes they run on <a href="#groups">Groups and classes</a>.</li><li>The dashboard adds up progress, accuracy, assignment completion and written work across those classes, and shows which courses students use most.</li><li>Teachers score written work inside each class, where they can see their own students' names.</li></ol></section>`;
};

PV.org = id => {
  const back = '<p class="small"><a href="#school">School and district</a></p>';
  if (!signedIn()) return back + '<h1 tabindex="-1">School or district</h1>' + needSignIn('Schools and districts');
  if (!SD.cur || SD.cur.org.id !== id) { loadOrg(id).then(() => location.hash === '#org/' + id && redraw()); return back + `<h1 tabindex="-1">Loading…</h1>${SD.err ? `<p class="note">${esc(SD.err)}</p>` : ''}`; }
  if (stale(SD.at) && !SD.loading.org) { SD.loading.org = 1; loadOrg(id).then(() => { SD.loading.org = 0; if (location.hash === '#org/' + id) redraw(); }); }
  const {org:o, staff, classes, hidden, totals:t, courses:cs, myClasses, maxClasses} = SD.cur, link = `https://mclearn-media.pages.dev/learn/#orgjoin/${o.code || ''}`;
  const stat = (k, v, s) => `<div class="stat"><span>${k}</span><b>${v}</b><small>${s}</small></div>`;
  return back + `<div class="sech"><div><h1 tabindex="-1">${esc(o.name)}</h1><p>${o.kind === 'district' ? 'District' : 'School'} · you are ${o.admin ? 'an admin' : 'a teacher'}</p></div>
    <div class="row"><button class="btn sm quiet" data-act="orgRefresh" data-id="${o.id}">Refresh</button><button class="btn sm quiet" data-act="orgCsv">Download (CSV)</button>${o.admin ? `<button class="btn sm ghost" data-act="orgDelete" data-id="${o.id}">Delete</button>` : `<button class="btn sm ghost" data-act="orgLeave" data-id="${o.id}">Leave</button>`}</div></div>
  ${o.admin ? `<section class="band"><h2>Invite teachers</h2><p>Staff code: <b class="code">${esc(o.code)}</b></p><div class="row"><button class="btn sm" data-act="gCopy" data-t="${esc(link)}">Copy staff invite link</button><button class="btn sm quiet" data-act="gCopy" data-t="${esc(o.code)}">Copy code</button></div><p class="tiny muted">Only teacher accounts can join. Share it with staff only, not students.</p></section>` : ''}
  <div class="stats">${stat('Classes', t.classes, `${t.teachers} teacher${t.teachers === 1 ? '' : 's'} · up to ${maxClasses}`)}${stat('Students', t.students, `${t.active} active in the last 7 days`)}
    ${stat('Accuracy', pctCell(t.accuracy), `over ${t.questions.toLocaleString()} practice answers`)}${stat('Assignments done', pctCell(t.completion), 'of assigned work, across classes')}
    ${stat('Written work', t.written.graded + t.written.pending, `${t.written.graded} scored · ${t.written.pending} waiting`)}</div>
  <section class="sec band"><h2>Classes</h2>${classes.length ? `<div class="tablewrap"><table class="stack"><thead><tr><th>Class</th><th>Teacher</th><th class="num">Students</th><th class="num">Active this week</th><th class="num">Lessons per student</th><th class="num">Accuracy</th><th class="num">Assignments done</th><th class="num">Written work</th><th></th></tr></thead><tbody>
    ${classes.map(c => `<tr><td>${c.mine ? `<a href="#group/${c.id}"><b>${esc(c.name)}</b></a>` : `<b>${esc(c.name)}</b>`}</td><td data-l="Teacher">${esc(c.teacher)}</td><td class="num" data-l="Students">${c.students}</td><td class="num" data-l="Active this week">${c.active}</td>
      <td class="num" data-l="Lessons per student">${c.students ? Math.round(c.lessons / c.students * 10) / 10 : '–'}</td><td class="num" data-l="Accuracy">${pctCell(c.accuracy)}</td><td class="num" data-l="Assignments done">${c.assignments ? pctCell(c.completion) : '<span class="muted">none set</span>'}</td>
      <td class="num" data-l="Written work">${c.written.graded} scored${c.written.pending ? `, <b>${c.written.pending} waiting</b>` : ''}${c.written.avg !== null ? `<br><span class="tiny muted">average ${c.written.avg}%</span>` : ''}</td>
      <td>${o.admin || c.mine ? `<button class="link tiny" data-act="orgUnlink" data-id="${o.id}" data-g="${c.id}">Unlink</button>` : ''}</td></tr>`).join('')}</tbody></table></div>` : '<p class="muted">No classes of yours are linked yet.</p>'}
    ${hidden ? `<p class="small muted">${hidden} other class${hidden === 1 ? ' is' : 'es are'} counted in the totals above. Only admins see each class's row.</p>` : ''}</section>
  <section class="sec band"><h2>Link my classes</h2>${myClasses.length ? `<ul class="list">${myClasses.map(c => `<li><b>${esc(c.name)}</b> ${c.linked ? '<span class="tag">Linked</span>' : ''} <button class="btn sm ${c.linked ? 'ghost' : 'quiet'}" data-act="${c.linked ? 'orgUnlink' : 'orgLink'}" data-id="${o.id}" data-g="${c.id}">${c.linked ? 'Unlink' : 'Link to ' + (o.kind === 'district' ? 'district' : 'school')}</button></li>`).join('')}</ul>` : '<p class="muted">You have no classes yet. <a href="#groups">Create a class</a>, then link it here.</p>'}
    <p class="tiny muted">Linking shares your class's totals (counts and averages) with this ${o.kind}. Student names stay in your class.</p></section>
  <section class="sec band"><h2>Courses in use</h2>${cs.length ? `<div class="tablewrap"><table class="stack"><thead><tr><th>Course</th><th class="num">Students</th><th class="num">Finished</th><th class="num">Average progress</th><th class="num">Took a practice exam</th><th class="num">Average best exam</th></tr></thead><tbody>
    ${cs.map(c => `<tr><td>${byId(c.id) ? `<a href="#course-${byId(c.id).slug}">${esc(c.title)}</a>` : esc(c.title)}</td><td class="num" data-l="Students">${c.learners}</td><td class="num" data-l="Finished">${c.finished}</td><td class="num" data-l="Average progress">${meter(c.avgProgress)}<span class="tiny">${c.avgProgress}%</span></td><td class="num" data-l="Took a practice exam">${c.exams}</td><td class="num" data-l="Average best exam">${pctCell(c.avgExam)}</td></tr>`).join('')}</tbody></table></div>` : '<p class="muted">Course numbers appear once students in linked classes start courses and their apps sync.</p>'}</section>
  <section class="sec band"><h2>Staff</h2><table class="stack"><thead><tr><th>Name</th><th>Role</th><th class="num">Linked classes</th>${o.admin ? '<th></th>' : ''}</tr></thead><tbody>
    ${staff.map(s => `<tr><td><b>${esc(s.name)}</b>${s.me ? ' (you)' : ''}<br><span class="tiny muted">@${esc(s.handle)}</span></td><td data-l="Role">${s.role === 'admin' ? 'Admin' : 'Teacher'}</td><td class="num" data-l="Linked classes">${s.classes}</td>
      ${o.admin ? `<td>${s.me ? '' : `<button class="link tiny" data-act="orgRole" data-id="${o.id}" data-u="${s.id}" data-r="${s.role === 'admin' ? 'teacher' : 'admin'}">${s.role === 'admin' ? 'Make teacher' : 'Make admin'}</button> · <button class="link tiny" data-act="orgRemove" data-id="${o.id}" data-u="${s.id}">Remove</button>`}</td>` : ''}</tr>`).join('')}</tbody></table></section>
  <p class="tiny muted reading">Numbers come from each student's synced app and are self-recorded (students mark lessons complete). Practice and exam scores are informal, not official. This view shows counts and averages only; check your school's rules on student accounts and data before linking classes.</p>`;
};
PV.orgjoin = code => { if (!signedIn()) return `<h1 tabindex="-1">Join a school or district</h1><p>You've been invited to join a school or district on McLearn with the staff code <b>${esc(code)}</b>.</p>${needSignIn('Schools and districts')}`;
  api('orgs/join', {method:'POST', body:{code}}).then(j => { SD.list = null; location.replace('#org/' + j.id); }).catch(e => { $('#main').innerHTML = `<div class="band"><h1 tabindex="-1">Join a school or district</h1><p class="note">${esc(e.message)}</p><a class="btn" href="#school">School and district</a></div>`; });
  return '<h1 tabindex="-1">Joining…</h1>'; };

document.addEventListener('submit', async e => { const f = e.target, d = f.dataset.form; if (!['orgJoin', 'orgNew', 'wrGrade'].includes(d)) return; e.preventDefault(); const o = formObj(f);
  try {
    if (d === 'orgJoin') { const j = await api('orgs/join', {method:'POST', body:{code:o.code}}); SD.list = null; toast(`You joined ${j.name}.`); location.hash = 'org/' + j.id; return; }
    if (d === 'orgNew') { if (!String(o.name || '').trim()) { toast('Give it a name first.'); return; } const j = await api('orgs', {method:'POST', body:{name:o.name, kind:o.kind}}); SD.list = null; location.hash = 'org/' + j.id; return; }
    if (d === 'wrGrade') { await api(`groups/${f.dataset.g}/submissions/${f.dataset.s}/grade`, {method:'POST', body:{score:o.score, feedback:o.feedback}}); toast(o.score === '' ? 'Score cleared.' : 'Score and feedback saved. Your student sees them on the class page.'); await loadSubs(f.dataset.g); redraw(); }
  } catch (x) { toast(x.message); } });
Object.assign(A, {
  async orgRefresh(b){ await loadOrg(b.dataset.id); redraw(); },
  async orgLink(b){ try { await api(`orgs/${b.dataset.id}/classes`, {method:'POST', body:{group:b.dataset.g}}); await loadOrg(b.dataset.id); toast('Class linked.'); redraw(); } catch (e) { toast(e.message); } },
  async orgUnlink(b){ try { await api(`orgs/${b.dataset.id}/classes/${b.dataset.g}`, {method:'DELETE'}); await loadOrg(b.dataset.id); redraw(); } catch (e) { toast(e.message); } },
  async orgRole(b){ try { await api(`orgs/${b.dataset.id}/members/${b.dataset.u}`, {method:'PATCH', body:{role:b.dataset.r}}); await loadOrg(b.dataset.id); redraw(); } catch (e) { toast(e.message); } },
  orgRemove(b){ ask('Remove this teacher from the staff? Their classes are unlinked too.', async () => { try { await api(`orgs/${b.dataset.id}/members/${b.dataset.u}`, {method:'DELETE'}); await loadOrg(b.dataset.id); redraw(); } catch (e) { toast(e.message); } }, 'Remove'); },
  orgLeave(b){ ask('Leave this school or district? Your linked classes are unlinked.', async () => { try { await api(`orgs/${b.dataset.id}/leave`, {method:'POST'}); SD.list = null; SD.cur = null; location.hash = 'school'; } catch (e) { toast(e.message); } }, 'Leave'); },
  orgDelete(b){ ask('Delete this school or district for all staff? Classes themselves are not deleted; they are only unlinked.', async () => { try { await api(`orgs/${b.dataset.id}`, {method:'DELETE'}); SD.list = null; SD.cur = null; location.hash = 'school'; } catch (e) { toast(e.message); } }, 'Delete'); },
  orgCsv(){ const {org:o, classes, totals:t, courses:cs} = SD.cur, q = v => `"${String(v ?? '').replace(/"/g, '""')}"`;
    const rows = [[o.name + ' (' + o.kind + ')', 'Exported ' + localDay()].map(q).join(','), '', ['Class', 'Teacher', 'Students', 'Active this week', 'Lessons per student', 'Accuracy %', 'Assignments done %', 'Written scored', 'Written waiting', 'Written average %'].map(q).join(',')];
    classes.forEach(c => rows.push([c.name, c.teacher, c.students, c.active, c.students ? Math.round(c.lessons / c.students * 10) / 10 : '', c.accuracy ?? '', c.completion ?? '', c.written.graded, c.written.pending, c.written.avg ?? ''].map(q).join(',')));
    rows.push(['All linked classes', '', t.students, t.active, t.students ? Math.round(t.lessons / t.students * 10) / 10 : '', t.accuracy ?? '', t.completion ?? '', t.written.graded, t.written.pending, ''].map(q).join(','), '', ['Course', 'Students', 'Finished', 'Average progress %', 'Took a practice exam', 'Average best exam %'].map(q).join(','));
    cs.forEach(c => rows.push([c.title, c.learners, c.finished, c.avgProgress, c.exams, c.avgExam ?? ''].map(q).join(',')));
    dl(`${o.name.replace(/[^a-z0-9]+/gi, '-')}-summary-${localDay()}.csv`, rows.join('\n'), 'text/csv'); }
});

/* ---------- Written work inside a class ---------- */
async function loadSubs(gid){ try { SD.subs[gid] = (await api(`groups/${gid}/submissions`)).submissions; SD.subAt[gid] = Date.now(); SD.subErr[gid] = ''; } catch (e) { SD.subs[gid] = []; SD.subErr[gid] = e.message; } }
function writtenWork(g){
  const list = SD.subs[g.id];
  if (list !== undefined && stale(SD.subAt[g.id]) && !SD.loading[g.id]) { SD.loading[g.id] = 1; loadSubs(g.id).then(() => { SD.loading[g.id] = 0; if (location.hash === '#group/' + g.id) redraw(); }); }
  if (list === undefined) { if (!SD.loading[g.id]) { SD.loading[g.id] = 1; loadSubs(g.id).then(() => { SD.loading[g.id] = 0; if (location.hash === '#group/' + g.id) redraw(); }); } return '<section class="band"><h2>Written work</h2><p class="muted" role="status">Loading…</p></section>'; }
  const err = SD.subErr[g.id] ? `<p class="note">${esc(SD.subErr[g.id])}</p>` : '';
  const writing = courses.filter(c => EXAMS[c.id] && EXAMS[c.id].written);
  if (!g.owner) return `<section class="band"><h2>My written work</h2>${err}${list.length ? `<ul class="list">${list.map(s => { const c = byId(s.course);
      return `<li><b>${esc(s.title)}</b> <span class="tag ${s.score === null ? '' : 'ok'}">${s.score === null ? 'Waiting for your teacher' : `Scored ${s.score} of ${s.points}`}</span><br><span class="small muted">${esc(c ? c.title : s.course)} · sent ${esc(fmtDate(s.created))}${s.score === null ? ` · <button class="link tiny" data-act="wrUnsend" data-g="${g.id}" data-s="${s.id}">Take back</button>` : ''}</span>
      ${s.feedback ? `<div class="note" style="margin-top:6px"><b>Feedback:</b> ${esc(s.feedback)}</div>` : ''}</li>`; }).join('')}</ul>` : '<p class="muted">Nothing sent yet.</p>'}
    <p class="tiny muted">To send written work, open a course's <b>Written-response practice</b>${writing.length ? ` (for example <a href="#course-${writing[0].slug}">${esc(writing[0].title)}</a>)` : ''}, write your response and choose <b>Send to my teacher</b>. Sending it again before it is scored replaces the earlier copy.</p></section>`;
  const pend = list.filter(s => s.score === null);
  list.forEach(s => { const c = byId(s.course); if (c && FULL[c.id] && !c.full && !SD.loading['c' + c.id]) { SD.loading['c' + c.id] = 1; ensureFull(c).then(() => /^#group\//.test(location.hash) && redraw()).catch(() => {}); } });
  return `<section class="band"><h2>Written work${pend.length ? ` <span class="tag warn">${pend.length} to score</span>` : ''}</h2>${err}
    ${list.length ? list.map(s => { const c = byId(s.course), T = c && c.full && (c.written || [])[s.task]; const T2 = T && T.title === s.title ? T : null;
      return `<details class="band" style="box-shadow:none;margin:10px 0"${list.length === 1 ? ' open' : ''}><summary><b>${esc(s.name)}</b> <span class="tiny muted">@${esc(s.handle)}</span> · ${esc(s.title)} <span class="tag ${s.score === null ? 'warn' : 'ok'}">${s.score === null ? 'Needs a score' : `${s.score} of ${s.points}`}</span><br><span class="small muted">${esc(c ? c.title : s.course)} · sent ${esc(new Date(s.created).toLocaleString())} · ${wordCount(s.text)} words</span></summary>
        ${T2 ? `<details style="margin:8px 0"><summary>Show the prompt</summary>${paras(T2.prompt)}</details>` : ''}
        <h3>Response</h3><div class="reading">${paras(s.text)}</div>
        ${T2 ? `<h4>Scoring guide</h4>${guideTable(T2)}<details style="margin:8px 0"><summary>Show the model response</summary>${paras(T2.model)}${T2.notes ? `<p class="small"><b>What scorers look for:</b> ${esc(T2.notes)}</p>` : ''}</details>` : ''}
        <form data-form="wrGrade" data-g="${g.id}" data-s="${s.id}" class="form"><div><label for="ws-${s.id}">Score</label><select id="ws-${s.id}" name="score"><option value="">Not scored</option>${[...Array(s.points + 1)].map((_, p) => `<option value="${p}" ${s.score === p ? 'selected' : ''}>${p} of ${s.points}</option>`).join('')}</select></div>
          <div style="grid-column:1/-1"><label for="wf-${s.id}">Feedback for the student</label><textarea id="wf-${s.id}" name="feedback" rows="4" maxlength="2000" placeholder="One strength, one next step">${esc(s.feedback || '')}</textarea></div>
          <div class="row"><button class="btn">Save score and feedback</button><button type="button" class="btn ghost sm" data-act="wrUnsend" data-g="${g.id}" data-s="${s.id}">Delete</button></div></form></details>`; }).join('') : `<p class="muted">No written work yet. Students send it from a course's Written-response practice${writing.length ? `, in courses such as ${writing.slice(0, 3).map(c => esc(c.title)).join(', ')}` : ''}.</p>`}
    <p class="tiny muted">The scoring guides are McLearn practice guides, not official scores. Your score and feedback appear on the student's class page.</p></section>`;
}
A.wrUnsend = b => ask('Delete this written work from the class?', async () => { try { await api(`groups/${b.dataset.g}/submissions/${b.dataset.s}`, {method:'DELETE'}); await loadSubs(b.dataset.g); redraw(); } catch (e) { toast(e.message); } }, 'Delete');

/* "Send to my teacher" under each written task on a course page */
function sendToTeacher(c, i){
  if (!signedIn()) return '';
  if (G.list === null) { if (!SD.loading.gl) { SD.loading.gl = 1; loadGroups().then(() => { SD.loading.gl = 0; if (location.hash === '#course-' + c.slug) redraw(); }); } return ''; }
  const cls = G.list.filter(g => g.kind === 'class' && !g.mine); if (!cls.length) return '';
  return cls.length === 1 ? `<button class="btn quiet" data-act="wrSend" data-c="${c.id}" data-i="${i}" data-g="${cls[0].id}">Send to my teacher (${esc(cls[0].name)})</button>`
    : `<label class="sr" for="wrc-${i}">Class</label><select id="wrc-${i}" style="width:auto">${cls.map(g => opt(g.id, '', g.name)).join('')}</select><button class="btn quiet" data-act="wrSend" data-c="${c.id}" data-i="${i}">Send to my teacher</button>`;
}
A.wrSend = async b => { const c = byId(b.dataset.c), i = +b.dataset.i, T = c.written[i], text = ((S.wrDraft || {})[c.id + ':' + i] || '').trim(), gid = b.dataset.g || ($('#wrc-' + i) || {}).value;
  if (wordCount(text) < 5) { toast('Write your response first.'); return; }
  try { const j = await api(`groups/${gid}/submissions`, {method:'POST', body:{course:c.id, task:i, title:T.title, text, points:T.points}});
    delete SD.subs[gid]; log('Sent written work to my teacher: ' + T.title); save(); toast(j.updated ? 'Updated the copy your teacher has.' : 'Sent. Your score and feedback will appear on your class page.'); } catch (e) { toast(e.message); } };
