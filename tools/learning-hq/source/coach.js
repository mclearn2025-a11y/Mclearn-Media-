/* ===================== Study coach: spaced review, flashcards, diagnostic, planner, insights =====================
   Everything runs on the device. Review items use a Leitner-style schedule: each correct recall moves an item
   to a longer gap (1, 3, 7, 16, 35, 80 days); a miss sends it back to the start. Item keys:
   q|course|bank index   l|course|lesson|quiz index   t|course|lesson|term index */
I.coach = '<path d="M12 3v3M12 18v3M3 12h3M18 12h3"/><circle cx="12" cy="12" r="5"/><path d="M12 9.5V12l1.8 1.2"/>';
I.review = '<path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 4v5h-5"/>';
I.insights = '<path d="M4 19h16"/><path d="M6 15l4-5 3 3 5-7"/>';
I.cards = '<rect x="3" y="6" width="14" height="12" rx="2"/><path d="M7 3h12a2 2 0 0 1 2 2v10"/>';
NAV.push(['coach', 'Study coach'], ['review', 'Daily review'], ['insights', 'Insights']);

const GAPS = [0, 1, 3, 7, 16, 35, 80];           // days to wait in each box
const REVIEW_MAX = 20;                            // items per review session
const DAY = 864e5;
const today0 = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return d.getTime(); };
const daysUntil = ymd => Math.round((new Date(ymd + 'T00:00').getTime() - today0()) / DAY);

function srsGrade(key, g){ // g: 0 again, 1 hard, 2 good, 3 easy
  const it = S.srs[key] || {b:0, n:0, l:0};
  if (g === 0) { it.b = 0; it.l++; } else if (g === 1) it.b = Math.max(1, it.b); else it.b = Math.min(GAPS.length - 1, it.b + (g === 3 ? 2 : 1));
  it.n++; it.last = Date.now();
  it.due = g === 0 ? Date.now() : today0() + Math.max(1, Math.round(GAPS[it.b] * (g === 1 ? 0.6 : 1))) * DAY;
  S.srs[key] = it;
}
/* Turn a key into something we can show. Returns null when its course is not loaded yet. */
function srsItem(key){
  const [k, cid, a, b] = key.split('|'), c = byId(cid); if (!c || (FULL[cid] && !c.full)) return null;
  if (k === 'q') { const q = c.questions[+a]; return q ? {key, kind:'q', c, q, src:q.category || 'Question bank'} : null; }
  const l = c.lessons[+a]; if (!l) return null;
  if (k === 'l') { const q = l.quiz && l.quiz[+b]; return q ? {key, kind:'q', c, q, src:'Lesson ' + (+a + 1) + ': ' + l.title, li:+a} : null; }
  if (k === 't') { const t = l.terms && l.terms[+b]; return t ? {key, kind:'t', c, t, src:'Lesson ' + (+a + 1) + ': ' + l.title, li:+a} : null; }
  return null;
}
/* Everything due now: scheduled items whose time has come, plus bank questions answered wrong that are not scheduled yet. */
function dueKeys(cid){
  const now = Date.now(), keys = Object.entries(S.srs).filter(([k, v]) => v.due <= now && (!cid || k.split('|')[1] === cid)).sort((a, b) => a[1].due - b[1].due).map(([k]) => k);
  Object.entries(S.qLast).forEach(([k, v]) => { if (v !== 0) return; const [c, i] = k.split(':'), key = `q|${c}|${i}`; if ((!cid || c === cid) && !S.srs[key]) keys.push(key); });
  return keys;
}
const dueCount = cid => dueKeys(cid).length;
const srsCourses = () => [...new Set([...Object.keys(S.srs), ...Object.keys(S.qLast).filter(k => S.qLast[k] === 0).map(k => 'q|' + k.split(':')[0])].map(k => k.split('|')[1]))].filter(byId);
/* Load any complete course that a list of keys needs, then redraw. Returns true while loading. */
function needCourses(ids){
  const waits = ids.map(byId).filter(c => c && FULL[c.id] && !c.full).map(c => ensureFull(c)).filter(Boolean);
  if (!waits.length) return false;
  Promise.allSettled(waits).then(() => render());
  return true;
}

/* ---------- Category groups for a course, from the real exam's categories ---------- */
function catGroups(c){
  const E = EXAMS[c.id]; if (!E) return [];
  const sec = E.sections.some(s => s.cats) ? {cats:E.sections.filter(s => s.cats && !s.optional).flatMap(s => s.cats).concat(E.extraCats || [])} : null;
  const all = c.questions.map((q, i) => ({q, i}));
  return sec ? sec.cats.map(([label, w, names]) => ({label, w, idx:all.filter(x => inCat(x.q, names)).map(x => x.i)}))
    : E.sections.filter(s => !s.optional && !/module 2/.test(s.name)).map(s => ({label:s.name.replace(/, module \d/, ''), w:s.count, idx:all.filter(x => inMatch(x.q, s.match)).map(x => x.i)}));
}
function catStats(c, g){
  const a = g.idx.filter(i => S.qLast[c.id + ':' + i] !== undefined), r = a.filter(i => S.qLast[c.id + ':' + i] === 1).length;
  return {answered:a.length, right:r, acc:a.length ? pct(r, a.length) : null};
}
/* Mastery levels, similar to what learners know from mastery-based sites. */
function mastery(st, total){
  if (!st.answered) return ['Not started', 0];
  if (st.answered < Math.min(5, total)) return ['Attempted', 1];
  if (st.acc >= 85 && st.answered >= Math.min(CAT_MIN, total)) return ['Mastered', 4];
  if (st.acc >= 70) return ['Proficient', 3];
  if (st.acc >= 50) return ['Familiar', 2];
  return ['Attempted', 1];
}
const LEVEL_CLS = ['', 'low', 'mid', 'good', 'good'];
/* Which units teach a category, read from the course's blueprint ("Units 5 and 6"). */
function unitsFor(c, label){
  if (!c.blueprint || !c.units) return [];
  const words = s => lc(s).split(/[^a-z]+/).filter(w => w.length > 3);
  const lw = words(label); let best = null, bs = 0;
  c.blueprint.forEach(b => { const s = words(b.category).filter(w => lw.includes(w)).length; if (s > bs) { bs = s; best = b; } });
  if (!best) return [];
  return (String(best.units).match(/\d+/g) || []).map(n => +n - 1).filter(n => c.units[n]);
}
const firstLessonOfUnit = (c, u) => c.units.slice(0, u).reduce((n, x) => n + x.lessons.length, 0);

