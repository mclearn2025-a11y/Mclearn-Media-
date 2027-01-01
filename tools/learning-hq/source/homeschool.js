/* ===================== Homeschool: a home school hub for parents =====================
   #homeschool  the hub: home school details, children, a parent PIN, this week at a glance.
   #hs/<child>  one child: subjects (McLearn courses or the parent's own), the weekly lesson plan, a quick daily
                log (attendance and hours), grades, work samples, printables with student copies and a
                parent-only answer key, a report card, a high school transcript, and finishing the school year.
   #homelaw     home school rules: Mississippi in plain language; other states get official sources (states.js). Not legal advice.
   #homecover   which subjects and grades McLearn covers today, and the gaps.
   Everything lives in S.home on this device (and in the learner's own account copy if they sync). Nothing is
   sent anywhere else. The parent PIN only hides answer keys and grade editing from children on a shared device;
   it is not a security lock. Children are listed by first name or nickname and grade only. */
I.homeschool = '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>';
NAV.push(['homeschool', 'Homeschool'], ['homelaw', 'Homeschool rules by state'], ['homecover', 'Homeschool subjects and gaps']);

const HS_DEF = {pinHash:'', pinSalt:'', school:{name:'', parent:'', state:'', county:'', year:'', start:'', end:'', targetDays:180, cut:[90, 80, 70, 60], creditHours:120},
  kids:[], logs:[], grades:[], samples:[], filed:{}};
