/* ===================== Going back: Previous, Mark for review, question navigator (review.js) =====================
   Every question flow lets the learner step back one question, or jump straight to any earlier one, without
   redoing anything.

   Untimed flows that show feedback right after each answer (practice sets, course final tests, unit mastery checks,
   daily review, unit quizzes, flashcard quizzes): earlier questions open read-only, with the learner's first answer,
   the right answer and the explanation. The first answer is the one that counts, as on any graded check.
   Each flow object keeps its own list; an answered item stores pk (the choice picked), tp (typed answer) and fl
   (marked for review). F.view is the index being looked at, or null for the current question (or the results).

   Flows where answers stay hidden until the end (diagnostic, timed exams) let the learner change answers, mark
   questions and see a review screen before submitting. Timed exams follow the real test rule: you can move freely
   inside the current section or module, never back into one you have finished (see exam.js). */

const QB = {
  practice: () => P && !P.exam ? {F:P, front:P.done ? P.list.length : P.i, done:P.done} : null,
  mastery: () => MC ? {F:MC, front:MC.done ? MC.list.length : MC.i, done:MC.done} : null,
  review: () => RV && !RV.done ? {F:RV, front:RV.i, done:false} : RV && RV.done ? {F:RV, front:RV.list.length, done:true} : null,
  cards: () => FC && FC.list.length ? {F:FC, front:Math.min(FC.i, FC.list.length), done:FC.i >= FC.list.length} : null
};
const qbItem = (F, k) => F.list[k] || {};
/* Status of question k in a feedback flow: right, wrong, or not answered yet. */
function qbState(f, F, k){
  const x = qbItem(F, k);
  if (f === 'cards') { if (x.pk === undefined) return x.g === undefined ? '' : x.g >= 2 ? 'right' : 'wrong'; return x.pk === x.answer ? 'right' : 'wrong'; }
  if (f === 'review' && x.kind === 't') return x.g === undefined ? '' : x.g >= 1 ? 'right' : 'wrong';
  if (x.pk === undefined || x.pk === null) return '';
  const q = f === 'practice' ? byId(x.c).questions[x.qi] : f === 'mastery' ? mQ(byId(MC.cid), x) : x.q;
  return q && x.pk === q.answer ? 'right' : 'wrong';
}
const qbStateWord = s => s === 'right' ? tx('correct', 'correcta') : s === 'wrong' ? tx('missed', 'fallada') : s === 'done' ? tx('answered', 'respondida') : s === 'skip' ? tx('marked "I don\'t know"', 'marcada "No lo sé"') : tx('not answered yet', 'sin responder');

