/* ===================== Learning games (games.js) =====================
   #games is the games hub. #games-<course slug> plays three short games built from that course's own content:
   - Question Blitz: answer as many course questions as you can in 90 seconds. The clock stops while a missed answer is
     on screen, and "No clock" mode turns timing off (WCAG 2.2.1).
   - Term Match: match key terms to their meanings, five pairs a round, three rounds, from the course glossary.
   - Right or Not?: a question and one answer. Is it the right answer? Ten rounds.
   Games never touch practice history or exam scores (those are keyed by question position); they keep only best scores
   in S.games and add one line to Recent activity per finished game, which counts toward today's goal.
   The hub also links to McLearn Arena (/arena/ on this site), McLearn Media's free game room, as a timed game break.
   Only calm brain games are linked (never the practice-chip casino tables), the links carry ?from=learn&break=<min> so
   the Arena shows a break timer and a way back, and under-13 accounts do not see the Arena section.
   To change which Arena games are linked, edit ARENA_PICKS. */
I.games = '<rect x="2" y="7" width="20" height="11" rx="5"/><path d="M7 11v3M5.5 12.5h3"/><circle cx="16" cy="11.5" r=".8"/><circle cx="18" cy="13.5" r=".8"/>';
NAV.push(['games', 'Learning games']);
const ARENA_URL = '/arena/';
const ARENA_PICKS = [
  ['chess', 'Grandmaster Chess', 'Ajedrez', 'Five engine levels and a coach that explains every move.', 'Cinco niveles y un entrenador que explica cada jugada.'],
  ['sudoku', 'Sudoku', 'Sudoku', 'A fresh one-answer number puzzle, with notes and hints.', 'Un rompecabezas de números nuevo, con notas y pistas.'],
  ['challenges', 'Trivia challenges', 'Retos de trivia', 'Quick trivia rounds in history, music, sports and more.', 'Rondas rápidas de trivia de historia, música, deportes y más.'],
  ['memory', 'Set List', 'Set List', 'A memory match game. Fewest turns wins.', 'Un juego de memoria. Gana quien use menos turnos.'],
  ['solitaire', 'Solitaire', 'Solitario', 'Klondike with undo. Every deal can be won.', 'Klondike con deshacer. Cada reparto se puede ganar.'],
  ['mahjong', 'Mahjong Solitaire', 'Mahjong', 'Match the free tile pairs and clear the wall.', 'Empareja fichas libres y despeja el muro.'],
  ['four', 'Four in a Row', 'Cuatro en línea', 'Drop discs and line up four before your opponent.', 'Suelta fichas y alinea cuatro antes que tu rival.'],
  ['dominoes', 'Dominoes', 'Dominó', 'Draw, Block and All Fives, with simple counting practice.', 'Robo, bloqueo y "All Fives", con práctica de sumas.']];
const GM_BREAKS = [5, 10, 15];
const GM_BLITZ_SEC = 90;
const GM = {slug:null, game:null, st:null, timer:null};
const gmStore = () => { if (!S.games || typeof S.games !== 'object') S.games = {best:{}, played:0}; if (!S.games.best) S.games.best = {}; return S.games; };
const gmBest = (cid, g) => ((gmStore().best[cid] || {})[g]);
// A game question: plain multiple choice, no passage, no typed answer, short enough to read quickly.
const gmQs = c => (c.questions || []).map((q, qi) => ({q, qi})).filter(({q}) => !q.spr && !q.p && Array.isArray(q.choices) && q.choices.length >= 2 && q.answer >= 0 && q.answer < q.choices.length && String(q.q).length <= 320);
const gmTerms = c => typeof glossaryTerms === 'function' ? glossaryTerms(c).filter(t => t.d && String(t.d).length >= 8 && String(t.d).length <= 200 && String(t.t).length <= 60) : [];
const gmCourses = () => { const st = courses.filter(c => prog(c.id).started); return [...st, ...courses.filter(c => !st.includes(c))]; };
function gmStop(){ clearInterval(GM.timer); GM.timer = null; }
function gmFinish(g, value, better, line){
  gmStop(); const c = bySlug(GM.slug), s = gmStore(), b = s.best[c.id] = s.best[c.id] || {}, old = b[g];
  const isBest = value !== null && (old === undefined || better(value, old)); if (isBest) b[g] = value;
  s.played = (s.played || 0) + 1; GM.st.done = true; GM.st.newBest = isBest && old !== undefined; log(line); save();
}

