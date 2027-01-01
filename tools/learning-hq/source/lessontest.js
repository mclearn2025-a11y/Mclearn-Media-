/* ===================== Test your knowledge (lessontest.js) =====================
   The last step of every lesson in a full course. A matching warm-up (key terms and meanings), then 5 questions.
   80% passes and marks the lesson complete. 90% is Mastered, 100% Excellence. Retakes are unlimited and use new
   questions first. Passing opens the next lesson (gate.js). Questions come only from the course itself, in this order:
     bank  course practice questions in this unit that use one of this lesson's key terms
     term  "Which term fits this meaning?" built from the lesson's own glossary
     quiz  the lesson's quick check, only to fill up to 5
   Safety questions must all be answered right before a lesson passes, whatever the score.
   Best scores are kept in S.lessonTests['<course>:<lesson>'] = {best, n, at}. Nothing leaves the device. */
const LT_N = 5, LT_PASS = 80, LT_MASTER = 90;
const LT_SAFE = new Set(['jobsite_safety', 'bloodborne', 'patient_safety']);
let LT = null; const LT_SEEN = {};
const ltKey = (c, i) => c.id + ':' + i, ltRec = (c, i) => mObj('lessonTests')[ltKey(c, i)] || null;
const ltPassed = (c, i) => { const r = ltRec(c, i); return !!(r && r.best >= LT_PASS); };
const ltClean = t => String(t || '').replace(/\s*\(.*?\)/g, '').trim();
/* Starter courses (6 short lessons, one question each) have one 10-question test for the whole course, on the last lesson.
   Its key terms come from starter-terms.txt (course key "starterTerms", added by starter_terms.py). */
