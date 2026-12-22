/* ===================== Class kit: printable materials for a whole class =====================
   #classkit lists every full course plus the printables any class needs. #kit-<slug> builds, on the device,
   every printable a teacher needs to run that course as a class: syllabus, pacing calendar, lesson plans,
   student handouts (guided notes), worksheets, word wall cards, unit organizers, unit quizzes, a final
   practice exam, exit tickets, rubrics, attendance and sign-in sheets, a gradebook, a progress checklist,
   a family letter with a return slip, a tri-fold brochure, an enrollment flyer, completion records and awards.
   Each one opens the browser's Print dialog (print or save as PDF) or downloads as one HTML file.
   Nothing is sent to a server. Teacher details are kept in S.kit on this device. */
I.classkit = '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>';
NAV.push(['classkit', 'Class kit (printables)']);
const CONTACT = {org:'McLearn Media', unit:'Learning Headquarters', city:'Brandon, Mississippi', email:'mclearn2025@gmail.com', phone:'601-808-9559', web:'mclearn-media.pages.dev/learn'};
const KIT_DEF = {teacher:'', className:'', place:'', start:'', days:2, minutes:60, rows:25};
const kitSet = () => { S.kit = {...KIT_DEF, ...(S.kit && typeof S.kit === 'object' ? S.kit : {})}; return S.kit; };
const KIT = {unit:0};

/* ---------- Sessions and dates ---------- */
function kitSessions(c){
  const out = [{kind:'orient', title:'Orientation and pre-assessment'}];
  (c.units || [{title:'Lessons', lessons:c.lessons}]).forEach((u, ui) => {
    const base = c.lessons.findIndex(l => l.title === u.lessons[0].title);
    u.lessons.forEach((l, k) => out.push({kind:'lesson', title:l.title, unit:ui, i:base + k}));
    out.push({kind:'review', title:`Unit ${ui + 1} review and quiz`, unit:ui});
  });
  out.push({kind:'final', title:'Final practice exam and celebration'});
  return out;
}
const KIT_OFFS = {1:[0], 2:[0, 2], 3:[0, 2, 4], 4:[0, 1, 2, 3], 5:[0, 1, 2, 3, 4]};
function kitDates(n){
  const k = kitSet(); if (!k.start) return [];
  const s = new Date(k.start + 'T12:00'); if (isNaN(s)) return [];
  const offs = KIT_OFFS[k.days] || KIT_OFFS[2], out = [];
  for (let w = 0; out.length < n; w++) offs.forEach(o => { if (out.length < n) { const d = new Date(s); d.setDate(s.getDate() + w * 7 + o); out.push(d); } });
  return out;
}
const kDate = d => d ? d.toLocaleDateString(undefined, {weekday:'short', month:'short', day:'numeric'}) : '';