/* ---------- Hub ---------- */
V.games = () => {
  const s = gmStore(), list = gmCourses().slice(0, 60), u13 = typeof isU13 === 'function' && isU13();
  return `<header class="pagehead"><h1 tabindex="-1">${tx('Learning games', 'Juegos de aprendizaje')}</h1>
  <p class="muted lead">${tx('Short games built from your own courses: real questions and key terms, with the right answer shown every time you miss. Pick a course to play.', 'Juegos cortos hechos con tus propios cursos: preguntas reales y términos clave, con la respuesta correcta cada vez que fallas. Elige un curso para jugar.')}</p></header>
  <div class="gm-kinds">
    <div class="tile"><b>${tx('Question Blitz', 'Pregunta relámpago')}</b><span class="muted small">${tx(`As many course questions as you can in ${GM_BLITZ_SEC} seconds. Streaks score extra.`, `Todas las preguntas del curso que puedas en ${GM_BLITZ_SEC} segundos. Las rachas suman extra.`)}</span></div>
    <div class="tile"><b>${tx('Term Match', 'Une los términos')}</b><span class="muted small">${tx('Match key terms to what they mean. Beat your best time.', 'Une los términos clave con su significado. Supera tu mejor tiempo.')}</span></div>
    <div class="tile"><b>${tx('Right or Not?', '¿Correcta o no?')}</b><span class="muted small">${tx('One question, one answer. Is it right? Ten quick calls.', 'Una pregunta, una respuesta. ¿Es correcta? Diez decisiones rápidas.')}</span></div>
  </div>
  <section class="band" aria-labelledby="gmpick"><h2 id="gmpick">${tx('Choose a course', 'Elige un curso')}</h2>
    <p class="muted small">${tx('Courses you have started come first.', 'Primero aparecen los cursos que ya empezaste.')}${s.played ? ' ' + tx(`Games finished: ${s.played}.`, `Juegos terminados: ${s.played}.`) : ''}</p>
    <ul class="list gm-courses">${list.map(c => { const b = s.best[c.id] || {}, bits = [b.blitz !== undefined ? tx('Blitz best ', 'Mejor relámpago ') + b.blitz : '', b.match !== undefined ? tx('Match best ', 'Mejor tiempo ') + gmTime(b.match) : '', b.tf !== undefined ? tx('Right or Not best ', 'Mejor ¿correcta? ') + b.tf + '/10' : ''].filter(Boolean);
      return `<li><a href="#games-${c.slug}">${esc(c.title)}</a>${bits.length ? `<span class="tiny muted"> · ${esc(bits.join(' · '))}</span>` : ''}</li>`; }).join('')}</ul></section>
  ${u13 ? '' : gmArena()}
  <p class="tiny muted">${tx('Games are for practice and fun. Scores are informal and never count as exam results.', 'Los juegos son para practicar y divertirse. Los puntajes son informales y nunca cuentan como resultados de examen.')}</p>`;
};
function gmArena(compact){
  const mins = GM_BREAKS.map(m => `<option value="${m}"${m === 10 ? ' selected' : ''}>${m} ${tx('minutes', 'minutos')}</option>`).join('');
  return `<section class="band gm-arena" aria-labelledby="gmar"><h2 id="gmar">${tx('Game break at McLearn Arena', 'Descanso con juegos en McLearn Arena')}</h2>
    <p>${tx('McLearn Arena is McLearn Media\'s free game room. Pick a calm brain game for a short, timed break. The Arena opens in a new tab with a break timer and a button back to your studies.', 'McLearn Arena es la sala de juegos gratuita de McLearn Media. Elige un juego tranquilo para una pausa corta con tiempo. Arena se abre en una pestaña nueva con un temporizador y un botón para volver a estudiar.')}</p>
    <div class="row"><label for="gmMin">${tx('Break length', 'Duración de la pausa')}</label><select id="gmMin" class="gm-min">${mins}</select></div>
    <div class="helpgrid gm-arenagrid">${ARENA_PICKS.slice(0, compact ? 4 : 8).map(([v, en, es, den, des]) => `<a class="tile helpi" href="${ARENA_URL}?game=${v}&amp;from=learn&amp;break=10" target="_blank" rel="noopener" data-gmarena="${v}"><b>${esc(tx(en, es))}</b><span class="muted small">${esc(tx(den, des))}</span><span class="sr"> ${tx('(opens in a new tab)', '(se abre en una pestaña nueva)')}</span></a>`).join('')}</div>
    <p class="tiny muted">${tx('Free, no ads. The Arena also has card and casino-style tables with practice chips only; those are not part of McLearn study breaks.', 'Gratis y sin anuncios. Arena también tiene mesas de cartas y de estilo casino solo con fichas de práctica; no forman parte de las pausas de estudio de McLearn.')}</p></section>`;
}
// Sets the break length on the link the learner clicked, and remembers when the break should end so this tab can
// welcome them back. (A plain listener, not data-act, because data-act links do not navigate.)
const gmBreakMin = () => Math.max(1, Math.min(30, +(($('#gmMin') || {}).value) || 10));
document.addEventListener('change', e => { if (e.target.id !== 'gmMin') return; const m = gmBreakMin();
  document.querySelectorAll('#main [data-gmarena]').forEach(a => { a.href = `${ARENA_URL}?game=${encodeURIComponent(a.dataset.gmarena)}&from=learn&break=${m}`; }); });
