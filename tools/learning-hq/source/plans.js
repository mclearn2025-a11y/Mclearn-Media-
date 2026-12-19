/* ===================== Plans and the free trial (plans.js, plans.css) =====================
   A "reverse trial": every learner gets 14 days of All-Access free, with no card and no sign-up. Then they drop to
   the Free plan. Lessons, practice, notes, scores and progress are NEVER locked. Only the All-Access extras listed in
   PLANS.extras can lock, and only when PLANS.locks is true.
   - #plans: the learner's plan, days left, the plan cards, what stays free, what All-Access adds, and short answers.
   - Reminders: a banner on day 10 and day 13 of the trial (PLANS.remindOn), and once when it ends.
   - Home and My account show a small "All-Access trial: N days left" line.

   EDIT EVERYTHING HERE, then rebuild. Nothing else needs to change.
   - PLANS.locks: false = free launch: when the trial ends, the learner keeps every extra. true = extras lock after
     the trial for learners without a paid plan. Turn it on only when people can actually pay (PLANS.payments).
   - PLANS.payments: false = no payments anywhere; paid plan buttons say "Coming soon". To open payments later, set
     true and put a checkout link in that tier's "checkout". Before charging anyone, have a lawyer review the Terms
     (billing, renewals, refunds, cancelling, state auto-renewal laws) and add the matching Terms text.
   - PLANS.tiers: names, prices, notes and lists shown on the plan cards. Prices are plain text, so write them exactly
     as they should read (price '$24.99', per 'a month, or $149 a year'). Leave price '' to show "Price coming soon".
   - PLANS.extras: which screens are All-Access extras. view = a screen (#review), tool = a course tool (#cards-<course>).
     exams = how many timed practice exams per course the Free plan includes (All-Access: unlimited).
   The trial clock lives in this browser (S.trial). When accounts start taking payments, the server should become
   the source of truth for "paid" (see planPaid) and for the trial start, so clearing the browser cannot restart it.
   Site owner preview: #plans has a folded "Preview" section to see day 10, day 13 and the ended trial with locks on.
   The preview lasts until the tab is closed and changes nothing for anyone else. */
const PLANS = {
  trialDays: 14,
  remindOn: [10, 13],
  locks: false,
  payments: false,
  trialTier: 'all',
  tiers: [
    {id:'free', name:['Free', 'Gratis'], price:['$0', '$0'], per:['forever', 'para siempre'], note:['Every lesson in every course, always.', 'Todas las lecciones de todos los cursos, siempre.'],
      list:[['All lessons and courses', 'Todas las lecciones y cursos'], ['Practice questions with reasons', 'Preguntas de práctica con explicaciones'], ['Unit checks and the diagnostic', 'Repasos de unidad y el diagnóstico'], ['1 timed practice exam per course', '1 examen de práctica cronometrado por curso'], ['Your notes, scores and records', 'Tus notas, puntajes y registros']]},
    {id:'all', name:['All-Access', 'Acceso total'], price:['$24.99', '$24.99'], per:['a month, or $149 a year', 'al mes, o $149 al año'], note:['Everything in Free, plus every extra.', 'Todo lo de Gratis, más todos los extras.'], best:true, checkout:'',
      list:[['Unlimited timed practice exams', 'Exámenes de práctica cronometrados ilimitados'], ['Flashcards and daily review', 'Tarjetas y repaso diario'], ['AI tutor and virtual professor', 'Tutor de IA y profesor virtual'], ['Study roadmap and insights', 'Ruta de estudio y análisis'], ['Study packs, printables and games', 'Paquetes de estudio, imprimibles y juegos']]},
    {id:'family', name:['Family', 'Familia'], price:['$29.99', '$29.99'], per:['a month, or $199 a year', 'al mes, o $199 al año'], note:['All-Access for up to 5 learners.', 'Acceso total para hasta 5 estudiantes.'], checkout:'',
      list:[['Up to 5 learners', 'Hasta 5 estudiantes'], ['Everything in All-Access', 'Todo lo de Acceso total'], ['Great for homeschool families', 'Ideal para familias que educan en casa']]},
    {id:'school', name:['Schools', 'Escuelas'], price:['From $8', 'Desde $8'], per:['per student a year', 'por estudiante al año'], note:['For schools, districts and programs.', 'Para escuelas, distritos y programas.'], contact:'#request',
      list:[['All-Access for every student', 'Acceso total para cada estudiante'], ['Teacher and class tools', 'Herramientas para maestros y clases'], ['Ask us for a quote', 'Pídenos una cotización']]}
  ],
  extras: {
    view: ['tutor', 'professor', 'review', 'roadmap', 'insights', 'packs', 'games'],
    tool: ['tutor', 'professor', 'voicequiz', 'cards', 'roadmap', 'pack', 'printset', 'games'],
    exams: 1
  }
};
const MCLEARN_EXTRA_NAMES = {tutor:['AI tutor', 'Tutor de IA'], professor:['Virtual professor', 'Profesor virtual'], review:['Daily review', 'Repaso diario'], roadmap:['Study roadmap', 'Ruta de estudio'],
  insights:['Study insights', 'Análisis de estudio'], packs:['Study packs', 'Paquetes de estudio'], pack:['Study pack', 'Paquete de estudio'], printset:['Printables', 'Imprimibles'], games:['Learning games', 'Juegos de aprendizaje'],
  voicequiz:['Voice quiz', 'Cuestionario por voz'], cards:['Flashcards', 'Tarjetas'], exam:['More timed practice exams', 'Más exámenes de práctica cronometrados']};