/* ---------- Practice hooks: misses go into review; a category-only set ---------- */
const CONF = {v:null, at:''};
const _answer = A.answer;
A.answer = (b, e) => {
  if (!P || P.picked !== null || P.exam) return _answer(b, e);
  const it = P.list[P.i], q = byId(it.c).questions[it.qi], key = `q|${it.c}|${it.qi}`, ok = +b.dataset.k === q.answer, sure = CONF.v;
  if (!ok) srsGrade(key, 0); else if (sure === 'guess') srsGrade(key, 1); else if (S.srs[key]) srsGrade(key, 2);
  if (sure) { S.conf.unshift({c:it.c, sure:sure === 'sure', ok, d:Date.now()}); S.conf = S.conf.slice(0, 1000); }
  _answer(b, e);
};
const _lessonAnswer = A.lessonAnswer;
A.lessonAnswer = (b, e) => {
  const key = b.dataset.key; if (LQ[key] !== undefined) return;
  const c = byId(b.dataset.c), q = c.lessons[+b.dataset.i].quiz[+b.dataset.k], sk = `l|${c.id}|${b.dataset.i}|${b.dataset.k}`;
  if (+b.dataset.n !== q.answer) srsGrade(sk, 0); else if (S.srs[sk]) srsGrade(sk, 2);
  _lessonAnswer(b, e);
};
Object.assign(A, {
  practiceCat(b){ const c = bySlug(b.dataset.c), g = catGroups(c)[+b.dataset.g]; if (!g || !g.idx.length) return;
    const unseen = shuffle(g.idx.filter(i => S.qLast[c.id + ':' + i] === undefined)), rest = shuffle(g.idx.filter(i => S.qLast[c.id + ':' + i] !== undefined));
    P = newSession(c.slug, [...unseen, ...rest].slice(0, +b.dataset.n || 15).map(qi => ({c:c.id, qi}))); const h = '#practice-' + c.slug; if (location.hash === h) redraw(); else location.hash = h; },
  conf(b){ CONF.v = CONF.v === b.dataset.v ? null : b.dataset.v; document.querySelectorAll('.conf [data-v]').forEach(x => x.setAttribute('aria-pressed', String(x.dataset.v === CONF.v))); }
});

/* ---------- Daily review ---------- */
let RV = null;
function newReview(cid){
  const keys = dueKeys(cid), items = keys.map(srsItem).filter(Boolean);
  // Interleave: alternate courses and kinds instead of blocking them.
  const byGroup = {}; items.forEach(x => (byGroup[x.c.id + x.kind] = byGroup[x.c.id + x.kind] || []).push(x));
  const lists = Object.values(byGroup), out = [];
  while (out.length < REVIEW_MAX && lists.some(l => l.length)) lists.forEach(l => { if (l.length && out.length < REVIEW_MAX) out.push(l.shift()); });
  return {cid:cid || null, list:out.map(x => ({...x, order:x.kind === 'q' ? choiceOrder(x.q) : null})), i:0, shown:false, picked:null, right:0, again:0, done:!out.length};
}
V.review = () => {
  const ids = srsCourses(); if (needCourses(ids)) return `<div class="band"><h1 tabindex="-1">Daily review</h1><p class="muted" role="status">Gathering your review cards…</p>${meter(40)}</div>`;
  if (!RV || RV.stale) RV = newReview(RV && RV.cid);
  const head = `<h1 tabindex="-1">Daily review</h1><p class="muted reading">Short, spaced reviews are one of the best-proven ways to remember for test day. Each item comes back after a longer gap every time you get it right, and sooner when you miss it. Questions you miss anywhere in the app, and flashcards you study, land here.</p>`;
  if (RV.done) {
    const n = dueCount(), next = Object.values(S.srs).filter(v => v.due > Date.now()).sort((a, b) => a.due - b.due)[0];
    if (RV.view != null && RV.list[RV.view]) { const it = RV.list[RV.view]; return qbReviewView(`${head}<div class="band qbox"><div class="row" style="justify-content:space-between"><span class="muted small">Item ${RV.view + 1} of ${RV.list.length} · ${esc(it.c.title)}</span><span class="tag">${tx('Looking back', 'Revisando')}</span></div>`); }
    return `${head}<div class="band qbox">${RV.list.length ? `<h2>Review done</h2><div class="score">${RV.right}/${RV.list.length}</div><p>${RV.again ? `${RV.again} missed item${RV.again === 1 ? '' : 's'} can be relearned right away.` : 'Everything you reviewed moved to a longer gap.'}</p>` : `<h2>Nothing is due right now</h2>`}
      <p class="muted">${n ? `${n} more item${n === 1 ? ' is' : 's are'} due.` : next ? `Your next review is due ${esc(new Date(next.due).toLocaleString(undefined, {weekday:'long', hour:'numeric', minute:'2-digit'}))}.` : 'Study flashcards or answer practice questions to fill your review deck.'}</p>
      <div class="row">${n ? `<button class="btn" data-act="reviewAgain">Review ${Math.min(n, REVIEW_MAX)} more</button>` : ''}<a class="btn quiet" href="#coach">Back to my study coach</a></div>${RV.list.length > 1 ? qbResults('review', RV, x => x.kind === 'q' ? x.q : null) : ''}</div>
      ${memoryTable()}`;
  }
  const it = RV.list[RV.view != null ? RV.view : RV.i];
  const top = `${head}<div class="band qbox"><div class="row" style="justify-content:space-between"><span class="muted small">Item ${(RV.view != null ? RV.view : RV.i) + 1} of ${RV.list.length} · ${esc(it.c.title)}</span>${RV.view != null ? `<span class="tag">${tx('Looking back', 'Revisando')}</span>` : `<span class="muted small">${esc(it.src)}</span>`}</div>${meter(pct(RV.i, RV.list.length))}`;
  if (RV.view != null) return qbReviewView(top);
  if (it.kind === 't') return `${top}<p class="tiny muted" style="margin-top:8px">Say or write the meaning before you turn the card. Trying to recall is what builds memory.</p>
    <div class="flash ${RV.shown ? 'on' : ''}"><div class="front"><span class="tag">Term</span><h2 class="qtext" tabindex="-1">${esc(it.t.t)}</h2></div>${RV.shown ? `<div class="back"><p>${esc(it.t.d)}</p></div>` : ''}</div>
    ${RV.shown ? rateRow('rvRate') : `<button class="btn" data-act="rvShow" id="rvshow">Show the answer</button>`}${qbBar('review')}${qbMap('review')}</div>`;
  const q = it.q, ans = RV.picked !== null;
  return `${top}${psg(it.c, q)}<h2 class="qtext" tabindex="-1" style="margin-top:12px">${esc(q.q)}</h2>
    <div class="opts" role="group" aria-label="Answer choices">${it.order.map((k, n) => { const cls = ans ? (k === q.answer ? 'right' : k === RV.picked ? 'wrong' : '') : ''; return `<button class="opt ${cls}" data-act="rvPick" data-k="${k}" ${ans ? 'disabled' : ''}><span class="k">${'ABCDE'[n]}</span><span>${esc(q.choices[k])}</span></button>`; }).join('')}</div>
    ${ans ? `<div class="fb ${RV.picked === q.answer ? 'good' : 'bad'}" role="status"><b>${RV.picked === q.answer ? 'Correct.' : 'Not quite.'}</b> ${RV.picked === q.answer ? '' : 'The answer is ' + esc(q.choices[q.answer]) + '.'}<p style="margin:8px 0 12px">${esc(q.explanation)}</p>${solveHTML(q, RV.picked, {order:it.order, c:it.c})}
      ${RV.picked === q.answer ? `<div class="row"><button class="btn" data-act="rvNext" data-g="2" id="rvnext" data-qb="next">Next</button><button class="btn quiet" data-act="rvNext" data-g="1">I got it, but it was a guess</button><button class="btn quiet" data-act="rvNext" data-g="3">Too easy</button></div>` : `<button class="btn" data-act="rvNext" data-g="0" id="rvnext" data-qb="next">Next</button>`}
      ${it.li !== undefined ? ` <a class="small" href="#lesson-${it.c.slug}-${it.li}">Reread the lesson</a>` : ''}</div>` : ''}${qbBar('review')}${qbMap('review')}</div>`;
};
const rateRow = act => `<p class="small muted" style="margin:12px 0 6px">How well did you remember it?</p><div class="row rate" role="group" aria-label="How well did you remember it?">
  <button class="btn quiet" data-act="${act}" data-g="0"><b>1</b> Didn't know</button><button class="btn quiet" data-act="${act}" data-g="1"><b>2</b> Hard</button><button class="btn" data-act="${act}" data-g="2" id="rategood"><b>3</b> Knew it</button><button class="btn quiet" data-act="${act}" data-g="3"><b>4</b> Easy</button></div>`;