/* The numbered navigator. st(k) gives the status class; reach(k) says whether the learner may open it. */
function qbMapHTML(o){
  const {n, cur, act, f, st, flag, reach, legend} = o, shown = Math.min(n, o.show || n);
  const cells = [...Array(shown)].map((_, k) => { const s = st(k), fl = flag(k), ok = reach(k);
    const lab = `${tx('Question', 'Pregunta')} ${k + 1}: ${qbStateWord(s)}${fl ? ', ' + tx('marked for review', 'marcada para revisar') : ''}${k === cur ? ', ' + tx('showing now', 'en pantalla') : ''}${ok ? '' : ', ' + tx('not reached yet', 'aún no llegas')}`;
    return `<button type="button" class="${s} ${fl ? 'flag' : ''} ${k === cur ? 'cur' : ''} ${ok ? '' : 'todo'}" data-act="${act}" data-f="${f || ''}" data-i="${k}" aria-label="${esc(lab)}" ${k === cur ? 'aria-current="true"' : ''} ${ok ? '' : 'disabled'}>${k + 1}</button>`; }).join('');
  return `<nav class="qnav noprint" aria-label="${tx('Question navigator', 'Navegador de preguntas')}"><div class="qnav-h"><b>${tx('Go to any question', 'Ir a cualquier pregunta')}</b>
    <span class="qnav-key" aria-hidden="true">${(legend || ['right', 'wrong', 'flag', 'todo']).map(k => `<span class="qk ${k}">${({right:tx('Correct', 'Correcta'), wrong:tx('Missed', 'Fallada'), done:tx('Answered', 'Respondida'), open:tx('Not answered', 'Sin responder'), flag:tx('Marked', 'Marcada'), todo:tx('Not reached', 'Pendiente')})[k]}</span>`).join('')}</span></div>
    <div class="qgrid">${cells}</div>${shown < n ? `<p class="tiny muted" style="margin:4px 0 0">${tx(`${n - shown} more question${n - shown === 1 ? '' : 's'} ahead in this set.`, `${n - shown} pregunta${n - shown === 1 ? '' : 's'} más por delante en esta serie.`)}</p>` : ''}</nav>`;
}
/* Navigator for a feedback flow: any answered question, and the current one, can be opened. */
function qbMap(f){
  const z = QB[f](); if (!z) return '';
  const {F, front, done} = z, n = F.list.length, cur = F.view != null ? F.view : done ? -1 : front;
  /* Long open-ended sets (a whole question bank) list only the questions reached so far. */
  const show = n > 60 ? Math.min(n, front + 1) : n;
  if (n < 2 || show < 2) return '';
  return qbMapHTML({n, show, cur, act:'qbGo', f, st:k => qbState(f, F, k), flag:k => !!qbItem(F, k).fl, reach:k => k <= front && k < n});
}
/* Previous / Next / Mark for review row. In the current question (not yet viewing back), only Previous and the flag show;
   the flow's own "Next question" button moves on after an answer. */
