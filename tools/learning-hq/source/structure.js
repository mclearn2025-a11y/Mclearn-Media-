/* ===================== Structure: clear screens and big icon buttons (structure.js, structure.css) =====================
   Testers said the app had too many words, too few buttons, and no clear place to go inside a course.
   This layer gives every main screen the same simple shape: one big "continue" button, then a grid of
   large icon buttons, with the longer reading one tap away.
   - Home: greeting, one Continue card, "Where to?" icon buttons, my courses, a small Today strip.
   - Course home: a short header and six buttons (Lessons, Practice, Exam or Final test, My progress, Study tools,
     About). Each button opens only that part of the course; a strip of the same buttons stays on top.
     Nothing is removed: the existing course page is drawn as before, then its parts are sorted into the six areas.
     The open area is kept in the browser history, so Back returns to the course home.
   - Lessons: a slim bar with Back to course, the lesson number and Next, instead of the long "Next step" banner.
   Built in LAST (see buildpage.py), after walkfix.js. To move a course part to another area, edit chArea() below. */

Object.assign(I, {
  play:'<path d="M7 4.5v15l12-7.5z"/>',
  list:'<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/>',
  timer:'<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5M9 2h6"/>',
  tools:'<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
  info:'<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.01"/>',
  calendar:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
  games:'<rect x="2" y="7" width="20" height="11" rx="5"/><path d="M7 11v3M5.5 12.5h3M15.5 12h.01M18 14h.01"/>',
  gift:'<rect x="3" y="9" width="18" height="12" rx="1.5"/><path d="M3 13h18M12 9v12M12 9c-2-4-6-4-6-1.5S10 9 12 9zM12 9c2-4 6-4 6-1.5S14 9 12 9z"/>',
  cards:'<rect x="6" y="3" width="14" height="18" rx="2"/><path d="M4 7v12a2 2 0 0 0 2 2h10"/>',
  bolt:'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
  shuffle:'<path d="M3 7h4c4 0 6 10 10 10h4M3 17h4c1.5 0 2.7-1.4 3.8-3.2M14 9.6C15 8 16 7 17 7h4M18 4l3 3-3 3M18 14l3 3-3 3"/>',
  retry:'<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/>',
  back:'<path d="M15 5l-7 7 7 7"/>', next:'<path d="M9 5l7 7-7 7"/>',
  compass:'<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
  chat:'<path d="M4 5h16v11H9l-5 4z"/>', pin:'<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
  map:'<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>', print:'<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M6 14h12v7H6z"/>',
  glossary:'<path d="M4 4h12a4 4 0 0 1 4 4v12H8a4 4 0 0 1-4-4z"/><path d="M8 9h8M8 13h5"/>', check:'<path d="M4 12.5 9.5 18 20 6"/>',
  pack:'<path d="M3 7l9-4 9 4-9 4z"/><path d="M3 7v10l9 4 9-4V7M12 11v10"/>', people:'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.6-3.6 3.3-6 6.5-6s5.9 2.4 6.5 6"/><circle cx="17.5" cy="9" r="2.5"/><path d="M16 14.2c2.8.3 4.8 2.6 5.3 5.8"/>',
  flag:'<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>', mic:'<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
  pen:'<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>'
});