function rvAdvance(g){
  const it = RV.list[RV.i]; it.g = g; if (RV.picked !== null) it.pk = RV.picked; srsGrade(it.key, g); if (g >= 1) RV.right++; else { RV.again++; }
  S.questionAttempts += it.kind === 'q' ? 1 : 0; if (it.kind === 'q' && g >= 1) S.correctAnswers++;
  if (it.kind === 'q' && it.key[0] === 'q') S.qLast[it.c.id + ':' + it.key.split('|')[2]] = g >= 1 ? 1 : 0;
  RV.i++; RV.shown = false; RV.picked = null;
  if (RV.i >= RV.list.length) { RV.done = true; S.reviewDays = [...new Set([localDay(), ...(S.reviewDays || [])])].slice(0, 400); log(`Daily review: ${RV.right} of ${RV.list.length} remembered`); }
  save(); render();
}
Object.assign(A, {
  rvShow(){ RV.shown = true; redraw(); const g = $('#rategood'); if (g) g.focus(); },
  rvRate(b){ rvAdvance(+b.dataset.g); },
  rvPick(b){ if (RV.picked !== null) return; RV.picked = +b.dataset.k; redraw(); const n = $('#rvnext'); if (n) n.focus(); },
  rvNext(b){ rvAdvance(+b.dataset.g); },
  reviewAgain(){ RV = newReview(RV && RV.cid); render(); },
  startReview(b){ RV = newReview(b.dataset.c || null); if (location.hash === '#review') render(); else location.hash = 'review'; }
});
function memoryTable(){
  const rows = {}; Object.entries(S.srs).forEach(([k, v]) => { const c = k.split('|')[1]; rows[c] = rows[c] || [0, 0, 0]; rows[c][v.b <= 1 ? 0 : v.b <= 3 ? 1 : 2]++; });
  const ids = Object.keys(rows).filter(byId); if (!ids.length) return '';
  return `<section class="sec band"><h2>My memory bank</h2><p class="muted small">Learning: seen recently or missed. Strengthening: remembered across days. Long-term: remembered after a week or more.</p><table class="stack"><thead><tr><th>Course</th><th class="num">Learning</th><th class="num">Strengthening</th><th class="num">Long-term</th><th class="num">Due now</th></tr></thead><tbody>
    ${ids.map(id => `<tr><td>${esc(byId(id).title)}</td><td class="num" data-l="Learning">${rows[id][0]}</td><td class="num" data-l="Strengthening">${rows[id][1]}</td><td class="num" data-l="Long-term">${rows[id][2]}</td><td class="num" data-l="Due now">${dueCount(id) || '–'}</td></tr>`).join('')}</tbody></table></section>`;
}