I.plans = '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>';
I.lock = I.lock || '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>';
NAV.push(['plans', 'Plans']);
if (typeof ES === 'object') Object.assign(ES, {'Plans':'Planes'});
if (typeof ES_NAV === 'object') Object.assign(ES_NAV, {'Plans':'Planes'});

const pT = a => Array.isArray(a) ? tx(a[0], a[1]) : String(a || '');
const PLAN_PREVIEW_KEY = 'mclearn_plan_preview';
const planPreview = () => { try { return +sessionStorage.getItem(PLAN_PREVIEW_KEY) || 0; } catch (e) { return 0; } };
/* Paid plans are not open, so nobody is paid. When payments start, the server sets this after checkout. */
const planPaid = () => false;
function trialStore(){
  if (!S.trial || typeof S.trial !== 'object' || !Date.parse(S.trial.start)) { S.trial = {start:new Date().toISOString(), seen:{}}; save(); }
  S.trial.seen = S.trial.seen && typeof S.trial.seen === 'object' ? S.trial.seen : {};
  return S.trial;
}
/* day: 1 on the first day of the trial. left: whole days of trial left, counting today. */
function planState(){
  const t = trialStore(), pv = planPreview();
  const day = pv || Math.max(1, Math.floor((Date.now() - Date.parse(t.start)) / 864e5) + 1);
  const left = Math.max(0, PLANS.trialDays - day + 1), paid = planPaid(), inTrial = !paid && left > 0;
  const locked = !paid && !inTrial && (PLANS.locks || !!pv);
  return {day, left, paid, inTrial, ended:!paid && !inTrial, locked, preview:pv,
    name: paid ? pT(PLANS.tiers.find(x => x.id === PLANS.trialTier).name) : inTrial ? tx('All-Access trial', 'Prueba de Acceso total') : pT(PLANS.tiers[0].name)};
}
const daysLeftText = n => n === 1 ? tx('Last day', 'Último día') : tx(`${n} days left`, `Quedan ${n} días`);