function qbBar(f){
  const z = QB[f](); if (!z) return '';
  const {F, front, done} = z, k = F.view != null ? F.view : front, x = qbItem(F, k), back = F.view != null;
  const nextLab = !back ? '' : k + 1 < front ? tx('Next', 'Siguiente') : done ? tx('Back to results', 'Volver a los resultados') : tx('Back to current question', 'Volver a la pregunta actual');
  return `<div class="qbar noprint" role="group" aria-label="${tx('Move between questions', 'Moverse entre preguntas')}">
    <button type="button" class="btn quiet" data-act="qbStep" data-f="${f}" data-d="-1" data-qb="prev" ${k === 0 ? 'disabled' : ''}>${tx('Previous', 'Anterior')}</button>
    <button type="button" class="btn ghost qflag" data-act="qbFlag" data-f="${f}" aria-pressed="${!!x.fl}">${x.fl ? '⚑ ' + tx('Marked for review', 'Marcada para revisar') : tx('Mark for review', 'Marcar para revisar')}</button>
    ${back ? `<button type="button" class="btn" data-act="qbStep" data-f="${f}" data-d="1" data-qb="next">${nextLab}</button>` : ''}
    ${back && k + 1 < front && !done ? `<button type="button" class="btn ghost" data-act="qbExit" data-f="${f}">${tx('Return to current question', 'Volver a la pregunta actual')}</button>` : ''}</div>`;
}
const qbNote = () => `<p class="small qbnote" role="note">${tx('You are looking back at a question you already answered. Your first answer is the one that counts; read the explanation, then carry on.', 'Estás viendo una pregunta que ya respondiste. Cuenta tu primera respuesta; lee la explicación y continúa.')}</p>`;
/* A question already answered, read-only, with the learner's answer marked. */
function qbPast(c, q, order, pk, typed, h){
  h = h || 'h1'; const ok = pk === q.answer, ord = order || q.choices.map((_, k) => k);
  return `${c ? psg(c, q) : ''}<${h} class="qtext" tabindex="-1">${esc(q.q)}</${h}>
    ${q.spr ? `<p style="margin-top:10px"><b>${tx('Your answer', 'Tu respuesta')}:</b> ${esc(typed || '–')}</p>` : `<div class="opts" role="group" aria-label="${tx('Answer choices', 'Opciones de respuesta')}">${ord.map((k, n) => `<button class="opt ${k === q.answer ? 'right' : k === pk ? 'wrong' : ''}" disabled><span class="k">${'ABCDE'[n]}</span><span>${esc(q.choices[k])}</span>${k === pk && k === q.answer ? `<span class="sr">${tx('Your answer', 'Tu respuesta')}</span>` : ''}</button>`).join('')}</div>`}
    <div class="fb ${ok ? 'good' : 'bad'}"><b>${ok ? tx('You got this one right.', 'Acertaste esta.') : tx('You missed this one.', 'Fallaste esta.')}</b> ${ok ? '' : tx('The answer is ', 'La respuesta es ') + esc(q.choices[q.answer]) + '.'}${q.explanation ? `<p style="margin:8px 0 0">${esc(q.explanation)}</p>` : ''}${typeof solveHTML === 'function' ? solveHTML(q, pk, {order:ord, c}) : ''}</div>`;
}
/* After moving, show the question at the top of the screen and put keyboard focus on it. */
function qbShow(){
  render(); const box = document.querySelector('#main .qbox'), q = document.querySelector('#main .qbox .qtext');
  if (box && box.getBoundingClientRect().top < 0 || box && box.getBoundingClientRect().top > window.innerHeight * 0.5) box.scrollIntoView({block:'start'});
  if (q) q.focus({preventScroll:true});
}
Object.assign(A, {
  qbGo(b){ const f = b.dataset.f, z = QB[f] && QB[f](); if (!z) return; const n = +b.dataset.i; if (n > z.front) return; z.F.view = n >= z.front && !z.done ? null : n; qbShow(); },
  qbStep(b){ const f = b.dataset.f, z = QB[f] && QB[f](); if (!z) return; const cur = z.F.view != null ? z.F.view : z.front, n = cur + +b.dataset.d;
    if (n < 0) return; z.F.view = n >= z.front ? null : n; qbShow(); },
  qbExit(b){ const z = QB[b.dataset.f] && QB[b.dataset.f](); if (!z) return; z.F.view = null; qbShow(); },
  qbFlag(b){ const z = QB[b.dataset.f] && QB[b.dataset.f](); if (!z) return; const k = z.F.view != null ? z.F.view : z.front, x = z.F.list[k]; if (!x) return; x.fl = !x.fl; redraw(); }
});

/* ---------- Practice sets and course final tests (P) ---------- */
function qbPracticeView(key, title, back){
  const k = P.view, it = P.list[k], c = byId(it.c), q = c.questions[it.qi];
  return `<p class="small"><a href="${back}">${key === 'mixed' ? 'Practice lab' : esc(title)}</a></p><div class="band qbox">
    <div class="row" style="justify-content:space-between"><span class="muted small">Question ${k + 1} of ${P.list.length}${key === 'mixed' ? ' · ' + esc(c.title) : ''}</span><span class="tag">${tx('Looking back', 'Revisando')}</span></div>
    ${qbNote()}${qbPast(c, q, it.order, it.pk, it.tp)}${qbBar('practice')}${qbMap('practice')}</div>`;
}
/* Results page: open any question again, and list the ones marked for review. */
function qbResults(f, F, getQ){
  const marked = F.list.map((x, k) => [x, k]).filter(([x]) => x.fl);
  return `<div class="row" style="margin-top:12px"><button class="btn quiet" data-act="qbGo" data-f="${f}" data-i="0">${tx('Go back through every question', 'Revisar cada pregunta')}</button></div>
    ${qbMap(f)}
    ${marked.length ? `<section class="sec"><h2>${tx('Marked for review', 'Marcadas para revisar')} (${marked.length})</h2>${marked.map(([x, k]) => { const q = getQ(x); return q ? `<details><summary>${tx('Question', 'Pregunta')} ${k + 1}: ${esc(q.q)}</summary><p style="margin-top:10px"><b>${tx('Answer', 'Respuesta')}:</b> ${esc(q.choices[q.answer])}</p>${q.explanation ? `<p>${esc(q.explanation)}</p>` : ''}${typeof solveHTML === 'function' ? solveHTML(q) : ''}</details>` : ''; }).join('')}</section>` : ''}`;
}