/* ---------- Flashcards (built from each lesson's key terms; older courses use their questions) ---------- */
const FC = {cid:null, unit:'all', mode:'study', i:0, shown:false, list:[], quiz:null};
function deck(c, unit){
  const out = [];
  c.lessons.forEach((l, li) => { if (unit !== 'all' && l.unit !== unit) return; (l.terms || []).forEach((t, k) => out.push({key:`t|${c.id}|${li}|${k}`, front:t.t, back:t.d, li})); });
  if (!out.length && unit === 'all') c.questions.forEach((q, i) => out.push({key:`q|${c.id}|${i}`, front:q.q, back:q.choices[q.answer] + '. ' + (q.explanation || ''), li:null}));
  return out;
}
function fcStart(c, unit, mode){
  const d = deck(c, unit);
  // New cards and cards due come first; then the rest, so a session is always useful.
  const pri = x => { const s = S.srs[x.key]; return !s ? 0 : s.due <= Date.now() ? 1 : 2; };
  Object.assign(FC, {cid:c.id, unit, mode, i:0, view:null, shown:false, right:0, list:shuffle(d).sort((a, b) => pri(a) - pri(b)).slice(0, 20), quiz:null, picked:null, all:d});
  if (mode === 'quiz') FC.list = FC.list.map(x => { const others = shuffle(d.filter(y => y.key !== x.key)).slice(0, 3); const ch = shuffle([x, ...others]); return {...x, choices:ch.map(y => y.back), answer:ch.indexOf(x)}; });
}
CV.cards = c => {
  if (FC.cid !== c.id) fcStart(c, 'all', 'study');
  const units = c.units ? c.units.map(u => u.title) : [], d = deck(c, 'all'), known = d.filter(x => S.srs[x.key] && S.srs[x.key].b >= 2).length;
  const head = `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a></p><h1 tabindex="-1">Flashcards</h1>
    <p class="muted reading">${d.length} cards from the key terms in every lesson. ${known} are in your long-term memory bank. Cards you rate go into your daily review on a spaced schedule.</p>
    <div class="band row" style="padding:14px 18px"><div style="flex:2 1 220px"><label for="fcu">Cards from</label><select id="fcu" data-act="fcUnit">${opt('all', FC.unit, 'Every unit')}${units.map((u, k) => opt(u, FC.unit, 'Unit ' + (k + 1) + ': ' + u)).join('')}</select></div>
    <div class="row" role="group" aria-label="Mode" style="align-self:end"><button class="chip" data-act="fcMode" data-m="study" aria-pressed="${FC.mode === 'study'}">Flip cards</button><button class="chip" data-act="fcMode" data-m="quiz" aria-pressed="${FC.mode === 'quiz'}">Quiz me</button></div></div>`;
  if (!FC.list.length) return head + '<div class="empty">No cards here yet.</div>';
  if (FC.view != null && FC.list[FC.view]) { const x = FC.list[FC.view]; return qbCardsView(`${head}<div class="band qbox"><div class="row" style="justify-content:space-between"><span class="muted small">Card ${FC.view + 1} of ${FC.list.length}</span><span class="tag">${tx('Looking back', 'Revisando')}</span></div>`); }
  if (FC.i >= FC.list.length) return `${head}<div class="band qbox"><h2>Set complete</h2><div class="score">${FC.right}/${FC.list.length}</div><p>Cards you found hard will come back first in your daily review.</p><div class="row"><button class="btn" data-act="fcRestart">Another 20 cards</button><a class="btn quiet" href="#review">Go to daily review</a><a class="btn ghost" href="#course-${c.slug}">Back to the course</a></div>${qbResults('cards', FC, x => x.choices ? {q:x.front, choices:x.choices, answer:x.answer, explanation:x.back} : {q:x.front, choices:[x.back], answer:0})}</div>`;
  const x = FC.list[FC.i], top = `${head}<div class="band qbox"><div class="row" style="justify-content:space-between"><span class="muted small">Card ${FC.i + 1} of ${FC.list.length}</span>${x.li !== null ? `<a class="small" href="#lesson-${c.slug}-${x.li}">From lesson ${x.li + 1}</a>` : ''}</div>${meter(pct(FC.i, FC.list.length))}`;
  if (FC.mode === 'quiz') { const ans = FC.picked !== null;
    return `${top}<h2 class="qtext" tabindex="-1">${esc(x.front)}</h2><p class="muted small">Choose its meaning.</p>
    <div class="opts">${x.choices.map((t, n) => `<button class="opt ${ans ? (n === x.answer ? 'right' : n === FC.picked ? 'wrong' : '') : ''}" data-act="fcPick" data-n="${n}" ${ans ? 'disabled' : ''}><span class="k">${'ABCDE'[n]}</span><span>${esc(t)}</span></button>`).join('')}</div>
    ${ans ? `<div class="fb ${FC.picked === x.answer ? 'good' : 'bad'}"><b>${FC.picked === x.answer ? 'Correct.' : 'Not quite.'}</b><div class="row" style="margin-top:10px"><button class="btn" data-act="fcNext" id="fcnext" data-qb="next">Next card</button></div></div>` : ''}${qbBar('cards')}${qbMap('cards')}</div>`; }
  return `${top}<p class="tiny muted" style="margin-top:8px">Recall the meaning out loud or in your head, then turn the card. Keyboard: space turns the card, 1 to 4 rates it.</p>
    <div class="flash ${FC.shown ? 'on' : ''}"><div class="front"><span class="tag">Term</span><h2 class="qtext" tabindex="-1">${esc(x.front)}</h2></div>${FC.shown ? `<div class="back"><p>${esc(x.back)}</p></div>` : ''}</div>
    ${FC.shown ? rateRow('fcRate') : `<button class="btn" data-act="fcShow" id="fcshow">Turn the card</button>`}${qbBar('cards')}${qbMap('cards')}</div>`;
};
Object.assign(A, {
  fcShow(){ FC.shown = true; redraw(); const g = $('#rategood'); if (g) g.focus(); },
  fcRate(b){ const g = +b.dataset.g; FC.list[FC.i].g = g; srsGrade(FC.list[FC.i].key, g); if (g >= 2) FC.right++; FC.i++; FC.shown = false; if (FC.i >= FC.list.length) log(`Flashcards: ${FC.right} of ${FC.list.length} known, ${byId(FC.cid).title}`); save(); render(); },
  fcPick(b){ if (FC.picked !== null) return; FC.picked = +b.dataset.n; FC.list[FC.i].pk = FC.picked; const ok = FC.picked === FC.list[FC.i].answer; if (ok) FC.right++; srsGrade(FC.list[FC.i].key, ok ? 2 : 0); S.questionAttempts++; if (ok) S.correctAnswers++; save(); redraw(); const n = $('#fcnext'); if (n) n.focus(); },
  fcNext(){ FC.i++; FC.picked = null; if (FC.i >= FC.list.length) log(`Flashcard quiz: ${FC.right} of ${FC.list.length}, ${byId(FC.cid).title}`); render(); },
  fcRestart(){ fcStart(byId(FC.cid), FC.unit, FC.mode); render(); },
  fcMode(b){ fcStart(byId(FC.cid), FC.unit, b.dataset.m); render(); },
  fcUnit(t){ fcStart(byId(FC.cid), t.value, FC.mode); render(); }
});