document.addEventListener('click', e => { const a = e.target.closest('[data-gmarena]'); if (!a) return; const m = gmBreakMin();
  a.href = `${ARENA_URL}?game=${encodeURIComponent(a.dataset.gmarena)}&from=learn&break=${m}`; S.gameBreak = {until:Date.now() + m * 60000, min:m}; save(); });
const gmTime = s => { s = Math.round(s); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };

/* ---------- One course's games ---------- */
CV.games = c => {
  if (GM.slug !== c.slug) { gmStop(); GM.slug = c.slug; GM.game = null; GM.st = null; }
  const back = `<p class="small"><a href="#games">${tx('Learning games', 'Juegos de aprendizaje')}</a> · <a href="#course-${c.slug}">${esc(c.title)}</a></p>`;
  if (GM.game === 'blitz') return back + gmBlitzView(c);
  if (GM.game === 'match') return back + gmMatchView(c);
  if (GM.game === 'tf') return back + gmTfView(c);
  const nq = gmQs(c).length, nt = gmTerms(c).length, b = gmStore().best[c.id] || {};
  const card = (g, t, d, ok, why, best) => `<div class="tile gm-card"><b>${t}</b><span class="muted small">${d}</span>${best ? `<span class="tiny">${best}</span>` : ''}
    ${ok ? `<button class="btn" data-act="gmStart" data-g="${g}">${tx('Play', 'Jugar')}</button>${g === 'blitz' ? `<button class="btn quiet sm" data-act="gmStart" data-g="blitz" data-relax="1">${tx('Play with no clock', 'Jugar sin reloj')}</button>` : ''}` : `<span class="muted small">${why}</span>`}</div>`;
  return `${back}<header class="pagehead"><h1 tabindex="-1">${tx('Games', 'Juegos')}: ${esc(c.title)}</h1>
    <p class="muted lead">${tx('Every game uses this course\'s own questions and key terms. When you miss, you see the right answer and why.', 'Cada juego usa las preguntas y términos clave de este curso. Si fallas, ves la respuesta correcta y por qué.')}</p></header>
  <div class="gm-kinds">
    ${card('blitz', tx('Question Blitz', 'Pregunta relámpago'), tx(`Answer as many as you can in ${GM_BLITZ_SEC} seconds. A correct answer is 10 points, plus a streak bonus. The clock stops while a missed answer is explained.`, `Responde todas las que puedas en ${GM_BLITZ_SEC} segundos. Cada acierto vale 10 puntos, más un bono por racha. El reloj se detiene mientras se explica un error.`), nq >= 10, tx('This course does not have enough short multiple-choice questions yet.', 'Este curso aún no tiene suficientes preguntas cortas de opción múltiple.'), b.blitz !== undefined ? tx('Your best: ', 'Tu mejor: ') + b.blitz : '')}
    ${card('match', tx('Term Match', 'Une los términos'), tx('Three rounds of five key terms. Tap a term, then its meaning.', 'Tres rondas de cinco términos clave. Toca un término y luego su significado.'), nt >= 5, tx('This course does not have enough key terms for this game yet.', 'Este curso aún no tiene suficientes términos clave para este juego.'), b.match !== undefined ? tx('Your best time: ', 'Tu mejor tiempo: ') + gmTime(b.match) : '')}
    ${card('tf', tx('Right or Not?', '¿Correcta o no?'), tx('Ten rounds. Read the question and the answer shown, then decide: is it the right answer?', 'Diez rondas. Lee la pregunta y la respuesta que aparece y decide: ¿es la correcta?'), nq >= 10, tx('This course does not have enough short multiple-choice questions yet.', 'Este curso aún no tiene suficientes preguntas cortas de opción múltiple.'), b.tf !== undefined ? tx('Your best: ', 'Tu mejor: ') + b.tf + '/10' : '')}
  </div>
  <div class="row"><a class="btn quiet" href="#practice-${c.slug}">${tx('Regular practice', 'Práctica normal')}</a><a class="btn quiet" href="#glossary-${c.slug}">${tx('Glossary A to Z', 'Glosario de la A a la Z')}</a></div>`;
};
A.gmStart = b => { const c = bySlug(GM.slug); if (!c) return; gmStop(); GM.game = b.dataset.g;
  if (GM.game === 'blitz') gmBlitzNew(c, !!b.dataset.relax); else if (GM.game === 'match') gmMatchNew(c); else gmTfNew(c);
  render(); gmFocus(); };