const HS = {open:false, loading:{}};
function hsSet(){
  if (S.home && S.home === HS.ref) return S.home; // normalized once; a restore or sync brings a new object
  const h = S.home && typeof S.home === 'object' ? S.home : {}, o = {...HS_DEF, ...h};
  o.school = {...HS_DEF.school, ...(h.school && typeof h.school === 'object' ? h.school : {})};
  if (!Array.isArray(o.school.cut) || o.school.cut.length !== 4) o.school.cut = HS_DEF.school.cut.slice();
  ['kids', 'logs', 'grades', 'samples'].forEach(k => { if (!Array.isArray(o[k])) o[k] = []; });
  if (!o.filed || typeof o.filed !== 'object') o.filed = {};
  o.kids.forEach(k => { if (!Array.isArray(k.subjects)) k.subjects = []; if (!Array.isArray(k.record)) k.record = []; });
  if (!o.school.year) o.school.year = hsYearOf(new Date());
  S.home = o; HS.ref = o; return o;
}
function hsYearOf(d){ const y = d.getFullYear(); return d.getMonth() >= 6 ? `${y}-${y + 1}` : `${y - 1}-${y}`; }
const hsKid = id => hsSet().kids.find(k => k.id === id);
const hsSubj = (kid, sid) => kid && kid.subjects.find(s => s.id === sid);
const hsLocked = () => !!hsSet().pinHash && !HS.open;
const hsGate = () => { if (!hsLocked()) return true; toast('Unlock parent mode first.'); return false; };
const HS_GRADES = ['Pre-K', 'K', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', 'Adult'];
const hsGradeName = g => g === 'Pre-K' || g === 'K' || g === 'Adult' ? (g === 'K' ? 'Kindergarten' : g) : `Grade ${g}`;
const hsHigh = k => ['9', '10', '11', '12'].includes(k.grade);
const HS_AREAS = ['English language arts', 'Mathematics', 'Science', 'Social studies and history', 'Fine arts', 'Career and technical', 'Technology', 'World languages', 'Health and physical education', 'Electives and life skills', 'Personal finance', 'Test preparation'];

/* Where each McLearn course fits in a home school, and for whom. 'parent' marks courses for the parent-teacher. */
const HS_MAP = {
  financial_literacy:["Personal finance", "9-12", "Full high school personal finance course: budgeting, banking, credit, debt, taxes, benefits, investing, insurance and consumer protection, with a capstone financial action plan. Pair with Money Basics for extra depth."],
  money_basics:["Personal finance", "9-12", "Budgeting, paychecks, banking, saving, consumer skills and insurance. Part of a full personal finance credit with the Financial Literacy foundation course."],
  credit_debt:["Personal finance", "9-12", "Credit reports and scores, credit cards, loans, debt payoff and consumer rights. Adds depth to the Financial Literacy foundation course."],
  college_pay:["Personal finance", "11-12", "Paying for college or career training: FAFSA, grants, Mississippi aid, scholarships, student loans and repayment. Adds depth to the Financial Literacy foundation course."],
  investing_basics:["Personal finance", "10-12", "Investing and retirement basics: compound growth, risk, stocks, bonds and funds, retirement accounts, taxes and fraud protection. Adds depth to the Financial Literacy foundation course."],
  taxes101:["Personal finance", "9-12", "Income, payroll, sales and property taxes, paychecks and W-4s, filing a return, credits, side income and tax scams, with Mississippi taxes. Adds depth to the Financial Literacy foundation course."],
  small_biz_money:["Personal finance", "10-12", "Startup costs, business structures, pricing and break-even, cash flow, funding, business taxes and payroll, insurance and a business financial plan, with Mississippi rules. Pairs with the Entrepreneurship course."],
  act:['Test preparation', '10-12', 'ACT test preparation, with a timed practice exam. Often counted as an elective.'],
  sat:['Test preparation', '10-12', 'Digital SAT preparation with adaptive practice. Often counted as an elective.'],
  workkeys:['Career and technical', '11-12', 'Workplace math, reading and graphics skills for the ACT WorkKeys career readiness tests.'],
  entrepreneurship:['Career and technical', '9-12', 'Start and run a small business: ideas, customers, money and a real launch project.'],
  filmmaking:['Fine arts', '9-12', 'Plan, shoot and edit short films.'],
  music:['Fine arts', '9-12', 'Music creation, recording and the music business.'],
  publishing:['English language arts', '9-12', 'Writing and publishing: drafting, editing and releasing a book. Fits a writing or composition elective.'],
  thinking:['Study skills', '6-12', 'Patterns, logic, memory, planning and problem solving.'],
  prompting:['Technology', '6-12', 'Asking AI clear questions, checking answers and staying safe.'],
  ai:['Technology', '9-12', 'Using AI tools well and safely for school, work and projects.'],
  leadership:['Electives and life skills', '9-12', 'Leading yourself and others: goals, communication, teams and service.'],
  black_history:['Social studies and history', '9-12', 'Black history for high school, built from "Before Adam, Beyond the Chains", with its 36-week pacing.'],
  mental_wellness:['Health', '9-12', 'Stress, sleep, mood, asking for help and supporting others. Preview it first: it talks plainly about suicide prevention.'],
  substance_recovery:['Health', '9-12', 'Drugs, alcohol, overdose response and recovery. Preview it first and talk it through together.'],
  autism:['parent', '', 'For the parent-teacher of an autistic child: diagnosis, communication and AAC, sensory needs, IEP and 504 rights, and planning for adult life.'],
  for890:['parent', '', 'For the parent-teacher: how reading develops and how to teach phonics, fluency, vocabulary and comprehension.'],
  praxis5205:['parent', '', 'For the parent-teacher: teaching reading in the elementary years.'],
  praxis_plt:['parent', '', 'For the parent-teacher: planning lessons, managing learning time and checking understanding.'],
  praxis5355:['parent', '', 'For the parent-teacher of a child with a disability: supports, accommodations and progress monitoring.'],
  praxis5358:['parent', '', 'For the parent-teacher of an advanced or gifted learner.'],
  praxis5362:['parent', '', 'For the parent-teacher of a child learning English.']
};
/* What a complete K-12 home school needs that McLearn does not offer yet. */
const HS_GAPS = [
  ['Kindergarten to grade 5', 'School Day gives class periods, short video classes and practice in math, reading, spelling, science and social studies, plus hands-on art, music, P.E. and health. Add handwriting, plenty of real books and more science and history topics than the main ones here. Pre-K is not covered. (The parent can learn how to teach reading in Foundations of Reading 890 and Teaching Reading 5205.)'],
  ['Grades 6 to 8', 'School Day covers the main skills in math, English, science and social studies. Add novels, longer writing, labs and your state\'s history.'],
  ['High school', 'School Day has skill practice named for Algebra I, Geometry, Algebra II, precalculus and statistics, English, biology, chemistry, physics, history, government and economics. It is not a full credit course in any of them. Add a textbook or course, novels, essays and lab work before you count a credit.'],
  ['World languages', 'School Day has short language activities, and the language lessons help you begin. Add a full course for high school credit. What a graduate needs differs by state and by college.'],
  ['Health and physical education', 'School Day has a short activity most days. Add regular exercise and a fuller health course for high school.']
];

/* ---------- Dates, weeks, hours, grades ---------- */
const hsToday = () => localDay();
const hsDate = s => s ? new Date(s + 'T12:00') : null;
const hsInYear = d => { const sc = hsSet().school; return (!sc.start || d >= sc.start) && (!sc.end || d <= sc.end); };
const hsLogs = kid => hsSet().logs.filter(l => l.kid === kid.id);
const hsYearLogs = kid => hsLogs(kid).filter(l => hsInYear(l.date));
const hsDays = kid => new Set(hsYearLogs(kid).filter(l => !l.off).map(l => l.date)).size;
const hsMin = (kid, sid) => hsYearLogs(kid).filter(l => !sid || l.subj === sid).reduce((n, l) => n + (+l.min || 0), 0);
const hsGradeRows = (kid, sid) => hsSet().grades.filter(g => g.kid === kid.id && (!sid || g.subj === sid));
const hsAvg = (kid, sid) => { const g = hsGradeRows(kid, sid).filter(x => +x.max > 0); if (!g.length) return null;
  return Math.round(g.reduce((n, x) => n + (+x.score || 0), 0) / g.reduce((n, x) => n + (+x.max || 0), 0) * 100); };
const hsLetter = p => { if (p === null || p === undefined) return ''; const c = hsSet().school.cut; return p >= c[0] ? 'A' : p >= c[1] ? 'B' : p >= c[2] ? 'C' : p >= c[3] ? 'D' : 'F'; };
const HS_POINTS = {A:4, B:3, C:2, D:1, F:0};
const hsGPA = rows => { const r = rows.filter(x => HS_POINTS[x.letter] !== undefined && +x.credits > 0), cr = r.reduce((n, x) => n + +x.credits, 0);
  return cr ? (r.reduce((n, x) => n + HS_POINTS[x.letter] * +x.credits, 0) / cr).toFixed(2) : ''; };
const hsHours = m => (m / 60).toFixed(1).replace(/\.0$/, '');
/* Lessons planned for a week: the course's own pacing when it has one, otherwise spread evenly over the weeks. */
function hsWeekOf(s){ const st = hsDate(s.start || hsSet().school.start); if (!st) return 0; return Math.floor(Math.round((hsDate(hsToday()) - st) / 864e5) / 7); }  // whole days, so a new week starts in the morning, not at noon
function hsWeekLessons(s, w){
  const c = s.cid && byId(s.cid); if (!c || !c.full) return [];
  if (Array.isArray(c.pacing) && c.pacing.length) { const p = c.pacing.find(x => +x.week === w + 1); return p && Array.isArray(p.lessons) ? p.lessons.filter(i => c.lessons[i]) : []; }
  const n = c.lessons.length, W = Math.max(1, +s.weeks || 36); if (w < 0 || w >= W) return [];
  const a = Math.floor(w * n / W), b = Math.floor((w + 1) * n / W); const out = []; for (let i = a; i < b; i++) out.push(i); return out;
}
function hsLoad(kid){ // open the full content of every McLearn course a child takes, then redraw once
  const need = kid.subjects.map(s => s.cid && byId(s.cid)).filter(c => c && FULL[c.id] && !c.full && !HS.loading[c.id]);
  if (!need.length) return; need.forEach(c => HS.loading[c.id] = 1);
  Promise.allSettled(need.map(c => ensureFull(c))).then(() => { if (/^#(hs\/|homeschool)/.test(location.hash)) redraw(); });
}

/* ---------- Parent PIN (hides keys and grade editing on a shared device; not a security lock) ---------- */
async function hsHash(pin, salt){ const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(salt + ':' + pin)); return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join(''); }
const hsPinBox = () => { const h = hsSet();
  if (!h.pinHash) return `<section class="sec band"><h2>Parent PIN</h2><p class="small">Set a 4 to 8 digit PIN to keep answer keys, grade entry and settings away from children using this device. It is a simple lock for a shared device, not a password, and it is kept only on this device.</p>
    <form class="row" data-form="hsPinSet"><label class="sr" for="hpn">New parent PIN</label><input id="hpn" name="pin" inputmode="numeric" autocomplete="off" pattern="[0-9]{4,8}" maxlength="8" required placeholder="4 to 8 digits" style="max-width:12em"><button class="btn quiet">Set PIN</button></form></section>`;
  return HS.open ? `<p class="ok noprint">Parent mode is on. <button class="link ilink" data-act="hsLock">Lock parent mode</button> before handing the device to a child. <button class="link ilink" data-act="hsPinClear">Remove the PIN</button></p>`
    : `<section class="sec band noprint"><h2>Parent mode is locked</h2><p class="small">Children can see their plan, log their work and print student copies. Enter the parent PIN for answer keys, grades and settings.</p>
    <form class="row" data-form="hsPin"><label class="sr" for="hpu">Parent PIN</label><input id="hpu" name="pin" type="password" inputmode="numeric" autocomplete="off" maxlength="8" required placeholder="Parent PIN" style="max-width:12em"><button class="btn">Unlock</button></form>
    <p class="tiny muted">Forgot the PIN? A backup restore keeps it. To start over, the parent can erase the home school records in Settings on the Homeschool page after unlocking, or clear this site's data.</p></section>`; };

/* ---------- Hub ---------- */
V.homeschool = () => { const h = hsSet(), sc = h.school, lk = hsLocked();
  return `<h1 tabindex="-1">Homeschool</h1><p class="muted reading">Run your home school with McLearn: a weekly plan for each child, a quick daily log for attendance and hours, grades, work samples, printable worksheets with a parent-only answer key, report cards and a high school transcript. Free, and kept on this device.</p>
  <div class="note"><b>Not legal advice.</b> McLearn Media helps you plan and keep records. Home school rules are set by each state. ${sc.state === 'Mississippi' ? 'See <a href="#homelaw">Mississippi home school rules</a> for what the law asks, with official sources.' : 'Check your state\'s department of education for its current rules.'} McLearn Media is not a school, and its records are not accredited.</div>
  ${hsPinBox()}
  ${V.k12 ? `<section class="sec band k12-hs"><h2>Pre-K to 12 Practice</h2><p class="small">Math, reading, spelling, science and social studies for every grade, kindergarten to 12, with video classes, hints, read-aloud and a certificate of completion for each finished course. Each child you add below gets their own progress.</p><div class="row"><a class="btn" href="#k12">Open Pre-K to 12 Practice</a><a class="btn quiet" href="academy.html">Learning studio</a><a class="btn quiet" href="grade5.html">Grade 5 practice and tests</a></div></section>` : ''}
  <section class="sec band"><div class="sech"><div><h2>Your children</h2><p class="small muted">Use a first name or nickname. No birth dates or addresses are needed here.</p></div></div>
  ${h.kids.length ? `<div class="grid">${h.kids.map(k => { const d = hsDays(k), avg = hsAvg(k);
    return `<article class="card"><h3><a href="#hs/${esc(k.id)}">${esc(k.name)}</a></h3><p class="small muted">${esc(hsGradeName(k.grade))} · ${k.subjects.length} subject${k.subjects.length === 1 ? '' : 's'}</p>
    <p class="small">School days logged this year: <b>${d}</b>${sc.targetDays ? ` of ${sc.targetDays}` : ''}<br>Hours logged: <b>${hsHours(hsMin(k))}</b>${avg !== null ? `<br>Overall grade: <b>${avg}% ${hsLetter(avg)}</b>` : ''}</p>
    ${sc.targetDays ? meter(Math.min(100, pct(d, sc.targetDays))) : ''}<div class="row" style="margin-top:8px"><a class="btn sm" href="#hs/${esc(k.id)}">Open ${esc(k.name)}'s plan</a></div></article>`; }).join('')}</div>` : '<p class="muted">Add each child you teach at home to start their plan.</p>'}
  ${lk ? '' : `<form class="form" data-form="hsKid" style="margin-top:14px"><div><label for="hkn">Child's first name or nickname</label><input id="hkn" name="name" maxlength="30" required></div>
    <div><label for="hkg">Grade this year</label><select id="hkg" name="grade">${HS_GRADES.map(g => opt(g, '9', hsGradeName(g))).join('')}</select></div><div style="align-self:end"><button class="btn">Add child</button></div></form>`}</section>
  <section class="sec band"><h2>Home school details</h2>${lk ? `<p class="small">${esc(sc.name || 'Home school')}${sc.parent ? ' · ' + esc(sc.parent) : ''} · ${esc(sc.year)}${sc.start ? ` · ${esc(fmtDate(hsDate(sc.start)))} to ${sc.end ? esc(fmtDate(hsDate(sc.end))) : '…'}` : ''}</p>` : `
  <p class="small muted">These print on report cards, transcripts and records.</p>
  <form class="form" data-form="hsSchool"><div><label for="hsn">Home school name</label><input id="hsn" name="name" maxlength="80" value="${esc(sc.name)}" placeholder="For example: Oak Hill Home Academy"></div>
  <div><label for="hsp">Parent-teacher name</label><input id="hsp" name="parent" maxlength="60" value="${esc(sc.parent)}"></div>
  <div><label for="hst">State</label><input id="hst" name="state" maxlength="40" value="${esc(sc.state)}"></div>
  <div><label for="hsc">County or school district (optional)</label><input id="hsc" name="county" maxlength="60" value="${esc(sc.county)}"></div>
  <div><label for="hsy">School year</label><input id="hsy" name="year" maxlength="9" value="${esc(sc.year)}" placeholder="2026-2027"></div>
  <div><label for="hs1">First day</label><input id="hs1" name="start" type="date" value="${esc(sc.start)}"></div>
  <div><label for="hs2">Last day</label><input id="hs2" name="end" type="date" value="${esc(sc.end)}"></div>
  <div><label for="hsd">School days goal</label><input id="hsd" name="targetDays" type="number" min="0" max="366" value="${esc(sc.targetDays)}"></div>
  <div><label for="hsh">Hours for 1 high school credit</label><input id="hsh" name="creditHours" type="number" min="1" max="400" value="${esc(sc.creditHours)}"></div>
  <div><label for="hsg">Grade scale: lowest A, B, C, D (%)</label><input id="hsg" name="cut" maxlength="15" value="${esc(sc.cut.join(','))}" placeholder="90,80,70,60"></div>
  <div style="grid-column:1/-1"><button class="btn quiet">Save details</button></div></form>
  <p class="tiny muted">The school days goal is your own target. 180 days is the usual public school year, and a common guide is 120 to 180 hours of work for one high school credit. Choose what fits your family and your state's rules.</p>`}</section>
  <section class="sec band"><h2>More for home schools</h2><ul class="list">
  <li><a href="#overrides"><b>Move-ahead history and passing rules</b></a><br><span class="small muted">See each class a grown-up opened early, by whom and why.</span></li>
  <li><a href="#homelaw"><b>Mississippi home school rules</b></a><br><span class="small muted">The certificate of enrollment, who must file and when, with official sources.</span></li>
  <li><a href="#homecover"><b>Subjects and grades McLearn covers</b></a><br><span class="small muted">Which courses fit which subjects, courses for the parent-teacher, and what to add from elsewhere.</span></li>
  <li><a href="#classkit"><b>Class kit printables</b></a><br><span class="small muted">Syllabi, lesson plans, handouts, rubrics and more for every course.</span></li>
  <li><a href="#portfolio"><b>Portfolio</b></a> and <a href="#record"><b>study record</b></a><br><span class="small muted">Projects saved from courses, and a printable record of app study on this device.</span></li></ul></section>
  ${lk ? '' : `<section class="sec band noprint"><h2>Home school records</h2><p class="small">Home school records are part of this device's backup file (Settings, Download backup) and of your account copy if you sync. Keep a backup at the end of each term.</p>
  <button class="btn ghost sm" data-act="hsErase">Erase home school records</button></section>`}`; };

/* ---------- One child ---------- */
PV.hs = id => { const k = hsKid(id); if (!k) return '<div class="band"><h1 tabindex="-1">Child not found</h1><p><a href="#homeschool">Back to Homeschool</a></p></div>';
  hsLoad(k); const h = hsSet(), lk = hsLocked(), today = hsToday(), sc = h.school;
  const subjName = s => s.cid && byId(s.cid) ? byId(s.cid).title : s.title;
  const week = k.subjects.map(s => { const c = s.cid && byId(s.cid), w = hsWeekOf(s), ls = hsWeekLessons(s, w);
    if (!c) return `<li><b>${esc(s.title)}</b> <span class="muted small">· your own subject${s.plan ? ': ' + esc(s.plan) : ''}</span></li>`;
    if (!c.full) return `<li><b>${esc(c.title)}</b> <span class="muted small">· opening the course…</span></li>`;
    const W = Array.isArray(c.pacing) && c.pacing.length ? c.pacing.length : +s.weeks || 36;
    return `<li><b>${esc(c.title)}</b> <span class="muted small">· week ${Math.min(W, Math.max(1, w + 1))} of ${W}</span>${w < 0 ? '<br><span class="small">Starts on ' + esc(fmtDate(hsDate(s.start || sc.start))) + '.</span>' : w >= W ? '<br><span class="small">All weeks are done. Finish any open lessons and the final practice test.</span>' : (() => { const pn = Array.isArray(c.pacing) ? c.pacing.find(x => +x.week === w + 1) : null, note = pn && pn.note ? `<br><span class="small">${esc(pn.note)}</span>` : '';
      return ls.length ? note + `<ul class="small">${ls.map(i => `<li><a href="#lesson-${c.slug}-${i}">${esc(c.lessons[i].title)}</a>${done(c, i) ? ' ✓' : ''}</li>`).join('')}</ul>` : note || '<br><span class="small">Review week: practice and catch up.</span>'; })()}</li>`; }).join('');
  const logs = hsLogs(k).slice().sort((a, b) => b.date < a.date ? -1 : 1);
  const subjOpts = (cur) => k.subjects.map(s => opt(s.id, cur, subjName(s))).join('') + opt('', cur, 'General / other');
  const avail = courses.filter(c => FULL[c.id] && HS_MAP[c.id] && HS_MAP[c.id][0] !== 'parent' && !k.subjects.some(s => s.cid === c.id));
  return `<p class="small"><a href="#homeschool">Homeschool</a></p><h1 tabindex="-1">${esc(k.name)}'s home school</h1><p class="muted">${esc(hsGradeName(k.grade))} · ${esc(sc.year)}${sc.name ? ' · ' + esc(sc.name) : ''}</p>
  ${hsPinBox()}
  <div class="stats"><div class="stat"><span>School days logged</span><b>${hsDays(k)}</b><small>${sc.targetDays ? 'goal ' + sc.targetDays : ''}</small></div><div class="stat"><span>Hours logged</span><b>${hsHours(hsMin(k))}</b></div>
  <div class="stat"><span>Overall grade</span><b>${hsAvg(k) === null ? '–' : hsAvg(k) + '%'}</b><small>${hsLetter(hsAvg(k))}</small></div><div class="stat"><span>Work samples</span><b>${h.samples.filter(x => x.kid === k.id).length}</b></div></div>

  <section class="sec band"><h2>This week</h2>${k.subjects.length ? `<ul class="list">${week}</ul>` : '<p class="muted">Add subjects below to build the weekly plan.</p>'}
  <p class="tiny muted">Lesson checkmarks show lessons completed in the app on this device. If several children share one device, log each child's work below so their records stay separate.</p></section>

  <section class="sec band"><h2>Log today's school work</h2><form class="form" data-form="hsLog" data-kid="${esc(k.id)}">
  <div><label for="hld">Date</label><input id="hld" name="date" type="date" value="${today}" max="${today}" required></div>
  <div><label for="hls">Subject</label><select id="hls" name="subj">${subjOpts(k.subjects[0] ? k.subjects[0].id : '')}</select></div>
  <div><label for="hlm">Minutes</label><input id="hlm" name="min" type="number" min="0" max="720" value="45" required></div>
  <div style="grid-column:1/-1"><label for="hln">What was done (optional)</label><input id="hln" name="note" maxlength="200" placeholder="For example: Lesson 4, worksheet, read chapter 2"></div>
  <div style="grid-column:1/-1" class="row"><button class="btn">Add to log</button><button class="btn quiet" type="button" data-act="hsAppToday" data-kid="${esc(k.id)}">Add today's app study</button><button class="btn ghost" type="button" data-act="hsOff" data-kid="${esc(k.id)}">Mark a day off</button></div></form>
  ${logs.length ? `<details style="margin-top:12px"><summary>Log entries (${logs.length})</summary><table class="stack"><thead><tr><th>Date</th><th>Subject</th><th class="num">Minutes</th><th>Notes</th><th></th></tr></thead><tbody>${logs.slice(0, 200).map(l => { const s = hsSubj(k, l.subj);
    return `<tr><td data-l="Date">${esc(fmtDate(hsDate(l.date)))}</td><td data-l="Subject">${l.off ? '<i>Day off</i>' : esc(s ? subjName(s) : 'General')}</td><td class="num" data-l="Minutes">${l.off ? '' : +l.min}</td><td data-l="Notes">${esc(l.note || '')}</td><td>${lk ? '' : `<button class="link" data-act="hsDel" data-k="logs" data-id="${esc(l.id)}" aria-label="Remove log entry">Remove</button>`}</td></tr>`; }).join('')}</tbody></table></details>` : ''}</section>

  <section class="sec band"><h2>Subjects</h2>${k.subjects.length ? `<table class="stack"><thead><tr><th>Subject</th><th>Area</th><th class="num">Hours</th><th class="num">Grade</th><th class="num">Credit</th><th></th></tr></thead><tbody>${k.subjects.map(s => { const a = hsAvg(k, s.id), c = s.cid && byId(s.cid);
    return `<tr><td data-l="Subject">${c ? `<a href="#course-${c.slug}">${esc(c.title)}</a> <span class="tag">McLearn</span>` : esc(s.title)}${c && c.full ? `<br><span class="tiny muted">${prog(c.id).completed.length} of ${nLessons(c)} lessons done in the app</span>` : ''}</td><td data-l="Area">${esc(s.area)}</td><td class="num" data-l="Hours">${hsHours(hsMin(k, s.id))}</td><td class="num" data-l="Grade">${a === null ? '–' : a + '% ' + hsLetter(a)}</td><td class="num" data-l="Credit">${+s.credits || ''}</td>
    <td>${lk ? '' : `<button class="link" data-act="hsDelSubj" data-kid="${esc(k.id)}" data-id="${esc(s.id)}" aria-label="Remove subject ${esc(subjName(s))}">Remove</button>`}</td></tr>`; }).join('')}</tbody></table>` : '<p class="muted">No subjects yet.</p>'}
  ${lk ? '' : `<h3 style="margin-top:16px">Add a McLearn course</h3>${avail.length ? `<form class="form" data-form="hsAddCourse" data-kid="${esc(k.id)}"><div><label for="hac">Course</label><select id="hac" name="cid">${avail.map(c => opt(c.id, '', `${c.title} (${HS_MAP[c.id][0]}, grades ${HS_MAP[c.id][1]})`)).join('')}</select></div>
    <div><label for="haw">Weeks to finish</label><select id="haw" name="weeks">${[9, 12, 18, 24, 30, 36].map(n => opt(String(n), '36', n + ' weeks')).join('')}</select></div>
    <div><label for="has">Start date</label><input id="has" name="start" type="date" value="${esc(sc.start || today)}"></div>
    <div><label for="hacr">Credit (high school)</label><select id="hacr" name="credits">${['0', '0.25', '0.5', '1'].map(n => opt(n, hsHigh(k) ? '0.5' : '0', n === '0' ? 'None' : n)).join('')}</select></div>
    <div style="align-self:end"><button class="btn quiet">Add course</button></div></form>` : '<p class="small muted">Every McLearn course for students is already on this plan. See <a href="#homecover">subjects and gaps</a>.</p>'}
  <h3 style="margin-top:16px">Add your own subject</h3><p class="small muted">For curriculum from elsewhere: a math textbook, a co-op class, piano lessons, a field trip series.</p>
  <form class="form" data-form="hsAddOwn" data-kid="${esc(k.id)}"><div><label for="hot">Subject name</label><input id="hot" name="title" maxlength="60" required placeholder="For example: Algebra I"></div>
  <div><label for="hoa">Area</label><select id="hoa" name="area">${HS_AREAS.filter(a => a !== 'Test preparation').map(a => opt(a, '', a)).join('')}</select></div>
  <div><label for="hop">Materials or plan (optional)</label><input id="hop" name="plan" maxlength="120" placeholder="Book, program or class"></div>
  <div><label for="hoc">Credit (high school)</label><select id="hoc" name="credits">${['0', '0.25', '0.5', '1'].map(n => opt(n, hsHigh(k) ? '1' : '0', n === '0' ? 'None' : n)).join('')}</select></div>
  <div style="align-self:end"><button class="btn quiet">Add subject</button></div></form>`}</section>

  <section class="sec band"><h2>Grades</h2>${(() => { const gs = hsGradeRows(k).slice().sort((a, b) => b.date < a.date ? -1 : 1);
    return (gs.length ? `<table class="stack"><thead><tr><th>Date</th><th>Subject</th><th>Work</th><th class="num">Score</th><th></th></tr></thead><tbody>${gs.slice(0, 150).map(g => { const s = hsSubj(k, g.subj);
      return `<tr><td data-l="Date">${esc(fmtDate(hsDate(g.date)))}</td><td data-l="Subject">${esc(s ? subjName(s) : 'General')}</td><td data-l="Work">${esc(g.title)} <span class="tiny muted">${esc(g.kind)}</span></td><td class="num" data-l="Score">${+g.score}/${+g.max} (${pct(+g.score, +g.max)}%)</td><td>${lk ? '' : `<button class="link" data-act="hsDel" data-k="grades" data-id="${esc(g.id)}" aria-label="Remove grade">Remove</button>`}</td></tr>`; }).join('')}</tbody></table>` : '<p class="muted">No grades yet.</p>')
    + (lk ? '<p class="small muted">The parent enters grades in parent mode.</p>' : `<form class="form" data-form="hsGrade" data-kid="${esc(k.id)}" style="margin-top:12px"><div><label for="hgs">Subject</label><select id="hgs" name="subj">${subjOpts(k.subjects[0] ? k.subjects[0].id : '')}</select></div>
    <div><label for="hgt">Assignment</label><input id="hgt" name="title" maxlength="80" required placeholder="For example: Unit 2 quiz"></div><div><label for="hgk">Kind</label><select id="hgk" name="kind">${['Quiz', 'Test', 'Worksheet', 'Project', 'Writing', 'Participation', 'Final'].map(x => opt(x, 'Quiz', x)).join('')}</select></div>
    <div><label for="hgx">Score</label><input id="hgx" name="score" type="number" min="0" step="0.5" required></div><div><label for="hgm">Out of</label><input id="hgm" name="max" type="number" min="1" step="0.5" value="100" required></div>
    <div><label for="hgd">Date</label><input id="hgd" name="date" type="date" value="${today}" required></div><div style="align-self:end"><button class="btn quiet">Add grade</button></div></form>
    <p class="tiny muted">Tip: a practice set or unit mastery check score from the app can be entered here as a quiz.</p>`); })()}</section>

  <section class="sec band"><h2>Work samples</h2><p class="small muted">Keep a few samples of real work from each subject through the year: a short description here, and the paper copy in a folder.</p>
  ${(() => { const xs = h.samples.filter(x => x.kid === k.id).sort((a, b) => b.date < a.date ? -1 : 1); return xs.length ? `<ul class="list">${xs.map(x => { const s = hsSubj(k, x.subj); return `<li><b>${esc(x.title)}</b> <span class="small muted">· ${esc(s ? subjName(s) : 'General')} · ${esc(fmtDate(hsDate(x.date)))}</span>${x.text ? `<br><span class="small">${esc(x.text)}</span>` : ''}${lk ? '' : ` <button class="link" data-act="hsDel" data-k="samples" data-id="${esc(x.id)}" aria-label="Remove work sample">Remove</button>`}</li>`; }).join('')}</ul>` : ''; })()}
  <form class="form" data-form="hsSample" data-kid="${esc(k.id)}"><div><label for="hws">Subject</label><select id="hws" name="subj">${subjOpts(k.subjects[0] ? k.subjects[0].id : '')}</select></div><div><label for="hwt">Title</label><input id="hwt" name="title" maxlength="80" required placeholder="For example: Business plan draft"></div>
  <div><label for="hwd">Date</label><input id="hwd" name="date" type="date" value="${today}" required></div><div style="grid-column:1/-1"><label for="hwx">Description (optional)</label><textarea id="hwx" name="text" maxlength="600" rows="2"></textarea></div><div><button class="btn quiet">Save sample</button></div></form>
  ${S.projects.length ? `<p class="small" style="margin-top:10px">Projects saved from courses on this device are in the <a href="#portfolio">portfolio</a>.</p>` : ''}</section>

  <section class="sec band"><h2>Printables</h2>${hsPrintables(k)}</section>

  <section class="sec band"><h2>Report card and records</h2><div class="row"><button class="btn" data-act="hsDoc" data-d="report" data-kid="${esc(k.id)}">Print report card</button><button class="btn quiet" data-act="hsDoc" data-d="year" data-kid="${esc(k.id)}">Print year record (attendance, hours, samples)</button>
  ${hsHigh(k) || k.record.length ? `<button class="btn quiet" data-act="hsDoc" data-d="transcript" data-kid="${esc(k.id)}">${lk ? 'Print transcript' : 'Print transcript'}</button>` : ''}</div>
  ${lk ? '' : `<details style="margin-top:12px"><summary>Transcript: add a course from an earlier year</summary><form class="form" data-form="hsRec" data-kid="${esc(k.id)}" style="margin-top:8px"><div><label for="hry">School year</label><input id="hry" name="year" maxlength="9" required placeholder="2025-2026"></div>
    <div><label for="hrg">Grade level</label><select id="hrg" name="grade">${['9', '10', '11', '12'].map(g => opt(g, '9', 'Grade ' + g)).join('')}</select></div><div><label for="hrt">Course</label><input id="hrt" name="title" maxlength="60" required></div>
    <div><label for="hrc">Credits</label><input id="hrc" name="credits" type="number" min="0" max="4" step="0.25" value="1"></div><div><label for="hrl">Final grade</label><select id="hrl" name="letter">${['A', 'B', 'C', 'D', 'F', 'P'].map(x => opt(x, 'A', x === 'P' ? 'P (pass)' : x)).join('')}</select></div><div style="align-self:end"><button class="btn quiet">Add to transcript</button></div></form>
    ${k.record.length ? `<ul class="small">${k.record.map(r => `<li>${esc(r.year)} · grade ${esc(r.grade)} · ${esc(r.title)} · ${esc(r.credits)} credit · ${esc(r.letter)} <button class="link" data-act="hsDelRec" data-kid="${esc(k.id)}" data-id="${esc(r.id)}" aria-label="Remove transcript course">Remove</button></li>`).join('')}</ul>` : ''}</details>
  <details style="margin-top:8px"><summary>Finish the school year</summary><p class="small">Saves each subject's final grade and credit to ${esc(k.name)}'s permanent record (used by the transcript), then moves ${esc(k.name)} up one grade. Logs, grades and samples stay in the records. Print the report card and year record first.</p><button class="btn quiet" data-act="hsFinish" data-kid="${esc(k.id)}">Finish ${esc(sc.year)} for ${esc(k.name)}</button></details>
  <details style="margin-top:8px"><summary>Edit or remove ${esc(k.name)}</summary><form class="form" data-form="hsKidEdit" data-kid="${esc(k.id)}" style="margin-top:8px"><div><label for="hke">Name</label><input id="hke" name="name" maxlength="30" value="${esc(k.name)}" required></div><div><label for="hkg2">Grade</label><select id="hkg2" name="grade">${HS_GRADES.map(g => opt(g, k.grade, hsGradeName(g))).join('')}</select></div><div style="align-self:end"><button class="btn quiet">Save</button></div></form>
    <button class="btn ghost sm" data-act="hsDelKid" data-kid="${esc(k.id)}" style="margin-top:8px">Remove ${esc(k.name)} and all of their records</button></details>`}</section>`; };

/* ---------- Printables: student copies for anyone, answer keys for the parent ---------- */
function hsPrintables(k){
  const lk = hsLocked(), cs = k.subjects.map(s => s.cid && byId(s.cid)).filter(c => c && FULL[c.id]);
  const home = `<h3>Home school forms</h3><div class="row">${[['planner', 'Weekly planner'], ['attendance', 'Attendance calendar'], ['hourlog', 'Hours log']].map(([d, t]) => `<button class="btn sm quiet" data-act="hsDoc" data-d="${d}" data-kid="${esc(k.id)}">${t}</button>`).join('')}</div>`;
  if (!cs.length) return home + '<p class="small muted" style="margin-top:10px">Add a McLearn course to print its worksheets, quizzes and answer keys.</p>';
  return home + cs.map(c => { if (!c.full) return `<h3>${esc(c.title)}</h3><p class="small muted">Opening the course…</p>`;
    const nU = c.units ? c.units.length : 1;
    return `<h3>${esc(c.title)}</h3><div class="row" style="align-items:center"><label class="sr" for="hu-${c.id}">Unit</label><select id="hu-${c.id}" data-hsunit="${c.id}" style="width:auto;max-width:100%">${Array.from({length:nU}, (_, u) => opt(String(u), String(HS['u' + c.id] || 0), unitTitle(c, u))).join('')}</select></div>
    <div class="row" style="margin-top:6px">${[['worksheets', 'Worksheets'], ['quiz', 'Unit quiz'], ['handouts', 'Guided notes']].map(([d, t]) => `<button class="btn sm" data-act="hsKit" data-c="${c.id}" data-d="${d}" data-kid="${esc(k.id)}">${t}</button>`).join('')}
    <button class="btn sm quiet" data-act="hsKit" data-c="${c.id}" data-d="final" data-kid="${esc(k.id)}">Final practice test</button><button class="btn sm quiet" data-act="hsKit" data-c="${c.id}" data-d="checklist" data-kid="${esc(k.id)}">Progress checklist</button></div>
    <div class="row" style="margin-top:6px">${lk ? '<span class="small muted">Answer keys: parent mode only.</span>' : [['worksheets', 'Worksheet key'], ['quiz', 'Quiz key'], ['final', 'Final test key']].map(([d, t]) => `<button class="btn sm ghost" data-act="hsKit" data-key="1" data-c="${c.id}" data-d="${d}" data-kid="${esc(k.id)}">🔑 ${t}</button>`).join('') + `<button class="btn sm ghost" data-act="hsKit" data-c="${c.id}" data-d="plans" data-kid="${esc(k.id)}">Lesson plans</button>`}</div>`; }).join('')
    + '<p class="tiny muted" style="margin-top:10px">Student copies leave the answer key out. Keys print on their own pages for the parent.</p>';
}
const hsSplit = html => { const keys = [], rest = html.replace(/<section class="page">(?:(?!<section class="page">)[\s\S])*?<\/section>/g, s => /Answer key/.test(s) ? (keys.push(s), '') : s); return {rest, keys}; };
function hsKitDoc(k, c, d, wantKey){
  const sc = hsSet().school, saved = S.kit; S.kit = {...KIT_DEF, teacher:sc.parent, className:`${sc.name || 'Home school'} · ${k.name}`};
  let x; try { x = kitBuild(c, d, HS['u' + c.id] || 0); } finally { S.kit = saved; }
  if (!x || !['worksheets', 'quiz', 'final'].includes(d)) return x;
  const m = x.html.match(/^([\s\S]*?<body>)([\s\S]*)(<\/body><\/html>)$/); if (!m) return x;
  let body = m[2];
  const sp = hsSplit(body); return {title:x.title + (wantKey ? ' (answer key)' : ''), html:m[1] + (wantKey ? (sp.keys.join('') || '<p>No answer key for this item.</p>') : sp.rest) + m[3]};
}

/* ---------- Home school documents ---------- */
function hsDocHead(k, title){ const sc = hsSet().school;
  return `<div class="dochead"><div><b>${esc(sc.name || 'Home school')}</b>${sc.county || sc.state ? ' · ' + esc([sc.county, sc.state].filter(Boolean).join(', ')) : ''}<br><span class="muted">${esc(k.name)} · ${esc(hsGradeName(k.grade))} · ${esc(sc.year)}</span></div><div class="right small">${sc.parent ? 'Parent-teacher: ' + esc(sc.parent) + '<br>' : ''}Printed ${esc(fmtDate(new Date()))}</div></div><h1>${esc(title)}</h1>`; }
const hsFoot = () => `<p class="docfoot">Prepared by the parent-teacher with McLearn Media Learning Headquarters (${esc(CONTACT.web)}). McLearn Media is not a school and is not accredited; this record is issued by the home school, not by McLearn Media.</p>`;
const hsSign = () => `<p style="margin-top:28px">Parent-teacher signature: <span class="u" style="min-width:18em"></span> &nbsp; Date: <span class="u" style="min-width:8em"></span></p>`;
const HS_DOCS = {
  report:k => { const h = hsSet(), sc = h.school, subjName = s => s.cid && byId(s.cid) ? byId(s.cid).title : s.title;
    return hsDocHead(k, 'Report card') + `<table class="grid"><thead><tr><th>Subject</th><th>Area</th><th class="num">Hours</th><th class="num">Average</th><th class="num">Grade</th><th>Comments</th></tr></thead><tbody>
    ${k.subjects.map(s => { const a = hsAvg(k, s.id); return `<tr><td>${esc(subjName(s))}</td><td>${esc(s.area)}</td><td class="num">${hsHours(hsMin(k, s.id))}</td><td class="num">${a === null ? '' : a + '%'}</td><td class="num"><b>${hsLetter(a)}</b></td><td style="width:30%"></td></tr>`; }).join('') || '<tr><td colspan="6">No subjects yet.</td></tr>'}</tbody></table>
    <p>School days attended: <b>${hsDays(k)}</b>${sc.targetDays ? ` (goal ${sc.targetDays})` : ''} · Hours logged: <b>${hsHours(hsMin(k))}</b></p>
    <p class="small">Grade scale: A ${sc.cut[0]}-100, B ${sc.cut[1]}-${sc.cut[0] - 1}, C ${sc.cut[2]}-${sc.cut[1] - 1}, D ${sc.cut[3]}-${sc.cut[2] - 1}, F below ${sc.cut[3]}.</p><h2>Parent-teacher comments</h2><div class="lines" style="height:8em"></div>` + hsSign() + hsFoot(); },
  transcript:k => { const sc = hsSet().school, subjName = s => s.cid && byId(s.cid) ? byId(s.cid).title : s.title;
    const cur = hsHigh(k) ? k.subjects.filter(s => +s.credits > 0).map(s => ({year:sc.year, grade:k.grade, title:subjName(s), credits:+s.credits, letter:hsLetter(hsAvg(k, s.id)) || 'IP', ip:true})) : [];
    const rows = [...k.record, ...cur], years = [...new Set(rows.map(r => r.year))].sort(), done = rows.filter(r => !r.ip);
    const earned = done.filter(r => r.letter !== 'F').reduce((n, r) => n + +r.credits, 0);
    return hsDocHead(k, 'High school transcript') + `<table class="info"><tbody><tr><th>Student</th><td>${esc(k.name)}</td><th>School</th><td>${esc(sc.name || 'Home school')}</td></tr><tr><th>Parent-teacher</th><td>${esc(sc.parent)}</td><th>Location</th><td>${esc([sc.county, sc.state].filter(Boolean).join(', '))}</td></tr></tbody></table>
    ${years.map(y => { const r = rows.filter(x => x.year === y), g = r[0] ? r[0].grade : ''; return `<h2>${esc(y)} · Grade ${esc(g)}</h2><table class="grid"><thead><tr><th>Course</th><th class="num">Credits</th><th class="num">Grade</th></tr></thead><tbody>${r.map(x => `<tr><td>${esc(x.title)}</td><td class="num">${esc(x.credits)}</td><td class="num">${esc(x.letter)}${x.ip ? ' (in progress)' : ''}</td></tr>`).join('')}</tbody></table><p class="small">Year GPA: ${hsGPA(r.filter(x => !x.ip)) || '–'}</p>`; }).join('') || '<p>No high school courses yet.</p>'}
    <h2>Summary</h2><p>Credits earned: <b>${earned}</b> · Cumulative GPA (unweighted, 4.0 scale): <b>${hsGPA(done) || '–'}</b></p><p class="small">Scale: A = 4, B = 3, C = 2, D = 1, F = 0. P = pass (no GPA effect). IP = in progress. One credit stands for about ${sc.creditHours} hours of work.</p>` + hsSign() + hsFoot(); },
  year:k => { const h = hsSet(), ls = hsYearLogs(k).slice().sort((a, b) => a.date < b.date ? -1 : 1), byM = {};
    ls.forEach(l => { const m = l.date.slice(0, 7); (byM[m] = byM[m] || {days:new Set(), min:0}); if (!l.off) { byM[m].days.add(l.date); byM[m].min += +l.min || 0; } });
    const subjName = s => s.cid && byId(s.cid) ? byId(s.cid).title : s.title, smp = h.samples.filter(x => x.kid === k.id && hsInYear(x.date));
    return hsDocHead(k, 'Year record: attendance, hours and work samples') + `<h2>Attendance and hours by month</h2><table class="grid"><thead><tr><th>Month</th><th class="num">School days</th><th class="num">Hours</th></tr></thead><tbody>${Object.entries(byM).map(([m, v]) => `<tr><td>${esc(new Date(m + '-15T12:00').toLocaleDateString(undefined, {month:'long', year:'numeric'}))}</td><td class="num">${v.days.size}</td><td class="num">${hsHours(v.min)}</td></tr>`).join('') || '<tr><td colspan="3">Nothing logged yet.</td></tr>'}</tbody></table>
    <p>Total: <b>${hsDays(k)}</b> school days, <b>${hsHours(hsMin(k))}</b> hours.</p><h2>Subjects and materials</h2><ul>${k.subjects.map(s => `<li>${esc(subjName(s))} (${esc(s.area)})${s.cid ? ' · McLearn Media course' : s.plan ? ' · ' + esc(s.plan) : ''} · ${hsHours(hsMin(k, s.id))} hours</li>`).join('') || '<li>None yet</li>'}</ul>
    <h2>Work samples</h2><ul>${smp.map(x => { const s = hsSubj(k, x.subj); return `<li><b>${esc(x.title)}</b> · ${esc(s ? subjName(s) : 'General')} · ${esc(fmtDate(hsDate(x.date)))}${x.text ? '<br>' + esc(x.text) : ''}</li>`; }).join('') || '<li>None recorded</li>'}</ul>
    <h2>Daily log</h2><table class="grid"><thead><tr><th>Date</th><th>Subject</th><th class="num">Min</th><th>Notes</th></tr></thead><tbody>${ls.map(l => { const s = hsSubj(k, l.subj); return `<tr><td>${esc(l.date)}</td><td>${l.off ? 'Day off' : esc(s ? subjName(s) : 'General')}</td><td class="num">${l.off ? '' : +l.min}</td><td>${esc(l.note || '')}</td></tr>`; }).join('')}</tbody></table>` + hsSign() + hsFoot(); },
  planner:k => { const subjName = s => s.cid && byId(s.cid) ? byId(s.cid).title : s.title, days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'];
    return hsDocHead(k, 'Weekly planner') + `<p>Week of <span class="u" style="min-width:12em"></span></p><table class="grid"><thead><tr><th>Subject</th>${days.map(d => `<th>${d}</th>`).join('')}</tr></thead><tbody>${(k.subjects.length ? k.subjects.map(subjName) : ['', '', '', '', '']).concat(['', '']).map(t => `<tr style="height:5.5em"><td><b>${esc(t)}</b></td>${days.map(() => '<td></td>').join('')}</tr>`).join('')}</tbody></table><h2>Notes and field trips</h2><div class="lines" style="height:6em"></div>` + hsFoot(); },
  attendance:k => { const sc = hsSet().school, st = hsDate(sc.start) || new Date(new Date().getFullYear(), 7, 1), out = [];
    for (let m = 0; m < 12; m++) { const d = new Date(st.getFullYear(), st.getMonth() + m, 1); out.push(d); }
    const logged = new Set(hsYearLogs(k).filter(l => !l.off).map(l => l.date));
    return hsDocHead(k, 'Attendance calendar') + `<p class="small">Mark each school day. Days already logged in McLearn are shown with ✓.</p><table class="grid"><thead><tr><th>Month</th>${Array.from({length:31}, (_, i) => `<th class="num" style="font-size:8pt">${i + 1}</th>`).join('')}<th class="num">Days</th></tr></thead><tbody>${out.map(d => { const y = d.getFullYear(), mo = d.getMonth(), n = new Date(y, mo + 1, 0).getDate(); let c = 0;
      return `<tr><td>${esc(d.toLocaleDateString(undefined, {month:'short', year:'2-digit'}))}</td>${Array.from({length:31}, (_, i) => { if (i >= n) return '<td style="background:#ddd"></td>'; const key = `${y}-${String(mo + 1).padStart(2, '0')}-${String(i + 1).padStart(2, '0')}`; const on = logged.has(key); if (on) c++; return `<td class="num" style="font-size:8pt">${on ? '✓' : ''}</td>`; }).join('')}<td class="num">${c || ''}</td></tr>`; }).join('')}</tbody></table>` + hsFoot(); },
  hourlog:k => { const subjName = s => s.cid && byId(s.cid) ? byId(s.cid).title : s.title;
    return hsDocHead(k, 'Hours log') + `<table class="grid"><thead><tr><th style="width:14%">Date</th><th style="width:26%">Subject</th><th style="width:10%">Minutes</th><th>What was done</th></tr></thead><tbody>${Array.from({length:26}, () => '<tr style="height:2em"><td></td><td></td><td></td><td></td></tr>').join('')}</tbody></table><p class="small">Subjects: ${k.subjects.map(s => esc(subjName(s))).join(' · ') || '________________'}</p>` + hsFoot(); }
};
const HS_LAND = ['planner', 'attendance'];

/* ---------- Mississippi rules (checked 2026-12-10; sources linked) ---------- */
const HS_LAW_CHECKED = '2026-12-10';
V.homelaw = () => { const h = hsSet(), y = h.school.year;
  return `<p class="small"><a href="#homeschool">Homeschool</a></p><h1 tabindex="-1">Mississippi home school rules</h1>
  <div class="note"><b>This is general information, not legal advice.</b> It summarizes the law as of ${esc(fmtDate(hsDate(HS_LAW_CHECKED)))}. Laws and forms change: confirm with the Mississippi Department of Education or your local school attendance officer, and ask an attorney about your own situation. McLearn Media is not affiliated with the Mississippi Department of Education.</div>
  <section class="sec band"><h2>What Mississippi asks of home school families</h2><ul>
  <li><b>Who it covers.</b> The compulsory attendance law (Mississippi Code § 37-13-91) covers a child who is 6 on or before September 1 and has not turned 17 on or before September 1 of that year. A home instruction program counts as a nonpublic school under that law.</li>
  <li><b>The certificate of enrollment.</b> For each compulsory-school-age child taught at home, the parent, guardian or custodian files a certificate of enrollment with the school attendance officer for the district where the child lives, every school year. The parent completes it; district staff cannot fill it in for you.</li>
  <li><b>The deadline is now August 15.</b> Senate Bill 2103 (2026 session) moved the yearly deadline from September 15 to August 15, starting with the 2026-27 school year. Older websites may still say September 15.</li>
  <li><b>What the certificate asks.</b> The child's name, address and date of birth; the parent's name, address and phone number; and a simple description of the type of education the child is receiving.</li>
  <li><b>Where the form comes from.</b> The certificate is prepared by the Mississippi Department of Education's Office of Compulsory School Attendance Enforcement. Get the current form from MDE or your school attendance officer.</li>
  <li><b>It must be a real program.</b> The law speaks of a "legitimate home instruction program": one that is not set up to avoid the compulsory attendance law. If an attendance officer gives written notice that you are out of compliance, the law gives 10 days to comply.</li>
  <li><b>Starting mid-year.</b> A family can move a child from public school to home instruction during the year by filing the certificate with the attendance officer at that time.</li></ul></section>
  <section class="sec band"><h2>Good records to keep</h2><p>Mississippi does not ask you to send grades or test scores to the state. Keeping simple records is still wise: they show your program is real if you are ever asked, and they help if your child returns to a school, applies to college, joins the military or needs a work permit. McLearn keeps these for you:</p>
  <ul><li>A copy of each year's certificate of enrollment and the date you filed it (check it off below).</li><li>Attendance and hours (the daily log).</li><li>Subjects and the materials you used.</li><li>Grades, report cards, and for high school, a transcript.</li><li>Samples of your child's work through the year.</li></ul></section>
  <section class="sec band"><h2>My filing checklist for ${esc(y)}</h2>${h.kids.length ? h.kids.map(k => { const key = y + ':' + k.id, f = h.filed[key];
    return `<label class="check"><input type="checkbox" data-act="hsFiled" data-key="${esc(key)}" ${f ? 'checked' : ''}><span>Certificate of enrollment filed for <b>${esc(k.name)}</b>${f ? ` on ${esc(fmtDate(f))}` : ''}</span></label>`; }).join('') : '<p class="muted">Add your children on the <a href="#homeschool">Homeschool</a> page to track filings.</p>'}
  <p class="tiny muted">Children under 6 or 17 and older on September 1 are outside the compulsory age range. Check with your attendance officer about your own child.</p></section>
  <section class="sec band"><h2>Official sources</h2><ul class="list">
  <li><a href="https://www.mdek12.org/OCSA" target="_blank" rel="noopener"><b>Mississippi Department of Education: Office of Compulsory School Attendance Enforcement</b></a><br><span class="small muted">Home school information, the certificate of enrollment and attendance officer contacts.</span></li>
  <li><a href="https://billstatus.ls.state.ms.us/documents/2026/html/SB/2100-2199/SB2103SG.htm" target="_blank" rel="noopener"><b>Mississippi Legislature: Senate Bill 2103 (2026), as sent to the Governor</b></a><br><span class="small muted">The 2026 change to § 37-13-91, including the August 15 deadline.</span></li>
  <li><a href="https://www.law.cornell.edu/regulations/mississippi/7-Miss-Code-R-SS-3-30-7" target="_blank" rel="noopener"><b>Mississippi Administrative Code: Home School Guidelines (7 Miss. Code R. 3-30.7)</b></a><br><span class="small muted">MDE's rule on the certificate of enrollment and the compulsory age range.</span></li>
  <li><a href="https://www.legislature.ms.gov/" target="_blank" rel="noopener"><b>Mississippi Legislature</b></a><br><span class="small muted">Search for Mississippi Code § 37-13-91 and any newer bills.</span></li></ul></section>
  <section class="sec band"><h2>Living in another state?</h2><p>Home school laws differ a lot from state to state: some ask only for a notice like Mississippi, others ask for set subjects, days, tests or portfolio reviews. Change the state on the <a href="#homeschool">Homeschool</a> page, and check your state department of education's home school page before you start.</p></section>`; };

/* ---------- Coverage and gaps ---------- */
V.homecover = () => { const live = id => FULL[id] && byId(id), row = ([id, m]) => { const c = live(id);
    return `<tr><td data-l="Course">${c ? `<a href="#course-${c.slug}">${esc(c.title)}</a>` : `${esc(id === 'black_history' ? 'Black History (high school)' : id)} <span class="tag">coming soon</span>`}</td><td data-l="Area">${esc(m[0])}</td><td data-l="Grades">${esc(m[1])}</td><td data-l="About">${esc(m[2])}</td></tr>`; };
  const kids = Object.entries(HS_MAP).filter(([id, m]) => m[0] !== 'parent' && (live(id) || id === 'black_history')), par = Object.entries(HS_MAP).filter(([id, m]) => m[0] === 'parent' && live(id));
  return `<p class="small"><a href="#homeschool">Homeschool</a></p><h1 tabindex="-1">Homeschool subjects and gaps</h1><p class="muted reading">McLearn today is strongest for high school electives, career readiness, test preparation, and for the parent who teaches. Use it alongside other curriculum for core subjects and the younger grades: add those as "your own subject" so everything lands in one plan, log and transcript.</p>
  <section class="sec band"><h2>Courses for students</h2><table class="stack"><thead><tr><th>Course</th><th>Subject area</th><th>Grades</th><th>About</th></tr></thead><tbody>${kids.map(row).join('')}</tbody></table>
  <p class="tiny muted">Grade bands and subject areas are McLearn's suggestions. The parent decides credit and placement.</p></section>
  <section class="sec band"><h2>Courses for the parent-teacher</h2><p class="small">These teacher-preparation courses teach the same skills a home school parent uses every day.</p><table class="stack"><thead><tr><th>Course</th><th>Area</th><th>Grades</th><th>Why it helps</th></tr></thead><tbody>${par.map(([id, m]) => row([id, ['For the parent', 'All', m[2]]])).join('')}</tbody></table></section>
  <section class="sec band"><h2>Not in McLearn yet</h2><p class="small">A complete K-12 home school also needs these. Until McLearn adds them, use another curriculum and add it as your own subject.</p><ul class="list">${HS_GAPS.map(([t, d]) => `<li><b>${esc(t)}</b><br><span class="small">${esc(d)}</span></li>`).join('')}</ul>
  <p class="small">Want McLearn to build one of these next? <a href="#request">Request a class</a>.</p></section>`; };

/* ---------- Actions ---------- */
const hsNum = (v, lo, hi, d) => { const n = +v; return Number.isFinite(n) ? Math.min(hi, Math.max(lo, n)) : d; };
const hsDay = v => /^\d{4}-\d{2}-\d{2}$/.test(v || '') ? v : '';
document.addEventListener('submit', async e => { const f = e.target, k = f.dataset.form; if (!k || !k.startsWith('hs')) return; e.preventDefault();
  const d = Object.fromEntries(new FormData(f)), h = hsSet(), kid = f.dataset.kid ? hsKid(f.dataset.kid) : null, T = v => String(v || '').trim();
  if (k === 'hsPin') { if (!crypto.subtle) return; if (await hsHash(T(d.pin), h.pinSalt) === h.pinHash) { HS.open = true; redraw(); toast('Parent mode unlocked.'); } else toast('That PIN is not right.'); return; }
  if (k === 'hsPinSet') { if (!/^\d{4,8}$/.test(T(d.pin))) { toast('Use 4 to 8 digits.'); return; } if (!crypto.subtle) { toast('This browser cannot set a PIN here.'); return; }
    h.pinSalt = uid(); h.pinHash = await hsHash(T(d.pin), h.pinSalt); HS.open = true; save(); redraw(); toast('Parent PIN set. Lock parent mode before handing the device to a child.'); return; }
  if (k === 'hsLog' && kid) { const date = hsDay(d.date); if (!date) return; h.logs.push({id:uid(), kid:kid.id, date, subj:d.subj || '', min:hsNum(d.min, 0, 720, 0), note:T(d.note).slice(0, 200)}); log(`Home school log: ${kid.name}, ${hsNum(d.min, 0, 720, 0)} minutes`); redraw(); toast('Added to the log.'); return; }
  if (!hsGate()) return;
  if (k === 'hsSchool') { const sc = h.school, cut = String(d.cut || '').split(/[,\s]+/).map(Number).filter(Number.isFinite);
    Object.assign(sc, {name:T(d.name).slice(0, 80), parent:T(d.parent).slice(0, 60), state:T(d.state).slice(0, 40), county:T(d.county).slice(0, 60), year:T(d.year).slice(0, 9) || sc.year, start:hsDay(d.start), end:hsDay(d.end), targetDays:hsNum(d.targetDays, 0, 366, 180), creditHours:hsNum(d.creditHours, 1, 400, 120)});
    if (cut.length === 4 && cut.every((x, i) => x > 0 && x <= 100 && (i === 0 || x < cut[i - 1]))) sc.cut = cut; else if (T(d.cut)) toast('Grade scale kept: use four falling numbers, such as 90,80,70,60.');
    save(); redraw(); toast('Home school details saved.'); return; }
  if (k === 'hsKid') { const name = T(d.name).slice(0, 30); if (!name) return; const c = {id:uid(), name, grade:HS_GRADES.includes(d.grade) ? d.grade : '9', subjects:[], record:[]}; h.kids.push(c); log('Added home school child: ' + name); save(); location.hash = 'hs/' + c.id; return; }
  if (!kid) return;
  if (k === 'hsKidEdit') { kid.name = T(d.name).slice(0, 30) || kid.name; if (HS_GRADES.includes(d.grade)) kid.grade = d.grade; save(); redraw(); toast('Saved.'); return; }
  if (k === 'hsAddCourse') { const c = byId(d.cid); if (!c) return; kid.subjects.push({id:uid(), cid:c.id, title:c.title, area:HS_MAP[c.id] ? HS_MAP[c.id][0] : 'Electives and life skills', weeks:hsNum(d.weeks, 1, 52, 36), start:hsDay(d.start), credits:hsNum(d.credits, 0, 4, 0)}); log(`Added ${c.title} to ${kid.name}'s home school plan`); save(); redraw(); toast('Course added to the plan.'); return; }
  if (k === 'hsAddOwn') { const t = T(d.title).slice(0, 60); if (!t) return; kid.subjects.push({id:uid(), cid:'', title:t, area:HS_AREAS.includes(d.area) ? d.area : 'Electives and life skills', plan:T(d.plan).slice(0, 120), credits:hsNum(d.credits, 0, 4, 0)}); save(); redraw(); toast('Subject added.'); return; }
  if (k === 'hsGrade') { const mx = hsNum(d.max, 0.5, 1000, 100), sc = hsNum(d.score, 0, mx * 2, 0); h.grades.push({id:uid(), kid:kid.id, subj:d.subj || '', title:T(d.title).slice(0, 80), kind:T(d.kind).slice(0, 20), score:sc, max:mx, date:hsDay(d.date) || hsToday()}); save(); redraw(); toast('Grade added.'); return; }
  if (k === 'hsSample') { h.samples.push({id:uid(), kid:kid.id, subj:d.subj || '', title:T(d.title).slice(0, 80), text:T(d.text).slice(0, 600), date:hsDay(d.date) || hsToday()}); save(); redraw(); toast('Work sample saved.'); return; }
  if (k === 'hsRec') { kid.record.push({id:uid(), year:T(d.year).slice(0, 9), grade:['9', '10', '11', '12'].includes(d.grade) ? d.grade : '9', title:T(d.title).slice(0, 60), credits:hsNum(d.credits, 0, 4, 1), letter:['A', 'B', 'C', 'D', 'F', 'P'].includes(d.letter) ? d.letter : 'P'}); save(); redraw(); toast('Added to the transcript.'); return; }
});
document.addEventListener('change', e => { const t = e.target; if (t.dataset && t.dataset.hsunit) HS['u' + t.dataset.hsunit] = +t.value || 0; });
Object.assign(A, {
  hsLock(){ HS.open = false; redraw(); toast('Parent mode locked.'); },
  hsPinClear(){ if (!hsGate()) return; ask('Remove the parent PIN? Answer keys and grades will be visible to anyone using this device.', () => { const h = hsSet(); h.pinHash = ''; h.pinSalt = ''; save(); redraw(); toast('PIN removed.'); }, 'Remove PIN'); },
  hsErase(){ if (!hsGate()) return; ask('This erases every home school record on this device: children, plans, logs, grades, samples and transcripts. Download a backup first if you might need them.', () => { S.home = null; hsSet(); HS.open = false; save(); redraw(); toast('Home school records erased.'); }, 'Erase home school records'); },
  hsDel(b){ if (!hsGate()) return; const h = hsSet(), k = b.dataset.k; if (!['logs', 'grades', 'samples'].includes(k)) return; h[k] = h[k].filter(x => x.id !== b.dataset.id); save(); redraw(); },
  hsDelSubj(b){ if (!hsGate()) return; const kid = hsKid(b.dataset.kid); if (!kid) return; ask('Remove this subject from the plan? Its log entries and grades stay in the records.', () => { kid.subjects = kid.subjects.filter(s => s.id !== b.dataset.id); save(); redraw(); }, 'Remove subject'); },
  hsDelRec(b){ if (!hsGate()) return; const kid = hsKid(b.dataset.kid); if (!kid) return; kid.record = kid.record.filter(r => r.id !== b.dataset.id); save(); redraw(); },
  hsDelKid(b){ if (!hsGate()) return; const h = hsSet(), kid = hsKid(b.dataset.kid); if (!kid) return; ask(`Remove ${kid.name} and all of their logs, grades, samples and transcript?`, () => { h.kids = h.kids.filter(k => k.id !== kid.id); ['logs', 'grades', 'samples'].forEach(x => h[x] = h[x].filter(r => r.kid !== kid.id)); save(); location.hash = 'homeschool'; }, 'Remove'); },
  hsOff(b){ const kid = hsKid(b.dataset.kid), f = b.closest('form'), date = hsDay(f && f.date.value) || hsToday(); if (!kid) return; hsSet().logs.push({id:uid(), kid:kid.id, date, subj:'', min:0, off:true, note:'Day off'}); save(); redraw(); toast('Day off noted. It does not count as a school day.'); },
  hsAppToday(b){ const kid = hsKid(b.dataset.kid); if (!kid) return; const t = hsToday(), acts = S.activity.filter(a => localDay(a.date) === t);
    const lessons = S.completedLessons.filter(k => S.lessonDates[k] && localDay(S.lessonDates[k]) === t), qs = S.practiceHistory.filter(p => localDay(p.date) === t);
    const by = {}; lessons.forEach(key => { const [cid, i] = key.split(':'), c = byId(cid), l = c && c.lessons[+i]; (by[cid] = by[cid] || {min:0, n:[]}); by[cid].min += l && l.min ? l.min : LESSON_MIN; by[cid].n.push('lesson ' + (+i + 1)); });
    qs.forEach(p => { (by[p.course] = by[p.course] || {min:0, n:[]}); by[p.course].min += Math.round((p.total || 0) * Q_MIN); by[p.course].n.push(`practice ${p.score}/${p.total}`); });
    const ids = Object.keys(by); if (!ids.length) { toast(acts.length ? 'No lessons or practice sets finished in the app today.' : 'No app study recorded on this device today.'); return; }
    const h = hsSet(); ids.forEach(cid => { const s = kid.subjects.find(x => x.cid === cid), c = byId(cid); h.logs.push({id:uid(), kid:kid.id, date:t, subj:s ? s.id : '', min:Math.min(720, Math.max(5, by[cid].min)), note:`McLearn app: ${c ? c.title + ', ' : ''}${by[cid].n.join(', ')}`.slice(0, 200)}); });
    save(); redraw(); toast(`Added today's app study for ${kid.name}. Check the minutes and edit if needed.`); },
  hsFinish(b){ if (!hsGate()) return; const h = hsSet(), kid = hsKid(b.dataset.kid); if (!kid) return;
    ask(`Save final grades for ${h.school.year} to ${kid.name}'s permanent record and move ${kid.name} up a grade?`, () => {
      if (hsHigh(kid)) kid.subjects.filter(s => +s.credits > 0).forEach(s => { const a = hsAvg(kid, s.id); kid.record.push({id:uid(), year:h.school.year, grade:kid.grade, title:s.cid && byId(s.cid) ? byId(s.cid).title : s.title, credits:+s.credits, letter:hsLetter(a) || 'P'}); });
      const gi = HS_GRADES.indexOf(kid.grade); if (gi >= 0 && gi < HS_GRADES.length - 2) kid.grade = HS_GRADES[gi + 1];
      log(`Finished the ${h.school.year} home school year for ${kid.name}`); save(); redraw(); toast('School year saved to the record. Update the school year and dates on the Homeschool page.'); }, 'Finish the year'); },
  hsFiled(t){ const h = hsSet(); if (t.checked) h.filed[t.dataset.key] = new Date().toISOString(); else delete h.filed[t.dataset.key]; save(); redraw(); },
  hsDoc(b){ const kid = hsKid(b.dataset.kid), f = HS_DOCS[b.dataset.d]; if (!kid || !f) return;
    if (['report', 'transcript'].includes(b.dataset.d) && hsLocked()) { toast('Unlock parent mode to print grades.'); return; }
    const t = {report:'Report card', transcript:'Transcript', year:'Year record', planner:'Weekly planner', attendance:'Attendance calendar', hourlog:'Hours log'}[b.dataset.d];
    printHTML(kitHTML(`${t} · ${kid.name}`, f(kid), HS_LAND.includes(b.dataset.d))); log(`Printed home school ${t.toLowerCase()} for ${kid.name}`); },
  hsKit(b){ const kid = hsKid(b.dataset.kid), c = byId(b.dataset.c); if (!kid || !c || !c.full) return; const key = !!b.dataset.key;
    if ((key || b.dataset.d === 'plans') && !hsGate()) return; const x = hsKitDoc(kid, c, b.dataset.d, key); if (!x) return; printHTML(x.html); log('Printed home school material: ' + x.title); }
});

/* ---------- Links from other screens ---------- */
const _msHome = V.mississippi;
V.mississippi = () => _msHome().replace('<section class="sec"><h2>Study plans</h2>', `<section class="sec band"><h2>Home school families</h2><p>Teaching at home in Mississippi? See <a href="#homelaw">Mississippi home school rules</a> (the certificate of enrollment is now due August 15) and set up your <a href="#homeschool">home school plan</a>.</p></section><section class="sec"><h2>Study plans</h2>`);