/* ---------- Diagnostic: a short, untimed check across every category, then a personal starting plan ---------- */
let DG = null;
function newDiag(c){
  const groups = catGroups(c), total = groups.reduce((n, g) => n + g.w, 0), list = [];
  /* About 36 questions, each category sampled in proportion to its weight on the real test (at least 3 each),
     so every category gets a score of its own. Questions already used in the learner's last diagnostic go last,
     so a retake is mostly new questions. */
  const seen = new Set(((S.diag[c.id] || {}).qs) || []), N = 36;
  groups.forEach((g, gi) => { const n = Math.min(g.idx.length, Math.max(3, Math.round(g.w / total * N)));
    const pool = shuffle(g.idx); pool.sort((a, b) => seen.has(a) - seen.has(b)); pool.slice(0, n).forEach(qi => list.push({qi, g:gi})); });
  return {cid:c.id, list:shuffle(list).map(x => ({...x, order:choiceOrder(c.questions[x.qi])})), i:0, ans:[], done:false, groups};
}
CV.diagnostic = c => {
  if (!EXAMS[c.id] || !catGroups(c).some(g => g.idx.length)) return `<div class="band"><h1 tabindex="-1">Diagnostic</h1><p>A diagnostic is available for exam courses once their full question bank is built.</p><a class="btn" href="#course-${c.slug}">Back to the course</a></div>`;
  const back = `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a></p>`;
  if (!DG || DG.cid !== c.id) {
    const prev = S.diag[c.id];
    return `${back}<div class="band reading"><h1 tabindex="-1">Diagnostic: where should you start?</h1>
      <p>About 36 questions spread across every category of the real test, in proportion to how much each counts on the real exam, with at least 3 from each category. It is untimed and you won't see answers until the end, so it measures what you already know. It takes most people 30 to 45 minutes.</p>
      <p>You'll get a score for each category and a study order, weakest category first, with the units to open for each. Taking it before you study is normal, so don't worry about the score.</p>
      ${prev ? `<p class="ok">You took the diagnostic on ${esc(fmtDate(prev.date))}. Taking it again shows how far you've come.</p>` : ''}
      <div class="row"><button class="btn" data-act="dgStart" data-c="${c.slug}">Start the diagnostic</button><a class="btn quiet" href="#course-${c.slug}">Not now</a></div></div>`;
  }
  if (DG.done) return back + diagResult(c, S.diag[c.id]);
  if (DG.review) return dgReviewView(c);
  const it = DG.list[DG.i], q = c.questions[it.qi], a = DG.ans[DG.i];
  return `${back}<div class="band qbox"><div class="row" style="justify-content:space-between"><span class="muted small">Diagnostic question ${DG.i + 1} of ${DG.list.length}</span><span class="muted small">${esc(DG.groups[it.g].label)}</span></div>${meter(pct(DG.i, DG.list.length))}
    ${psg(c, q)}<h1 class="qtext" tabindex="-1">${esc(q.q)}</h1><div class="opts">${it.order.map((k, n) => `<button class="opt ${a === k ? 'sel' : ''}" data-act="dgPick" data-k="${k}" aria-pressed="${a === k}"><span class="k">${'ABCDE'[n]}</span><span>${esc(q.choices[k])}</span></button>`).join('')}</div>
    <div class="row" style="margin-top:14px"><button class="btn" data-act="dgNext" data-qb="next" ${a === undefined ? 'disabled' : ''}>${DG.i + 1 === DG.list.length ? tx('Review my answers', 'Revisar mis respuestas') : tx('Next', 'Siguiente')}</button><button class="btn ghost" data-act="dgSkip">I don't know this yet</button></div>
    ${dgBar()}${dgMap()}</div>`;
};
function diagResult(c, R){
  const rows = R.cats.map(x => ({...x, p:x.t ? pct(x.r, x.t) : 0})).sort((a, b) => a.p - b.p || b.w - a.w);
  const units = l => unitsFor(c, l).map(u => `<a href="#lesson-${c.slug}-${firstLessonOfUnit(c, u)}">Unit ${u + 1}</a>`).join(', ');
  const level = p => p < 50 ? '<b>Study first.</b> Read the lessons closely.' : p < 75 ? 'Study, then practice.' : 'Move faster; practice to confirm.';
  return `<div class="band"><h1 tabindex="-1">Your diagnostic results</h1><div class="score">${R.r}/${R.t}</div><p class="muted">Taken ${esc(fmtDate(R.date))}. With 3 to 10 questions per category, each category score is a rough signal, good for choosing where to start but not a prediction of your test score.</p>
    <table class="stack"><thead><tr><th>Category</th><th class="num">Correct</th><th class="num">Score</th><th>What to do</th></tr></thead><tbody>
    ${rows.map(x => `<tr><td>${esc(x.label)}</td><td class="num" data-l="Correct">${x.r}/${x.t}</td><td class="num" data-l="Score">${x.p}%</td><td data-l="What to do">${level(x.p)} ${units(x.label)}</td></tr>`).join('')}</tbody></table>
    <h2>Your study order</h2><p class="muted small">Weakest category first. When two categories tie, the one with more questions on the real test comes first.</p><ol>${rows.map(x => `<li><b>${esc(x.label)}</b> (${x.p}%)${units(x.label) ? ': ' + units(x.label) : ''}. ${x.p < 75 ? 'Read the lessons, do every quick check and exercise, then practice 15 questions in this category.' : 'Skim the lessons, then practice 15 questions to confirm.'}</li>`).join('')}</ol>
    <p>Then set your test date so the coach can spread the rest over the days you have, and do your daily review. The questions you missed here are already in it.</p>
    <div class="row"><a class="btn" href="#coach">Set my test date</a><a class="btn quiet" href="#review">Review what I missed</a><a class="btn ghost" href="#course-${c.slug}">Back to the course</a></div></div>`;
}
Object.assign(A, {
  dgStart(b){ DG = newDiag(bySlug(b.dataset.c)); render(); },
  dgPick(b){ DG.ans[DG.i] = +b.dataset.k; redraw(); },
  dgSkip(){ DG.ans[DG.i] = -1; A.dgNext(); },
  dgNext(){ if (DG.ans[DG.i] === undefined) return;
    if (DG.i + 1 >= DG.list.length && !DG.finish) { A.dgReview(); return; }
    DG.i++;
    if (DG.i >= DG.list.length) { const c = byId(DG.cid), cats = DG.groups.map(g => ({label:g.label, w:g.w, r:0, t:0})); let r = 0;
      DG.list.forEach((it, n) => { const ok = DG.ans[n] === c.questions[it.qi].answer; cats[it.g].t++; if (ok) { cats[it.g].r++; r++; } S.qLast[c.id + ':' + it.qi] = ok ? 1 : 0; if (!ok) srsGrade(`q|${c.id}|${it.qi}`, 0); });
      S.questionAttempts += DG.list.length; S.correctAnswers += r;
      S.diag[c.id] = {date:new Date().toISOString(), r, t:DG.list.length, cats:cats.filter(x => x.t), qs:DG.list.map(it => it.qi)}; DG.done = true; startCourse(c); log(`Diagnostic: ${c.title}, ${r}/${DG.list.length}`); save(); }
    render(); }
});

/* ---------- Test-date planner: spreads what's left over the days until the test ---------- */
function planFor(c){
  const ymd = S.examDate[c.id]; if (!ymd) return null;
  const days = daysUntil(ymd); if (days < 0) return {days, past:true};
  const left = c.lessons.map((l, i) => i).filter(i => !done(c, i));
  const reserve = days > 21 ? 7 : days > 10 ? 4 : days > 4 ? 2 : 0, studyDays = Math.max(1, days - reserve), per = Math.ceil(left.length / studyDays);
  const weak = (() => { const g = catGroups(c).map(g => ({g, s:catStats(c, g)})).filter(x => x.g.idx.length).sort((a, b) => (a.s.acc ?? -1) - (b.s.acc ?? -1)); return g[0] ? g[0].g.label : null; })();
  const sched = [];
  for (let k = 0; k <= Math.min(days, 13); k++) {
    const t = [], ls = left.slice(k * per, (k + 1) * per), d = new Date(today0() + k * DAY);
    if (k === days) t.push(['Test day. Eat, arrive early, bring your ID, and trust your preparation.', 0]);
    else if (k === days - 1) t.push(['Light review of your one-page sheet only. Confirm your test time, location and ID. Sleep well.', 30]);
    else {
      ls.forEach(i => t.push([`Lesson ${i + 1}: ${c.lessons[i].title}`, c.lessons[i].min, `#lesson-${c.slug}-${i}`]));
      t.push(['Daily review (spaced flashcards and missed questions)', 15, '#review']);
      if (EXAMS[c.id] && days >= 10 && k === days - 7) t.push([`Full-length timed practice exam (${fmtMin(examMin(EXAMS[c.id]))}), then review every miss`, examMin(EXAMS[c.id]) + 30, `#course-${c.slug}`]);
      else if (EXAMS[c.id] && days >= 4 && k === days - 3) t.push(['Half-length timed practice exam, then review every miss', examMin(EXAMS[c.id]) / 2 + 20, `#course-${c.slug}`]);
      else if (!ls.length || k % 3 === 2) t.push([weak ? `Practice 15 questions in your weakest category: ${weak}` : 'Practice 15 mixed questions', 25, `#course-${c.slug}`]);
    }
    sched.push({d, k, t, min:t.reduce((n, x) => n + x[1], 0)});
  }
  const avg = Math.round(sched.filter(s => s.k < days - 1).reduce((n, s) => n + s.min, 0) / Math.max(1, sched.filter(s => s.k < days - 1).length));
  return {days, left:left.length, per, sched, avg, weak};
}
function todayTasks(){
  const out = [], n = dueCount();
  if (n) out.push([`Daily review: ${n} item${n === 1 ? '' : 's'} due`, Math.min(30, Math.ceil(n * 0.75)), '#review']);
  courses.filter(c => S.examDate[c.id]).forEach(c => { const p = planFor(c); if (!p || p.past || !p.sched.length) return; p.sched[0].t.filter(x => x[2] !== '#review').forEach(x => out.push([`${c.title}: ${x[0]}`, x[1], x[2]])); });
  if (!out.length) { const r = recommend(); if (r) out.push([r.label, 20, r.practice ? `#practice-${r.c.slug}` : `#lesson-${r.c.slug}-${r.i}`]); }
  return out;
}

