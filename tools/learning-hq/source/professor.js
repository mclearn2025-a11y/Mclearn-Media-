/* ===================== Virtual professor and course counselor =====================
   The professor answers from the course's own lessons, examples, key terms and explanations, so it works
   offline and never makes things up. When a question is outside the course, it offers the free Ask AI hand-off.
   The counselor matches a goal and a state to courses, and links to the official places to confirm requirements. */
I.professor = '<path d="M3 8l9-4 9 4-9 4z"/><path d="M7 10v5c2.5 2 7.5 2 10 0v-5"/><path d="M21 8v6"/>';
I.counselor = '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4.5-6 8-6s7 2 8 6"/>';
NAV.push(['counselor', 'Course counselor'], ['professor', 'Virtual professor']);

const STOP = new Set('a an and are as at be been but by can do does for from has have how i if in into is it its me my of on or our should so than that the their them then there these they this to was what when where which who why will with would you your about also more most other such not no only same very just'.split(' '));
const stem = w => w.length > 5 && w.endsWith('ies') ? w.slice(0, -3) + 'y' : w.length > 5 && w.endsWith('ing') ? w.slice(0, -3) : w.length > 4 && w.endsWith('ed') ? w.slice(0, -2) : w.length > 4 && w.endsWith('es') ? w.slice(0, -2) : w.length > 3 && w.endsWith('s') && !w.endsWith('ss') ? w.slice(0, -1) : w;
const toks = t => lc(t).replace(/[^a-z0-9\s-]/g, ' ').split(/[\s-]+/).filter(w => w.length > 1 && !STOP.has(w)).map(stem);
const firstSentence = p => (String(p).match(/^[\s\S]*?[.!?](?=\s|$)/) || [p])[0].trim();
/* "Lesson in 60 seconds": the main idea of each paragraph. Lessons usually open a paragraph with its main idea, but
   many open with a short label ("Naming (1911 to 1944).", "Three common patterns.") or a lead-in that ends in a colon.
   Those are skipped, and the first full sentence after them (a list item counts) is used instead. A paragraph with no
   full sentence is left out, and repeated ideas are dropped. (No regex lookbehind: older iPhones cannot parse it.) */