A.gmMenu = () => { gmStop(); GM.game = null; GM.st = null; render(); gmFocus(); };
const gmFocus = () => { const h = document.querySelector('#main [data-gmfocus]') || document.querySelector('#main h1'); if (h) h.focus(); };
const gmMissList = misses => misses.length ? `<section class="sec"><h2>${tx('Review what you missed', 'Repasa lo que fallaste')}</h2>${misses.map(({q}) => `<details><summary>${esc(q.q)}</summary><p style="margin-top:10px"><b>${tx('Answer', 'Respuesta')}:</b> ${esc(q.choices[q.answer])}</p>${q.explanation ? `<p>${esc(q.explanation)}</p>` : ''}${typeof exWrap === 'function' ? exWrap(q) : ''}</details>`).join('')}</section>` : '';
const gmEndRow = c => `<div class="row"><button class="btn" data-act="gmStart" data-g="${GM.game}"${GM.st && GM.st.relax ? ' data-relax="1"' : ''}>${tx('Play again', 'Jugar otra vez')}</button><button class="btn quiet" data-act="gmMenu">${tx('Other games', 'Otros juegos')}</button><a class="btn ghost" href="#practice-${c.slug}">${tx('Regular practice', 'Práctica normal')}</a></div>`;

/* ---------- Question Blitz ---------- */
function gmBlitzNew(c, relax){
  GM.st = {deck:shuffle(gmQs(c)), i:0, score:0, right:0, streak:0, top:0, left:GM_BLITZ_SEC, relax, miss:[], fb:null, done:false};
  gmBlitzOrder();
  if (!relax) GM.timer = setInterval(() => { const s = GM.st; if (!s || s.done || s.fb || GM.game !== 'blitz' || location.hash !== '#games-' + GM.slug) { if (!s || s.done || location.hash !== '#games-' + GM.slug) gmStop(); return; }
    s.left--; const k = $('#gmClock'); if (k) { k.textContent = gmTime(Math.max(0, s.left)); k.classList.toggle('low', s.left <= 10); if (s.left === 10 || s.left === 30) { const a = $('#gmSay'); if (a) a.textContent = tx(`${s.left} seconds left`, `Quedan ${s.left} segundos`); } }
    if (s.left <= 0) gmBlitzEnd(); }, 1000);
}
function gmBlitzOrder(){ const s = GM.st, it = s.deck[s.i % s.deck.length]; s.order = shuffle(it.q.choices.map((_, k) => k)); }
function gmBlitzEnd(){ const c = bySlug(GM.slug), s = GM.st; if (!s || s.done) return;
  gmFinish('blitz', s.relax ? null : s.score, (a, b) => a > b, `Learning game: Question Blitz, ${c.title}, ${s.right} correct${s.relax ? ' (no clock)' : `, ${s.score} points`}`);
  if (location.hash === '#games-' + GM.slug) { render(); gmFocus(); } }