/* ---------- Focus timer: a simple study block that logs its own time ---------- */
const FT = {end:0, min:0, t:null};
function ftTick(){ const el = document.getElementById('ft'); const left = Math.max(0, Math.round((FT.end - Date.now()) / 1000));
  if (el) el.textContent = FT.end ? `${Math.floor(left / 60)}:${String(left % 60).padStart(2, '0')}` : '';
  if (FT.end && left <= 0) { S.estimatedMinutes += FT.min; log(`Focus session: ${FT.min} minutes`); save(); toast(`Focus session done. ${FT.min} minutes added to your study time. Take a short break.`); if (S.vibrate && DEV.vibrate) try { navigator.vibrate([200, 100, 200]); } catch (e) {} FT.end = 0; clearInterval(FT.t); if (location.hash === '#coach') redraw(); } }
Object.assign(A, {
  ftStart(b){ FT.min = +b.dataset.m; FT.end = Date.now() + FT.min * 6e4; clearInterval(FT.t); FT.t = setInterval(ftTick, 1000); redraw(); toast(`Focus session started: ${FT.min} minutes.`); },
  ftStop(){ const used = Math.round((Date.now() - (FT.end - FT.min * 6e4)) / 6e4); FT.end = 0; clearInterval(FT.t); if (used > 0) { S.estimatedMinutes += used; log(`Focus session: ${used} minutes`); save(); } redraw(); toast(used > 0 ? `Stopped. ${used} minutes added.` : 'Stopped.'); },
  setExamDate(t){ const id = t.dataset.c; if (t.value) { S.examDate[id] = t.value; log(`Set test date for ${byId(id).title}: ${t.value}`); } else delete S.examDate[id]; save(); redraw(); }
});

