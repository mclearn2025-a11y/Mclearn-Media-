/* ===================== Greetings (greet.js) =====================
   A warm hello when the app opens and a friendly goodbye when a learner finishes.
   - Home headline: time of day, day of the week or a holiday, with the learner's name when known.
   - One short line under it: a nod to the streak, a welcome back after time away, or a rotating study line.
   - A small greeting toast if the app opens on another screen, or after the tab has been away 2+ hours.
   - #goodbye ("Done for today"): what the learner did today, their streak, the next step, and a see-you line.
     Signing out of an account opens it too. (Browsers cannot show a message when a tab is simply closed.)
   The greeting is picked once per visit, so it does not change while the learner moves around the app.
   All text is written here in English and Spanish (pairs below); edit or add lines freely. Loaded after rewards.js. */
NAV.push(['goodbye', 'Done for today']);
I.goodbye = I.moon;
const GL = (en, es) => uiLang() === 'es' ? es : en;
const gName = () => S.name || (typeof CL !== 'undefined' && CL.user && CL.user.name) || '';
const DAYS_EN = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'], DAYS_ES = ['domingo','lunes','martes','miércoles','jueves','viernes','sábado'];

/* Holidays and observances, by date. Add or remove freely: [test(date), English name, Spanish name]. */
const nthDow = (d, month, dow, n) => d.getMonth() === month && d.getDay() === dow && Math.ceil(d.getDate() / 7) === n;
const lastDow = (d, month, dow) => d.getMonth() === month && d.getDay() === dow && d.getDate() + 7 > new Date(d.getFullYear(), month + 1, 0).getDate();
const md = (d, m, day) => d.getMonth() === m - 1 && d.getDate() === day;
const HOLIDAYS = [
  [d => md(d, 1, 1), 'Happy New Year', '¡Feliz Año Nuevo'], [d => nthDow(d, 0, 1, 3), 'Happy Martin Luther King Jr. Day', '¡Feliz Día de Martin Luther King Jr.'],
  [d => md(d, 6, 19), 'Happy Juneteenth', '¡Feliz Juneteenth'], [d => md(d, 7, 4), 'Happy Fourth of July', '¡Feliz Cuatro de Julio'],
  [d => nthDow(d, 8, 1, 1), 'Happy Labor Day', '¡Feliz Día del Trabajo'], [d => nthDow(d, 10, 4, 4), 'Happy Thanksgiving', '¡Feliz Día de Acción de Gracias'],
  [d => md(d, 12, 24) || md(d, 12, 25), 'Happy holidays', '¡Felices fiestas'], [d => md(d, 12, 31), "Happy New Year's Eve", '¡Feliz víspera de Año Nuevo']
];
/* Returns the phrase (such as "Happy Thanksgiving") or ''. Spanish phrases open with ¡ and close with ! after the name. */
const holiday = (d = new Date()) => { const h = HOLIDAYS.find(x => x[0](d)); return h ? GL(h[1], h[2]) : ''; };
const gEnd = s => s + (/^¡/.test(s) ? '!' : '.');

/* Rotating lines under the headline (one is chosen per visit). */
const GREET_LINES = [
  ["Let's learn something today.", 'Aprendamos algo hoy.'], ['Ready when you are. Your next step is below.', 'Cuando quieras. Tu siguiente paso está abajo.'],
  ['Small steps every day add up.', 'Los pasos pequeños de cada día suman.'], ["Let's make today count.", 'Hagamos que hoy cuente.'],
  ['How are you doing today? A short lesson is a great place to start.', '¿Cómo estás hoy? Una lección corta es un buen comienzo.'],
  ['Good to have you here. Pick up where you left off.', 'Qué bueno tenerte aquí. Continúa donde lo dejaste.']
];
const DAY_LINES = {1:['A new week is a fresh start.', 'Una semana nueva es un nuevo comienzo.'], 5:['Finish the week strong.', 'Termina la semana con fuerza.'],
  6:['A little weekend study goes a long way.', 'Un poco de estudio el fin de semana rinde mucho.'], 0:['A little weekend study goes a long way.', 'Un poco de estudio el fin de semana rinde mucho.']};