function gmBlitzView(c){
  const s = GM.st;
  if (s.done) return `<div class="band qbox gm-end"><h1 tabindex="-1">${s.relax ? tx('Nice practice', 'Buena práctica') : tx('Time!', '¡Tiempo!')}</h1>
    ${s.relax ? '' : `<div class="score">${s.score}</div><p>${tx('points', 'puntos')}${s.newBest ? ' · <b>' + tx('New best!', '¡Nuevo récord!') + '</b>' : ''}</p>`}
    <p>${tx(`${s.right} correct, ${s.miss.length} missed, longest streak ${s.top}.`, `${s.right} correctas, ${s.miss.length} falladas, racha más larga ${s.top}.`)}</p>${gmEndRow(c)}</div>${gmMissList(s.miss)}`;
  const it = s.deck[s.i % s.deck.length], q = it.q, f = s.fb;
  return `<div class="band qbox gm-play"><div class="row gm-hud" style="justify-content:space-between">
      <span>${s.relax ? tx('No clock', 'Sin reloj') : `<span class="gm-clock" id="gmClock" role="timer" aria-label="${tx('Time left', 'Tiempo restante')}">${gmTime(s.left)}</span>`}</span>
      <span class="small"><b>${s.score}</b> ${tx('points', 'puntos')} · ${tx('streak', 'racha')} <b>${s.streak}</b></span>
      <button class="btn sm ghost" data-act="gmBlitzStop">${s.relax ? tx('Finish', 'Terminar') : tx('End game', 'Terminar juego')}</button></div>
    <p class="sr" id="gmSay" aria-live="polite">${f && f.ok ? tx('Correct.', 'Correcto.') : ''}</p>
    <h1 class="qtext" tabindex="-1" data-gmfocus>${esc(q.q)}</h1>
    <div class="opts" role="group" aria-label="${tx('Answer choices', 'Opciones de respuesta')}">${s.order.map((k, n) => { const cls = f && !f.ok ? (k === q.answer ? 'right' : k === f.k ? 'wrong' : '') : ''; return `<button class="opt ${cls}" data-act="gmBlitzPick" data-k="${k}"${f && !f.ok ? ' disabled' : ''}><span class="k">${'ABCDE'[n]}</span><span>${esc(q.choices[k])}</span></button>`; }).join('')}</div>
    ${f && !f.ok ? `<div class="fb bad" role="status"><b>${tx('Not quite.', 'Casi.')}</b> ${tx('The answer is', 'La respuesta es')} ${esc(q.choices[q.answer])}.${q.explanation ? `<p style="margin:8px 0 12px">${esc(q.explanation)}</p>` : ''}${s.relax ? '' : `<p class="tiny muted">${tx('The clock is stopped while you read.', 'El reloj está detenido mientras lees.')}</p>`}<button class="btn" data-act="gmBlitzNext" id="gmNext">${tx('Next question', 'Siguiente pregunta')}</button></div>` : ''}
    <p class="tiny muted kbd">${tx('Tip: on a keyboard, press A, B, C or D to answer.', 'Consejo: con teclado, pulsa A, B, C o D para responder.')}</p></div>`;
}
A.gmBlitzPick = b => { const s = GM.st; if (!s || s.done || s.fb) return; const it = s.deck[s.i % s.deck.length], k = +b.dataset.k, ok = k === it.q.answer;
  if (ok) { s.streak++; s.top = Math.max(s.top, s.streak); s.right++; s.score += 10 + Math.min(10, (s.streak - 1) * 2); s.i++; if (s.relax && s.i >= s.deck.length) { gmBlitzEnd(); return; } gmBlitzOrder(); s.fb = {ok:true}; render(); s.fb = null; gmFocus(); }
  else { s.streak = 0; s.miss.push(it); s.fb = {ok:false, k}; render(); const n = $('#gmNext'); if (n) n.focus(); } };