/* ---------- Study coach page ---------- */
V.coach = () => {
  const tasks = todayTasks(), mins = tasks.reduce((n, t) => n + t[1], 0), n = dueCount();
  const exams = courses.filter(c => c.division === 'academic' && (prog(c.id).started || S.examDate[c.id] || S.regionalPlan.bundledCourses.includes(c.id)));
  const pending = exams.map(c => c.id); if (needCourses(pending)) return `<div class="band"><h1 tabindex="-1">My study coach</h1><p class="muted" role="status">Building today's plan…</p>${meter(40)}</div>`;
  return `<h1 tabindex="-1">My study coach</h1><p class="muted reading">Today's plan, spaced review, flashcards and a focus timer in one place. Set a test date and the coach spreads what's left over the days you have.</p>
  <section class="band"><div class="sech"><div><h2>Today</h2><p>${tasks.length ? `About ${fmtMin(mins)} of study` : 'Nothing scheduled yet'}</p></div>${n ? `<button class="btn" data-act="startReview">Start daily review (${n})</button>` : ''}</div>
    ${tasks.length ? `<ul class="checks">${tasks.map(t => `<li><span aria-hidden="true">○</span> ${t[2] ? `<a href="${t[2]}">${esc(t[0])}</a>` : esc(t[0])}${t[1] ? ` <small class="muted">· ${fmtMin(t[1])}</small>` : ''}</li>`).join('')}</ul>` : '<p class="muted">Pick a course and set a test date below, or use the <a href="#counselor">course counselor</a> to choose one.</p>'}</section>
  <section class="sec two"><div class="band"><h2>Focus timer</h2><p class="muted small">Study in short, focused blocks with breaks. When the timer ends, the time is added to your study record.</p>
    ${FT.end ? `<div class="score" id="ft" role="timer" aria-live="off"></div><button class="btn quiet" data-act="ftStop">Stop and log time</button>` : `<div class="row">${[25, 45, 60].map(m => `<button class="btn ${m === 25 ? '' : 'quiet'}" data-act="ftStart" data-m="${m}">${m} minutes</button>`).join('')}</div>`}</div>
    <div class="band"><h2>Memory</h2><p>${n ? `<b>${n}</b> item${n === 1 ? ' is' : 's are'} due for review.` : 'Nothing is due right now.'} ${Object.keys(S.srs).length} item${Object.keys(S.srs).length === 1 ? '' : 's'} in your memory bank.</p><p class="muted small">You have reviewed on ${(S.reviewDays || []).length} day${(S.reviewDays || []).length === 1 ? '' : 's'}. A few minutes every day beats one long session.</p><a class="btn quiet" href="#review">Open daily review</a></div></section>
  <section class="sec band"><h2>Test dates and plans</h2>${exams.length ? exams.map(c => { const p = c.full || !FULL[c.id] ? planFor(c) : null; return `<div class="planbox"><h3><a href="#course-${c.slug}">${esc(c.title)}</a></h3>
    <div class="row"><label for="ed-${c.id}" style="margin:0">My test date</label><input id="ed-${c.id}" type="date" data-act="setExamDate" data-c="${c.id}" value="${esc(S.examDate[c.id] || '')}" min="${localDay()}" style="max-width:200px">
    ${EXAMS[c.id] ? `<a class="btn sm quiet" href="#diagnostic-${c.slug}">${S.diag[c.id] ? 'Retake' : 'Take'} the diagnostic</a>` : ''}<a class="btn sm quiet" href="#cards-${c.slug}">Flashcards</a><a class="btn sm quiet" href="#professor-${c.slug}">Ask the professor</a></div>
    ${!p ? '' : p.past ? '<p class="note small">That date has passed. Set your next test date, or clear it.</p>' : `<p class="small">${p.days} day${p.days === 1 ? '' : 's'} to go · ${p.left} lesson${p.left === 1 ? '' : 's'} left${p.left ? ` · about ${p.per} a day` : ''} · about <b>${fmtMin(p.avg)}</b> a day.${p.avg > 150 ? ' <span class="tag warn">That is a heavy load. Consider a later test date if you can.</span>' : ''}</p>
    <details><summary>Next ${p.sched.length} days</summary><ol class="plan">${p.sched.map(s => `<li><b>${esc(s.d.toLocaleDateString(undefined, {weekday:'short', month:'short', day:'numeric'}))}</b>${s.min ? ` <span class="muted small">· ${fmtMin(s.min)}</span>` : ''}<ul>${s.t.map(x => `<li>${x[2] ? `<a href="${x[2]}">${esc(x[0])}</a>` : esc(x[0])}</li>`).join('')}</ul></li>`).join('')}</ol></details>`}</div>`; }).join('')
    : '<div class="empty">Start an exam course, or add one to your plan with the <a href="#counselor">course counselor</a>, to set a test date.</div>'}</section>
  ${memoryTable()}`;
};

/* ---------- Insights ---------- */
const spark = vals => { if (vals.length < 2) return ''; const w = 220, h = 60, mx = 100, pts = vals.map((v, i) => `${Math.round(i / (vals.length - 1) * w)},${Math.round(h - v / mx * h)}`).join(' ');
  return `<svg class="spark" viewBox="-4 -4 ${w + 8} ${h + 8}" role="img" aria-label="Scores over time: ${vals.join('%, ')}%"><line x1="0" x2="${w}" y1="${h - TARGET / 100 * h}" y2="${h - TARGET / 100 * h}" class="tgt"/><polyline points="${pts}"/></svg>`; };
function heatmap(){
  const days = {}; S.activity.forEach(a => { const d = localDay(a.date); days[d] = (days[d] || 0) + 1; }); Object.values(S.lessonDates).forEach(x => { const d = localDay(x); days[d] = (days[d] || 0) + 1; });
  const start = new Date(today0() - 83 * DAY); start.setDate(start.getDate() - start.getDay());
  const cells = []; for (let t = start.getTime(); t <= today0(); t += DAY) { const d = localDay(new Date(t)), n = days[d] || 0; cells.push(`<i class="h${n ? Math.min(4, Math.ceil(n / 2)) : 0}" title="${esc(d)}: ${n} action${n === 1 ? '' : 's'}"></i>`); }
  const active = Object.keys(days).filter(d => d >= localDay(start)).length;
  return `<div class="heat" role="img" aria-label="Study activity over the last 12 weeks: active on ${active} days">${cells.join('')}</div><p class="muted small">Active on ${active} of the last 84 days. Darker squares mean more study actions.</p>`;
}
V.insights = () => {
  const list = courses.filter(c => EXAMS[c.id] && (prog(c.id).started || S.diag[c.id]));
  if (needCourses(list.map(c => c.id))) return `<div class="band"><h1 tabindex="-1">Insights</h1><p class="muted" role="status">Crunching your results…</p>${meter(40)}</div>`;
  return `<h1 tabindex="-1">Insights</h1><p class="muted reading">What your practice says about what you know. Categories use your most recent answer to each question, so retrying a miss counts.</p>
  <section class="band"><h2>Study rhythm</h2>${heatmap()}<div class="stats"><div class="stat"><span>Day streak</span><b>${streak()}</b><small>days in a row</small></div><div class="stat"><span>Memory bank</span><b>${Object.keys(S.srs).length}</b><small>${Object.values(S.srs).filter(v => v.b >= 4).length} long-term</small></div><div class="stat"><span>Accuracy</span><b>${S.questionAttempts ? accuracy() + '%' : '–'}</b><small>${S.questionAttempts} answers</small></div><div class="stat"><span>Study time</span><b>${fmtMin(totalMin())}</b><small>estimated</small></div></div></section>
  ${list.length ? list.map(c => { const gs = catGroups(c).map((g, gi) => ({...g, gi})).filter(g => g.idx.length), ex = S.examHistory.filter(h => h.course === c.id).slice().reverse();
    return `<section class="sec band"><div class="sech"><div><h2>${esc(c.title)}</h2><p>Mastery by category on the real test</p></div><a class="link" href="#course-${c.slug}">Open course</a></div>
    <table class="stack"><thead><tr><th>Category</th><th class="num">Answered</th><th class="num">Accuracy</th><th>Level</th><th></th></tr></thead><tbody>
    ${gs.map(g => { const s = catStats(c, g), m = mastery(s, g.idx.length), gi = g.gi; return `<tr><td>${esc(g.label)}</td><td class="num" data-l="Answered">${s.answered} of ${g.idx.length}</td><td class="num" data-l="Accuracy">${s.acc === null ? '–' : s.acc + '%'}</td><td data-l="Level"><span class="lvl l${m[1]}">${m[0]}</span></td><td class="num" data-l=""><button class="btn sm quiet" data-act="practiceCat" data-c="${c.slug}" data-g="${gi}">Practice 15</button></td></tr>`; }).join('')}</tbody></table>
    ${ex.length ? `<h3>Timed exam scores</h3>${spark(ex.map(h => pct(h.score, h.total)))}<p class="muted small">${ex.length} exam${ex.length === 1 ? '' : 's'}. The line across is the ${TARGET}% target.</p>` : '<p class="muted small">Take a timed practice exam to see your score trend.</p>'}</section>`; }).join('')
  : '<div class="empty">Start an exam course or take a diagnostic to see your category mastery.</div>'}`;
};