/* Today's numbers: a snapshot is taken at the first visit of each day, and today's work is the difference. */
const gPts = () => typeof points === 'function' ? points() : 0;
const gSnap = () => ({day:localDay(), q:S.questionAttempts, c:S.correctAnswers, min:totalMin(), sets:S.practiceHistory.length, pts:gPts()});
if (!S.daySnap || S.daySnap.day !== localDay()) { S.daySnap = gSnap(); save(); }
function todayDone(){
  const n = gSnap(), s = S.daySnap && S.daySnap.day === n.day ? S.daySnap : n, day = localDay();
  return {lessons:Object.values(S.lessonDates || {}).filter(t => t && localDay(t) === day).length, q:Math.max(0, n.q - s.q), c:Math.max(0, n.c - s.c),
    min:Math.max(0, n.min - s.min), sets:Math.max(0, n.sets - s.sets), pts:Math.max(0, n.pts - s.pts), acts:S.activity.filter(a => localDay(a.date) === day)};
}
const studiedToday = () => S.activity.some(a => localDay(a.date) === localDay());

/* The greeting for this visit. */
const GR = {away:typeof RW_AWAY === 'number' ? RW_AWAY : 0, pick:Math.floor(Math.random() * 1e6), at:Date.now()};
const gComma = (s, n) => n ? `${s}, ${esc(n)}` : s;
function greetHead(){
  const d = new Date(), h = d.getHours(), n = gName(), hol = holiday(d), k = GR.pick % 4;
  if (!S.activity.length && !n) return GL('Welcome to your learning headquarters.', 'Te damos la bienvenida a tu centro de aprendizaje.');
  if (hol) return gEnd(gComma(hol, n));
  if (GR.away >= 3 && k < 2) return gComma(GL('Welcome back', 'Qué bueno verte de nuevo'), n) + '.';
  if (k === 1) return gEnd(gComma(GL(`Happy ${DAYS_EN[d.getDay()]}`, `¡Feliz ${DAYS_ES[d.getDay()]}`), n));
  if (k === 2 && n) return GL(`Hi ${esc(n)}, how are you doing today?`, `Hola, ${esc(n)}. ¿Cómo estás hoy?`);
  if (h >= 5 && h < 12) return gComma(GL('Good morning', 'Buenos días'), n) + '.';
  if (h >= 12 && h < 17) return gComma(GL('Good afternoon', 'Buenas tardes'), n) + '.';
  if (h >= 17 && h < 22) return gComma(GL('Good evening', 'Buenas noches'), n) + '.';
  return gComma(GL('Hello', 'Hola'), n) + '.';
}
function greetLine(){
  const d = new Date(), h = d.getHours(), st = streak(), today = studiedToday();
  if (!S.activity.length) return '';
  if (S.doneDay === localDay()) return GL('Back again today? That is real dedication.', '¿De vuelta hoy? Eso es dedicación de verdad.');
  if (GR.away >= 3) return GL(`It has been ${GR.away} days. It is good to see you again. Let's pick up where you left off.`, `Han pasado ${GR.away} días. Qué bueno verte de nuevo. Sigamos donde lo dejaste.`);
  if (st >= 2 && today) return GL(`You have already studied today. Your streak is ${st} days.`, `Ya estudiaste hoy. Tu racha es de ${st} días.`);
  if (st >= 2) return GL(`You are on a ${st}-day streak. One lesson today keeps it going.`, `Llevas una racha de ${st} días. Una lección hoy la mantiene.`);
  if (h >= 22 || h < 5) return GL('Studying late? A short session counts. Get some rest afterward.', '¿Estudiando tarde? Una sesión corta cuenta. Descansa después.');
  const dl = DAY_LINES[d.getDay()], pool = dl ? [...GREET_LINES, dl, dl] : GREET_LINES, l = pool[GR.pick % pool.length];
  return GL(l[0], l[1]);
}
/* Used by V.home in app.js. Returns HTML (the name is escaped). */
function greetHome(){
  const line = greetLine();
  return {h:greetHead(), sub:line ? `<p class="greet-sub">${line}</p>` : ''};
}