/* ---------- Locks: only the extras, only when locked ---------- */
const extraName = k => pT(MCLEARN_EXTRA_NAMES[k] || [k, k]);
function lockCard(k, back){
  return `<section class="band pl-lock" aria-labelledby="pllock"><div class="pl-lockicon" aria-hidden="true">${ico('lock')}</div>
    <p class="eyebrow">${tx('All-Access extra', 'Extra de Acceso total')}</p>
    <h1 id="pllock" tabindex="-1">${esc(extraName(k))}</h1>
    <p class="lead">${tx('Your free trial has ended. This tool is part of All-Access.', 'Tu prueba gratis terminó. Esta herramienta es parte de Acceso total.')}</p>
    <p class="pl-safe">${ico('check')} ${tx('Your lessons, notes, scores and progress are still yours.', 'Tus lecciones, notas, puntajes y progreso siguen siendo tuyos.')}</p>
    <div class="row pl-btns"><a class="btn st-big" href="#plans">${ico('plans')}<span>${tx('See plans', 'Ver planes')}</span></a><a class="btn quiet st-big" href="${esc(back || '#home')}">${ico('back')}<span>${tx('Go back', 'Volver')}</span></a></div></section>`;
}
const planLocked = () => planState().locked;
PLANS.extras.view.forEach(k => { const f = V[k]; if (typeof f !== 'function') return; V[k] = function(){ return planLocked() ? lockCard(k, '#home') : f.apply(this, arguments); }; });
PLANS.extras.tool.forEach(k => { const f = CV[k]; if (typeof f !== 'function') return; CV[k] = function(c){ return planLocked() ? lockCard(k, c && c.slug ? '#course-' + c.slug : '#home') : f.apply(this, arguments); }; });
/* Timed practice exams: the Free plan keeps PLANS.extras.exams per course (any length); All-Access is unlimited. */
const examsTaken = id => (S.examHistory || []).filter(r => r && r.course === id).length;
if (typeof A === 'object' && typeof A.startExam === 'function') {
  const _startExam = A.startExam;
  A.startExam = function(b){
    const c = bySlug(b.dataset.k);
    if (c && planLocked() && examsTaken(c.id) >= PLANS.extras.exams) { planModal('exam'); return; }
    return _startExam.apply(this, arguments);
  };
}
function planModal(k){
  const m = document.createElement('div'); m.className = 'modal';
  m.innerHTML = `<div role="dialog" aria-modal="true" aria-labelledby="plmt" class="pl-modal"><div class="pl-lockicon" aria-hidden="true">${ico('lock')}</div><h2 id="plmt">${esc(extraName(k))}</h2>
    <p>${k === 'exam' ? tx(`The Free plan includes ${PLANS.extras.exams} timed practice exam per course. All-Access has unlimited exams.`, `El plan Gratis incluye ${PLANS.extras.exams} examen de práctica cronometrado por curso. Acceso total tiene exámenes ilimitados.`) : tx('This tool is part of All-Access.', 'Esta herramienta es parte de Acceso total.')}</p>
    <p class="small">${tx('Your past exams, scores and practice stay saved.', 'Tus exámenes pasados, puntajes y práctica siguen guardados.')}</p>
    <div class="row"><a class="btn" href="#plans" data-plgo>${tx('See plans', 'Ver planes')}</a><button class="btn quiet" data-n>${tx('Not now', 'Ahora no')}</button></div></div>`;
  const from = document.activeElement, close = () => { m.remove(); document.removeEventListener('keydown', key); if (from && from.isConnected) from.focus(); };
  const key = e => { if (e.key === 'Escape') close(); };
  m.addEventListener('click', e => { if (e.target === m || e.target.closest('[data-n]')) close(); else if (e.target.closest('[data-plgo]')) { m.remove(); document.removeEventListener('keydown', key); } });
  document.addEventListener('keydown', key); document.body.appendChild(m); m.querySelector('[data-plgo]').focus();
}