/* ---------- Home ---------- */
const stQN = c => ((FULL[c.id] && FULL[c.id].questions) || c.questions.length).toLocaleString(esUI() ? 'es' : 'en-US');
const ST_AIM_ICON = {academic:'academic', career:'target', business:'portfolio', creative:'original', money:'finance'};
function stGo(hideStart){
  const started = courses.filter(c => prog(c.id).started && !isDone(c)).length, gift = typeof giftReady === 'function' && giftReady() && S.activity.length;
  const sched = typeof enDone === 'function' && enDone() && V.schedule;
  return [
    ['#learning', 'book', tx('My courses', 'Mis cursos'), started ? tx(`${started} in progress`, `${started} en curso`) : tx('Start one today', 'Empieza uno hoy')],
    ['#schools', 'schools', tx('Find a course', 'Buscar un curso'), tx(`${courses.length} courses`, `${courses.length} cursos`)],
    ['#practice', 'practice', tx('Practice', 'Práctica'), tx('Questions with answers', 'Preguntas con respuestas')],
    ['#studyhelp', 'chat', tx('Get help', 'Pedir ayuda'), tx('Tutor, coach, professor', 'Tutor, entrenador, profesor')],
    [V.insights ? '#insights' : '#learning', 'learning', tx('My progress', 'Mi progreso'), S.questionAttempts ? tx(`${accuracy()}% correct`, `${accuracy()}% correcto`) : tx('Charts and scores', 'Gráficas y puntajes')],
    sched ? ['#schedule', 'calendar', tx('My schedule', 'Mi horario'), tx('This week', 'Esta semana')] : V.enroll && !hideStart ? ['#enroll', 'flag', tx('Start here', 'Empieza aquí'), tx('7 short steps', '7 pasos cortos')] : null,
    ['kids/', 'family', tx('Elementary school', 'Escuela primaria'), tx('K to 5, with your own avatar', 'K a 5.º, con tu propio avatar (en inglés)')],
    V.games ? ['#games', 'games', tx('Games', 'Juegos'), tx('Learn by playing', 'Aprende jugando')] : null,
    V.reading ? ['#reading', 'reading', tx('Reading Room', 'Sala de lectura'), tx('Read or listen to a story', 'Lee o escucha una historia')] : null,
    V.rewards ? ['#rewards', 'gift', tx('Rewards', 'Premios'), gift ? tx('A gift is waiting', 'Tienes un regalo') : tx('Streaks and badges', 'Rachas e insignias')] : null
  ].filter(Boolean);
}
const stTile = ([href, icon, label, sub], cls) => `<a class="st-tile${cls ? ' ' + cls : ''}" href="${href}"><span class="st-ico" aria-hidden="true">${ico(icon)}</span><b>${esc(label)}</b>${sub ? `<small>${esc(sub)}</small>` : ''}</a>`;
function stNext(r, isNew){
  if (r) {
    const c = r.c, href = r.practice ? `#practice-${c.slug}` : `#lesson-${c.slug}-${r.i}`, started = prog(c.id).started;
    const go = r.practice ? tx('Practice', 'Practicar') : started ? tx('Continue', 'Continuar') : tx('Start', 'Empezar');
    const aim = AIMS.find(x => x[0] === S.aim);
    return `<div class="st-next next" aria-labelledby="stnh">${typeof cover === 'function' ? `<a class="st-cov" href="#course-${c.slug}" tabindex="-1" aria-hidden="true">${cover(c)}</a>` : ''}
      <div class="st-nt">${aim && !started ? `<p class="st-goal">${esc(tx('Your goal: ' + aim[1], 'Tu meta: ' + aim[1]))}</p>` : `<p class="eyebrow">${esc(started ? tx('Pick up where you left off', 'Sigue donde lo dejaste') : tx('Suggested first course', 'Primer curso sugerido'))}</p>`}
      <h2 id="stnh"><a href="#course-${c.slug}">${esc(c.title)}</a></h2><p class="st-sub">${esc(r.practice ? tx('Check yourself with practice questions', 'Ponte a prueba con preguntas') : started ? r.label : tx(`${nLessons(c)} lessons · ${stQN(c)} practice questions`, `${nLessons(c)} lecciones · ${stQN(c)} preguntas`))}</p>
      ${started ? `<div class="st-bar">${meter(cpct(c))}<span class="tiny">${cpct(c)}%</span></div>` : ''}
      <div class="row"><a class="btn st-big" href="${href}">${ico('play')}<span>${esc(go)}</span></a><a class="btn quiet" href="#course-${c.slug}">${esc(tx('Course home', 'Inicio del curso'))}</a>${aim && !started ? `<button class="btn ghost" data-act="aimClear">${esc(tx('Change goal', 'Cambiar meta'))}</button>` : ''}</div></div></div>`;
  }
  if (courses.length && courses.every(isDone)) return `<div class="st-next next"><div class="st-nt"><h2>${esc(tx('You finished every course here.', 'Terminaste todos los cursos.'))}</h2><div class="row"><a class="btn st-big" href="#practice">${ico('practice')}<span>${esc(tx('Practice', 'Practicar'))}</span></a></div></div></div>`;
  const e = S.enroll || {}, going = +e.step > 0 || e.regAt, steps = typeof EN_STEPS !== 'undefined' ? EN_STEPS.length : 7;
  const startLbl = going ? tx(`Continue: step ${(+e.step || 0) + 1} of ${steps}`, `Continuar: paso ${(+e.step || 0) + 1} de ${steps}`) : tx('Start here', 'Empieza aquí');
  return `<div class="st-next st-start next${isNew && V.enroll ? ' enfocus' : ''}"><div class="st-nt"><p class="eyebrow">${esc(isNew ? tx('New here?', '¿Eres nuevo?') : tx('Your next step', 'Tu siguiente paso'))}</p><h2>${esc(isNew ? tx('Let\'s find your first course.', 'Busquemos tu primer curso.') : tx('Choose your next course.', 'Elige tu próximo curso.'))}</h2>
    <div class="row">${V.enroll && !(typeof enDone === 'function' && enDone()) ? `<a class="btn st-big" href="#enroll">${ico('flag')}<span>${esc(startLbl)}</span></a>` : ''}<a class="btn quiet st-big2" href="#schools">${ico('schools')}<span>${esc(tx('Browse courses', 'Ver cursos'))}</span></a>${isNew && A.tour ? `<button class="btn ghost" data-act="tour">${esc(tx('Take the 1-minute tour', 'Recorrido de 1 minuto'))}</button>` : ''}</div></div></div>`;
}
function stToday(){
  const n = typeof todayCount === 'function' ? todayCount() : 0, g = typeof dailyGoal === 'function' ? dailyGoal() : 3, p = Math.min(100, Math.round(n / g * 100)), s = streak();
  return `<div class="st-today" role="group" aria-label="${esc(tx('Today', 'Hoy'))}">${typeof ring === 'function' ? ring(p, tx(`Today's goal: ${Math.min(n, g)} of ${g} activities`, `Meta de hoy: ${Math.min(n, g)} de ${g} actividades`)) : ''}
    <span><b>${Math.min(n, g)} / ${g}</b> ${esc(tx('done today', 'hechas hoy'))}</span>${s ? `<span><span class="flame" aria-hidden="true"></span> <b>${s}</b> ${esc(tx(s === 1 ? 'day in a row' : 'days in a row', s === 1 ? 'día seguido' : 'días seguidos'))}</span>` : ''}
    ${S.activity.length && V.goodbye ? `<a class="btn ghost sm" href="#goodbye">${esc(tx('Done for today', 'Listo por hoy'))}</a>` : ''}</div>`;
}
V.home = () => {
  const r = recommend(), started = courses.filter(c => prog(c.id).started && !isDone(c)), isNew = !S.completedLessons.length && !S.questionAttempts && !started.length;
  const gr = typeof greetHome === 'function' ? greetHome() : {h:S.name ? `Welcome back, ${esc(S.name)}.` : 'Welcome.', sub:''};
  const daysSince = S.lastBackup ? (Date.now() - new Date(S.lastBackup)) / 864e5 : Infinity, remind = S.activity.length >= 5 && daysSince > 14;
  const place = !isNew && typeof placeCard === 'function' && placeCard();
  return `${remind ? `<p class="note row st-note"><span><b>${esc(tx('Protect your progress.', 'Protege tu progreso.'))}</b> ${esc(tx('Make a backup in Settings.', 'Haz una copia en Ajustes.'))}</span><a class="btn sm" href="#preferences">${esc(tx('Back up now', 'Copiar ahora'))}</a></p>` : ''}
  <section class="st-home" aria-label="${esc(tx('Your dashboard', 'Tu panel'))}">
    <header class="st-hi"><div><h1 tabindex="-1" class="greet">${gr.h}</h1>${gr.sub || ''}</div>${isNew ? '' : stToday()}</header>
    ${stNext(r, isNew)}<span class="bento st-anchor" style="display:none"></span>
    ${isNew && !S.aim ? `<section class="st-sec" aria-labelledby="aimh"><h2 id="aimh" class="st-h">${esc(tx('Or pick a goal', 'O elige una meta'))}</h2>
      <div class="st-grid st-aims">${AIMS.map(([k, t]) => `<button class="st-tile aim" data-act="aim" data-k="${k}"><span class="st-ico" aria-hidden="true">${ico(ST_AIM_ICON[k] || 'target')}</span><b>${esc(t)}</b></button>`).join('')}</div></section>` : ''}
    <section class="st-sec" aria-labelledby="stgo"><h2 id="stgo" class="st-h">${esc(tx('Where to?', '¿A dónde?'))}</h2><nav class="st-grid" aria-labelledby="stgo">${stGo(!r).map(t => stTile(t)).join('')}</nav></section>
    ${wellnessLink()}
    ${started.length ? `<section class="st-sec" aria-labelledby="stmine"><div class="st-hrow"><h2 id="stmine" class="st-h">${esc(tx('My courses', 'Mis cursos'))}</h2><a class="link small" href="#learning">${esc(tx('See all', 'Ver todos'))}</a></div>
      <div class="st-mine">${started.slice(0, 4).map(c => { const n = nextLesson(c); return `<a class="st-course" href="#course-${c.slug}">${typeof ring === 'function' ? ring(cpct(c), tx(`${cpct(c)}% complete`, `${cpct(c)}% completado`)) : ''}<span><b>${esc(c.title)}</b><small>${n === null ? esc(tx('Lessons done · practice', 'Lecciones listas · practica')) : esc(tx(`Next: lesson ${n + 1} of ${nLessons(c)}`, `Sigue: lección ${n + 1} de ${nLessons(c)}`))}</small></span>${ico('next')}</a>`; }).join('')}</div></section>` : ''}
    ${place && typeof placeForm === 'function' ? `<section class="placecard st-place noprint" aria-label="${esc(tx('Your state', 'Tu estado'))}"><span class="st-ico" aria-hidden="true">${ico('pin')}</span><div><b>${esc(tx('Your state', 'Tu estado'))}</b><small>${esc(tx('For local rules, scores and aid', 'Para reglas, puntajes y ayuda locales'))}</small></div>${placeForm('pcsel', tx('Save', 'Guardar'), ` <button type="button" class="btn quiet" data-act="placeLater">${esc(tx('Not now', 'Ahora no'))}</button>`)}</section>` : ''}
  </section>`;
};

/* ---------- Course home: six big buttons, one area at a time ---------- */
const CH = {hash:'', sec:'home'};
const CH_SHORT = {exam:['Exam', 'Examen'], progress:['Progress', 'Progreso'], tools:['Tools', 'Herramientas']};
/* Long reference parts fold shut under their own heading, one tap to open. */
function chFold(el, open){
  if (!el || el.closest('details.ch-fold')) return;
  const h = el.querySelector('h2, h3'), d = document.createElement('details'); d.className = 'ch-fold'; if (open) d.open = true;
  d.innerHTML = `<summary>${h ? esc(h.textContent) : esc(tx('More', 'Más'))}</summary>`; el.replaceWith(d); d.appendChild(el); if (h && h.tagName === 'H2') h.classList.add('sr');
}
/* Start buttons for timed exams and final tests become big tiles at the top of the Exam area. */
function chExamTop(c, pane){
  const btns = [...pane.querySelectorAll('button[data-act=startExam], section:not(#written) button[data-act=startSet][data-n]')]; if (!btns.length) return;
  const sec = document.createElement('section'); sec.className = 'sec ch-examtop';
  sec.innerHTML = `<h2>${esc(EXAMS[c.id] ? tx('Practice exam', 'Examen de práctica') : tx('Final test', 'Examen final'))}</h2><div class="st-grid"></div>`;
  const grid = sec.querySelector('.st-grid'), par = (t => { const m = t.match(/\(([^)]*)\)/); return m ? m[1] : ''; });
  btns.forEach(b => { const t = b.textContent, half = !!b.dataset.half, fin = b.dataset.act === 'startSet';
    const label = fin ? tx('Start the final test', 'Empezar el examen final') : half ? tx('Half-length exam', 'Examen de media longitud') : tx('Full-length exam', 'Examen completo');
    const sub = fin ? tx(`${b.dataset.n} questions, mixed review`, `${b.dataset.n} preguntas, repaso mixto`) : par(t) || '';
    b.className = 'st-tile' + (half ? '' : ' ch-primary'); b.innerHTML = `<span class="st-ico" aria-hidden="true">${ico(fin ? 'check' : 'timer')}</span><b>${esc(label)}</b>${sub ? `<small>${esc(sub)}</small>` : ''}`; grid.appendChild(b); });
  pane.querySelector('.ch-ph').after(sec);
  const exam = pane.querySelector('#exam');
  if (exam) { const h3 = [...exam.querySelectorAll(':scope > h3')].find(h => /Timed practice exam/i.test(h.textContent)); if (h3) { const p = h3.nextElementSibling; if (p && p.tagName === 'P') sec.appendChild(Object.assign(p, {className:'small muted ch-examnote'})); h3.remove(); }
    exam.querySelectorAll(':scope > .row').forEach(r => { if (!r.children.length) r.remove(); });
    /* The learner's own state passing score stays in view, next to the start buttons. */
    const pass = [...exam.querySelectorAll(':scope > .band')].find(x => /passing score/i.test((x.querySelector('h3') || {}).textContent || '')); if (pass) { pass.classList.add('sec', 'ch-pass'); sec.after(pass); }
    const h2 = exam.querySelector(':scope > h2'); if (h2) h2.textContent = tx('About the real test', 'Sobre el examen real');
    chFold(exam, false); }
  pane.querySelectorAll('section').forEach(x => { if (x !== sec && !x.querySelector('button, a, input, select, textarea, details') && /Final practice test/i.test(x.textContent) && x.querySelectorAll('p').length <= 1) { const p = x.querySelector('p'); if (p) sec.appendChild(Object.assign(p, {className:'small muted ch-examnote'})); x.remove(); } });
}
function chAreas(c){
  const ex = !!EXAMS[c.id], miss = missedIn(c).length, done = prog(c.id).completed.length;
  return [
    ['lessons', 'list', tx('Lessons', 'Lecciones'), tx(`${done} of ${nLessons(c)} done`, `${done} de ${nLessons(c)} listas`)],
    ['practice', 'practice', tx('Practice', 'Práctica'), miss ? tx(`${miss} to retry`, `${miss} por repasar`) : tx(`${stQN(c)} questions`, `${stQN(c)} preguntas`)],
    ex ? ['exam', 'timer', tx('Practice exam', 'Examen de práctica'), tx('Timed, like the real test', 'Cronometrado, como el real')]
      : c.finalTest ? ['exam', 'check', tx('Final test', 'Examen final'), tx(`${c.finalTest.count} questions`, `${c.finalTest.count} preguntas`)] : null,
    ['progress', 'learning', tx('My progress', 'Mi progreso'), `${cpct(c)}%`],
    ['tools', 'tools', tx('Study tools', 'Herramientas'), tx('Flashcards, tutor, guides', 'Tarjetas, tutor, guías')],
    ['about', 'info', tx('About', 'Acerca de'), tx('Who it\'s for, sources', 'Para quién, fuentes')]
  ].filter(Boolean);
}
/* Which area a part of the old course page belongs to. Unknown parts go to About, so nothing is ever lost. */
function chArea(el){
  const inner = el.matches('details.wf-fold') ? (el.querySelector('.wf-in') || el) : el;
  const id = inner.id || '', cl = inner.classList;
  if (el.matches('.nextstep')) return 'drop';
  if (el.querySelector('.crumblink') || el.matches('.wf-series') || el.matches('.chead')) return 'top';
  if (id === 'lessons' || id === 'examples') return 'lessons';
  if (id === 'exam' || id === 'written' || inner.querySelector('[data-act=startSet][data-n]') && /practice test/i.test(inner.textContent.slice(0, 120))) return 'exam';
  if (el.matches('.bh-place,.bh-tl')) return 'home';
  if (id === 'plan') return 'progress';
  if (cl.contains('tools') || id === 'projects') return 'tools';
  if (el.matches('p.note.small') && !inner.querySelector('h2')) return 'home';
  return 'about';
}
/* Small icon for a study tool link, from where it goes. */
const CH_TOOLICO = {roadmap:'map', professor:'mic', cards:'cards', diagnostic:'compass', coach:'calendar', guide:'book', mastery:'check', glossary:'glossary', games:'games', printset:'print', pack:'pack', kit:'people', tutor:'chat', report:'learning', voicequiz:'mic', certificate:'original'};
function chTile(el, iconKey){
  const b = el.querySelector('b'), s = el.querySelector('span:not(.st-ico)');
  const label = b ? b.textContent : el.textContent.trim(), sub = s && b ? s.textContent : '';
  el.className = 'st-tile ch-tool' + (el.classList.contains('gm-link') ? ' gm-link' : '');
  el.innerHTML = `<span class="st-ico" aria-hidden="true">${ico(iconKey)}</span><b>${esc(label)}</b>${sub ? `<small>${esc(sub)}</small>` : ''}`;
  return el;
}
function chBuild(){
  const m = location.hash.match(/^#course-(.+)$/), c = m && bySlug(decodeURIComponent(m[1])), main = $('#main');
  if (!c || !main || !main.querySelector('.chead') || main.querySelector('.ch')) return;
  if (CH.hash !== location.hash) { CH.hash = location.hash; CH.sec = (history.state && history.state.chsec) || CH.want || 'home'; }
  CH.want = null;
  const areas = chAreas(c), keys = ['home', ...areas.map(a => a[0])];
  if (!keys.includes(CH.sec)) CH.sec = 'home';
  const panes = {}; keys.forEach(k => { const d = document.createElement('div'); d.className = 'ch-pane'; d.dataset.sec = k; d.id = 'chp-' + k; panes[k] = d; });
  const top = [];
  [...main.children].forEach(el => {
    const a = chArea(el);
    if (a === 'drop') return el.remove();
    if (a === 'top') return top.push(el);
    if (el.matches('details.wf-fold')) { const inner = el.querySelector('.wf-in'); if (inner) { el.replaceWith(inner); el = inner; } }
    (panes[a] || panes.about).appendChild(el);
  });
  const head = main.querySelector('.chead'), hd = head.querySelector(':scope > div:not(.cover)'), facts = head.querySelector('dl.facts');
  /* About gets the long description, who it's for and the objectives from the header. */
  const aboutTop = document.createElement('section'); aboutTop.className = 'sec band ch-who';
  aboutTop.innerHTML = `<h2>${esc(tx('What this course is', 'Qué es este curso'))}</h2>`;
  if (hd) [...hd.children].forEach(x => { if (x.matches('.wf-for, p, details.wf-obj')) aboutTop.appendChild(x); else if (x.matches('.row')) x.remove(); });
  const obj = aboutTop.querySelector('details.wf-obj'); if (obj) obj.open = true;
  panes.about.prepend(aboutTop);
  /* Progress: the facts list and, for exam courses, the readiness part of the exam section. */
  const prog0 = document.createElement('section'); prog0.className = 'sec band ch-progress';
  prog0.innerHTML = `<h2>${esc(tx('My progress', 'Mi progreso'))}</h2>`;
  if (facts) prog0.appendChild(facts);
  panes.progress.prepend(prog0);
  const exam = panes.exam && panes.exam.querySelector('#exam');
  if (exam) { const est = exam.querySelector('.rp-est'), h3 = est && est.previousElementSibling && est.previousElementSibling.tagName === 'H3' ? est.previousElementSibling : [...exam.querySelectorAll(':scope > h3')].find(h => /readiness/i.test(h.textContent));
    if (h3) { const rd = document.createElement('section'); rd.className = 'sec band ch-ready'; let x = h3; const move = []; while (x) { move.push(x); x = x.nextElementSibling; }
      move.forEach(n => rd.appendChild(n)); const h = rd.querySelector('h3'); if (h) { const h2 = document.createElement('h2'); h2.innerHTML = h.innerHTML; h.replaceWith(h2); }
      prog0.after(rd); } }
  if (V.roadmap || CV.roadmap) prog0.insertAdjacentHTML('beforeend', `<div class="row ch-plinks">${CV.roadmap && EXAMS[c.id] ? `<a class="btn quiet" href="#roadmap-${c.slug}">${ico('map')}<span>${esc(tx('My study roadmap', 'Mi ruta de estudio'))}</span></a>` : ''}${CV.report && EXAMS[c.id] ? `<a class="btn quiet" href="#report-${c.slug}">${ico('learning')}<span>${esc(tx('Readiness report', 'Informe de preparación'))}</span></a>` : ''}${CV.mastery ? `<a class="btn quiet" href="#mastery-${c.slug}">${ico('check')}<span>${esc(tx('Unit mastery checks', 'Dominio por unidad'))}</span></a>` : ''}</div>`);
  /* Practice: big buttons first, then the category and unit drills moved from Study tools. */
  const tools = panes.tools.querySelector('section.tools'), miss = missedIn(c).length;
  const pbtn = (act, icon, label, sub, extra) => `<button class="st-tile" data-act="${act}" data-c="${c.slug}" data-k="${c.slug}"${extra || ''}><span class="st-ico" aria-hidden="true">${ico(icon)}</span><b>${esc(label)}</b>${sub ? `<small>${esc(sub)}</small>` : ''}</button>`;
  const plink = (href, icon, label, sub, cls) => stTile([href, icon, label, sub], cls);
  const pr = document.createElement('section'); pr.className = 'sec ch-practice';
  pr.innerHTML = `<h2>${esc(tx('Practice', 'Práctica'))}</h2><div class="st-grid">
    ${pbtn('startSet', 'bolt', tx('Quick 5', '5 rápidas'), tx('Five questions, about 3 minutes', 'Cinco preguntas, unos 3 minutos'), ' data-n="5"')}
    ${pbtn('startSet', 'practice', tx(`All ${stQN(c)}`, `Las ${stQN(c)}`), tx('Every question, at your pace', 'Todas, a tu ritmo'))}
    ${miss ? pbtn('practiceMissed', 'retry', tx(`Retry ${miss} missed`, `Repasar ${miss} falladas`), tx('Only the ones you got wrong', 'Solo las que fallaste')) : ''}
    ${A.practiceMix && typeof catGroups === 'function' && catGroups(c).filter(g => g.idx.length).length > 1 ? pbtn('practiceMix', 'shuffle', tx('Mixed 20', 'Mezcla de 20'), tx('Every topic, mixed', 'Todos los temas, mezclados')) : ''}
    ${CV.cards ? plink(`#cards-${c.slug}`, 'cards', tx('Flashcards', 'Tarjetas'), tx('Key terms, spaced review', 'Términos clave')) : ''}
    ${CV.games ? plink(`#games-${c.slug}`, 'games', tx('Games', 'Juegos'), tx('Learn by playing', 'Aprende jugando'), 'gm-link') : ''}
    ${CV.diagnostic && EXAMS[c.id] ? plink(`#diagnostic-${c.slug}`, 'compass', tx('Diagnostic', 'Diagnóstico'), tx('Find where to start', 'Dónde empezar')) : ''}</div>`;
  panes.practice.prepend(pr);
  if (tools) {
    /* Drills by category and by unit move to Practice, with their headings. */
    [...tools.querySelectorAll(':scope > h3')].forEach(h => { const nx = [], t = h.textContent;
      if (!/Practice one category|Unit quizzes/i.test(t)) return; let x = h.nextElementSibling; while (x && x.tagName !== 'H3') { nx.push(x); x = x.nextElementSibling; }
      const box = document.createElement('section'); box.className = 'sec band ch-drill'; const h2 = document.createElement('h3'); h2.textContent = t; box.appendChild(h2); nx.forEach(n => box.appendChild(n)); h.remove(); pr.after(box); });
    /* What is left becomes one grid of icon buttons. */
    const grid = document.createElement('div'); grid.className = 'st-grid ch-tools';
    tools.querySelectorAll('.capgrid a.cap, .row a.btn').forEach(a => { const k = ((a.getAttribute('href') || '').match(/^#([a-z]+)/) || [])[1] || '';
      if (['cards', 'games', 'diagnostic'].includes(k)) return a.remove(); grid.appendChild(chTile(a, CH_TOOLICO[k] || 'tools')); });
    tools.querySelectorAll('[data-act=practiceMix]').forEach(b => b.remove());
    [...tools.children].forEach(x => { if (x.matches('h2.sr')) return; if (x.matches('.capgrid, .row, h3') && !x.querySelector('a,button')) x.remove(); else if (x.matches('h3') ) x.remove(); });
    tools.querySelectorAll('.capgrid, .row').forEach(x => { if (!x.children.length) x.remove(); });
    tools.querySelector('h2.sr') ? tools.querySelector('h2.sr').after(grid) : tools.prepend(grid);
    const h2 = tools.querySelector('h2.sr'); if (h2) h2.classList.remove('sr');
  }
  /* The hub: header with one Continue button, then the six buttons. */
  const n = nextLesson(c), p = prog(c.id), pc = cpct(c);
  const cont = n === null ? `<button class="btn st-big" data-act="chGo" data-s="practice">${ico('practice')}<span>${esc(tx('Practice', 'Practicar'))}</span></button>`
    : `<a class="btn st-big" href="#lesson-${c.slug}-${n}">${ico('play')}<span>${esc(p.started ? tx(`Continue: lesson ${n + 1}`, `Continuar: lección ${n + 1}`) : tx('Start lesson 1', 'Empezar lección 1'))}</span></a>`;
  const nextT = n === null ? '' : `<p class="ch-nl small">${esc(lessonTitle(c, n))}</p>`;
  const tags = hd ? [...hd.querySelectorAll(':scope > .schoollink, :scope > .tag.warn')].map(x => x.outerHTML).join('') : '';
  const h1 = head.querySelector('h1'), coverEl = head.querySelector('.cover');
  const wrap = document.createElement('div'); wrap.className = 'ch'; wrap.dataset.sec = CH.sec;
  wrap.innerHTML = `<header class="ch-head">${coverEl ? coverEl.outerHTML : ''}<div class="ch-ht"><div class="ch-tags">${tags}</div><div class="ch-h1"></div>
      <p class="ch-line">${esc(c.tagline || '')}</p>
      <div class="ch-prog">${typeof ring === 'function' ? ring(pc, tx(`Course progress ${pc}%`, `Progreso del curso ${pc}%`)) : meter(pc)}<span><b>${p.completed.length} / ${nLessons(c)}</b> ${esc(tx('lessons done', 'lecciones listas'))}</span></div>
      <div class="ch-cont">${cont}${nextT}</div></div></header>
    <nav class="ch-tabs noprint" aria-label="${esc(tx('Course areas', 'Partes del curso'))}"><button class="ch-tab" data-act="chGo" data-s="home">${ico('home')}<span>${esc(tx('Overview', 'Resumen'))}</span></button>${areas.map(([k, i, t]) => `<button class="ch-tab" data-act="chGo" data-s="${k}">${ico(i)}<span>${esc(CH_SHORT[k] ? tx(CH_SHORT[k][0], CH_SHORT[k][1]) : t)}</span></button>`).join('')}</nav>`;
  if (h1) wrap.querySelector('.ch-h1').replaceWith(h1);
  const hub = document.createElement('section'); hub.className = 'ch-hub'; hub.setAttribute('aria-label', tx('Course areas', 'Partes del curso'));
  hub.innerHTML = `<div class="st-grid ch-grid">${areas.map(([k, i, t, s]) => `<button class="st-tile ch-${k}" data-act="chGo" data-s="${k}"><span class="st-ico" aria-hidden="true">${ico(i)}</span><b>${esc(t)}</b><small>${esc(s)}</small></button>`).join('')}</div>`;
  panes.home.prepend(hub);
  top.filter(x => x.matches('.wf-series')).forEach(x => hub.after(x));
  top.filter(x => !x.matches('.chead, .wf-series')).forEach(x => main.appendChild(x));
  head.remove();
  main.appendChild(wrap);
  /* Help lines and the preview note of the wellness courses stay in plain sight, above every course area. */
  [main, ...Object.values(panes)].flatMap(d => [...d.querySelectorAll('.wc-help, .wc-prev')]).filter((x, i, all) => all.indexOf(x) === i).forEach(x => wrap.querySelector('.ch-head').after(x));
  keys.forEach(k => { const t = areas.find(a => a[0] === k), d = panes[k];
    if (k !== 'home') d.insertAdjacentHTML('afterbegin', `<h2 class="sr ch-ph" tabindex="-1">${esc(t ? t[2] : '')}</h2>`);
    if (k === 'exam' && !d.querySelector('section, .band')) d.insertAdjacentHTML('beforeend', `<p class="muted">${esc(tx('No test for this course yet.', 'Aún no hay examen.'))}</p>`);
    wrap.appendChild(d); });
  chExamTop(c, panes.exam || document.createElement('div'));
  panes.about.querySelectorAll(':scope > .verify-stamp, :scope > #syllabus, :scope > section.sec.band:not(.ch-who):not(#intro)').forEach(x => chFold(x, false));
  const plan = panes.progress.querySelector('#plan'); if (plan) chFold(plan, false);
  chShow(CH.sec, false);
}
function chShow(sec, focus){
  const wrap = $('#main .ch'); if (!wrap) return;
  CH.sec = sec; wrap.dataset.sec = sec;
  wrap.querySelectorAll('.ch-pane').forEach(p => { p.hidden = p.dataset.sec !== sec; });
  wrap.querySelectorAll('.ch-tab').forEach(b => b.dataset.s === sec ? b.setAttribute('aria-current', 'true') : b.removeAttribute('aria-current'));
  const tabs = wrap.querySelector('.ch-tabs'), cur = tabs && tabs.querySelector('[aria-current]');
  if (cur && tabs.scrollWidth > tabs.clientWidth) tabs.scrollLeft = Math.max(0, cur.offsetLeft - (tabs.clientWidth - cur.offsetWidth) / 2);
  if (focus) { const t = sec === 'home' ? wrap.querySelector('h1') : wrap.querySelector(`#chp-${sec} .ch-ph`);
    window.scrollTo({top:0, behavior:matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'});
    if (t) t.focus({preventScroll:true}); }
}
A.chGo = b => { const s = b.dataset.s; if (!$('#main .ch') || s === CH.sec) return chShow(s, true);
  history.pushState({chsec:s}, '', location.href); chShow(s, true); };
/* Open a course straight to one of its areas (used by the lesson bar). */
A.chOpen = b => { CH.want = b.dataset.s || 'home'; const h = '#course-' + b.dataset.c; if (location.hash === h) { CH.hash = ''; redraw(); } else location.hash = h; };
addEventListener('popstate', e => { if (!$('#main .ch') || CH.hash !== location.hash) return; chShow((e.state && e.state.chsec) || 'home', true); });
/* "Jump to" buttons (outline, exam, projects, quick check...) first open the area that holds their target. */
const _jumpST = A.jump;
A.jump = b => { const el = document.getElementById(b.dataset.id), pane = el && el.closest('.ch-pane');
  if (pane && pane.hidden) { history.pushState({chsec:pane.dataset.sec}, '', location.href); chShow(pane.dataset.sec, false); }
  _jumpST(b); };

/* ---------- Lessons: a slim bar instead of the long banner ---------- */
function lsBar(){
  const m = location.hash.match(/^#lesson-(.+)-(\d+)$/), c = m && bySlug(decodeURIComponent(m[1])), main = $('#main');
  if (!c || !main || main.querySelector('.ls-bar')) return;
  const i = +m[2], n = c.lessons.length, ns = main.querySelector(':scope > .nextstep'); if (ns) ns.remove();
  const crumb = [...main.querySelectorAll(':scope > p.small, article > p.small')].find(p => p.querySelector(`a[href="#course-${c.slug}"]`));
  const bar = `<nav class="ls-bar noprint" aria-label="${esc(tx('Lesson navigation', 'Navegación de la lección'))}">
    <button class="btn quiet sm" data-act="chOpen" data-c="${c.slug}" data-s="home">${ico('back')}<span>${esc(tx('Course home', 'Inicio del curso'))}</span></button>
    <span class="ls-n"><b>${esc(tx(`Lesson ${i + 1} of ${n}`, `Lección ${i + 1} de ${n}`))}</b>${meter(pct(prog(c.id).completed.length, n))}</span>
    <button class="btn quiet sm" data-act="chOpen" data-c="${c.slug}" data-s="lessons">${ico('list')}<span>${esc(tx('All lessons', 'Lecciones'))}</span></button>
    ${i + 1 < n ? `<a class="btn sm" href="#lesson-${c.slug}-${i + 1}"><span>${esc(tx('Next', 'Siguiente'))}</span>${ico('next')}</a>` : `<button class="btn sm" data-act="chOpen" data-c="${c.slug}" data-s="exam"><span>${esc(tx('Final test', 'Examen final'))}</span>${ico('next')}</button>`}</nav>`;
  main.insertAdjacentHTML('afterbegin', bar);
  if (crumb) crumb.classList.add('ls-crumb');
}

AFTER.push(() => { try { chBuild(); lsBar(); } catch (e) { if (window.console) console.error('structure', e); } });