/* A short greeting toast when the app opens on another screen, or after the tab was away 2+ hours. */
const greetToast = () => { const l = greetLine(); toast(greetHead().replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'") + (l ? ' ' + l : '')); };
setTimeout(() => { const h = location.hash.slice(1); if (h && h !== 'home' && h !== 'goodbye' && S.activity.length && (!S.greetAt || Date.now() - S.greetAt > 3 * 36e5)) greetToast(); S.greetAt = Date.now(); save(); }, 700);
let gHidden = 0;
document.addEventListener('visibilitychange', () => {
  if (document.hidden) { gHidden = Date.now(); return; }
  if (gHidden && Date.now() - gHidden > 2 * 36e5) { GR.pick = Math.floor(Math.random() * 1e6); GR.away = 0; if (/^#?(home)?$/.test(location.hash)) redraw(); else greetToast(); S.greetAt = Date.now(); save(); }
  gHidden = 0;
});

/* ---------- Done for today (#goodbye) ---------- */
let GB_OUT = false;   // set by sign-out in cloud.js
function byeHead(){
  const d = new Date(), h = d.getHours(), n = gName(), hol = holiday(d), dow = d.getDay();
  if (hol) return gEnd(gComma(hol, n)) + GL(' See you soon.', ' Nos vemos pronto.');
  if (dow === 5 && h >= 12) return gComma(GL('Have a great weekend', 'Que tengas un buen fin de semana'), n) + '.';
  if (dow === 6) return gComma(GL('Enjoy the rest of your weekend', 'Disfruta el resto del fin de semana'), n) + '.';
  if (h >= 17 || h < 5) return gComma(GL('See you tomorrow', 'Nos vemos mañana'), n) + '.';
  return gComma(GL('See you later', 'Hasta luego'), n) + '.';
}
V.goodbye = () => {
  const t = todayDone(), st = streak(), r = recommend(), did = t.lessons || t.q || t.min || t.acts.length;
  if (S.doneDay !== localDay()) { S.doneDay = localDay(); save(); }
  if (typeof signedIn === 'function' && signedIn() && CL.dirty && typeof syncNow === 'function') syncNow(false).catch(() => {});
  const stat = (label, v, sm) => `<div class="stat"><span>${label}</span><b>${v}</b>${sm ? `<small>${sm}</small>` : ''}</div>`;
  const streakLine = !did && st ? GL(`Your ${st}-day streak is still going. One short lesson or practice set before midnight keeps it alive, or start fresh tomorrow.`, `Tu racha de ${st} días sigue en pie. Una lección corta o una práctica antes de la medianoche la mantiene, o empieza de nuevo mañana.`)
    : st ? GL(`Your streak: ${st} day${st === 1 ? '' : 's'}. Come back tomorrow to make it ${st + 1}.`, `Tu racha: ${st} ${st === 1 ? 'día' : 'días'}. Vuelve mañana para llegar a ${st + 1}.`) : '';
  const next = r ? `<p><b>${GL('Next time', 'La próxima vez')}:</b> <span lang="en">${esc(r.label)}</span></p>` : '';
  return `<section class="hero greet bye"><div>
    <h1 tabindex="-1">${byeHead()}</h1>
    ${GB_OUT ? `<p class="note small">${GL('You are signed out. Your progress stays saved on this device.', 'Cerraste sesión. Tu progreso sigue guardado en este dispositivo.')}</p>` : ''}
    <p class="greet-sub">${did ? GL('Great work today. Here is what you did.', 'Buen trabajo hoy. Esto es lo que hiciste.') : GL('Thanks for stopping by. Even a few minutes keeps your learning moving.', 'Gracias por pasar. Incluso unos minutos mantienen tu aprendizaje en marcha.')}</p>
    ${streakLine ? `<p>${streakLine}</p>` : ''}${next}
    <div class="row"><a class="btn" href="#home">${GL('Back to Home', 'Volver al inicio')}</a>${!did && r ? `<a class="btn quiet" href="${r.practice ? '#practice-' + r.c.slug : '#lesson-' + r.c.slug + '-' + r.i}">${GL('One quick lesson', 'Una lección rápida')}</a>` : ''}${typeof signedIn === 'function' && signedIn() ? `<button class="btn ghost" data-act="signOut">${GL('Sign out', 'Cerrar sesión')}</button>` : ''}</div>
  </div>${HQ}</section>
  ${did ? `<div class="stats">${stat(GL('Lessons finished today', 'Lecciones terminadas hoy'), t.lessons)}${stat(GL('Questions answered', 'Preguntas respondidas'), t.q, t.q ? GL(`${pct(t.c, t.q)}% correct`, `${pct(t.c, t.q)}% correctas`) : '')}${stat(GL('Study time today', 'Tiempo de estudio hoy'), fmtMin(t.min))}${typeof points === 'function' ? stat(GL('Points earned', 'Puntos ganados'), t.pts) : ''}</div>
  ${t.acts.length ? `<section class="band"><h2>${GL("Today's activity", 'Actividad de hoy')}</h2><ul class="list small">${t.acts.slice(0, 6).map(a => `<li lang="en">${esc(a.message)}</li>`).join('')}</ul></section>` : ''}` : ''}
  <p class="muted small">${GL('Your progress is saved on this device. You can simply close the app or tab whenever you are ready.', 'Tu progreso está guardado en este dispositivo. Puedes cerrar la app o la pestaña cuando quieras.')}</p>`;
};