/* ---------- Small builders ---------- */
const kLines = n => `<div class="lines">${'<i></i>'.repeat(n)}</div>`;
const kBlank = (label, w) => `<span class="fill">${esc(label)}: <span class="u" style="min-width:${w || 14}em"></span></span>`;
function kSeed(str){ let h = 7; for (const ch of String(str)) h = (h * 31 + ch.charCodeAt(0)) >>> 0; return () => (h = (h * 1103515245 + 12345) >>> 0) / 4294967296; }
const kShuffle = (a, seed) => { const r = kSeed(seed), b = a.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
const LET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
const kMin = (m, f) => Math.max(5, Math.round(m * f / 5) * 5);
const kHead = (c, title, student) => { const k = kitSet();
  return `<div class="dochead"><div><b>${esc(CONTACT.org)}</b> · ${esc(CONTACT.unit)}<br><span class="muted">${esc(k.className || (c ? c.title : 'McLearn class'))}${k.teacher ? ' · ' + esc(k.teacher) : ''}</span></div>
  ${student ? `<div class="right">${kBlank('Name', 13)}<br>${kBlank('Date', 8)}</div>` : ''}</div><h1>${esc(title)}</h1>`; };
const kFoot = c => `<p class="docfoot">${esc(CONTACT.org)} · ${esc(CONTACT.unit)} · ${esc(CONTACT.city)} · ${esc(CONTACT.email)} · ${esc(CONTACT.phone)}<br>${c && c.publisher ? `Independent study material, not affiliated with or endorsed by ${esc(c.publisher)}. ` : ''}Free to print and copy for teaching. McLearn course records are not licenses, certifications or academic credit.</p>`;
const kTermsOf = (c, lessons) => { const seen = new Set(), out = []; lessons.forEach(l => (l.terms || []).forEach(t => { const k = String(t.t).toLowerCase(); if (!seen.has(k)) { seen.add(k); out.push(t); } })); return out; };
const unitLessons = (c, u) => c.units ? c.lessons.filter(l => l.unit === c.units[u].title) : c.lessons;
const unitTitle = (c, u) => c.units ? `Unit ${u + 1}: ${c.units[u].title}` : 'All lessons';

/* Vocabulary match: numbered terms on the left, lettered definitions (shuffled) on the right. */
function kMatch(terms, seed){
  const T = terms.slice(0, 12), D = kShuffle(T.map((t, i) => ({d:t.d, i})), seed);
  const key = T.map((t, i) => LET[D.findIndex(x => x.i === i)]);
  return {html:`<table class="match"><tbody>${T.map((t, i) => `<tr><td class="ans">____</td><td><b>${i + 1}. ${esc(t.t)}</b></td><td>${D[i] ? `<b>${LET[i]}.</b> ${esc(D[i].d)}` : ''}</td></tr>`).join('')}</tbody></table>`, key};
}
const kMC = (qs, start) => `<ol class="q" start="${start || 1}">${qs.map(q => `<li>${esc(q.q)}<ol type="A">${q.choices.map(ch => `<li>${esc(ch)}</li>`).join('')}</ol></li>`).join('')}</ol>`;
const kKeyMC = (qs, start) => `<ol class="key" start="${start || 1}">${qs.map(q => `<li><b>${LET[q.answer]}. ${esc(q.choices[q.answer])}</b>${q.explanation ? ' ' + esc(q.explanation) : ''}</li>`).join('')}</ol>`;

/* Guided notes: key ideas with the lesson's own terms blanked out, and a word bank. */
function kCloze(l){
  const terms = (l.terms || []).map(t => String(t.t)).filter(t => t.length > 2).sort((a, b) => b.length - a.length), used = [];
  const ideas = keyIdeas(l, 6).map(s => { const hit = terms.find(t => !used.includes(t) && s.toLowerCase().includes(t.toLowerCase()));
    if (!hit) return {s:esc(s), a:null}; used.push(hit); const at = s.toLowerCase().indexOf(hit.toLowerCase());
    return {s:esc(s.slice(0, at)) + '<span class="u" style="min-width:' + Math.max(6, hit.length * 0.6) + 'em"></span>' + esc(s.slice(at + hit.length)), a:hit}; });
  return {ideas, bank:kShuffle(used, l.title)};
}

/* ---------- The documents ---------- */
const KDOCS = [
  // [id, label, what it is, group, needsUnit]
  ['syllabus', 'Syllabus', 'Course description, outcomes, schedule, grading, policies and contacts.', 'Plan the class'],
  ['pacing', 'Pacing calendar', 'Every class session in order, with dates once you set a start date.', 'Plan the class'],
  ['plans', 'Lesson plans', 'A timed plan for every lesson: warm-up, mini-lesson, guided and independent practice, check, exit ticket, support and extension.', 'Plan the class', true],
  ['handouts', 'Student handouts (guided notes)', 'Fill-in-the-blank notes for each lesson with a word bank, vocabulary and the worked example.', 'Teach', true],
  ['worksheets', 'Worksheets with answer key', 'Vocabulary match, quick-check questions, practice tasks with writing space and an apply-it task.', 'Teach', true],
  ['organizer', 'Unit organizer (K-W-L)', 'What I know, want to know and learned, plus the unit\'s lessons and big ideas.', 'Teach', true],
  ['wordwall', 'Word wall cards', 'Large vocabulary cards to cut out and post.', 'Teach', true],
  ['exits', 'Exit tickets', 'Two half-page tickets per sheet, one per lesson.', 'Check learning', true],
  ['quiz', 'Unit quiz with answer key', 'Every quick-check question in the unit plus a vocabulary match.', 'Check learning', true],
  ['final', 'Final practice exam with answer key', '50 questions across every topic, with explanations.', 'Check learning'],
  ['rubrics', 'Rubrics and scoring guides', 'Project, presentation and participation rubrics, plus written-response scoring guides where the course has them.', 'Check learning'],
  ['attendance', 'Attendance sheet', 'Student rows and one column per session date.', 'Run the class'],
  ['signin', 'Sign-in sheet', 'For open houses, workshops and visitors: name, contact, time in and out.', 'Run the class'],
  ['gradebook', 'Gradebook and progress tracker', 'Students by unit quizzes, projects, participation and final.', 'Run the class'],
  ['checklist', 'Student progress checklist', 'Every lesson with a check box and date, for learners to keep in a folder.', 'Run the class'],
  ['studylog', 'Study log', 'A weekly log of study time, what was studied and what comes next.', 'Run the class'],
  ['letter', 'Family letter with return slip', 'Welcome letter for families or employers, with a signed return slip.', 'Reach families and the community'],
  ['brochure', 'Tri-fold brochure', 'A two-sided, three-panel course pamphlet. Print landscape, double-sided, flip on short edge.', 'Reach families and the community'],
  ['flyer', 'Enrollment flyer', 'A one-page flyer with tear-off contact strips.', 'Reach families and the community'],
  ['certificate', 'Course Completion Record', 'A blank completion record to fill in for each learner who finishes.', 'Celebrate'],
  ['awards', 'Classroom awards', 'Six classroom awards: perfect attendance, most improved, star learner, streak champion, top project and helping hand.', 'Celebrate']
];

const KB = {};
KB.syllabus = c => { const k = kitSet(), ss = kitSessions(c), wk = Math.ceil(ss.length / (k.days || 2));
  return kHead(c, `${c.title}: course syllabus`) + `<table class="info"><tbody>
  <tr><th>Instructor</th><td>${esc(k.teacher) || '<span class="u" style="min-width:16em"></span>'}</td><th>Contact</th><td><span class="u" style="min-width:12em"></span></td></tr>
  <tr><th>Meets</th><td>${k.days} time${k.days == 1 ? '' : 's'} a week, ${k.minutes} minutes${k.place ? ' · ' + esc(k.place) : ''}</td><th>Length</th><td>${ss.length} sessions, about ${wk} weeks${k.start ? ', starting ' + esc(kDate(kitDates(1)[0])) : ''}</td></tr>
  <tr><th>Program</th><td colspan="3">${esc(CONTACT.org)} ${esc(CONTACT.unit)}, ${esc(CONTACT.city)} · ${esc(CONTACT.email)} · ${esc(CONTACT.phone)}</td></tr></tbody></table>
  <h2>About this course</h2>${paras(c.description)}
  ${(c.objectives || []).length ? `<h2>What you will be able to do</h2><ul>${c.objectives.map(o => `<li>${esc(o)}</li>`).join('')}</ul>` : ''}
  <h2>Course outline</h2>${(c.units || [{title:'Lessons', lessons:c.lessons}]).map((u, ui) => `<h3>${c.units ? 'Unit ' + (ui + 1) + ': ' : ''}${esc(u.title)}</h3>${u.summary ? `<p class="muted">${esc(u.summary)}</p>` : ''}<ol>${u.lessons.map(l => `<li>${esc(l.title)}</li>`).join('')}</ol>`).join('')}
  <h2>How the class works</h2><ul><li><b>Each session:</b> a warm-up, a short lesson, guided practice, independent practice and an exit ticket.</li><li><b>Between sessions:</b> finish the lesson in the free McLearn app (${esc(CONTACT.web)}) and do 10 minutes of spaced review.</li><li><b>Each unit</b> ends with a review day and a unit quiz.</li><li><b>The course</b> ends with a full practice exam and a project or written response.</li></ul>
  <h2>Grading</h2><table class="grid"><thead><tr><th>Part</th><th class="num">Weight</th></tr></thead><tbody>${[['Participation and exit tickets', 10], ['Worksheets and guided notes', 20], ['Unit quizzes', 25], ['Projects and written responses', 25], ['Final practice exam', 20]].map(([a, b]) => `<tr><td>${a}</td><td class="num">${b}%</td></tr>`).join('')}</tbody></table>
  <p class="small muted">Adjust the weights to your program's rules. Practice exam scores are class grades, not official test scores.</p>
  <h2>Materials</h2><ul><li>A folder or binder for handouts, worksheets and this syllabus</li><li>Pencil, highlighter and notebook paper</li><li>Optional: a phone, tablet, Chromebook or computer for the free McLearn app (works offline once opened)</li></ul>
  <h2>Class expectations</h2><ul><li>Come ready to learn and on time. Tell the instructor ahead of time about any absence.</li><li>Respect every voice. Disagree with ideas, never with people.</li><li>Do your own work. Ask for help early.</li><li>Accommodations: talk privately with the instructor about anything that would help you learn.</li></ul>
  <h2>Additional policies</h2>${kLines(4)}
  <div class="slip"><p><b>Syllabus acknowledgment.</b> I have read this syllabus and understand how the class works.</p><p>${kBlank('Learner signature', 14)} ${kBlank('Date', 8)}</p></div>` + kFoot(c); };

KB.pacing = c => { const ss = kitSessions(c), ds = kitDates(ss.length), k = kitSet();
  return kHead(c, `${c.title}: pacing calendar`) + `<p class="small">${ss.length} sessions of about ${k.minutes} minutes, ${k.days} a week.${k.start ? '' : ' Set a start date in the class kit to fill in the dates.'} Each lesson session uses the lesson plan, handout, worksheet and exit ticket for that lesson.</p>
  <table class="grid"><thead><tr><th class="num">#</th><th>Date</th><th>Session</th><th>Materials</th><th class="chk">Done</th></tr></thead><tbody>
  ${ss.map((s, n) => `<tr><td class="num">${n + 1}</td><td>${esc(kDate(ds[n])) || '<span class="u" style="min-width:6em"></span>'}</td><td>${s.kind === 'lesson' ? `Lesson ${s.i + 1}: ${esc(s.title)}` : `<b>${esc(s.title)}</b>`}</td><td class="small">${s.kind === 'lesson' ? 'Plan, handout, worksheet, exit ticket' : s.kind === 'review' ? 'Organizer, word wall, unit quiz' : s.kind === 'final' ? 'Final practice exam, completion records, awards' : 'Syllabus, family letter, K-W-L'}</td><td class="chk">☐</td></tr>`).join('')}</tbody></table>` + kFoot(c); };

KB.plans = (c, u) => { const k = kitSet(), M = +k.minutes || 60, ls = unitLessons(c, u);
  const t = {warm:kMin(M, .1), mini:kMin(M, .3), guided:kMin(M, .2), indep:kMin(M, .25), close:kMin(M, .15)};
  return ls.map(l => { const i = c.lessons.indexOf(l), prev = c.lessons[i - 1], pq = prev && (prev.quiz || [])[0], ideas = keyIdeas(l, 6), pr = l.practice || [];
    return `<section class="page">${kHead(c, `Lesson plan ${i + 1}: ${l.title}`)}
    <table class="info"><tbody><tr><th>Unit</th><td>${esc(l.unit || '')}</td><th>Time</th><td>${M} minutes</td></tr><tr><th>Objective</th><td colspan="3">${esc(l.objective || '')}</td></tr>
    <tr><th>Materials</th><td colspan="3">Student handout ${i + 1}, worksheet ${i + 1}, exit ticket ${i + 1}; optional device with the lesson open (${esc(CONTACT.web)}, lesson ${i + 1})</td></tr>
    ${(l.terms || []).length ? `<tr><th>Vocabulary</th><td colspan="3">${l.terms.map(x => esc(x.t)).join(' · ')}</td></tr>` : ''}</tbody></table>
    <h2>1. Warm-up <span class="mins">${t.warm} min</span></h2><p>${pq ? `<b>Retrieval from last lesson:</b> ${esc(pq.q)} <span class="muted">(Answer: ${LET[pq.answer]}. ${esc(pq.choices[pq.answer])})</span>` : `<b>Activate what learners know:</b> "What do you already know about ${esc(l.title.toLowerCase())}? Write two things, then share with a partner."`}</p>
    <h2>2. Mini-lesson <span class="mins">${t.mini} min</span></h2><p class="small muted">Teach these key ideas while learners fill in the guided notes (handout ${i + 1}).</p>${ideas.length ? `<ol>${ideas.map(s => `<li>${esc(s)}</li>`).join('')}</ol>` : paras(l.content)}
    ${l.example ? `<p><b>Model it:</b></p><div class="box">${paras(l.example)}</div>` : ''}
    <h2>3. Guided practice <span class="mins">${t.guided} min</span></h2>${pr[0] ? `<p>Work through this together. Think aloud, then let pairs finish it.</p><div class="box"><p><b>Task:</b> ${esc(pr[0].task)}</p><p class="small"><b>Look for:</b> ${esc(pr[0].answer)}</p></div>` : '<p>Pairs complete the vocabulary match on the worksheet and explain each choice to each other.</p>'}
    <h2>4. Independent practice <span class="mins">${t.indep} min</span></h2><p>Learners complete worksheet ${i + 1}${pr.length > 1 ? ` (practice tasks ${pr.length > 2 ? '2 and 3' : '2'})` : ''}${l.apply ? ' and begin the apply-it task' : ''}. Circulate, ask "How do you know?", and note who needs a reteach.</p>
    <h2>5. Check and close <span class="mins">${t.close} min</span></h2>${(l.quiz || []).length ? `<p>Ask the quick-check questions (whiteboards or show of fingers), then hand out exit ticket ${i + 1}.</p><ol class="small">${l.quiz.map(q => `<li>${esc(q.q)} <b>(${LET[q.answer]}. ${esc(q.choices[q.answer])})</b></li>`).join('')}</ol>` : `<p>Hand out exit ticket ${i + 1}.</p>`}
    <h2>Support and extension</h2><ul><li><b>Extra support:</b> give the word bank first, pair with a peer, read the example aloud, shorten the practice to the first task.</li><li><b>Language learners:</b> pre-teach the vocabulary with pictures or gestures; offer sentence frames such as "${esc((l.terms || [{t:'This idea'}])[0].t)} means ___ because ___."</li><li><b>Extension:</b> ${l.deeper ? esc(firstSentence(String(l.deeper).split(/\n\s*\n/)[0])) + ' Have fast finishers explain how this changes the lesson\'s main idea.' : 'Write a new example of the main idea from your own life or work.'}</li></ul>
    <h2>Homework</h2><p>Finish lesson ${i + 1} in the McLearn app${l.apply ? ' and complete the apply-it task' : ''}. Do 10 minutes of spaced review.</p>
    <h2>Teacher notes and reflection</h2>${kLines(3)}</section>`; }).join('') + kFoot(c); };

KB.handouts = (c, u) => unitLessons(c, u).map(l => { const i = c.lessons.indexOf(l), z = kCloze(l);
  return `<section class="page">${kHead(c, `Guided notes ${i + 1}: ${l.title}`, true)}<p><b>Goal:</b> ${esc(l.objective || '')}</p>
  <h2>Key ideas</h2>${z.bank.length ? `<p class="bank"><b>Word bank:</b> ${z.bank.map(esc).join(' · ')}</p>` : ''}<ol class="notes">${z.ideas.map(x => `<li>${x.s}</li>`).join('')}</ol>
  ${(l.terms || []).length ? `<h2>Vocabulary</h2><table class="grid"><thead><tr><th style="width:28%">Term</th><th>What it means</th><th style="width:28%">My example or picture</th></tr></thead><tbody>${l.terms.map(t => `<tr><td><b>${esc(t.t)}</b></td><td>${esc(t.d)}</td><td></td></tr>`).join('')}</tbody></table>` : ''}
  ${l.example ? `<h2>Worked example</h2><div class="box">${paras(l.example)}</div>` : ''}
  <h2>In my own words</h2><p class="small">Summarize the lesson in two or three sentences.</p>${kLines(4)}<h2>One question I still have</h2>${kLines(2)}
  ${z.ideas.some(x => x.a) ? `<p class="tkey">Teacher key: ${z.ideas.map((x, n) => x.a ? `${n + 1}. ${esc(x.a)}` : '').filter(Boolean).join(' · ')}</p>` : ''}</section>`; }).join('') + kFoot(c);

KB.worksheets = (c, u) => { const keys = [];
  const body = unitLessons(c, u).map(l => { const i = c.lessons.indexOf(l), m = kMatch(l.terms || [], l.title), qs = l.quiz || [], pr = l.practice || [];
    keys.push(`<h3>Worksheet ${i + 1}: ${esc(l.title)}</h3>${m.key.length ? `<p><b>A.</b> ${m.key.map((x, n) => `${n + 1}-${x}`).join(', ')}</p>` : ''}${qs.length ? `<p><b>B.</b></p>${kKeyMC(qs)}` : ''}${pr.length ? `<p><b>C. Suggested answers</b></p><ol>${pr.map(p => `<li>${esc(p.answer)}</li>`).join('')}</ol>` : ''}`);
    return `<section class="page">${kHead(c, `Worksheet ${i + 1}: ${l.title}`, true)}
    ${m.key.length ? `<h2>A. Vocabulary match</h2><p class="small">Write the letter of the meaning next to each term.</p>${m.html}` : ''}
    ${qs.length ? `<h2>B. Quick check</h2><p class="small">Circle the best answer.</p>${kMC(qs)}` : ''}
    ${pr.length ? `<h2>C. Practice</h2>${pr.map((p, n) => `<p><b>${n + 1}.</b> ${esc(p.task)}</p>${kLines(4)}`).join('')}` : ''}
    ${l.apply ? `<h2>D. Apply it</h2>${paras(l.apply)}${kLines(5)}` : ''}
    <p class="score">Score: ______ / ______</p></section>`; }).join('');
  return body + `<section class="page">${kHead(c, `Answer key: worksheets, ${unitTitle(c, u)}`)}${keys.join('')}</section>` + kFoot(c); };

KB.organizer = (c, u) => { const ls = unitLessons(c, u);
  return kHead(c, `Unit organizer: ${unitTitle(c, u)}`, true) + `${c.units && c.units[u] && c.units[u].summary ? `<p>${esc(c.units[u].summary)}</p>` : ''}
  <table class="grid kwl"><thead><tr><th>K: What I already know</th><th>W: What I want to know</th><th>L: What I learned</th></tr></thead><tbody><tr><td></td><td></td><td></td></tr></tbody></table>
  <h2>Lessons in this unit</h2><table class="grid"><thead><tr><th>Lesson</th><th>Big idea in my words</th><th class="chk">Done</th></tr></thead><tbody>${ls.map(l => `<tr><td><b>${c.lessons.indexOf(l) + 1}. ${esc(l.title)}</b></td><td style="height:3.2em"></td><td class="chk">☐</td></tr>`).join('')}</tbody></table>
  <h2>Connect the ideas</h2><p class="small">How do two of these lessons connect? Give an example.</p>${kLines(4)}` + kFoot(c); };

KB.wordwall = (c, u) => { const ts = kTermsOf(c, unitLessons(c, u));
  return `<h1 class="noprint-h">Word wall: ${esc(unitTitle(c, u))}</h1><p class="small">Cut along the lines. ${ts.length} terms.</p><div class="cards">${ts.map(t => `<div class="wcard"><b>${esc(t.t)}</b><span>${esc(t.d)}</span></div>`).join('')}</div>` + kFoot(c); };

KB.exits = (c, u) => unitLessons(c, u).map(l => { const i = c.lessons.indexOf(l), q = (l.quiz || [])[0];
  const one = `<div class="ticket">${kBlank('Name', 12)} ${kBlank('Date', 7)}<h3>Exit ticket ${i + 1}: ${esc(l.title)}</h3>
    ${q ? `<p><b>1.</b> ${esc(q.q)}</p><p class="small">${q.choices.map((ch, n) => `${LET[n]}. ${esc(ch)}`).join(' &nbsp; ')}</p>` : ''}
    <p><b>${q ? 2 : 1}.</b> In one sentence, what is the most important idea from today?</p>${kLines(2)}<p><b>${q ? 3 : 2}.</b> How sure do I feel? &nbsp; ☐ I could teach it &nbsp; ☐ Mostly &nbsp; ☐ I need help</p></div>`;
  return `<section class="page">${one}<div class="cut">✂ - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -</div>${one}</section>`; }).join('') + kFoot(c);

KB.quiz = (c, u) => { const ls = unitLessons(c, u), qs = ls.flatMap(l => l.quiz || []), m = kMatch(kTermsOf(c, ls), 'u' + u);
  return kHead(c, `Unit quiz: ${unitTitle(c, u)}`, true) + `${m.key.length ? `<h2>Part 1. Vocabulary</h2><p class="small">Write the letter of the meaning next to each term.</p>${m.html}` : ''}
  ${qs.length ? `<h2>Part 2. Multiple choice</h2><p class="small">Circle the best answer.</p>${kMC(qs)}` : ''}<p class="score">Score: ______ / ${m.key.length + qs.length}</p>
  <section class="page">${kHead(c, `Answer key: unit quiz, ${unitTitle(c, u)}`)}${m.key.length ? `<p><b>Part 1.</b> ${m.key.map((x, n) => `${n + 1}-${x}`).join(', ')}</p>` : ''}${qs.length ? `<p><b>Part 2.</b></p>${kKeyMC(qs)}` : ''}</section>` + kFoot(c); };

KB.final = c => { const qs = printSet(c, 50).map(x => x.q);
  return kHead(c, `${c.title}: final practice exam`, true) + `<p class="small">${qs.length} questions. Circle the best answer. ${EXAMS[c.id] ? 'This is class practice built from McLearn questions. It is not an official test, and its score is not an official score.' : ''}</p>${kMC(qs)}<p class="score">Score: ______ / ${qs.length}</p>
  <section class="page">${kHead(c, 'Answer key: final practice exam')}${kKeyMC(qs)}</section>` + kFoot(c); };

const RUB = {
  project:[['Understanding of the ideas', 'Accurate and thorough; uses course vocabulary correctly and explains why.', 'Accurate with small gaps; uses most vocabulary correctly.', 'Partly accurate; some ideas confused or missing.', 'Mostly inaccurate or missing.'],
    ['Application', 'Applies the ideas to a real, specific situation with sound reasoning.', 'Applies the ideas with mostly sound reasoning.', 'Application is general or loosely connected.', 'Little or no application.'],
    ['Organization', 'Clear, logical order; easy to follow from start to finish.', 'Mostly clear order.', 'Order is hard to follow in places.', 'No clear order.'],
    ['Communication', 'Clear, correct language suited to the audience; sources cited where used.', 'Mostly clear and correct.', 'Errors sometimes get in the way.', 'Errors make it hard to understand.'],
    ['Effort and completeness', 'All parts complete; goes beyond what was asked.', 'All parts complete.', 'Some parts missing.', 'Most parts missing.']],
  presentation:[['Content', 'Accurate, well chosen and well explained.', 'Accurate and mostly explained.', 'Some errors or thin explanation.', 'Many errors or little content.'],
    ['Delivery', 'Confident voice, eye contact, steady pace.', 'Mostly clear and steady.', 'Hard to hear or rushed at times.', 'Hard to follow.'],
    ['Visuals or examples', 'Help the audience understand.', 'Mostly helpful.', 'Distracting or unclear at times.', 'Missing or unrelated.'],
    ['Time and questions', 'On time; answers questions well.', 'Close to time; answers most questions.', 'Too long or short; some questions unanswered.', 'Far off time; cannot answer questions.']],
  participation:[['Preparation', 'Always ready with materials and homework done.', 'Usually ready.', 'Sometimes ready.', 'Rarely ready.'],
    ['Engagement', 'Contributes often and builds on others\' ideas.', 'Contributes regularly.', 'Contributes when asked.', 'Rarely contributes.'],
    ['Respect and teamwork', 'Listens, encourages and includes others.', 'Works well with others.', 'Sometimes off task in groups.', 'Often off task or disruptive.']]
};
const rubTable = (name, rows) => `<h2>${esc(name)}</h2><table class="grid rub"><thead><tr><th>Criteria</th><th>4 Excellent</th><th>3 Proficient</th><th>2 Developing</th><th>1 Beginning</th><th class="num">Score</th></tr></thead><tbody>${rows.map(r => `<tr><td><b>${esc(r[0])}</b></td>${r.slice(1).map(x => `<td>${esc(x)}</td>`).join('')}<td></td></tr>`).join('')}<tr><td colspan="5" style="text-align:right"><b>Total</b></td><td class="num">/ ${rows.length * 4}</td></tr></tbody></table>`;
KB.rubrics = c => kHead(c, `${c.title}: rubrics and scoring guides`) + `<p>${kBlank('Learner', 14)} ${kBlank('Assignment', 14)}</p>${rubTable('Project or apply-it rubric', RUB.project)}<p><b>Comments:</b></p>${kLines(3)}
  <section class="page">${kHead(c, 'Presentation and participation rubrics')}<p>${kBlank('Learner', 14)}</p>${rubTable('Presentation rubric', RUB.presentation)}${rubTable('Participation rubric', RUB.participation)}</section>
  ${(c.written || []).length ? `<section class="page">${kHead(c, 'Written-response scoring guides')}${c.written.map(T => `<h2>${esc(T.title)} <span class="mins">${T.points} points</span></h2>${guideTable(T)}${T.notes ? `<p class="small"><b>What scorers look for:</b> ${esc(T.notes)}</p>` : ''}`).join('')}</section>` : ''}` + kFoot(c);

KB.attendance = c => { const k = kitSet(), ss = c ? kitSessions(c) : [...Array(12)], ds = kitDates(ss.length), per = 12, pages = [];
  for (let p = 0; p < ss.length; p += per) pages.push(ss.slice(p, p + per).map((s, j) => ({s, d:ds[p + j], n:p + j + 1})));
  return pages.map((cols, pi) => `<section class="page land">${kHead(c, `Attendance${pages.length > 1 ? ` (sheet ${pi + 1} of ${pages.length})` : ''}`)}<p class="small">P = present · A = absent · T = tardy · E = excused</p>
    <table class="grid att"><thead><tr><th class="num">#</th><th style="width:22%">Learner</th>${cols.map(x => `<th class="day">${x.d ? esc(kDate(x.d)) : 'Session ' + x.n}</th>`).join('')}</tr></thead>
    <tbody>${[...Array(+k.rows || 25)].map((_, r) => `<tr><td class="num">${r + 1}</td><td></td>${cols.map(() => '<td></td>').join('')}</tr>`).join('')}</tbody></table></section>`).join('') + kFoot(c); };

KB.signin = c => kHead(c, 'Sign-in sheet') + `<p>${kBlank('Event', 18)} ${kBlank('Date', 9)} ${kBlank('Location', 12)}</p>
  <table class="grid tall"><thead><tr><th class="num">#</th><th style="width:26%">Name</th><th style="width:26%">Email or phone (optional)</th><th>Time in</th><th>Time out</th><th style="width:18%">Signature</th></tr></thead><tbody>${[...Array(20)].map((_, r) => `<tr><td class="num">${r + 1}</td><td></td><td></td><td></td><td></td><td></td></tr>`).join('')}</tbody></table>
  <p class="tiny muted">Contact details are used only to follow up about this class. Leave them blank if you prefer.</p>` + kFoot(c);

KB.gradebook = c => { const k = kitSet(), n = c && c.units ? c.units.length : 4;
  return `<section class="page land">${kHead(c, 'Gradebook and progress tracker')}<table class="grid att"><thead><tr><th class="num">#</th><th style="width:20%">Learner</th>${[...Array(n)].map((_, u) => `<th class="day">Unit ${u + 1} quiz</th>`).join('')}<th class="day">Worksheets</th><th class="day">Project</th><th class="day">Particip.</th><th class="day">Final exam</th><th class="day">Overall</th></tr></thead>
  <tbody>${[...Array(+k.rows || 25)].map((_, r) => `<tr><td class="num">${r + 1}</td><td></td>${'<td></td>'.repeat(n + 5)}</tr>`).join('')}</tbody></table></section>` + kFoot(c); };

KB.checklist = c => kHead(c, `${c.title}: my progress checklist`, true) + `<p class="small">Check each lesson when you finish it and write the date. Take a unit quiz a few days after you finish each unit.</p>
  ${(c.units || [{title:'Lessons', lessons:c.lessons}]).map((u, ui) => `<h2>${c.units ? 'Unit ' + (ui + 1) + ': ' : ''}${esc(u.title)}</h2><table class="grid"><tbody>${u.lessons.map(l => `<tr><td class="chk">☐</td><td>${c.lessons.indexOf(l) + 1}. ${esc(l.title)}</td><td style="width:22%">Date: </td></tr>`).join('')}<tr><td class="chk">☐</td><td><b>Unit ${ui + 1} quiz</b></td><td>Score: </td></tr></tbody></table>`).join('')}
  <h2>Finish line</h2><table class="grid"><tbody><tr><td class="chk">☐</td><td>Final practice exam</td><td style="width:22%">Score: </td></tr><tr><td class="chk">☐</td><td>Project or written response</td><td>Date: </td></tr></tbody></table>` + kFoot(c);

KB.studylog = c => kHead(c, 'My weekly study log', true) + `<p>${kBlank('Goal for this week', 30)}</p><table class="grid tall"><thead><tr><th>Day</th><th>Minutes</th><th style="width:40%">What I studied</th><th>What was hard</th><th class="chk">Review</th></tr></thead><tbody>${['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'].map(d => `<tr><td>${d}</td><td></td><td></td><td></td><td class="chk">☐</td></tr>`).join('')}<tr><td><b>Total</b></td><td></td><td colspan="3"></td></tr></tbody></table>
  <h2>Looking back</h2><p>One thing I can do now that I couldn't do last week:</p>${kLines(2)}<p>My plan for next week:</p>${kLines(2)}<p class="small">${kBlank('Instructor or family initials', 6)}</p>` + kFoot(c);

KB.letter = c => { const k = kitSet(), ss = c ? kitSessions(c) : [], ds = kitDates(1);
  return kHead(c, 'Welcome letter') + `<p>${esc(new Date().toLocaleDateString(undefined, {year:'numeric', month:'long', day:'numeric'}))}</p><p>Dear families, supporters and employers,</p>
  <p>Welcome to <b>${esc(k.className || (c ? c.title : 'our class'))}</b> with ${esc(CONTACT.org)} ${esc(CONTACT.unit)}. ${c ? esc(firstSentence(String(c.description || ''))) : ''} ${ss.length ? `The class meets ${k.days} time${k.days == 1 ? '' : 's'} a week for ${ss.length} sessions${ds[0] ? `, starting ${esc(kDate(ds[0]))}` : ''}.` : ''}</p>
  ${c && (c.objectives || []).length ? `<p>By the end of the course, learners will be able to:</p><ul>${c.objectives.slice(0, 5).map(o => `<li>${esc(o)}</li>`).join('')}</ul>` : ''}
  <p><b>How you can help.</b> Ask your learner to teach you one idea from each class. Help set aside 15 to 20 minutes a day for study. Celebrate effort and steady progress, not only scores.</p>
  <p><b>Free online practice.</b> Every lesson, practice question and study tool is free in the McLearn app at ${esc(CONTACT.web)}. It works on phones, tablets, Chromebooks and computers, even offline once opened.</p>
  <p>${c && c.publisher ? `Please note: this is independent preparation, not an official ${esc(c.publisher)} program, and practice scores are not official scores. ` : ''}Course completion records are not licenses, certifications or academic credit.</p>
  <p>Please reach out with any questions. Thank you for your support.</p><p>Sincerely,</p><p style="margin-top:2.2em">${esc(k.teacher) || '<span class="u" style="min-width:16em"></span>'}<br>${esc(CONTACT.org)} · ${esc(CONTACT.email)} · ${esc(CONTACT.phone)}</p>
  <div class="cut">✂ - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -</div>
  <div class="slip"><p><b>Return slip.</b> Please sign and return to the instructor.</p><p>${kBlank('Learner name', 16)}</p><p>☐ I have read the welcome letter and syllabus. &nbsp; ☐ I would like a call or meeting.</p><p>${kBlank('Family member or supporter', 14)} ${kBlank('Best way to reach me', 12)}</p><p>${kBlank('Signature', 18)} ${kBlank('Date', 8)}</p></div>` + kFoot(c); };

KB.brochure = c => { const k = kitSet(), ss = kitSessions(c), ds = kitDates(1), ls = c.lessons;
  const panel = h => `<div class="panel">${h}</div>`;
  return `<div class="tri">${panel(`<h3>Why learn with McLearn?</h3><ul><li>Full-length course: ${ls.length} lessons${c.units ? ` in ${c.units.length} units` : ''}</li><li>${nQuestions(c).toLocaleString()} practice questions with explanations</li><li>Free app with spaced review, flashcards and progress tracking</li><li>Works on phones, tablets, Chromebooks and computers, even offline</li><li>Printable notes, worksheets and study packs</li></ul><p class="small">${c.publisher ? `Independent preparation, not affiliated with or endorsed by ${esc(c.publisher)}. ` : ''}No score or pass is guaranteed.</p>`)}
    ${panel(`<h3>Contact us</h3><p><b>${esc(CONTACT.org)}</b><br>${esc(CONTACT.unit)}<br>${esc(CONTACT.city)}</p><p>${esc(CONTACT.email)}<br>${esc(CONTACT.phone)}</p><p>${esc(CONTACT.web)}</p>${k.teacher ? `<p>Instructor: ${esc(k.teacher)}</p>` : ''}`)}
    ${panel(`<div class="cover"><p class="small">${esc(CONTACT.org)} · ${esc(CONTACT.unit)}</p><h1>${esc(c.title)}</h1>${c.tagline ? `<p><i>${esc(c.tagline)}</i></p>` : ''}<div class="mark">M</div><p><b>${ss.length} sessions${ds[0] ? ` · starts ${esc(kDate(ds[0]))}` : ''}</b>${k.place ? `<br>${esc(k.place)}` : ''}</p><p class="small">Learn something. Build something. Move forward.</p></div>`)}</div>
  <div class="tri">${panel(`<h3>About the course</h3>${paras(String(c.description || '').split(/\n\s*\n/)[0])}`)}
    ${panel(`<h3>What you will learn</h3><ul>${(c.units || []).slice(0, 8).map(u => `<li>${esc(u.title)}</li>`).join('') || (c.objectives || []).slice(0, 6).map(o => `<li>${esc(o)}</li>`).join('')}</ul>`)}
    ${panel(`<h3>How it works</h3><ol><li>Come to class ${k.days} time${k.days == 1 ? '' : 's'} a week.</li><li>Practice in the free app between classes.</li><li>Take a quiz at the end of each unit.</li><li>Finish with a full practice exam and a project.</li><li>Earn a course completion record and class awards.</li></ol><p><b>Free to start.</b> Ask how to enroll.</p>`)}</div>`; };

KB.flyer = c => { const k = kitSet(), ds = kitDates(1);
  return `<div class="flyer"><p class="small">${esc(CONTACT.org)} · ${esc(CONTACT.unit)} · ${esc(CONTACT.city)}</p><h1 class="big">${esc(c.title)}</h1>${c.tagline ? `<p class="lead"><i>${esc(c.tagline)}</i></p>` : ''}
  <p class="lead">${ds[0] ? `Starts ${esc(kDate(ds[0]))} · ` : ''}${k.days} class${k.days == 1 ? '' : 'es'} a week${k.place ? ' · ' + esc(k.place) : ''}</p>
  <ul class="lead">${(c.objectives || []).slice(0, 4).map(o => `<li>${esc(o)}</li>`).join('')}</ul>
  <p class="lead"><b>${nLessons(c)} lessons · ${nQuestions(c).toLocaleString()} practice questions · free study app</b></p>
  <p>Questions or to enroll: <b>${esc(CONTACT.email)}</b> · <b>${esc(CONTACT.phone)}</b></p>${c.publisher ? `<p class="tiny">Independent preparation, not affiliated with or endorsed by ${esc(c.publisher)}.</p>` : ''}</div>
  <div class="tabs">${[...Array(8)].map(() => `<div>${esc(c.title)}<br>${esc(CONTACT.phone)}<br>${esc(CONTACT.email)}</div>`).join('')}</div>`; };

const certBox = (title, line, c) => { const k = kitSet();
  return `<section class="page land"><div class="certp"><p class="small">${esc(CONTACT.org)} · ${esc(CONTACT.unit)}</p><h1>${esc(title)}</h1><p>This is presented to</p><p class="cline"></p><p>${line}</p>${c ? `<p class="ctitle">${esc(c.title)}</p>` : ''}
  <div class="sigs"><div><span class="u"></span><br>${esc(k.teacher) || 'Instructor'}</div><div><span class="u"></span><br>Date</div></div>
  <p class="tiny">${title === 'Course Completion Record' ? 'A course completion record from McLearn Media. It is not a professional certification, license or academic credit.' : 'A classroom recognition from McLearn Media.'}</p></div></section>`; };
KB.certificate = c => certBox('Course Completion Record', 'for completing every lesson of the McLearn Media course', c);
const AWARDS = [['Perfect Attendance', 'for showing up, every session, ready to learn'], ['Most Improved', 'for steady effort that turned into real growth'], ['Star Learner', 'for curiosity, hard work and excellent results'],
  ['Study Streak Champion', 'for studying day after day without giving up'], ['Top Project', 'for outstanding work that put learning into action'], ['Helping Hand', 'for lifting up classmates and making our class better']];
KB.awards = c => AWARDS.map(([t, l]) => certBox(t, l, c)).join('');

/* ---------- Page wrapper and printing ---------- */
const KIT_CSS = `*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}body{font:12.5pt/1.5 system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;color:#1d1a17;max-width:780px;margin:0 auto;padding:24px 20px 50px;background:#fff}
h1{font:700 1.7em/1.2 Georgia,'Times New Roman',serif;margin:.3em 0 .5em;color:#5c2410}h2{font-size:1.12em;margin:1.2em 0 .35em;border-bottom:2px solid #8a3b1f;padding-bottom:3px}h3{font-size:1.02em;margin:1em 0 .3em}
.muted{color:#5f574f}.small{font-size:.88em}.tiny{font-size:.75em;color:#5f574f}.box{border:1px solid #d9d0c5;border-radius:8px;padding:8px 14px;margin:8px 0;background:#faf7f2}
table{border-collapse:collapse;width:100%;margin:6px 0}td,th{border:1px solid #9e948a;padding:5px 7px;text-align:left;vertical-align:top}th{background:#f3ece3}.num{text-align:center;width:2.6em}.chk{text-align:center;width:3.2em}
.info th{width:15%}.grid.tall td{height:2.1em}.att td{height:1.75em}.att th.day{font-size:.72em;text-align:center}.kwl td{height:16em}.rub td{font-size:.82em}
.dochead{display:flex;justify-content:space-between;gap:12px;font-size:.85em;border-bottom:1px solid #d9d0c5;padding-bottom:6px}.dochead .right{text-align:right;line-height:2}
.u{display:inline-block;border-bottom:1px solid #1d1a17;min-width:10em;height:1.1em;vertical-align:bottom}.fill{white-space:nowrap;margin-right:12px}
.lines{margin:4px 0 10px;break-inside:avoid}.lines i{display:block;height:2em;border-bottom:1px solid #9e948a}
ol.q>li{margin:0 0 10px;break-inside:avoid}ol.q ol{margin:3px 0}ol.notes>li{margin-bottom:10px;line-height:2}.bank{border:1px dashed #8a3b1f;padding:6px 10px;border-radius:6px}
.match td{border:0;border-bottom:1px solid #e3dbd0}.match .ans{width:3.5em}.score{text-align:right;font-weight:700;margin-top:14px}.mins{float:right;font-size:.85em;color:#5f574f;font-weight:400}
.tkey{font-size:.72em;color:#5f574f;border-top:1px dotted #9e948a;margin-top:18px;padding-top:4px;transform:rotate(180deg);text-align:right}
.ticket{border:2px solid #1d1a17;border-radius:10px;padding:10px 16px;min-height:44vh}.cut{text-align:center;color:#5f574f;margin:10px 0;letter-spacing:2px;font-size:.8em}
.slip{border:2px dashed #8a3b1f;border-radius:10px;padding:8px 16px;margin-top:14px}.docfoot{font-size:.72em;color:#5f574f;border-top:1px solid #d9d0c5;margin-top:24px;padding-top:6px}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:0}.wcard{border:1px dashed #5f574f;padding:16px;min-height:150px;display:flex;flex-direction:column;justify-content:center;text-align:center;break-inside:avoid}.wcard b{font:700 1.6em Georgia,serif;color:#5c2410}.wcard span{font-size:.85em;margin-top:6px}
.tri{display:grid;grid-template-columns:1fr 1fr 1fr;gap:0;min-height:7in;break-after:page}.panel{padding:16px 20px;border-right:1px dotted #c9bfb3;font-size:.92em}.panel:last-child{border-right:0}.panel h3{color:#5c2410;border-bottom:2px solid #8a3b1f;padding-bottom:3px}
.cover{text-align:center;padding-top:20px}.cover h1{font-size:1.9em}.mark{width:84px;height:84px;margin:20px auto;border-radius:22px;background:#8a3a1a;color:#fff;display:grid;place-items:center;font:700 44px Georgia,serif}
.flyer{border:4px solid #8a3a1a;border-radius:14px;padding:22px 28px;text-align:center}.flyer .big{font-size:2.6em}.lead{font-size:1.15em}.flyer ul{text-align:left;display:inline-block}
.tabs{display:grid;grid-template-columns:repeat(8,1fr);margin-top:10px}.tabs div{writing-mode:vertical-rl;transform:rotate(180deg);border:1px dashed #5f574f;padding:8px 4px;font-size:.72em;height:2.4in;text-align:left}
.certp{border:10px double #8a3a1a;padding:34px 40px;text-align:center;min-height:6.6in;display:flex;flex-direction:column;justify-content:center}.certp h1{font-size:2.5em}.cline{border-bottom:1.5px solid #1d1a17;width:70%;margin:18px auto 12px;height:1.6em}.ctitle{font:700 1.3em Georgia,serif}
.sigs{display:flex;justify-content:space-around;margin-top:36px}.sigs .u{min-width:14em}
.stick{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.stick div{border:3px solid #8a3a1a;border-radius:50%;aspect-ratio:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:10px;font-weight:700;color:#5c2410}.stick b{font-size:2em;color:#c98a1b}
.page{break-before:page}.page:first-child,.tri+.page{break-before:auto}.bar{background:#fbeee6;border:1px solid #e3c6b6;border-radius:8px;padding:8px 12px;margin-bottom:16px;font-size:.9em}
@media print{body{padding:0;max-width:none}.bar{display:none}a{color:inherit;text-decoration:none}h2{break-after:avoid}tr{break-inside:avoid}}`;
function kitHTML(title, body, land){
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(title)}</title><style>${KIT_CSS}${land ? '@page{size:landscape;margin:.4in}' : '@page{margin:.55in}'}</style></head><body>
<p class="bar">To print or save as a PDF, use your browser's Print command (Ctrl+P, or Share then Print on a phone or tablet).</p>${body}</body></html>`;
}
const LAND = ['brochure', 'attendance', 'gradebook', 'certificate', 'awards'];
function kitBuild(c, d, u){
  const def = KDOCS.find(x => x[0] === d); if (!def || !KB[d]) return null;
  const title = `${def[1]}${def[4] && c ? ' · ' + unitTitle(c, u) : ''}${c ? ' · ' + c.title : ''}`;
  return {title, name:`mclearn-${c ? c.slug + '-' : ''}${d}${def[4] && c && c.units ? '-unit' + (u + 1) : ''}.html`, html:kitHTML(title, KB[d](c, u), LAND.includes(d))};
}
function kitBinder(c){
  const parts = [], once = KDOCS.filter(x => !x[4]).map(x => x[0]), per = KDOCS.filter(x => x[4]).map(x => x[0]), nU = c.units ? c.units.length : 1;
  ['syllabus', 'pacing', 'letter', 'rubrics'].forEach(d => parts.push(KB[d](c)));
  for (let u = 0; u < nU; u++) per.forEach(d => parts.push(KB[d](c, u)));
  once.filter(d => !['syllabus', 'pacing', 'letter', 'rubrics', 'brochure', 'attendance', 'gradebook', 'certificate', 'awards'].includes(d)).forEach(d => parts.push(KB[d](c)));
  return kitHTML(`${c.title}: complete teacher binder`, `<h1>${esc(c.title)}</h1><p class="lead">Complete teacher binder · ${esc(CONTACT.org)} ${esc(CONTACT.unit)}</p><p>Contents: syllabus, pacing calendar, family letter, rubrics, then for each unit the lesson plans, guided notes, worksheets with keys, unit organizer, word wall, exit tickets and unit quiz, then the final exam, sign-in sheet, progress checklist and study log. Print the brochure, attendance sheet, gradebook, completion records and awards separately (they print landscape).</p>` + parts.map(p => `<section class="page">${p}</section>`).join(''));
}
function printHTML(html){
  const f = document.createElement('iframe'); f.setAttribute('aria-hidden', 'true'); f.tabIndex = -1; f.title = 'Print preview';
  f.style.cssText = 'position:fixed;right:0;bottom:0;width:1px;height:1px;border:0;opacity:0'; document.body.appendChild(f);
  f.onload = () => { try { f.contentWindow.focus(); f.contentWindow.print(); } catch (e) { toast('Printing is not available here. Use Download, then print the file.'); } setTimeout(() => f.remove(), 60000); };
  f.srcdoc = html;
}