A.gmBlitzNext = () => { const s = GM.st; if (!s || s.done) return; s.fb = null; s.i++; gmBlitzOrder(); if (s.relax && s.i >= s.deck.length) { gmBlitzEnd(); return; } render(); gmFocus(); };
A.gmBlitzStop = () => gmBlitzEnd();

/* ---------- Term Match ---------- */
function gmMatchNew(c){
  const pool = shuffle(gmTerms(c)), rounds = [];
  for (let r = 0; r < 3 && pool.length >= 5 * (r + 1); r++) rounds.push(pool.slice(r * 5, r * 5 + 5));
  GM.st = {rounds, r:0, sel:null, got:[], misses:0, t0:Date.now(), done:false, msg:''}; gmMatchDeal();
}
function gmMatchDeal(){ const s = GM.st, set = s.rounds[s.r]; s.L = shuffle(set.map((_, i) => i)); s.R = shuffle(set.map((_, i) => i)); s.got = []; s.sel = null; }
function gmMatchView(c){
  const s = GM.st;
  if (s.done) return `<div class="band qbox gm-end"><h1 tabindex="-1">${tx('All matched!', '¡Todo unido!')}</h1><div class="score">${gmTime(s.secs)}</div>
    <p>${tx(`${s.rounds.length * 5} terms, ${s.misses} wrong tries.`, `${s.rounds.length * 5} términos, ${s.misses} intentos fallidos.`)}${s.newBest ? ' <b>' + tx('New best time!', '¡Nuevo mejor tiempo!') + '</b>' : ''}</p>
    <p class="tiny muted">${tx('Each wrong try adds 5 seconds to your time.', 'Cada intento fallido suma 5 segundos a tu tiempo.')}</p>${gmEndRow(c)}</div>
    <section class="sec"><h2>${tx('The terms you matched', 'Los términos que uniste')}</h2><dl class="gm-dl">${s.rounds.flat().map(t => `<dt><a href="#lesson-${c.slug}-${t.i}">${esc(t.t)}</a></dt><dd>${esc(t.d)}</dd>`).join('')}</dl></section>`;
  const set = s.rounds[s.r];
  return `<div class="band qbox gm-play"><div class="row gm-hud" style="justify-content:space-between"><span class="small">${tx(`Round ${s.r + 1} of ${s.rounds.length}`, `Ronda ${s.r + 1} de ${s.rounds.length}`)} · ${tx('wrong tries', 'intentos fallidos')} <b>${s.misses}</b></span><button class="btn sm ghost" data-act="gmMenu">${tx('Quit', 'Salir')}</button></div>
    <h1 tabindex="-1" data-gmfocus class="gm-h">${tx('Tap a term, then its meaning', 'Toca un término y luego su significado')}</h1>
    <p class="sr" aria-live="polite" id="gmSay">${esc(s.msg)}</p>
    <div class="gm-match"><div role="group" aria-label="${tx('Terms', 'Términos')}">${s.L.map(i => { const d = s.got.includes(i); return `<button class="gm-cell term${s.sel === i ? ' on' : ''}${d ? ' done' : ''}" data-act="gmPickTerm" data-i="${i}" aria-pressed="${s.sel === i}"${d ? ' disabled' : ''}>${esc(set[i].t)}</button>`; }).join('')}</div>
    <div role="group" aria-label="${tx('Meanings', 'Significados')}">${s.R.map(i => { const d = s.got.includes(i); return `<button class="gm-cell def${d ? ' done' : ''}" data-act="gmPickDef" data-i="${i}"${d ? ' disabled' : ''}>${esc(set[i].d)}</button>`; }).join('')}</div></div>
    ${s.msg ? `<p class="small gm-msg" aria-hidden="true">${esc(s.msg)}</p>` : ''}</div>`;
}
A.gmPickTerm = b => { const s = GM.st; s.sel = +b.dataset.i; s.msg = tx('Now pick its meaning.', 'Ahora elige su significado.'); redraw(); };
A.gmPickDef = b => { const s = GM.st, set = s.rounds[s.r], i = +b.dataset.i;
  if (s.sel === null) { s.msg = tx('Pick a term first.', 'Primero elige un término.'); redraw(); return; }
  if (i === s.sel) { s.got.push(i); s.msg = tx(`Match: ${set[i].t}.`, `Correcto: ${set[i].t}.`); s.sel = null;
    if (s.got.length === set.length) { if (s.r + 1 < s.rounds.length) { s.r++; gmMatchDeal(); s.msg = tx('Round complete. Next round.', 'Ronda completa. Siguiente ronda.'); render(); gmFocus(); return; }
      const c = bySlug(GM.slug); s.secs = Math.round((Date.now() - s.t0) / 1000) + s.misses * 5;
      gmFinish('match', s.secs, (a, b) => a < b, `Learning game: Term Match, ${c.title}, ${gmTime(s.secs)}`); render(); gmFocus(); return; } }
  else { s.misses++; s.msg = tx('Not a match. Try again.', 'No coincide. Intenta otra vez.'); }
  redraw(); };