/* ---------- Unit mastery checks (MC) ---------- */
function qbMasteryView(c, head){
  const k = MC.view, x = MC.list[k], q = mQ(c, x);
  return head + `${meter(pct(MC.done ? MC.list.length : MC.i, MC.list.length))}<div class="row" style="justify-content:space-between"><span class="muted small">${tx('Question', 'Pregunta')} ${k + 1} ${tx('of', 'de')} ${MC.list.length}</span><span class="tag">${tx('Looking back', 'Revisando')}</span></div>
    ${qbNote()}${qbPast(x.t === 'bank' ? c : null, q, x.order, x.pk)}${qbBar('mastery')}${qbMap('mastery')}</div>`;
}

/* ---------- Daily review and unit quizzes (RV), flashcards (FC) ---------- */
function qbReviewView(top){
  const it = RV.list[RV.view];
  if (it.kind === 't') return `${top}${qbNote()}<div class="flash on"><div class="front"><span class="tag">${tx('Term', 'Término')}</span><h2 class="qtext" tabindex="-1">${esc(it.t.t)}</h2></div><div class="back"><p>${esc(it.t.d)}</p></div></div>
    <p class="small">${tx('You rated it', 'Lo calificaste')}: <b>${[tx("Didn't know", 'No lo sabía'), tx('Hard', 'Difícil'), tx('Knew it', 'Lo sabía'), tx('Easy', 'Fácil')][it.g] || '–'}</b></p>${qbBar('review')}${qbMap('review')}</div>`;
  return `${top}${qbNote()}${qbPast(it.c, it.q, it.order, it.pk, null, 'h2')}${it.li !== undefined ? `<p class="small"><a href="#lesson-${it.c.slug}-${it.li}">${tx('Reread the lesson', 'Releer la lección')}</a></p>` : ''}${qbBar('review')}${qbMap('review')}</div>`;
}
function qbCardsView(top){
  const x = FC.list[FC.view];
  if (x.choices) return `${top}${qbNote()}${qbPast(null, {q:x.front, choices:x.choices, answer:x.answer, explanation:x.back}, null, x.pk, null, 'h2')}${qbBar('cards')}${qbMap('cards')}</div>`;
  return `${top}${qbNote()}<div class="flash on"><div class="front"><span class="tag">${tx('Term', 'Término')}</span><h2 class="qtext" tabindex="-1">${esc(x.front)}</h2></div><div class="back"><p>${esc(x.back)}</p></div></div>
    <p class="small">${tx('You rated it', 'Lo calificaste')}: <b>${[tx("Didn't know", 'No lo sabía'), tx('Hard', 'Difícil'), tx('Knew it', 'Lo sabía'), tx('Easy', 'Fácil')][x.g] || '–'}</b></p>${qbBar('cards')}${qbMap('cards')}</div>`;
}