/* ---------- Screens ---------- */
const kitCourses = () => courses.filter(c => FULL[c.id]);
const kitForm = () => { const k = kitSet();
  return `<section class="sec band"><h2>Your class details</h2><p class="small muted">These appear on syllabi, letters, flyers, completion records and calendars. They stay on this device.</p>
  <form data-form="kit" class="form"><div><label for="kt">Instructor name</label><input id="kt" name="teacher" maxlength="60" value="${esc(k.teacher)}" placeholder="For example: Ms. Rivera"></div>
  <div><label for="kc">Class name (optional)</label><input id="kc" name="className" maxlength="80" value="${esc(k.className)}" placeholder="For example: Saturday Praxis Prep"></div>
  <div><label for="kp">Where it meets (optional)</label><input id="kp" name="place" maxlength="80" value="${esc(k.place)}" placeholder="For example: Room 12 or online"></div>
  <div><label for="ks">Start date</label><input id="ks" name="start" type="date" value="${esc(k.start)}"></div>
  <div><label for="kd">Sessions a week</label><select id="kd" name="days">${[1, 2, 3, 4, 5].map(n => opt(String(n), String(k.days), n + (n === 1 ? ' session' : ' sessions'))).join('')}</select></div>
  <div><label for="km">Minutes a session</label><select id="km" name="minutes">${[30, 45, 50, 60, 75, 90, 120].map(n => opt(String(n), String(k.minutes), n + ' minutes')).join('')}</select></div>
  <div><label for="kr">Rows on class sheets</label><select id="kr" name="rows">${[10, 15, 20, 25, 30, 35].map(n => opt(String(n), String(k.rows), n + ' learners')).join('')}</select></div>
  <div style="grid-column:1/-1"><button class="btn quiet">Save class details</button></div></form></section>`; };