/* ---------- Right or Not? ---------- */
function gmTfNew(c){
  const deck = shuffle(gmQs(c)).slice(0, 10).map(it => { const right = Math.random() < .5, wrongs = it.q.choices.map((_, k) => k).filter(k => k !== it.q.answer);
    return {...it, shown:right || !wrongs.length ? it.q.answer : wrongs[Math.floor(Math.random() * wrongs.length)]}; });
  GM.st = {deck, i:0, right:0, streak:0, top:0, miss:[], fb:null, done:false};
}
function gmTfView(c){
  const s = GM.st;
  if (s.done) return `<div class="band qbox gm-end"><h1 tabindex="-1">${tx('Round over', 'Fin de la ronda')}</h1><div class="score">${s.right}/${s.deck.length}</div>
    <p>${tx(`Longest streak ${s.top}.`, `Racha más larga ${s.top}.`)}${s.newBest ? ' <b>' + tx('New best!', '¡Nuevo récord!') + '</b>' : ''}</p>${gmEndRow(c)}</div>${gmMissList(s.miss)}`;
  const it = s.deck[s.i], q = it.q, f = s.fb, isRight = it.shown === q.answer;
  return `<div class="band qbox gm-play"><div class="row gm-hud" style="justify-content:space-between"><span class="small">${tx(`Round ${s.i + 1} of ${s.deck.length}`, `Ronda ${s.i + 1} de ${s.deck.length}`)} · <b>${s.right}</b> ${tx('right', 'bien')} · ${tx('streak', 'racha')} <b>${s.streak}</b></span><button class="btn sm ghost" data-act="gmMenu">${tx('Quit', 'Salir')}</button></div>
    <h1 class="qtext" tabindex="-1" data-gmfocus>${esc(q.q)}</h1>
    <div class="gm-shown"><span class="tiny muted">${tx('Answer shown', 'Respuesta mostrada')}</span><b>${esc(q.choices[it.shown])}</b></div>
    ${f ? `<div class="fb ${f.ok ? 'good' : 'bad'}" role="status"><b>${f.ok ? tx('Yes!', '¡Sí!') : tx('Not quite.', 'Casi.')}</b> ${isRight ? tx('That is the right answer.', 'Esa es la respuesta correcta.') : tx('That is not it. The right answer is', 'No es esa. La respuesta correcta es') + ' ' + esc(q.choices[q.answer]) + '.'}${q.explanation ? `<p style="margin:8px 0 12px">${esc(q.explanation)}</p>` : ''}<button class="btn" data-act="gmTfNext" id="gmNext">${s.i + 1 === s.deck.length ? tx('See results', 'Ver resultados') : tx('Next', 'Siguiente')}</button></div>`
      : `<div class="row gm-tf"><button class="btn" data-act="gmTfPick" data-v="1">${tx('Right answer', 'Es correcta')}</button><button class="btn quiet" data-act="gmTfPick" data-v="0">${tx('Not the answer', 'No es la respuesta')}</button></div>`}</div>`;
}
A.gmTfPick = b => { const s = GM.st; if (!s || s.fb || s.done) return; const it = s.deck[s.i], ok = (b.dataset.v === '1') === (it.shown === it.q.answer);
  if (ok) { s.right++; s.streak++; s.top = Math.max(s.top, s.streak); } else { s.streak = 0; s.miss.push(it); }
  s.fb = {ok}; render(); const n = $('#gmNext'); if (n) n.focus(); };