const ideaWords = t => t.split(/\s+/).filter(Boolean).length;
const IDEA_ABBR = /\b(U\.S|e\.g|i\.e|vs|etc|Dr|Mr|Mrs|Ms|St|No|approx)\./g;
const isListLine = x => /^\s*([-*\u2022]|\d+[.)])\s+/.test(x);
/* A paragraph's sentences in order, as [sentence, isHeading]. The opening line counts as a heading when a list follows it. */
function ideaSentences(p){
  const lines = String(p).split('\n').filter(x => x.trim()), out = [];
  lines.forEach((line, k) => {
    const body = line.replace(/^\s*([-*\u2022]|\d+[.)])\s+/, '').replace(IDEA_ABBR, m => m.replace(/\./g, '\u2024')).replace(/(\d)\.(\d)/g, '$1\u2024$2').trim();
    const parts = (body.match(/\S.*?(?:[.!?]+["\u201d')\]]*(?=\s|$)|$)/g) || [body]).map(x => x.replace(/\u2024/g, '.').trim()).filter(Boolean);
    const head = k === 0 && lines.length > 1 && isListLine(lines[1]) && parts.length === 1;
    parts.forEach(t => out.push([t, head]));
  });
  return out;
}
const isLabel = ([t, head]) => head || ideaWords(t) < 6 || /:\s*$/.test(t) || (/\?["\u201d')]*$/.test(t) && ideaWords(t) < 10) || (ideaWords(t) <= 8 && t.includes(':') && (ideaWords(t.split(':')[0]) <= 3 || ideaWords(t.split(':').slice(1).join(':')) <= 3));
function keyIdeas(l, n){
  if (l.plain && !S.fullWords) return l.plain.split('\n\n').slice(0, n || 6); // plain paragraphs are short enough to stand whole
  const seen = new Set();
  return String(l.content || '').split(/\n\s*\n/).map(p => p.trim()).filter(p => p.length > 60 && !/^(%chart|\||#)/.test(p))
    .map(p => (ideaSentences(p).find(x => !isLabel(x)) || [])[0])
    .filter(t => t && !seen.has(t.toLowerCase()) && seen.add(t.toLowerCase()))
    .slice(0, n || 6);
}

const PIDX = {};
function profIndex(c){
  if (PIDX[c.id] && PIDX[c.id].n === c.lessons.length + c.questions.length) return PIDX[c.id];
  const docs = [];
  c.lessons.forEach((l, li) => {
    String(l.content || '').split(/\n\s*\n/).forEach(p => p.trim() && docs.push({kind:'Lesson', li, text:p.trim(), title:l.title}));
    if (l.example) docs.push({kind:'Worked example', li, text:String(l.example).replace(/\n\s*\n/g, ' '), title:l.title});
    (l.terms || []).forEach(t => docs.push({kind:'Key term', li, text:`${t.t}: ${t.d}`, title:l.title, boost:1.4}));
  });
  c.questions.forEach((q, qi) => q.explanation && docs.push({kind:'Practice explanation', qi, text:`${q.q} Answer: ${q.choices[q.answer]}. ${q.explanation}`, title:q.category || 'Question bank', boost:0.8}));
  const df = {}; docs.forEach(d => { d.tt = new Set(toks(d.kind === 'Key term' ? d.text.split(':')[0] : d.title)); d.tk = toks(d.title + ' ' + d.text); d.tf = {}; d.tk.forEach(w => d.tf[w] = (d.tf[w] || 0) + 1); Object.keys(d.tf).forEach(w => df[w] = (df[w] || 0) + 1); });
  const avg = docs.reduce((n, d) => n + d.tk.length, 0) / Math.max(1, docs.length);
  return PIDX[c.id] = {docs, df, avg, N:docs.length, n:c.lessons.length + c.questions.length};
}
function profSearch(c, query, k){
  const X = profIndex(c), qt = [...new Set(toks(query))]; if (!qt.length) return [];
  const scored = X.docs.map(d => { let s = 0, hit = 0;
    qt.forEach(w => { const f = d.tf[w]; if (!f) return; hit++; const idf = Math.log(1 + (X.N - X.df[w] + 0.5) / (X.df[w] + 0.5)); s += idf * f * 2.2 / (f + 1.2 * (0.25 + 0.75 * d.tk.length / X.avg)); });
    const th = qt.filter(w => d.tt.has(w)).length; return {d, s:s * (d.boost || 1) * (0.5 + hit / qt.length) * (1 + th / qt.length)}; }).filter(x => x.s > 0).sort((a, b) => b.s - a.s);
  const out = [], seen = new Set();
  for (const x of scored) { const key = x.d.kind + (x.d.li ?? 'q' + x.d.qi) + x.d.text.slice(0, 40); if (seen.has(key)) continue; seen.add(key); out.push(x); if (out.length >= (k || 4)) break; }
  return out;
}

const PROF = {cid:null, q:'', res:null};
CV.professor = c => {
  if (PROF.cid !== c.id) Object.assign(PROF, {cid:c.id, q:'', res:null});
  const R = PROF.res, strong = R && R.length && R[0].s > 4;
  const gs = EXAMS[c.id] && c.full ? catGroups(c).filter(g => g.idx.length).map(g => ({g, s:catStats(c, g)})) : [];
  const weak = gs.filter(x => x.s.answered >= 5).sort((a, b) => a.s.acc - b.s.acc)[0];
  const n = nextLesson(c);
  const advice = [
    n === null ? 'You have finished every lesson. Now your job is retrieval: daily review, category practice and timed exams.' : `Your next lesson is <a href="#lesson-${c.slug}-${n}">Lesson ${n + 1}: ${esc(c.lessons[n].title)}</a>. Read it once for the big picture, then do the quick check before you reread.`,
    weak ? `Your weakest category right now is <b>${esc(weak.g.label)}</b> at ${weak.s.acc}%. ${unitsFor(c, weak.g.label).length ? 'It is taught in ' + unitsFor(c, weak.g.label).map(u => `<a href="#lesson-${c.slug}-${firstLessonOfUnit(c, u)}">Unit ${u + 1}</a>`).join(' and ') + '. ' : ''}Reread those lessons, then <button class="link ilink" data-act="practiceCat" data-c="${c.slug}" data-g="${catGroups(c).indexOf(weak.g)}">practice 15 questions in it</button>.`
      : gs.length ? `Once you have answered at least 5 questions in a category, I'll tell you which one needs the most work. ${S.diag[c.id] ? '' : `The <a href="#diagnostic-${c.slug}">diagnostic</a> is the fastest way to find out.`}` : '',
    dueCount(c.id) ? `You have ${dueCount(c.id)} review item${dueCount(c.id) === 1 ? '' : 's'} due in this course. <button class="link ilink" data-act="startReview" data-c="${c.id}">Review them now</button>. Spaced review is how today's learning lasts until test day.` : ''
  ].filter(Boolean);
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a></p><h1 tabindex="-1">Virtual professor</h1>
  <p class="muted reading">Ask anything about this course. The professor answers from the course's own lessons, worked examples, key terms and practice explanations, and shows you where to read more. It works offline. For questions the course doesn't cover, you can hand the question to a free AI assistant when you're online.</p>
  <section class="band"><h2>Office hours: my advice for you</h2><ul class="list">${advice.map(a => `<li>${a}</li>`).join('')}</ul></section>
  <section class="band" id="ask"><h2>Ask the professor</h2><form data-form="prof" class="row"><label class="sr" for="pq">Your question</label><input id="pq" name="q" maxlength="300" value="${esc(PROF.q)}" placeholder="For example: what is the difference between acceleration and enrichment?" style="flex:3 1 260px" enterkeyhint="search"><button class="btn">Ask</button></form>
  <div class="chips" style="margin-top:10px">${c.lessons.flatMap(l => (l.terms || []).slice(0, 1).map(t => t.t)).slice(0, 6).map(t => `<button class="chip" data-act="profAsk" data-q="What is ${esc(t)}?">What is ${esc(t)}?</button>`).join('')}</div>
  <div id="profans" aria-live="polite">${R ? (R.length ? `${strong ? '' : '<p class="note small">I found only loosely related material in this course. If it doesn\'t answer you, try other words or use Ask AI below.</p>'}
    <div class="row noprint" style="margin:12px 0">${DEV.speech ? `<button class="btn sm quiet" data-act="profListen">${PLAY}Listen to the answer</button>` : ''}</div>
    ${R.map((x, k) => `<article class="ans ${k ? '' : 'top'}"><span class="tag ${x.d.kind === 'Key term' ? 'acad' : ''}">${esc(x.d.kind)}</span>${paras(x.d.text)}<p class="small muted">${x.d.li !== undefined ? `From <a href="#lesson-${c.slug}-${x.d.li}">Lesson ${x.d.li + 1}: ${esc(x.d.title)}</a>` : `From the question bank (${esc(x.d.title)})`}</p></article>`).join('')}
    ${(() => { const qs = R.filter(x => x.d.qi !== undefined).map(x => x.d.qi), more = profSearch(c, PROF.q, 12).filter(x => x.d.qi !== undefined).map(x => x.d.qi); const ids = [...new Set([...qs, ...more])].slice(0, 5);
      return ids.length ? `<p><button class="btn sm" data-act="profPractice" data-c="${c.slug}" data-ids="${ids.join(',')}">Practice ${ids.length} related question${ids.length === 1 ? '' : 's'}</button></p>` : ''; })()}`
    : `<p class="note">This course doesn't cover that directly. Try different words, browse the review below, or ask an AI assistant.</p>`) : ''}
  ${R ? `<details style="margin-top:12px"><summary>Ask AI for a different explanation</summary>${aiPanel(`I am studying ${c.title}. ${PROF.q} Please explain simply with an example.`, 'pai')}</details>` : ''}</div></section>
  <section class="sec band"><h2>Lecture review: every lesson in 60 seconds</h2><p class="muted small">The main idea of each paragraph, the key terms and the objective. Use it to preview a lesson before reading, or to review after. Try to recall each lesson's ideas before you open it.</p>
  ${(c.units || [{title:'Lessons', lessons:c.lessons}]).map((u, ui) => { const base = c.units ? firstLessonOfUnit(c, ui) : 0; return `<h3>${c.units ? 'Unit ' + (ui + 1) + ': ' : ''}${esc(u.title)}</h3>${u.lessons.map((l, k) => { const i = base + k, ideas = keyIdeas(l); return `<details><summary>Lesson ${i + 1}: ${esc(l.title)}${done(c, i) ? ' ✓' : ''}</summary>
    <p class="small" style="margin-top:10px"><b>Objective:</b> ${esc(l.objective)}</p>${ideas.length ? `<ul>${ideas.map(t => `<li>${esc(t)}</li>`).join('')}</ul>` : paras(l.content)}
    ${l.terms && l.terms.length ? `<p class="small"><b>Key terms:</b> ${l.terms.map(t => esc(t.t)).join(' · ')}</p>` : ''}<a class="btn sm quiet" href="#lesson-${c.slug}-${i}">Open the full lesson</a></details>`; }).join('')}`; }).join('')}</section>`;
};
V.professor = () => `<h1 tabindex="-1">Virtual professor</h1><p class="muted reading">Pick a course. The professor answers your questions from that course's lessons, gives you personal study advice, and walks you through every lesson in 60 seconds.</p>
  <div class="grid">${courses.slice().sort((a, b) => !!FULL[b.id] - !!FULL[a.id]).map(c => `<article class="card"><div>${divTag(c)}</div><h3>${esc(c.title)}</h3><p>${c.format==='career-primer' ? 'Introductory class' : FULL[c.id] ? 'Extended study course' : 'Introductory class'} · ${nLessons(c)} lessons</p><a class="btn quiet" href="#professor-${c.slug}">Ask the professor</a></article>`).join('')}</div>`;
Object.assign(A, {
  profAsk(b){ PROF.q = b.dataset.q; PROF.res = profSearch(byId(PROF.cid), PROF.q); log(`Asked the professor: ${PROF.q.slice(0, 80)}`); redraw(); const a = $('#profans'); if (a) a.scrollIntoView({block:'start'}); },
  profListen(){ if (SPK.on) { speakStop(); return; } speakStart(() => [...document.querySelectorAll('#profans .ans p:not(.small)')]); },
  profPractice(b){ const c = bySlug(b.dataset.c); P = newSession(c.slug, b.dataset.ids.split(',').map(qi => ({c:c.id, qi:+qi}))); location.hash = 'practice-' + c.slug; }
});
document.addEventListener('submit', e => { if (e.target.dataset.form !== 'prof') return; const q = String(new FormData(e.target).get('q') || '').trim(); if (!q) { toast('Type a question first.'); return; }
  A.profAsk({dataset:{q}}); });

/* ---------- Course counselor ---------- */
const GOALS = [
  {id:'teach', label:'Earn my first teaching license', courses:['praxis5752', 'praxis5001', 'praxis_plt', 'for890', 'praxis5205'], exam:true,
    why:'Most states that use Praxis ask new teachers for a basic skills test (or an approved alternative, such as qualifying ACT or SAT scores), a content test for the subject and grade you will teach, and often a teaching-principles test. Elementary and reading licenses often add a reading test such as Foundations of Reading.'},
  {id:'gifted', label:'Add a gifted education endorsement', courses:['praxis5358'], exam:true, why:'Praxis 5358 is the test many Praxis states use for a gifted and talented endorsement. Some states require coursework or experience instead of, or as well as, a test.'},
  {id:'esol', label:'Teach English learners (ESOL or ESL)', courses:['praxis5362'], exam:true, why:'Praxis 5362 is used by many states for an ESOL or ESL endorsement or license.'},
  {id:'sped', label:'Teach special education', courses:['praxis5355'], exam:true, why:'Praxis 5355 covers foundational special education knowledge. Many states also require a separate test for the specific special education area or a reading test.'},
  {id:'lead', label:'Become a principal or school administrator', courses:['praxis5412', 'leadership'], exam:true, why:'Praxis 5412 is used by many states for school leader or administrator licensure, usually alongside a master\'s degree and years of teaching experience.'},
  {id:'college', label:'Get into college (ACT or SAT)', courses:['sat', 'act', 'publishing'], exam:false, why:'Most colleges accept either the SAT or the ACT, and many are test-optional. Check the admissions page of each college on your list for what it requires and the score range it admits.'},
  {id:'business', label:'Start or grow a creative business', courses:['entrepreneurship', 'music', 'filmmaking', 'ai'], exam:false, why:'These McLearn originals are project-based: you finish with a plan and real work in your portfolio.'},
  {id:'write', label:'Write and publish', courses:['publishing', 'ai'], exam:false, why:'Start with storytelling and publishing, then use AI tools to speed up research and editing, carefully.'},
  {id:'career', label:'Grow at work (leadership, AI, communication)', courses:['leadership', 'ai', 'entrepreneurship'], exam:false, why:'Practical skills you can apply this week, each ending with an applied project.'}
];
const STATES = ['Alabama','Alaska','Arizona','Arkansas','California','Colorado','Connecticut','Delaware','District of Columbia','Florida','Georgia','Hawaii','Idaho','Illinois','Indiana','Iowa','Kansas','Kentucky','Louisiana','Maine','Maryland','Massachusetts','Michigan','Minnesota','Mississippi','Missouri','Montana','Nebraska','Nevada','New Hampshire','New Jersey','New Mexico','New York','North Carolina','North Dakota','Ohio','Oklahoma','Oregon','Pennsylvania','Rhode Island','South Carolina','South Dakota','Tennessee','Texas','Utah','Vermont','Virginia','Washington','West Virginia','Wisconsin','Wyoming','Guam','Puerto Rico','U.S. Virgin Islands'];
/* States widely known to run their own educator test programs for most licenses. Others may too: always confirm. */
const OWN_TESTS = {Arizona:'the AEPA/NES tests', California:'CBEST, CSET and RICA', Florida:'the FTCE tests', Georgia:'the GACE tests', Illinois:'the ILTS tests', Massachusetts:'the MTEL tests', Michigan:'the MTTC tests', 'New York':'the NYSTCE tests', Oklahoma:'the OSAT, OGET and OPTE tests', Texas:'the TExES tests', Washington:'the WEST tests'};
const OFFICIAL = {
  ets:['ETS: find your state\'s Praxis requirements', 'https://praxis.ets.org/state-requirements.html'],
  scores:['ETS: compare Praxis passing scores by state', 'https://praxis.ets.org/scores'],
  act:['ACT: official test information', 'https://www.act.org/'],
  sat:['College Board: official SAT information', 'https://satsuite.collegeboard.org/sat']
};
const CS = {goal:'', state:'', date:'', hours:6};
function courseHours(c){ return Math.round(((c.readMin || 0) + nQuestions(c) * Q_MIN + (EXAMS[c.id] ? examMin(EXAMS[c.id]) * 2 : 0) + (FULL[c.id] ? FULL[c.id].lessons * 25 : 0)) / 60); }
V.counselor = () => {
  const g = GOALS.find(x => x.id === CS.goal), list = g ? g.courses.map(byId).filter(Boolean) : [];
  const hrs = list.reduce((n, c) => n + courseHours(c), 0), weeks = CS.date ? Math.max(0, Math.round(daysUntil(CS.date) / 7)) : null, need = weeks ? Math.ceil(hrs / Math.max(1, weeks)) : null;
  const own = OWN_TESTS[CS.state];
  return `<h1 tabindex="-1">Course counselor</h1><p class="muted reading">Tell me what you're working toward. I'll suggest the courses that fit, estimate the study time, and point you to the official places to confirm what your state or school requires. I can't confirm licensing rules for you: they change, and only your state or school can say for sure.</p>
  <section class="band"><form data-form="counsel" class="form">
    <div style="grid-column:1/-1"><label for="cg">What is your goal?</label><select id="cg" name="goal" required>${opt('', CS.goal, 'Choose a goal')}${GOALS.map(x => opt(x.id, CS.goal, x.label)).join('')}</select></div>
    <div><label for="cst">Where will you use it?</label><select id="cst" name="state">${opt('', CS.state, 'Choose a state or territory')}${STATES.map(s => opt(s, CS.state, s)).join('')}${opt('Outside the U.S.', CS.state, 'Outside the U.S.')}</select></div>
    <div><label for="cdt">Target test or finish date (optional)</label><input id="cdt" name="date" type="date" value="${esc(CS.date)}" min="${localDay()}"></div>
    <div><label for="chr">Hours a week I can study</label><input id="chr" name="hours" type="number" min="1" max="60" value="${esc(CS.hours)}"></div>
    <div style="align-self:end"><button class="btn">Get my recommendation</button></div></form></section>
  ${g ? `<section class="sec band" id="crec" tabindex="-1"><h2>My recommendation</h2><p>${esc(g.why)}</p>
    <ol class="steps">${list.map((c, k) => `<li class="${k ? '' : 'cur'}"><span class="dot">${k + 1}</span><span><b>${esc(c.title)}</b><br><span class="tiny muted">${c.format==='career-primer' ? 'Introductory class' : FULL[c.id] ? 'Extended study course' : 'Introductory class'} · about ${courseHours(c)} hours with practice</span></span><a class="btn sm quiet" href="#course-${c.slug}">Open</a></li>`).join('')}</ol>
    <p>All together: about <b>${hrs} hours</b> of study. ${need !== null ? (weeks < 1 ? 'Your date is less than a week away: focus on the diagnostic, your weakest category and one timed practice exam.' : `With ${weeks} week${weeks === 1 ? '' : 's'} to go, that is about <b>${need} hours a week</b>${need > CS.hours ? `, more than the ${CS.hours} you have. Consider a later date, or start with the first course only.` : `, which fits the ${CS.hours} you have.`}`) : `At ${CS.hours} hours a week, that is about ${Math.ceil(hrs / Math.max(1, CS.hours))} weeks.`}</p>
    ${g.exam ? `<h3>Confirm with the official sources${CS.state ? ' for ' + esc(CS.state) : ''}</h3>
      ${own ? `<p class="note small">${esc(CS.state)} is known for using its own educator tests (${esc(own)}) for many licenses, so Praxis may not be what you need. Check with the state before you register for anything.</p>` : ''}
      ${CS.state === 'Outside the U.S.' ? '<p class="small">Outside the U.S., teaching requirements are set by each country\'s ministry or licensing body. Praxis scores are sometimes accepted for international schools: ask the school or authority directly.</p>' : ''}
      <ul>${[OFFICIAL.ets, OFFICIAL.scores].map(([t, u]) => `<li><a href="${u}" target="_blank" rel="noopener">${esc(t)}</a></li>`).join('')}
      ${CS.state && CS.state !== 'Outside the U.S.' ? `<li><a href="https://www.google.com/search?q=${encodeURIComponent(CS.state + ' department of education educator certification requirements')}" target="_blank" rel="noopener">Search for the ${esc(CS.state)} educator certification office</a> (look for the official state .gov site)</li>` : ''}</ul>`
      : g.id === 'college' ? `<h3>Official sources</h3><ul>${[OFFICIAL.sat, OFFICIAL.act].map(([t, u]) => `<li><a href="${u}" target="_blank" rel="noopener">${esc(t)}</a></li>`).join('')}</ul>` : ''}
    <p class="tiny muted">Guidance only. McLearn Media is not affiliated with ETS, ACT or College Board, and does not decide eligibility, licensure or admission.</p>
    <div class="row"><button class="btn" data-act="counselSave">Make this my plan</button><a class="btn quiet" href="#testday">Get the test-day toolkit</a></div></section>` : ''}`;
};
document.addEventListener('submit', e => { if (e.target.dataset.form !== 'counsel') return; const d = Object.fromEntries(new FormData(e.target));
  Object.assign(CS, {goal:d.goal, state:d.state, date:d.date, hours:Math.min(60, Math.max(1, +d.hours || 6))}); redraw(); const r = $('#crec'); if (r) { r.scrollIntoView(); r.focus({preventScroll:true}); } });
A.counselSave = () => { const g = GOALS.find(x => x.id === CS.goal); if (!g) return; const rp = S.regionalPlan;
  rp.regionType = g.id === 'college' ? 'admissions' : CS.state === 'Outside the U.S.' ? 'international' : 'us_state';
  rp.jurisdictionName = CS.state && CS.state !== 'Outside the U.S.' ? CS.state : rp.jurisdictionName; rp.targetCredential = g.label;
  rp.bundledCourses = [...new Set([...rp.bundledCourses, ...g.courses.filter(byId)])];
  if (CS.date) { const first = g.courses.map(byId).find(c => c && EXAMS[c.id]); if (first) S.examDate[first.id] = CS.date; }
  if (!S.goals.some(x => x.text === g.label)) S.goals.unshift({id:uid(), text:g.label, due:CS.date || '', done:false, created:new Date().toISOString()});
  log('Counselor plan: ' + g.label + (CS.state ? ', ' + CS.state : '')); save(); toast('Saved to your pathway, goals and study coach.'); location.hash = 'coach'; };