V.classkit = () => `<h1 tabindex="-1">Class kit: printables for a whole class</h1><p class="muted reading">Everything a teacher, tutor or group leader needs to run a McLearn course as a class, ready to print or save as a PDF: syllabus, pacing calendar, lesson plans, handouts, worksheets with answer keys, quizzes, exit tickets, rubrics, attendance and sign-in sheets, a family letter, a brochure, a flyer, completion records and awards. Free, and made on your device.</p>
  ${kitForm()}
  ${['academic', 'original', 'finance'].map(dv => { const cs = kitCourses().filter(c => c.division === dv); return cs.length ? `<section class="sec band"><h2>${esc(DIV[dv].short)}</h2><ul class="list">${cs.map(c => `<li><a href="#kit-${c.slug}"><b>${esc(c.title)}</b></a><br><span class="muted small">${nLessons(c)} lessons · ${KDOCS.length} kinds of printables</span></li>`).join('')}</ul></section>` : ''; }).join('')}
  <section class="sec band"><h2>For any class or event</h2><div class="row">${['signin', 'studylog', 'awards'].map(d => `<button class="btn sm quiet" data-act="kitPrint" data-d="${d}">Print ${esc(KDOCS.find(x => x[0] === d)[1].toLowerCase())}</button>`).join('')}</div>
  <p class="small" style="margin-top:10px">Learners can also print their own <a href="#record">study activity record</a>, and earn printable rewards on the <a href="#rewards">Rewards</a> page.</p></section>`;