/* ---------- The Plans page ---------- */
function planStatusCard(st){
  if(!PLANS.locks&&!st.preview&&!st.paid)return `<div class="pl-status"><b>${tx('Free launch: all learning tools are currently open','Lanzamiento gratuito: todas las herramientas están disponibles')}</b><p>${tx('No payment required. No trial expiry removes access during the free launch.','No se requiere pago ni vence el acceso durante el lanzamiento.')}</p></div>`;
  const pctLeft = Math.round(100 * st.left / PLANS.trialDays);
  if (st.paid) return `<div class="pl-status"><b>${tx('Your plan', 'Tu plan')}: ${esc(st.name)}</b></div>`;
  if (st.inTrial) return `<div class="pl-status pl-trial"><div class="pl-big"><b>${st.left}</b><span>${st.left === 1 ? tx('day left', 'día restante') : tx('days left', 'días restantes')}</span></div>
    <div><p class="pl-h">${tx('You have All-Access free for 14 days.', 'Tienes Acceso total gratis por 14 días.')}</p>
    <div class="pl-meter" role="img" aria-label="${esc(daysLeftText(st.left))}"><i style="width:${pctLeft}%"></i></div>
    <p class="small muted">${tx('No card needed. Nothing is charged. When it ends you keep the Free plan and all your work.', 'No necesitas tarjeta. No se cobra nada. Cuando termine, te quedas con el plan Gratis y todo tu trabajo.')}</p></div></div>`;
  return `<div class="pl-status pl-ended"><p class="pl-h">${tx('Your free trial has ended.', 'Tu prueba gratis terminó.')}</p>
    <p>${st.locked ? tx('You are on the Free plan. Every lesson is still open, and all your work is saved.', 'Estás en el plan Gratis. Todas las lecciones siguen abiertas y todo tu trabajo está guardado.')
      : tx('Good news: during our free launch, you keep every extra at no cost.', 'Buena noticia: durante nuestro lanzamiento gratis, conservas todos los extras sin costo.')}</p></div>`;
}
function tierCard(t, st){
  const current = st.paid ? false : t.id === 'free' ? st.ended : t.id === PLANS.trialTier && st.inTrial;
  let btn;
  if (t.contact) btn = `<a class="btn quiet st-big" href="${esc(t.contact)}">${tx('Contact us', 'Contáctanos')}</a>`;
  else if (t.id === 'free') btn = `<a class="btn quiet st-big" href="#explore">${tx('Start learning', 'Empezar a aprender')}</a>`;
  else if (PLANS.payments && t.checkout) btn = `<a class="btn st-big" href="${esc(t.checkout)}" target="_blank" rel="noopener">${tx('Choose', 'Elegir')} ${esc(pT(t.name))}</a>`;
  else btn = `<button class="btn st-big" disabled aria-disabled="true">${tx('Coming soon', 'Muy pronto')}</button>`;
  return `<article class="pl-tier${t.best ? ' pl-best' : ''}${current ? ' pl-current' : ''}" aria-labelledby="pt-${t.id}">
    ${current ? `<span class="pl-flag">${tx('You are here', 'Estás aquí')}</span>` : t.best ? `<span class="pl-flag">${st.inTrial ? tx('Your trial', 'Tu prueba') : tx('Most popular', 'El más elegido')}</span>` : ''}
    <h2 id="pt-${t.id}" class="h3">${esc(pT(t.name))}</h2>
    <p class="pl-price"><b>${esc(pT(t.price) || tx('Price coming soon', 'Precio muy pronto'))}</b>${t.per ? `<span>${esc(pT(t.per))}</span>` : ''}</p>
    <p class="small muted">${esc(pT(t.note))}</p>
    <ul class="pl-list">${(t.list || []).map(x => `<li>${ico('check')}<span>${esc(pT(x))}</span></li>`).join('')}</ul>
    ${btn}</article>`;
}
V.plans = () => {
  const st = planState();
  return `<header class="pagehead pl-head"><h1 tabindex="-1">${ico('plans')} ${tx('Plans', 'Planes')}</h1>
    <p class="lead muted">${tx('Learn for free. Add All-Access for the extras.', 'Aprende gratis. Agrega Acceso total para los extras.')}</p></header>
  ${planStatusCard(st)}
  ${PLANS.payments ? '' : `<p class="pl-note">${ico('info')} <span>${tx('Paid plans are not open yet. No one is charged.', 'Los planes pagados aún no están abiertos. No se cobra a nadie.')}</span></p>`}
  <div class="pl-tiers">${PLANS.tiers.map(t => tierCard(t, st)).join('')}</div>
  <section class="band pl-faq" aria-labelledby="plfaq"><h2 id="plfaq" class="h3">${tx('Good to know', 'Bueno saber')}</h2>
    <dl>
      <div><dt>${tx('What happens when the trial ends?', '¿Qué pasa cuando termina la prueba?')}</dt><dd>${tx('You move to the Free plan. Every lesson stays open. Your notes, scores and progress are never locked or deleted.', 'Pasas al plan Gratis. Todas las lecciones siguen abiertas. Tus notas, puntajes y progreso nunca se bloquean ni se borran.')}</dd></div>
      <div><dt>${tx('Do I need a card?', '¿Necesito una tarjeta?')}</dt><dd>${tx('No. The trial starts on its own and nothing is charged.', 'No. La prueba empieza sola y no se cobra nada.')}</dd></div>
      <div><dt>${tx('Will I get a reminder?', '¿Recibiré un aviso?')}</dt><dd>${tx('Yes. We remind you on day 10 and day 13, right here in the app.', 'Sí. Te avisamos el día 10 y el día 13, aquí mismo en la app.')}</dd></div>
    </dl></section>
  <details class="band pl-owner"><summary>${tx('Preview (for the site owner)', 'Vista previa (para el dueño del sitio)')}</summary>
    <p class="small muted">${tx('See what learners see on each day. Only this tab changes, until you close it.', 'Mira lo que ven los estudiantes cada día. Solo cambia esta pestaña, hasta que la cierres.')}</p>
    <div class="row">${[[1, tx('Day 1', 'Día 1')], [10, tx('Day 10', 'Día 10')], [13, tx('Day 13', 'Día 13')], [PLANS.trialDays + 1, tx('Trial ended, extras locked', 'Prueba terminada, extras bloqueados')]].map(([d, l]) => `<button class="btn sm${st.preview === d ? '' : ' quiet'}" data-act="planPreview" data-d="${d}">${l}</button>`).join('')}${st.preview ? `<button class="btn sm ghost" data-act="planPreview" data-d="0">${tx('Stop preview', 'Terminar vista previa')}</button>` : ''}</div></details>`;
};
A.planPreview = b => { const d = +b.dataset.d; try { if (d) sessionStorage.setItem(PLAN_PREVIEW_KEY, String(d)); else sessionStorage.removeItem(PLAN_PREVIEW_KEY); } catch (e) {}
  if (d && S.trial) S.trial.seenPreview = {}; redraw(); toast(d ? tx('Preview on. Only this tab changes.', 'Vista previa activada. Solo cambia esta pestaña.') : tx('Preview off.', 'Vista previa desactivada.')); };