/* ---------- Put the new tools on existing screens ---------- */
const _home = V.home;
V.home = () => { const html = _home(), t = todayTasks(), n = dueCount();
  if (!S.activity.length) return html;
  const band = `<section class="band today"><div class="sech"><div><h2>Today's study</h2><p>${t.length ? `About ${fmtMin(t.reduce((a, x) => a + x[1], 0))}` : 'Your coach is ready'}</p></div><a class="link" href="#coach">Study coach</a></div>
    <ul class="checks">${t.slice(0, 4).map(x => `<li><span aria-hidden="true">○</span> ${x[2] ? `<a href="${x[2]}">${esc(x[0])}</a>` : esc(x[0])}</li>`).join('')}</ul>${n ? `<button class="btn sm" data-act="startReview">Review ${Math.min(n, REVIEW_MAX)} now</button>` : ''}</section>`;
  return html.replace('<div class="stats">', band + '<div class="stats">'); };
const _course = V.course;
V.course = c => { const html = _course(c), ex = !!EXAMS[c.id] && c.full, gs = ex ? catGroups(c).map((g, gi) => ({...g, gi})).filter(g => g.idx.length) : [];
  const tools = `<section class="band tools"><h2>Study tools for this course</h2><div class="capgrid">
    <a class="cap" href="#professor-${c.slug}"><b>Virtual professor</b><span>Ask a question; get the lesson passage that answers it</span></a>
    <a class="cap" href="#cards-${c.slug}"><b>Flashcards</b><span>${deck(c, 'all').length} cards with spaced review</span></a>
    ${ex ? `<a class="cap" href="#diagnostic-${c.slug}"><b>Diagnostic</b><span>${S.diag[c.id] ? 'Last: ' + S.diag[c.id].r + '/' + S.diag[c.id].t : 'Find where to start'}</span></a>` : ''}
    <a class="cap" href="#coach"><b>Test date plan</b><span>${S.examDate[c.id] ? daysUntil(S.examDate[c.id]) + ' days to go' : 'Set your test date'}</span></a>
    ${dueCount(c.id) ? `<button class="cap" data-act="startReview" data-c="${c.id}"><b>Review</b><span>${dueCount(c.id)} due now</span></button>` : ''}</div>
    ${gs.length ? `<h3>Practice one category</h3><div class="row">${gs.map(g => `<button class="btn sm quiet" data-act="practiceCat" data-c="${c.slug}" data-g="${g.gi}">${esc(g.label)}</button>`).join('')}</div>` : ''}</section>`;
  return html.replace('<div class="capgrid">', tools + '<div class="capgrid">'); };

/* Confidence before answering a practice question (not in timed exams). */
function coachAfterRender(){
  const qt = document.querySelector('#main .qbox .qtext'), opts = document.querySelector('#main .qbox .opts');
  if (P && !P.exam && !P.done && P.view == null && /^#practice-/.test(location.hash) && qt && opts && P.picked === null && !document.querySelector('.conf')) {
    const at = P.key + ':' + P.i + ':' + P.list.length; if (CONF.at !== at) { CONF.at = at; CONF.v = null; }
    opts.insertAdjacentHTML('beforebegin', `<div class="conf row noprint" role="group" aria-label="Before you answer, how sure are you?"><span class="small muted">Before you answer:</span><button class="chip" data-act="conf" data-v="sure" aria-pressed="${CONF.v === 'sure'}">I know this</button><button class="chip" data-act="conf" data-v="guess" aria-pressed="${CONF.v === 'guess'}">I'd be guessing</button></div>`);
  }
  if (location.hash === '#coach' && FT.end) ftTick();
}
document.addEventListener('keydown', e => {
  if (/INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || e.altKey || e.ctrlKey || e.metaKey) return;
  const h = location.hash;
  if (/^#(cards-|review$)/.test(h)) {
    const show = $('#fcshow') || $('#rvshow');
    if (e.key === ' ' && show) { e.preventDefault(); show.click(); return; }
    const r = document.querySelectorAll('.rate .btn'); if (/^[1-4]$/.test(e.key) && r.length) { e.preventDefault(); r[+e.key - 1].click(); return; }
    const n = 'abcde'.indexOf(e.key.toLowerCase()), o = document.querySelectorAll('#main .opt'); if (n >= 0 && o[n] && !o[n].disabled) o[n].click();
  }
  if (/^#diagnostic-/.test(h) && DG && !DG.done) { const n = 'abcde'.indexOf(e.key.toLowerCase()), o = document.querySelectorAll('#main .opt'); if (n >= 0 && o[n]) o[n].click(); if (e.key === 'Enter' && !/BUTTON|A/.test(e.target.tagName)) { const b = document.querySelector('[data-act=dgNext]'); if (b && !b.disabled) b.click(); } }
});
document.addEventListener('change', e => { if (e.target.dataset.act === 'setExamDate') A.setExamDate(e.target); });