CV.kit = c => { const nU = c.units ? c.units.length : 1, u = Math.min(KIT.unit, nU - 1), groups = [...new Set(KDOCS.map(x => x[3]))];
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a> · <a href="#classkit">All class kits</a></p><h1 tabindex="-1">${esc(c.title)}: class kit</h1>
  <p class="muted reading">Print any piece, or save it as a PDF from the Print window. Download keeps a copy you can open, print or edit later, even offline.</p>
  <section class="sec band"><h2>Complete teacher binder</h2><p class="small">Everything for every unit in one file (${nLessons(c)} lesson plans, handouts, worksheets, quizzes and more). Large: allow a moment.</p><div class="row"><button class="btn" data-act="kitBinder" data-c="${c.id}">Download the teacher binder</button></div></section>
  ${kitForm()}
  ${nU > 1 ? `<section class="sec band"><label for="kun"><b>Unit for lesson materials</b></label> <select id="kun" data-act="kitUnit" style="width:auto;max-width:100%">${c.units.map((x, k) => opt(String(k), String(u), `Unit ${k + 1}: ${x.title}`)).join('')}</select><p class="tiny muted">Items marked "by unit" use this unit.</p></section>` : ''}
  ${groups.map(g => `<section class="sec band"><h2>${esc(g)}</h2><ul class="list">${KDOCS.filter(x => x[3] === g).map(([d, label, what, , byU]) => `<li><b>${esc(label)}</b>${byU && nU > 1 ? ' <span class="tag">by unit</span>' : ''}<br><span class="small muted">${esc(what)}</span>
    <div class="row" style="margin-top:6px"><button class="btn sm" data-act="kitPrint" data-c="${c.id}" data-d="${d}">Print</button><button class="btn sm quiet" data-act="kitDl" data-c="${c.id}" data-d="${d}">Download</button></div></li>`).join('')}</ul></section>`).join('')}
  <p class="tiny muted">Free to print and copy for teaching. ${c.publisher ? `Independent study material, not affiliated with or endorsed by ${esc(c.publisher)}. ` : ''}Completion records and awards are classroom recognitions, not professional certifications, licenses or academic credit.</p>`; };

/* Course page: add the class kit next to the other printables */
const _courseKit = V.course;
V.course = c => { const html = _courseKit(c); if (!FULL[c.id]) return html; const a = `<a class="btn sm quiet" href="#guide-${c.slug}">Printable study guide</a>`;
  return html.includes(a) ? html.replace(a, a + `<a class="btn sm quiet" href="#kit-${c.slug}">Class kit for teachers</a>`) : html; };

document.addEventListener('submit', e => { const f = e.target; if (f.dataset.form !== 'kit') return; e.preventDefault(); const d = Object.fromEntries(new FormData(f)), k = kitSet();
  k.teacher = String(d.teacher || '').trim().slice(0, 60); k.className = String(d.className || '').trim().slice(0, 80); k.place = String(d.place || '').trim().slice(0, 80);
  k.start = /^\d{4}-\d{2}-\d{2}$/.test(d.start || '') ? d.start : ''; k.days = Math.min(5, Math.max(1, +d.days || 2)); k.minutes = Math.min(180, Math.max(20, +d.minutes || 60)); k.rows = Math.min(40, Math.max(5, +d.rows || 25));
  save(); toast('Class details saved.'); redraw(); });
Object.assign(A, {
  kitUnit(t){ KIT.unit = +t.value || 0; },
  kitPrint(b){ const c = b.dataset.c ? byId(b.dataset.c) : null, x = kitBuild(c, b.dataset.d, KIT.unit); if (!x) return; printHTML(x.html); log('Printed class material: ' + x.title); },
  kitDl(b){ const c = b.dataset.c ? byId(b.dataset.c) : null, x = kitBuild(c, b.dataset.d, KIT.unit); if (!x) return; dl(x.name, x.html, 'text/html'); toast('Downloaded. Open the file to print it.'); },
  kitBinder(b){ const c = byId(b.dataset.c); dl(`mclearn-${c.slug}-teacher-binder.html`, kitBinder(c), 'text/html'); log('Downloaded the teacher binder: ' + c.title); toast('Teacher binder downloaded. Open the file to print it.'); }
});