/* ---------- Trial line on Home and My account, and the day 10 / day 13 / ended reminders ---------- */
function trialLine(st){
  if (st.paid) return '';
  if (!PLANS.locks && !st.preview) return '';
  if (st.inTrial) return `<a class="pl-chip" href="#plans">${ico('plans')}<span><b>${tx('All-Access trial', 'Prueba de Acceso total')}</b> · ${esc(daysLeftText(st.left))}</span>${ico('next')}</a>`;
  return `<a class="pl-chip pl-chipfree" href="#plans">${ico('plans')}<span><b>${esc(st.name)}</b> · ${tx('See plans', 'Ver planes')}</span>${ico('next')}</a>`;
}
function reminderDue(st){
  if (!PLANS.locks && !st.preview) return null;
  if (st.paid) return null;
  const seen = st.preview ? (S.trial.seenPreview = S.trial.seenPreview || {}) : S.trial.seen;
  if (st.ended) return seen.end ? null : 'end';
  const due = PLANS.remindOn.filter(d => st.day >= d && !seen[d]); return due.length ? due[due.length - 1] : null;
}
function reminderBanner(st, k){
  const msg = k === 'end' ? (st.locked ? tx('Your 14-day All-Access trial has ended. You are on the Free plan now, and all your work is saved.', 'Tu prueba de 14 días de Acceso total terminó. Ahora estás en el plan Gratis y todo tu trabajo está guardado.')
      : tx('Your 14-day trial has ended. During our free launch, you keep every extra.', 'Tu prueba de 14 días terminó. Durante nuestro lanzamiento gratis, conservas todos los extras.'))
    : tx(`Your All-Access trial ends in ${st.left} ${st.left === 1 ? 'day' : 'days'}.`, `Tu prueba de Acceso total termina en ${st.left} ${st.left === 1 ? 'día' : 'días'}.`);
  return `<div class="pl-remind" role="status">${ico(k === 'end' ? 'info' : 'calendar')}<p>${esc(msg)}</p><div class="row"><a class="btn sm" href="#plans" data-act="planSeen" data-k="${k}">${tx('See plans', 'Ver planes')}</a><button class="btn sm quiet" data-act="planSeen" data-k="${k}">${tx('Got it', 'Entendido')}</button></div></div>`;
}
A.planSeen = (b, e) => { const st = planState(), seen = st.preview ? (S.trial.seenPreview = S.trial.seenPreview || {}) : S.trial.seen;
  const k = b.dataset.k; if (k === 'end') seen.end = 1; else PLANS.remindOn.forEach(d => { if (d <= +k) seen[d] = 1; }); save();
  if (b.tagName === 'A') location.hash = '#plans'; const r = document.querySelector('.pl-remind'); if (r) r.remove(); };
const _afterRenderPlans = afterRender;
afterRender = function(){
  _afterRenderPlans.apply(this, arguments);
  try {
    const main = $('#main'); if (!main || (typeof P !== 'undefined' && P && P.exam && !P.done)) return;   /* never during a timed exam */
    const st = planState(), h = decodeURIComponent(location.hash.slice(1)) || 'home';
    if ((h === 'home' || h === 'account') && !main.querySelector('.pl-chip')) {
      const line = trialLine(st); if (line) { const h1 = main.querySelector('h1'), host = h1 && (h1.closest('header, .band, section') || h1.parentNode);
        const div = document.createElement('div'); div.className = 'pl-chiprow'; div.innerHTML = line;
        if (host && host.parentNode === main) host.after(div); else main.prepend(div); }
    }
    const k = reminderDue(st);
    if (k && h !== 'plans' && !main.querySelector('.pl-remind')) { const d = document.createElement('div'); d.innerHTML = reminderBanner(st, k); main.prepend(d.firstElementChild); }
  } catch (e) { console.error(e); }
};
if (/[?&]gametest\b/.test(location.search)) window.__pl = {PLANS, S:() => S, save:() => save(), A, planState};  // used by tests/run30-plans.js only