/* ---------- Diagnostic (DG): answers hidden until the end, so they can be changed ---------- */
function dgMap(){
  return qbMapHTML({n:DG.list.length, cur:DG.review ? -1 : DG.i, act:'dgGo', f:'', st:k => DG.ans[k] === undefined ? '' : DG.ans[k] === -1 ? 'skip' : 'done', flag:k => !!(DG.fl || {})[k], reach:() => true, legend:['done', 'open', 'flag']});
}
function dgBar(){
  const fl = !!(DG.fl || {})[DG.i], last = DG.i + 1 === DG.list.length;
  return `<div class="qbar noprint" role="group" aria-label="${tx('Move between questions', 'Moverse entre preguntas')}">
    <button type="button" class="btn quiet" data-act="dgPrev" data-qb="prev" ${DG.i === 0 ? 'disabled' : ''}>${tx('Previous', 'Anterior')}</button>
    <button type="button" class="btn ghost qflag" data-act="dgFlag" aria-pressed="${fl}">${fl ? '⚑ ' + tx('Marked for review', 'Marcada para revisar') : tx('Mark for review', 'Marcar para revisar')}</button>
    <button type="button" class="btn ${last ? '' : 'quiet'}" data-act="dgReview">${tx('Review my answers', 'Revisar mis respuestas')}</button></div>`;
}
function dgReviewView(c){
  const n = DG.list.length, ans = DG.list.filter((_, k) => DG.ans[k] !== undefined && DG.ans[k] !== -1).length, skip = DG.list.filter((_, k) => DG.ans[k] === -1).length, open = n - ans - skip, fl = Object.keys(DG.fl || {}).filter(k => DG.fl[k]).length;
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a></p><div class="band qbox"><h1 tabindex="-1">${tx('Review your answers', 'Revisa tus respuestas')}</h1>
    <p class="muted">${tx('Check anything you are unsure of before you see your results. Select a number to go back to that question and change your answer.', 'Revisa lo que no tengas claro antes de ver tus resultados. Elige un número para volver a esa pregunta y cambiar tu respuesta.')}</p>
    ${qbCounts([[ans, tx('Answered', 'Respondidas'), 'done'], [skip, tx('"I don\'t know"', '"No lo sé"'), 'skip'], [open, tx('Not answered', 'Sin responder'), 'open'], [fl, tx('Marked for review', 'Marcadas'), 'flag']])}
    ${dgMap()}
    ${open ? `<p class="small" role="status">${tx(`${open} question${open === 1 ? ' is' : 's are'} not answered yet. They will count as "I don't know".`, `${open} pregunta${open === 1 ? '' : 's'} sin responder. Contarán como "No lo sé".`)}</p>` : ''}
    <div class="row" style="margin-top:12px"><button class="btn" data-act="dgSubmit">${tx('See my results', 'Ver mis resultados')}</button><button class="btn quiet" data-act="dgGo" data-i="${Math.max(0, DG.list.findIndex((_, k) => DG.ans[k] === undefined || (DG.fl || {})[k]))}">${tx('Back to the questions', 'Volver a las preguntas')}</button></div></div>`;
}
const qbCounts = rows => `<div class="qcounts">${rows.map(([v, l, k]) => `<div class="qcount ${k}"><b>${v}</b><span>${l}</span></div>`).join('')}</div>`;
Object.assign(A, {
  dgPrev(){ if (!DG || DG.i === 0) return; DG.review = false; DG.i--; qbShow(); },
  dgGo(b){ if (!DG) return; DG.review = false; DG.i = Math.max(0, Math.min(DG.list.length - 1, +b.dataset.i)); qbShow(); },
  dgFlag(){ DG.fl = DG.fl || {}; DG.fl[DG.i] = !DG.fl[DG.i]; redraw(); },
  dgReview(){ DG.review = true; qbShow(); const h = document.querySelector('#main h1'); if (h) h.focus(); },
  dgSubmit(){ DG.list.forEach((_, k) => { if (DG.ans[k] === undefined) DG.ans[k] = -1; }); DG.review = false; DG.finish = true; DG.i = DG.list.length - 1; A.dgNext(); }
});

/* ---------- Keyboard: P goes to the previous question, N to the next one, in every question flow ---------- */
document.addEventListener('keydown', e => {
  if (/INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || e.target.isContentEditable || e.altKey || e.ctrlKey || e.metaKey || document.querySelector('.modal')) return;
  if (!/^#(practice-|mastery-|review$|cards-|diagnostic-)/.test(location.hash)) return;
  const k = e.key.toLowerCase(), b = k === 'p' ? document.querySelector('#main [data-qb=prev]') : k === 'n' ? document.querySelector('#main [data-qb=next]') : null;
  if (b && !b.disabled) { e.preventDefault(); b.click(); }
});