const ltStarter = c => isPrimer(c) && Array.isArray(c.starterTerms), ltSize = c => ltStarter(c) ? 10 : LT_N;
const ltSrc = (c, i) => ltStarter(c) ? {terms:c.starterTerms, quiz:c.lessons.flatMap(l => l.quiz || []), lang:c.lessons[i].lang} : c.lessons[i];
const ltTerms = l => (l.terms || []).filter(t => { const n = ltClean(t.t), d = String(t.d || ''); return n.length >= 2 && n.length <= 60 && d.length >= 12 && d.length <= 260; });
const ltSafe = (c, q) => LT_SAFE.has(c.id) || /\bsafety\b/i.test(q.category || '');
function ltPool(c, i){
  const l = ltSrc(c, i), st = ltStarter(c), u = unitOf(c, i), T = ltTerms(l), low = s => ltClean(s).toLowerCase();
  const names = (l.terms || []).map(t => ltClean(t.t)).filter(t => t.length >= 4), asked = new Set((l.quiz || []).map(q => q.q));
  const re = names.length ? new RegExp('(^|[^A-Za-zÀ-ÿ0-9])(' + names.map(reEsc).join('|') + ')(?![A-Za-zÀ-ÿ0-9])', 'i') : null;
  const bank = st || u < 0 || !re ? [] : unitBank(c, u).filter(qi => { const q = c.questions[qi]; return !q.p && !q.rc && !asked.has(q.q) && q.q.length < 420 && re.test(q.q + ' ' + q.choices[q.answer]); }).map(qi => ({id:'b' + qi, t:'bank', qi}));
  const near = st ? T : (u < 0 ? [i] : mUnitLessons(c, u)).flatMap(k => ltTerms(c.lessons[k])), es = l.lang === 'es';
  const term = T.map((t, k) => { const n = low(t.t), d = String(t.d).toLowerCase();
    if (new RegExp('(^|[^a-zà-ÿ])' + reEsc(n) + '(?![a-zà-ÿ])').test(d)) return null;   // the meaning gives the term away
    const has = new Set([n]), W = shuffle(near).filter(o => { const x = low(o.t); if (has.has(x) || x.includes(n) || n.includes(x)) return false; has.add(x); return true; }).slice(0, 9).sort((a, b) => Math.abs(ltClean(a.t).length - n.length) - Math.abs(ltClean(b.t).length - n.length)).slice(0, 3).map(o => ltClean(o.t));
    return W.length < 3 ? null : {id:'t' + k, t:'term', q:{q:(es ? '¿Qué término corresponde a este significado? ' : 'Which term fits this meaning? ') + t.d, choices:[ltClean(t.t), ...W], answer:0, explanation:ltClean(t.t) + ': ' + t.d, lang:l.lang}}; }).filter(Boolean);
  const quiz = (l.quiz || []).map((q, k) => ({id:'q' + k, t:'quiz', k}));
  return {bank, term, quiz};
}
const ltQ = (c, i, x) => x.t === 'bank' ? c.questions[x.qi] : x.t === 'term' ? x.q : ltSrc(c, i).quiz[x.k];
function ltPick(c, i){
  const P = ltPool(c, i), key = ltKey(c, i), seen = LT_SEEN[key] || (LT_SEEN[key] = new Set()), fresh = a => { const s = shuffle(a); return [...s.filter(x => !seen.has(x.id)), ...s.filter(x => seen.has(x.id))]; };
  const b = fresh(P.bank), t = fresh(P.term), q = fresh(P.quiz), N = ltSize(c), list = ltStarter(c) ? [...t.slice(0, 6), ...q.slice(0, 4)] : [...b.slice(0, 3), ...t.slice(0, 2)];
  [...b, ...t, ...q].forEach(x => { if (list.length < N && !list.includes(x)) list.push(x); });
  list.forEach(x => seen.add(x.id));
  return shuffle(list.slice(0, N)).map(x => ({...x, order:choiceOrder(ltQ(c, i, x))}));
}
const ltReady = (c, i) => { if (!c.full || (isPrimer(c) && (!ltStarter(c) || i !== c.lessons.length - 1))) return false; const P = ltPool(c, i); return P.bank.length + P.term.length + P.quiz.length >= ltSize(c); };
const ltBadge = r => !r ? '' : r.best >= LT_PASS ? `<span class="pill small">${MLGate.badge(r.best, document.documentElement.lang === 'es')}</span>` : `<span class="muted small">${tx(`Best so far ${r.best}%`, `Mejor resultado ${r.best}%`)}</span>`;
function lessonTestHTML(c, i){
  if (!ltReady(c, i)) return '';
  const l = ltSrc(c, i), N = ltSize(c), st = ltStarter(c), r = ltRec(c, i), on = LT && LT.key === ltKey(c, i), at = `data-c="${c.id}" data-i="${i}"`;
  const wrap = h => `<section class="lt" id="lt"><h2 tabindex="-1">${st ? tx('Test your knowledge: the whole starter course', 'Pon a prueba lo que sabes: todo el curso inicial') : tx('Test your knowledge', 'Pon a prueba lo que sabes')}</h2>${h}</section>`;
  if (!on) return wrap(`<p>${tx(`${N} questions, no hints. ${LT_PASS}% passes this ${st ? 'starter course' : 'lesson'}. ${st ? '9 right is Mastered. All 10 is Excellence.' : 'All 5 right is Excellence.'} Take it as many times as you like.`, `${N} preguntas, sin pistas. Con ${LT_PASS}% apruebas ${st ? 'este curso inicial' : 'esta lección'}. ${st ? 'Con 9 correctas la dominas. Con las 10 logras Excelencia.' : 'Con las 5 correctas logras Excelencia.'} Puedes repetirla las veces que quieras.`)} ${ltBadge(r)}</p>
    <div class="row">${ltTerms(l).length >= 3 ? `<button class="btn" data-act="ltWarm" ${at}>${tx('Warm up: match it', 'Calentamiento: une los pares')}</button>` : ''}<button class="btn ${ltTerms(l).length >= 3 ? 'quiet' : ''}" data-act="ltStart" ${at}>${r ? tx('Take it again', 'Repetir la prueba') : tx(`Start the ${N} questions`, `Empezar las ${N} preguntas`)}</button></div>`);
  if (LT.mode === 'warm') { const m = LT.m, all = m.got.length === m.set.length;
    return wrap(`<p>${all ? tx('All matched. You are ready.', 'Todo listo. Ya puedes empezar.') : tx('Tap a term, then tap its meaning.', 'Toca un término y luego su significado.')}</p><div class="gm-match"><div role="group" aria-label="${tx('Terms', 'Términos')}">${m.L.map(k => `<button class="gm-cell term${m.sel === k ? ' on' : ''}${m.got.includes(k) ? ' done' : ''}" data-act="ltTerm" data-k="${k}" aria-pressed="${m.sel === k}" ${m.got.includes(k) ? 'disabled' : ''} data-ct>${esc(ltClean(m.set[k].t))}</button>`).join('')}</div>
      <div role="group" aria-label="${tx('Meanings', 'Significados')}">${m.R.map(k => `<button class="gm-cell def${m.got.includes(k) ? ' done' : ''}" data-act="ltDef" data-k="${k}" ${m.got.includes(k) ? 'disabled' : ''} data-ct>${esc(m.set[k].d)}</button>`).join('')}</div></div><p role="status" class="small">${esc(m.msg)}</p>
      <div class="row"><button class="btn ${all ? '' : 'quiet'}" data-act="ltStart" id="ltgo" ${at}>${tx(`Start the ${N} questions`, `Empezar las ${N} preguntas`)}</button></div>`); }
  if (LT.mode === 'done') { const p = LT.p, left = LT.safe.length, ok = p >= LT_PASS && !left, nx = i + 1 < c.lessons.length;
    return wrap(`<div class="score">${LT.score}/${LT.list.length}</div><p><b>${!ok ? left && p >= LT_PASS ? tx('One step left: safety.', 'Falta un paso: seguridad.') : tx('Review and retry.', 'Repasa e inténtalo otra vez.') : p === 100 ? tx('★★ Excellence!', '★★ ¡Excelencia!') : p >= LT_MASTER ? tx('★ Mastered!', '★ ¡Dominada!') : tx('✓ You passed!', '✓ ¡Aprobaste!')}</b> ${ok ? tx('This lesson is marked complete.', 'Esta lección quedó marcada como completa.') : p < LT_PASS ? tx(`${LT_PASS}% passes. Read about what you missed below, look back at the lesson, then try again with new questions.`, `Se aprueba con ${LT_PASS}%. Lee abajo lo que fallaste, repasa la lección e inténtalo con preguntas nuevas.`) : tx('You missed a safety question. On the job a wrong answer could hurt someone, so answer it right before you pass.', 'Fallaste una pregunta de seguridad. En el trabajo, un error podría lastimar a alguien, así que respóndela bien antes de aprobar.')}</p>
      ${LT.missed.map(x => { const q = ltQ(c, i, x); return `<details ${LT.missed.length < 3 ? 'open' : ''}><summary>${esc(q.q)}</summary><p style="margin-top:8px"><b>${tx('Answer', 'Respuesta')}:</b> ${esc(q.choices[q.answer])}</p><p>${esc(q.explanation)}</p></details>`; }).join('')}
      <div class="row" style="margin-top:12px">${left && p >= LT_PASS ? `<button class="btn" data-act="ltSafety" ${at}>${tx('Answer the safety question again', 'Responder de nuevo la pregunta de seguridad')}</button>` : ''}${ok && nx ? `<a class="btn" href="#lesson-${c.slug}-${i + 1}">${tx('Next lesson', 'Siguiente lección')}</a>` : ''}<button class="btn quiet" data-act="ltStart" ${at}>${tx('Try new questions', 'Probar preguntas nuevas')}</button></div>
      <p class="tiny muted">${tx('Practice result saved on this device. Not an official score.', 'Resultado de práctica guardado en este dispositivo. No es una calificación oficial.')}</p>`); }
  const x = LT.list[LT.i], q = ltQ(c, i, x), ans = LT.picked !== null, good = LT.picked === q.answer;
  return wrap(`${meter(pct(LT.i + (ans ? 1 : 0), LT.list.length))}<p class="muted small">${tx('Question', 'Pregunta')} ${LT.i + 1} ${tx('of', 'de')} ${LT.list.length}${ltSafe(c, q) ? ' · ' + tx('Safety: must know', 'Seguridad: imprescindible') : ''}</p><h3 class="qtext" tabindex="-1" id="ltq" data-ct>${esc(q.q)}</h3>
    <div class="opts" role="group" aria-labelledby="ltq">${x.order.map((k, n) => `<button class="opt ${!ans ? '' : k === q.answer ? 'right' : k === LT.picked ? 'wrong' : ''}" data-act="ltAnswer" data-k="${k}" ${ans ? 'disabled' : ''}><span class="k">${'ABCDE'[n]}</span><span data-ct>${esc(q.choices[k])}</span></button>`).join('')}</div>
    ${ans ? `<div class="fb ${good ? 'good' : 'bad'}" role="status"><b>${good ? tx('Correct.', 'Correcto.') : tx('Not quite.', 'No exactamente.')}</b> ${good ? '' : tx('The answer is ', 'La respuesta es ') + esc(q.choices[q.answer]) + '.'}<p style="margin:8px 0 12px" data-ct>${esc(q.explanation)}</p>${typeof solveHTML === 'function' && x.t !== 'term' ? solveHTML(q, LT.picked, {order:x.order, c}) : ''}<button class="btn" data-act="ltNext" id="ltnext">${LT.i + 1 === LT.list.length ? tx('See my result', 'Ver mi resultado') : tx('Next question', 'Siguiente pregunta')}</button></div>` : ''}`);
}
const ltDraw = sel => { redraw(); setTimeout(() => { const e = document.querySelector(sel); if (e) { e.focus({preventScroll:true}); const r = document.getElementById('lt'); if (r && !/next|go$/.test(sel)) r.scrollIntoView({block:'start', behavior:'auto'}); } }, 30); };
function ltSave(c, i, p){
  const all = mObj('lessonTests'), k = ltKey(c, i), r = all[k] || {best:0, n:0}, was = r.best >= LT_PASS;
  gtOld(); all[k] = {best:Math.max(r.best, p), n:r.n + 1, at:new Date().toISOString()};
  if (p >= LT_PASS && !was) { log(`Passed the lesson test: ${c.lessons[i].title} (${p}%)`); if (!done(c, i)) A.toggleLesson({dataset:{c:c.id, i:String(i)}}); }
  save();
}
/* A score that would pass counts only once every missed safety question has been answered right. */
function ltFinish(c, i){
  if (LT.fix) { LT.safe = LT.missed.filter(x => ltSafe(c, ltQ(c, i, x))); LT.missed = [...LT.missed, ...LT.old.filter(x => !LT.missed.some(y => y.id === x.id))]; LT.list = LT.oldList; LT.score = LT.oldScore; LT.fix = false; }
  else { LT.p = MLGate.pct(LT.score, LT.list.length); LT.safe = LT.missed.filter(x => ltSafe(c, ltQ(c, i, x))); }
  LT.mode = 'done'; ltSave(c, i, LT.safe.length ? Math.min(LT.p, LT_PASS - 1) : LT.p);
}
Object.assign(A, {
  ltWarm(b){ const c = byId(b.dataset.c), i = +b.dataset.i, set = shuffle(ltTerms(ltSrc(c, i))).slice(0, 5), n = set.map((_, k) => k); LT = {key:ltKey(c, i), c:c.id, li:i, mode:'warm', m:{set, L:shuffle(n), R:shuffle(n), sel:null, got:[], msg:''}}; ltDraw('#lt h2'); },
  ltTerm(b){ LT.m.sel = +b.dataset.k; LT.m.msg = tx('Now tap its meaning.', 'Ahora toca su significado.'); ltDraw(`#lt .term[data-k="${b.dataset.k}"]`.replace('#lt', '#lt ')); },
  ltDef(b){ const m = LT.m, k = +b.dataset.k; if (m.sel === null) { m.msg = tx('Tap a term first.', 'Primero toca un término.'); redraw(); return; }
    if (m.sel === k) { m.got.push(k); m.sel = null; m.msg = tx('Yes, that is a match.', 'Sí, es correcto.'); } else m.msg = tx('Not that one. Try another meaning.', 'Ese no es. Prueba otro significado.');
    if (m.got.length === m.set.length) ltDraw('#ltgo'); else { redraw(); const e = document.querySelector(m.sel === null ? '#lt .term:not([disabled])' : `#lt .def[data-k="${k}"]`); if (e) e.focus({preventScroll:true}); } },
  ltStart(b){ const c = byId(b.dataset.c), i = +b.dataset.i; gtOld(); LT = {key:ltKey(c, i), c:c.id, li:i, mode:'ask', list:ltPick(c, i), i:0, picked:null, score:0, missed:[], safe:[]}; ltDraw('#ltq'); },
  ltAnswer(b){ if (!LT || LT.picked !== null) return; const c = byId(LT.c), x = LT.list[LT.i], q = ltQ(c, LT.li, x); LT.picked = +b.dataset.k; S.questionAttempts++; if (LT.picked === q.answer) { LT.score++; S.correctAnswers++; } else LT.missed.push(x); save(); ltDraw('#ltnext'); },
  ltNext(){ const c = byId(LT.c); if (LT.i + 1 < LT.list.length) { LT.i++; LT.picked = null; ltDraw('#ltq'); } else { ltFinish(c, LT.li); ltDraw('#lt h2'); } },
  ltSafety(){ const c = byId(LT.c); LT.oldList = LT.list; LT.oldScore = LT.score; LT.old = LT.missed; LT.list = LT.safe.map(x => ({...x, order:choiceOrder(ltQ(c, LT.li, x))})); LT.i = 0; LT.picked = null; LT.score = 0; LT.missed = []; LT.fix = true; LT.mode = 'ask'; ltDraw('#ltq'); }
});
/* Test hook, used by tests/run54-lessontest.js only (?lttest). */
if (/[?&]lttest\b/.test(location.search)) window.__lt = {pool:ltPool, pick:ltPick, q:ltQ, ready:ltReady, rec:ltRec, safe:ltSafe, cur:() => LT, courses:() => courses, full:c => ensureFull(c), byId, S:() => S};