A.gmTfNext = () => { const s = GM.st; s.fb = null; s.i++;
  if (s.i >= s.deck.length) { const c = bySlug(GM.slug); gmFinish('tf', s.right, (a, b) => a > b, `Learning game: Right or Not?, ${c.title}, ${s.right}/${s.deck.length}`); }
  render(); gmFocus(); };

/* Keyboard: A to E answers Question Blitz, like the practice screens. */
document.addEventListener('keydown', e => {
  if (GM.game !== 'blitz' || !GM.st || GM.st.done || GM.st.fb || location.hash !== '#games-' + GM.slug || e.ctrlKey || e.metaKey || e.altKey || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || document.querySelector('.modal')) return;
  const n = 'abcde'.indexOf(e.key.toLowerCase()), btns = document.querySelectorAll('#main .opt'); if (n >= 0 && btns[n] && !btns[n].disabled) { e.preventDefault(); btns[n].click(); }
});

/* ---------- Links into the games from other screens ---------- */
AFTER.push(() => {
  const h = location.hash, main = $('#main'); if (!main) return;
  if (!h.startsWith('#games-')) gmStop();
  // Practice lab: a games band under the intro.
  if (h === '#practice' && !main.querySelector('.gm-link')) { const p = main.querySelector('p.muted'); if (p) p.insertAdjacentHTML('afterend', `<div class="band row gm-link" style="justify-content:space-between"><div><h2 style="margin:0">${tx('Learning games', 'Juegos de aprendizaje')}</h2><p class="muted" style="margin:4px 0 0">${tx('Question Blitz, Term Match and Right or Not?, built from your courses.', 'Pregunta relámpago, Une los términos y ¿Correcta o no?, hechos con tus cursos.')}</p></div><a class="btn" href="#games">${tx('Play a learning game', 'Jugar un juego de aprendizaje')}</a></div>`); }
  // A course's practice screen and course page: a small link to that course's games.
  let m = h.match(/^#course-(.+)$/);
  if (m && bySlug(m[1]) && !main.querySelector('.gm-link')) { const g = main.querySelector(`a[href="#glossary-${m[1]}"]`); if (g) g.insertAdjacentHTML('afterend', `<a class="btn sm quiet gm-link" href="#games-${m[1]}">${tx('Learning games', 'Juegos de aprendizaje')}</a>`); }
  // Take a break: a game-break section before the faith app section (not for under-13 accounts).
  if (h === '#break' && !main.querySelector('.gm-arena') && !(typeof isU13 === 'function' && isU13())) { const f = main.querySelector('.brk-faith'); if (f) f.insertAdjacentHTML('beforebegin', gmArena(true)); }
  // Study group challenges: warm up with a learning game first.
  if (/^#group\/[^/]+\/challenges$/.test(h) && !main.querySelector('.gm-link')) { const s = main.querySelector('.band .sech'); if (s) s.insertAdjacentHTML('afterend', `<p class="small gm-link">${tx('Warm up first:', 'Calienta primero:')} <a href="#games">${tx('play a learning game from your course', 'juega un juego de aprendizaje de tu curso')}</a>.</p>`); }
  // Back from an Arena break: a friendly welcome-back line once the break time is up.
  gmBreakCheck();
});
function gmBreakCheck(){
  const b = S.gameBreak; if (!b || !b.until || document.hidden || Date.now() < b.until) return;
  S.gameBreak = null; save(); toast(tx('Welcome back. Your game break is over. Ready for the next step?', 'Bienvenido de nuevo. Terminó tu pausa de juego. ¿Listo para el siguiente paso?'));
}
document.addEventListener('visibilitychange', () => { if (!document.hidden) gmBreakCheck(); });
if (/[?&]gametest\b/.test(location.search)) window.__gm = {GM, S:() => S, save:() => save(), bySlug, byId, setUser:u => { CL.user = u; CL.token = u ? 'test' : null; }, u13:() => typeof isU13 === 'function' && isU13()};  // used by tests/run26-games.js only
