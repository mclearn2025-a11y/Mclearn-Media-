/* ===================== Start here: the first-day enrollment path (enroll.js, enroll.css) =====================
   New learners start McLearn the way a student starts school, in order:
     1 Register (a student profile on this device)   2 Orientation   3 See all the classes (shortlist)
     4 Meet the counselor (goal -> recommended classes)   5 Set my class schedule (term plan, weekly pacing, calendar file)
     6 Choose my professor and tutor (teaching style)   7 First-day checklist, then the first class.
   Route #enroll (resumes at the saved step) and #schedule (My class schedule, after enrolling).
   Everything is optional: a learner can skip, leave and come back, and existing learners keep all their progress.
   Saved in S.enroll; nothing is sent anywhere. Built in after campus.js (see buildpage.py), so it can wrap it.
   Wording rules: no "university", no "enrolled" in a school; the counselor is an automated guide, not a licensed counselor. */
I.enroll = '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>';
I.schedule = '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M7 14h3M7 17h3M13 14h4"/>';
NAV.push(['enroll', 'Start here'], ['schedule', 'My class schedule']);
if (typeof ES_NAV === 'object') Object.assign(ES_NAV, {'Start here':'Empieza aquí', 'My schedule':'Mi horario'});

const EN_STEPS = [
  ['register', ['Register', 'Registro']], ['orient', ['Orientation', 'Orientación']], ['catalog', ['See the classes', 'Ver las clases']],
  ['counsel', ['Meet your counselor', 'Habla con tu consejero']], ['plan', ['Set my schedule', 'Mi horario']],
  ['tutor', ['Choose a professor and tutor', 'Elige profesor y tutor']], ['firstday', ['First-day checklist', 'Lista del primer día']]
];
const EN_ROLES = [['hs', 'High school student', 'Estudiante de secundaria'], ['college', 'College student', 'Estudiante universitario'],
  ['teacher', 'Teacher or future teacher', 'Maestro o futuro maestro'], ['adult', 'Working adult or career changer', 'Adulto que trabaja o cambia de carrera'],
  ['parent', 'Parent or homeschool family', 'Padre, madre o familia que educa en casa'], ['owner', 'Business owner or creator', 'Dueño de negocio o creador']];
const EN_DAYS = [['MO', 'Mon', 'lun'], ['TU', 'Tue', 'mar'], ['WE', 'Wed', 'mié'], ['TH', 'Thu', 'jue'], ['FR', 'Fri', 'vie'], ['SA', 'Sat', 'sáb'], ['SU', 'Sun', 'dom']];
/* Goals the counselor knows: the course counselor's list (professor.js) plus the newer schools. Edit freely;
   course ids that do not exist are skipped. role = the goal suggested first for that kind of learner. */
const EN_GOALS = [...(typeof GOALS !== 'undefined' ? GOALS : []),
  {id:'nbpts', label:'National Board for Gifted (Exceptional Needs Specialist certificate)', courses:['nbpts_ens', 'nbpts_ens_portfolio', 'nbpts_gifted', 'praxis5358'], exam:true, why:'Component 1 of the National Board Exceptional Needs Specialist certificate tests content knowledge, the portfolio guide walks through Components 2, 3 and 4, and Part 3 builds the gifted education knowledge underneath both. The Praxis gifted education course builds the same background.'},
  {id:'workready', label:'Get job-ready (WorkKeys, government job exams, AI and leadership)', courses:['workkeys', 'civil_service', 'ai', 'leadership'], exam:false, why:'WorkKeys is the test behind the National Career Readiness Certificate many employers ask for, and Civil Service Exam Prep gets you ready for government job tests. AI and leadership skills round it out.'},
  {id:'manage', label:'Become a stronger manager', courses:['management', 'leadership', 'ai'], exam:false, why:'Start with management systems and people skills, then add AI tools that save time.'},
  {id:'money', label:'Take control of my money', courses:['money_basics', 'financial_literacy', 'credit_debt', 'investing_basics', 'taxes101'], exam:false, why:'Start with a budget and an emergency fund, then credit, investing and taxes. Each course has calculators and real-life practice.'},
  {id:'paycollege', label:'Pay for college', courses:['college_pay', 'money_basics'], exam:false, why:'Learn how financial aid, grants, scholarships and loans work, then build a budget for school.'},
  {id:'bizmoney', label:'Run the money side of a small business', courses:['small_biz_money', 'entrepreneurship', 'management'], exam:false, why:'Bookkeeping, pricing and cash flow first, then planning and growth.'},
  {id:'history', label:'Learn Black history and culture', courses:['black_history'], exam:false, why:'A full high-school-level course with primary sources, discussion and projects.'},
  {id:'autism', label:'Understand and support autistic people', courses:['autism'], exam:false, why:'An education course for families, educators and autistic learners themselves. It does not diagnose.'},
  {id:'wellness', label:'Take care of my mental health, or help someone', courses:['mental_wellness', 'substance_recovery'], exam:false, why:'Coping skills, finding care, recovery and how to support someone. Education, not medical care.'},
  {id:'homeschool', label:'Homeschool my child', courses:['money_basics', 'black_history', 'publishing', 'autism'], exam:false, why:'Pick courses for each child, then use the Homeschool tools to plan the year, keep logs and print a report card.'},
  {id:'explore', label:'I\'m not sure yet. Help me explore', courses:[], exam:false, why:'That is a great place to start. Take one or two classes from what caught your eye; you can add more any time.'}
].filter((g, i, a) => a.findIndex(x => x.id === g.id) === i);
const EN_ROLE_GOAL = {hs:'college', college:'paycollege', teacher:'teach', adult:'workready', parent:'homeschool', owner:'business'};
const EN_GOAL_AIM = {teach:'academic', gifted:'academic', esol:'academic', sped:'academic', lead:'academic', nbpts:'academic', college:'academic', history:'academic', autism:'academic', wellness:'academic',
  business:'business', bizmoney:'business', manage:'career', workready:'career', career:'career', write:'creative', money:'money', paycollege:'money', homeschool:'academic', explore:null};
/* Teaching styles. The AI tutor (on-device or free cloud) follows the chosen style; the offline tutor always
   answers from the course's own lessons. */
const TSTYLES = [
  {id:'steps', t:['Step by step', 'Paso a paso'], d:['Patient and thorough. Breaks every idea into small steps and checks you understand before moving on.', 'Paciente y detallado. Divide cada idea en pasos pequeños.'],
    prompt:'Teach patiently, one small numbered step at a time, and end by asking one short question that checks understanding.'},
  {id:'coach', t:['Coach (asks you questions)', 'Entrenador (te hace preguntas)'], d:['Helps you think it through. Asks guiding questions and gives hints before giving the answer.', 'Te ayuda a pensar con preguntas y pistas antes de darte la respuesta.'],
    prompt:'Coach the learner Socratically: start with a hint or a guiding question, then explain briefly. Encourage them to try first.'},
  {id:'direct', t:['Quick and direct', 'Rápido y directo'], d:['Gets to the point. Key facts, a short rule and a memory tip.', 'Va al grano: datos clave, una regla corta y un truco para recordar.'],
    prompt:'Be brief and direct: the key point first, then at most three bullet points and one memory tip.'},
  {id:'stories', t:['Examples first', 'Primero ejemplos'], d:['Starts with a real-life example or story, then explains the idea behind it.', 'Empieza con un ejemplo de la vida real y luego explica la idea.'],
    prompt:'Start with a short real-life example or story the learner can picture, then explain the idea behind it in plain words.'}
];

const EN = () => {
  if (!S.enroll || typeof S.enroll !== 'object') S.enroll = {};
  const e = S.enroll;
  e.step = Math.min(EN_STEPS.length - 1, Math.max(0, +e.step || 0)); e.seen = Math.max(e.step, +e.seen || 0);
  ['shortlist', 'courses', 'days'].forEach(k => { if (!Array.isArray(e[k])) e[k] = k === 'days' ? ['MO', 'TU', 'WE', 'TH'] : []; });
  if (!e.check || typeof e.check !== 'object') e.check = {};
  if (!(+e.hours > 0)) e.hours = 5; if (!e.time) e.time = '18:00'; if (!e.start) e.start = localDay();
  return e;
};
const enDone = () => !!(S.enroll && S.enroll.done);
const enStepName = k => tx(EN_STEPS[k][1][0], EN_STEPS[k][1][1]);
const enAddDays = (ymd, n) => { const d = new Date(ymd + 'T00:00'); d.setDate(d.getDate() + n); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
const enFmtDay = ymd => new Date(ymd + 'T00:00').toLocaleDateString(esUI() ? 'es' : 'en-US', {month:'short', day:'numeric', year:'numeric'});
const enHours = c => Math.max(1, typeof courseHours === 'function' ? courseHours(c) : Math.round(nLessons(c) * 25 / 60));
const enGoal = () => EN_GOALS.find(g => g.id === EN().goal);
const enLoadAuto = (h, n) => Math.max(1, Math.min(n || 1, h < 5 ? 1 : h < 10 ? 2 : 3));

/* The term plan: classes run side by side up to the load; each gets an equal share of the weekly hours.
   When a class ends, the next one on the list starts in its place. */
function enPlan(){
  const e = EN(), list = e.courses.map(byId).filter(Boolean), H = Math.max(1, +e.hours || 5);
  if (!list.length) return null;
  const load = Math.min(list.length, +e.load > 0 ? +e.load : enLoadAuto(H, list.length)), per = H / load, slots = Array(load).fill(0);
  const items = list.map(c => { const hrs = enHours(c), s = Math.min(...slots), k = slots.indexOf(s), w = Math.max(1, Math.ceil(hrs / per)); slots[k] = s + w;
    return {c, hrs, startW:s, weeks:w, endW:s + w, lpw:Math.max(1, Math.ceil(nLessons(c) / w)), hpw:Math.round(per * 10) / 10,
      start:enAddDays(e.start, s * 7), end:enAddDays(e.start, (s + w) * 7 - 1)}; });
  const weeks = Math.max(...items.map(x => x.endW));
  return {items, load, H, weeks, end:enAddDays(e.start, weeks * 7 - 1)};
}
const enWeekNow = () => Math.floor((new Date(localDay() + 'T00:00') - new Date(EN().start + 'T00:00')) / 864e5 / 7);
function enPace(x){
  const w = enWeekNow(), n = nLessons(x.c), d = prog(x.c.id).completed.length;
  if (d >= n) return {k:'done', t:tx('Finished', 'Terminado')};
  if (w < x.startW) return {k:'soon', t:tx('Starts ' + enFmtDay(x.start), 'Empieza ' + enFmtDay(x.start))};
  const due = Math.min(n, Math.round(x.lpw * (w - x.startW + 1)) ), gap = due - d;
  return gap <= 0 ? {k:'ok', t:d > due ? tx('Ahead of schedule', 'Adelantado') : tx('On track', 'Al día'), due}
    : {k:'behind', t:tx(`Behind by ${gap} lesson${gap === 1 ? '' : 's'}`, `Atrasado ${gap} lección${gap === 1 ? '' : 'es'}`), due};
}
/* A typical week: each study day goes to one class in turn. */
function enWeek(plan, w){
  const e = EN(), act = plan.items.filter(x => w >= x.startW && w < x.endW), days = EN_DAYS.filter(d => e.days.includes(d[0]));
  const mins = days.length ? Math.max(15, Math.round(plan.H * 60 / days.length / 5) * 5) : 0;
  return `<div class="enweek" role="list" aria-label="${esc(tx('A typical study week', 'Una semana típica de estudio'))}">${EN_DAYS.map(d => { const k = days.findIndex(x => x[0] === d[0]), x = k >= 0 && act.length ? act[k % act.length] : null;
    return `<div class="enday${x ? ' on' : ''}" role="listitem"><b>${esc(tx(d[1], d[2]))}</b>${x ? `<span class="ens ${schoolOf(x.c).tint}">${esc(x.c.title)}</span><small>${esc(e.time ? enFmtTime(e.time) : '')} · ${mins} min</small>` : `<small class="muted">${esc(tx('Rest day', 'Descanso'))}</small>`}</div>`; }).join('')}</div>`;
}
const enFmtTime = t => { const [h, m] = t.split(':').map(Number); const d = new Date(); d.setHours(h, m || 0, 0, 0); return d.toLocaleTimeString(esUI() ? 'es' : 'en-US', {hour:'numeric', minute:'2-digit'}); };

/* ---------- The page ---------- */
function enStepper(e){
  return `<ol class="enstepper" aria-label="${esc(tx('Enrollment steps', 'Pasos de inscripción'))}">${EN_STEPS.map((s, k) => { const st = k < e.step || (enDone() && k <= e.seen) ? 'done' : k === e.step ? 'cur' : '';
    const label = `<span class="dot" aria-hidden="true">${st === 'done' ? '✓' : k + 1}</span><span class="enl">${esc(enStepName(k))}</span>`;
    return `<li class="${st}"${k === e.step ? ' aria-current="step"' : ''}>${k <= e.seen && k !== e.step ? `<button class="enjump" data-act="enGo" data-k="${k}">${label}<span class="sr"> (${esc(tx('go back to this step', 'volver a este paso'))})</span></button>` : `<span class="enjump">${label}</span>`}</li>`; }).join('')}</ol>`;
}
const enNav = (e, next, opts) => `<div class="ennav noprint">${e.step ? `<button class="btn quiet" data-act="enGo" data-k="${e.step - 1}">${esc(tx('Back', 'Atrás'))}</button>` : ''}
  ${next || ''}<span class="enspacer"></span>${opts && opts.noLater ? '' : `<a class="btn ghost" href="#home" data-act="enLater">${esc(tx('Finish later', 'Terminar después'))}</a>`}</div>`;
const enSay = (who, html) => `<div class="msg ${who === 'me' ? 'me' : 'ai'} enmsg">${who === 'me' ? '' : `<span class="enav" aria-hidden="true">${ico('counselor')}</span>`}<div>${html}</div></div>`;

V.enroll = () => {
  const e = EN(), k = EN_STEPS[e.step][0];
  const head = `<header class="pagehead enhead"><p class="eyebrow">${esc(tx('Start here', 'Empieza aquí'))} · ${esc(tx(`Step ${e.step + 1} of ${EN_STEPS.length}`, `Paso ${e.step + 1} de ${EN_STEPS.length}`))}</p>
    <h1 tabindex="-1">${esc(tx('Your first day at McLearn', 'Tu primer día en McLearn'))}</h1>
    <p class="muted lead">${esc(tx('Just like starting school: register, see the classes, meet your counselor, set your schedule, pick your professor and tutor, then start class. About 5 minutes. You can stop and come back any time.', 'Como empezar la escuela: regístrate, mira las clases, habla con tu consejero, arma tu horario, elige profesor y tutor, y empieza. Unos 5 minutos. Puedes parar y volver cuando quieras.'))}</p>
    ${enDone() ? `<p class="note small">${esc(tx('You finished enrollment. Changes you make here update your class schedule.', 'Ya terminaste la inscripción. Los cambios que hagas aquí actualizan tu horario.'))} <a href="#schedule">${esc(tx('Open my class schedule', 'Abrir mi horario'))}</a></p>` : ''}
    ${enStepper(e)}</header>`;
  return head + `<section class="band enbody" aria-labelledby="ensh"><h2 id="ensh" tabindex="-1">${esc(enStepName(e.step))}</h2>${(EN_BODY[k] || (() => ''))(e)}</section>`
    + (enDone() || e.step ? '' : `<p class="small muted center">${esc(tx('Already know your way around?', '¿Ya conoces McLearn?'))} <button class="link ilink" data-act="enSkip">${esc(tx('Skip enrollment and go to my dashboard', 'Saltar la inscripción e ir a mi panel'))}</button></p>`);
};

const EN_BODY = {
  register(e){
    const radios = (name, list, cur) => list.map(([v, en, es]) => `<label class="enchoice"><input type="radio" name="${name}" value="${v}" ${v === cur ? 'checked' : ''}><span>${esc(tx(en, es))}</span></label>`).join('');
    return `<p class="reading">${esc(tx('Create your student profile. It stays on this device and is never sent anywhere. (A free account is optional: add one later if you want to sync devices or join a class.)', 'Crea tu perfil de estudiante. Se queda en este dispositivo y no se envía a ningún lugar. (Una cuenta gratis es opcional.)'))}</p>
    <form data-form="enReg" class="enform">
      <div><label for="enName">${esc(tx('First name or nickname', 'Nombre o apodo'))}</label><input id="enName" name="name" maxlength="40" autocomplete="given-name" value="${esc(S.name || '')}" placeholder="${esc(tx('What should we call you?', '¿Cómo te llamamos?'))}"></div>
      <fieldset><legend>${esc(tx('I am a…', 'Soy…'))}</legend><div class="enchoices">${radios('role', EN_ROLES, e.role)}</div></fieldset>
      <fieldset><legend>${esc(tx('Age', 'Edad'))}</legend><div class="enchoices three">${radios('age', [['13', '13 or older', '13 años o más'], ['u13', 'Under 13 (a parent or guardian is helping me)', 'Menor de 13 (me ayuda un adulto)']], e.age)}</div></fieldset>
      <div class="engrid">
        <div><label for="enHrs">${esc(tx('Hours a week I can study', 'Horas por semana para estudiar'))}</label><select id="enHrs" name="hours">${[2, 3, 4, 5, 6, 8, 10, 12, 15, 20].map(h => opt(String(h), String(e.hours), tx(`${h} hours${h <= 3 ? ' (light)' : h >= 12 ? ' (full load)' : ''}`, `${h} horas${h <= 3 ? ' (ligero)' : h >= 12 ? ' (carga completa)' : ''}`))).join('')}</select></div>
        <div><label for="enTime">${esc(tx('Usual study time', 'Hora habitual de estudio'))}</label><input id="enTime" name="time" type="time" value="${esc(e.time)}"></div>
        <div><label for="enStart">${esc(tx('First day of classes', 'Primer día de clases'))}</label><input id="enStart" name="start" type="date" value="${esc(e.start)}"></div>
      </div>
      <fieldset><legend>${esc(tx('Days I can study', 'Días que puedo estudiar'))}</legend><div class="endays">${EN_DAYS.map(([v, en, es]) => `<label class="enchip"><input type="checkbox" name="d_${v}" ${e.days.includes(v) ? 'checked' : ''}><span>${esc(tx(en, es))}</span></label>`).join('')}</div></fieldset>
      ${enNav(e, `<button class="btn">${esc(tx('Save and continue', 'Guardar y continuar'))}</button>`)}
    </form>`;
  },
  orient(e){
    const t = (icon, h, p, href, l) => `<div class="tile enor"><span class="stat-ico" aria-hidden="true">${ico(icon)}</span><b>${esc(h)}</b><p class="small">${esc(p)}</p>${href ? `<a class="link small" href="${href}">${esc(l)}</a>` : ''}</div>`;
    return `<p class="reading">${esc(tx(`Welcome${S.name ? ', ' + S.name : ''}! Here is how McLearn works, in four parts.`, `¡Bienvenido${S.name ? ', ' + S.name : ''}! Así funciona McLearn, en cuatro partes.`))}</p>
    <div class="enorient">
      ${t('schools', tx('Learning academies', 'Academias de aprendizaje'), tx(`${courses.length} courses and foundations are grouped into schools: Education, College and Career Prep, Business and Money, Creative Arts, Humanities and Life, and Family and Homeschool.`, `${courses.length} cursos y fundamentos agrupados en escuelas.`), '', '')}
      ${t('learning', tx('How a class works', 'Cómo funciona una clase'), tx('Each class is a path of short lessons. Read or listen, see a worked example, answer a quick check, then practice. Exam courses add timed practice tests.', 'Cada clase es un camino de lecciones cortas: lee o escucha, mira un ejemplo, responde una revisión rápida y practica.'), '', '')}
      ${t('studyhelp', tx('Help when you need it', 'Ayuda cuando la necesitas'), tx('Your counselor plans your classes. The virtual professor explains topics another way. The AI tutor answers questions. The study coach plans each day.', 'Tu consejero planifica tus clases. El profesor virtual explica de otra forma. El tutor de IA responde preguntas. El entrenador planifica cada día.'), '', '')}
      ${t('portfolio', tx('Your records', 'Tus registros'), tx('Progress, streaks, a portfolio of your work and a Course Completion Record for each class you finish. These are personal records, not academic credit: McLearn Media is not an accredited school.', 'Progreso, rachas, un portafolio y un registro de finalización por cada clase. Son registros personales, no créditos académicos: McLearn Media no es una escuela acreditada.'), '', '')}
    </div>
    <p class="small muted">${esc(tx('Everything is free and works on phones, tablets, Chromebooks and computers, even offline.', 'Todo es gratis y funciona en teléfonos, tabletas, Chromebooks y computadoras, incluso sin conexión.'))}</p>
    ${enNav(e, `<button class="btn" data-act="enGo" data-k="2">${esc(tx('Continue: see the classes', 'Continuar: ver las clases'))}</button><button class="btn quiet" data-act="tour">${esc(tx('Take the 1-minute tour', 'Recorrido de 1 minuto'))}</button>`)}`;
  },
  catalog(e){
    const row = c => { const on = e.shortlist.includes(c.id);
      return `<li class="enrow${on ? ' on' : ''}"><label><input type="checkbox" data-act="enPick" data-id="${esc(c.id)}" ${on ? 'checked' : ''}><span><b>${esc(c.title)}</b><small class="muted">${esc(c.tagline || c.category || '')}</small></span></label>
        <span class="tiny muted ennum">${nLessons(c)} ${esc(tx('lessons', 'lecciones'))} · ~${enHours(c)} h</span><a class="link small" href="#course-${esc(c.slug)}">${esc(tx('Details', 'Detalles'))}<span class="sr"> ${esc(c.title)}</span></a></li>`; };
    return `<p class="reading">${esc(tx('Here is every class McLearn offers. Check the ones that interest you; your counselor will look at them in the next step. Nothing is final yet.', 'Estas son todas las clases de McLearn. Marca las que te interesan; tu consejero las verá en el siguiente paso. Nada es definitivo todavía.'))}</p>
    <p class="enshort" role="status">${e.shortlist.length ? esc(tx(`${e.shortlist.length} class${e.shortlist.length === 1 ? '' : 'es'} on your list`, `${e.shortlist.length} clase${e.shortlist.length === 1 ? '' : 's'} en tu lista`)) : esc(tx('No classes checked yet (that\'s fine: the counselor can suggest some).', 'Aún no marcaste clases (está bien: el consejero puede sugerir algunas).'))}</p>
    ${SCHOOLS.map((s, k) => { const list = s.id === 'family' ? [] : schCourses(s); if (!list.length) return '';
      const n = list.filter(c => e.shortlist.includes(c.id)).length;
      return `<details class="enschool ${s.tint}" open><summary><span class="sch-ico" aria-hidden="true">${ico(s.icon)}</span><b>${esc(schName(s))}</b><span class="tiny muted">${list.length} ${esc(tx('classes', 'clases'))}${n ? ' · ' + n + ' ' + esc(tx('checked', 'marcadas')) : ''}</span></summary>
        <p class="small muted">${esc(schBlurb(s))}</p><ul class="enlist">${list.map(row).join('')}</ul></details>`; }).join('')}
    ${enNav(e, `<button class="btn" data-act="enGo" data-k="3">${esc(tx('Continue: meet your counselor', 'Continuar: habla con tu consejero'))}</button>`)}`;
  },
  counsel(e){
    const g = enGoal(), role = EN_ROLES.find(r => r[0] === e.role), pick = e.goal || EN_ROLE_GOAL[e.role] || '';
    const intro = enSay('ai', `<p>${esc(tx(`Hi${S.name ? ' ' + S.name : ''}, I'm your McLearn counselor.`, `Hola${S.name ? ' ' + S.name : ''}, soy tu consejero de McLearn.`))} ${esc(tx(`I see you study about ${e.hours} hours a week${role ? ' as a ' + role[1].toLowerCase() : ''}${e.shortlist.length ? ` and you checked ${e.shortlist.length} class${e.shortlist.length === 1 ? '' : 'es'}` : ''}. What are you working toward?`, `Veo que estudias unas ${e.hours} horas por semana${e.shortlist.length ? ` y marcaste ${e.shortlist.length} clase${e.shortlist.length === 1 ? '' : 's'}` : ''}. ¿Cuál es tu meta?`))}</p>
      <p class="tiny muted">${esc(tx('I\'m an automated guide, not a licensed school counselor. For licensing or admission rules, always confirm with the official source I link to.', 'Soy una guía automática, no un consejero escolar con licencia. Confirma siempre las reglas con la fuente oficial.'))}</p>`);
    const form = `<form data-form="enCounsel" class="enform">
      <div><label for="enGoal">${esc(tx('My main goal', 'Mi meta principal'))}</label><select id="enGoal" name="goal" required>${opt('', pick, tx('Choose a goal', 'Elige una meta'))}${EN_GOALS.map(x => opt(x.id, pick, x.label)).join('')}</select></div>
      <div class="engrid"><div><label for="enState">${esc(tx('State or territory (for licensing and test rules)', 'Estado (para reglas de licencias y exámenes)'))}</label><select id="enState" name="state">${opt('', e.state || '', tx('Optional', 'Opcional'))}${(typeof STATES !== 'undefined' ? STATES : []).map(s => opt(s, e.state || '', s)).join('')}${opt('Outside the U.S.', e.state || '', 'Outside the U.S.')}</select></div>
      <div><label for="enDate">${esc(tx('Test date or finish-by date (optional)', 'Fecha del examen o fecha límite (opcional)'))}</label><input id="enDate" name="date" type="date" value="${esc(e.date || '')}" min="${localDay()}"></div></div>
      <div class="row"><button class="btn">${esc(tx(g ? 'Update my recommendation' : 'Get my recommendation', g ? 'Actualizar mi recomendación' : 'Ver mi recomendación'))}</button></div></form>`;
    if (!g) return intro + form + enNav(e, '');
    let sugg = [...new Set([...g.courses, ...e.shortlist])].map(byId).filter(Boolean);
    if (!sugg.length) sugg = SCHOOLS.map(s => schCourses(s)[0]).filter(Boolean);   // "not sure yet": one starter class from each school
    if (!e.courses.length && !e.cleared) e.courses = sugg.slice(0, Math.max(1, g.courses.filter(byId).length || (e.shortlist.length ? 0 : 1))).map(c => c.id).concat(e.shortlist.filter(id => !g.courses.includes(id)).slice(0, 2)).filter((x, i, a) => a.indexOf(x) === i);
    const chosen = e.courses.map(byId).filter(Boolean), hrs = chosen.reduce((n, c) => n + enHours(c), 0), load = enLoadAuto(e.hours, chosen.length);
    const loadWord = e.hours < 5 ? tx('a light, part-time load', 'una carga ligera') : e.hours < 10 ? tx('a steady part-time load', 'una carga media') : tx('a full load', 'una carga completa');
    const own = typeof OWN_TESTS !== 'undefined' && OWN_TESTS[e.state];
    const reply = enSay('ai', `<p><b>${esc(g.label)}.</b> ${esc(g.why)}</p>
      <p>${esc(tx(`With ${e.hours} hours a week, that's ${loadWord}. I suggest taking ${load} class${load === 1 ? '' : 'es'} at a time and starting the next one when you finish.`, `Con ${e.hours} horas por semana es ${loadWord}. Te sugiero ${load} clase${load === 1 ? '' : 's'} a la vez.`))}</p>
      ${g.exam && own ? `<p class="note small">${esc(e.state)} ${esc(tx(`is known for using its own educator tests (${own}) for many licenses, so check with the state before you register for a Praxis test.`, `usa sus propios exámenes para muchas licencias (${own}); confírmalo con el estado antes de inscribirte en Praxis.`))}</p>` : ''}
      ${g.exam || g.id === 'college' ? `<p class="small">${esc(tx('Confirm with the official sources:', 'Confirma con las fuentes oficiales:'))} ${(g.id === 'college' ? [OFFICIAL.sat, OFFICIAL.act] : [OFFICIAL.ets, OFFICIAL.scores]).map(([t, u]) => `<a href="${u}" target="_blank" rel="noopener">${esc(t)}</a>`).join(' · ')}</p>` : ''}`);
    const list = `<fieldset class="enpicklist"><legend>${esc(tx('Classes for your schedule (check or uncheck)', 'Clases para tu horario (marca o desmarca)'))}</legend><ul class="enlist">${sugg.map(c => { const on = e.courses.includes(c.id), why = g.courses.includes(c.id) ? tx('Counselor pick', 'Recomendada') : tx('From your list', 'De tu lista');
      return `<li class="enrow${on ? ' on' : ''}"><label><input type="checkbox" data-act="enCourse" data-id="${esc(c.id)}" ${on ? 'checked' : ''}><span><b>${esc(c.title)}</b><small class="muted">${esc(why)} · ${esc(schName(schoolOf(c)))}</small></span></label><span class="tiny muted ennum">~${enHours(c)} h</span><a class="link small" href="#course-${esc(c.slug)}">${esc(tx('Details', 'Detalles'))}<span class="sr"> ${esc(c.title)}</span></a></li>`; }).join('')}</ul>
      <p class="small">${esc(tx('Want something else?', '¿Quieres otra clase?'))} <button class="link ilink" data-act="enGo" data-k="2">${esc(tx('Add classes from the catalog', 'Agregar clases del catálogo'))}</button></p></fieldset>`;
    const sum = chosen.length ? `<p>${esc(tx(`All together: about ${hrs} hours of study, roughly ${Math.ceil(hrs / e.hours)} weeks at ${e.hours} hours a week.`, `En total: unas ${hrs} horas de estudio, unas ${Math.ceil(hrs / e.hours)} semanas a ${e.hours} horas por semana.`))}</p>` : `<p class="note small">${esc(tx('Check at least one class to build a schedule.', 'Marca al menos una clase para armar el horario.'))}</p>`;
    return intro + enSay('me', `<p>${esc(g.label)}${e.state ? ' · ' + esc(e.state) : ''}${e.date ? ' · ' + esc(enFmtDay(e.date)) : ''}</p>`) + reply
      + `<details class="enedit"><summary>${esc(tx('Change my answers', 'Cambiar mis respuestas'))}</summary>${form}</details>` + list + sum
      + enNav(e, chosen.length ? `<button class="btn" data-act="enGo" data-k="4">${esc(tx('Build my class schedule', 'Armar mi horario'))}</button>` : '');
  },
  plan(e){
    const p = enPlan(); if (!p) return `<p>${esc(tx('Choose at least one class with your counselor first.', 'Primero elige al menos una clase con tu consejero.'))}</p>` + enNav(e, `<button class="btn" data-act="enGo" data-k="3">${esc(tx('Back to my counselor', 'Volver con mi consejero'))}</button>`);
    return `<p class="reading">${esc(tx(`Here is your term plan: ${p.items.length} class${p.items.length === 1 ? '' : 'es'}, ${p.load} at a time, from ${enFmtDay(e.start)} to about ${enFmtDay(p.end)} (${p.weeks} week${p.weeks === 1 ? '' : 's'}). Reorder classes or change the pace until it feels right.`, `Tu plan: ${p.items.length} clase${p.items.length === 1 ? '' : 's'}, ${p.load} a la vez, del ${enFmtDay(e.start)} al ${enFmtDay(p.end)} (${p.weeks} semanas). Cambia el orden o el ritmo hasta que te guste.`))}</p>
    ${enTable(p, true)}
    <div class="engrid enpace">
      <div><label for="enLoad">${esc(tx('Classes at the same time', 'Clases al mismo tiempo'))}</label><select id="enLoad" data-act="enLoad">${opt('', e.load ? String(e.load) : '', tx(`Counselor's suggestion (${enLoadAuto(e.hours, p.items.length)})`, `Sugerencia (${enLoadAuto(e.hours, p.items.length)})`))}${[1, 2, 3, 4].filter(n => n <= p.items.length).map(n => opt(String(n), e.load ? String(e.load) : '', String(n))).join('')}</select></div>
      <div><label for="enHrs2">${esc(tx('Hours a week', 'Horas por semana'))}</label><select id="enHrs2" data-act="enHours">${[2, 3, 4, 5, 6, 8, 10, 12, 15, 20].map(h => opt(String(h), String(e.hours), String(h))).join('')}</select></div>
    </div>
    ${enExamWarn(p)}
    <h3>${esc(tx('A typical week', 'Una semana típica'))}</h3>${enWeek(p, 0)}
    <p class="small muted">${esc(tx('Change your study days and time in Register (step 1).', 'Cambia tus días y hora de estudio en el Registro (paso 1).'))} <button class="link ilink" data-act="enIcs">${esc(tx('Add my schedule to my calendar (.ics file)', 'Agregar mi horario a mi calendario (archivo .ics)'))}</button></p>
    ${enNav(e, `<button class="btn" data-act="enGo" data-k="5">${esc(tx('Confirm my schedule', 'Confirmar mi horario'))}</button>`)}`;
  },
  tutor(e){
    const p = enPlan(), cur = S.tutorStyle || 'steps', u13 = e.age === 'u13' || (typeof isU13 === 'function' && isU13());
    return `<p class="reading">${esc(tx('Every class comes with a virtual professor and an AI tutor, free. Choose how you like to be taught.', 'Cada clase incluye un profesor virtual y un tutor de IA, gratis. Elige cómo te gusta aprender.'))}</p>
    <fieldset><legend>${esc(tx('My tutor\'s teaching style', 'Estilo de enseñanza de mi tutor'))}</legend><div class="enstyles">${TSTYLES.map(s => `<button type="button" class="enstyle${s.id === cur ? ' on' : ''}" data-act="enStyle" data-id="${s.id}" aria-pressed="${s.id === cur}"><b>${esc(tx(s.t[0], s.t[1]))}</b><span class="small">${esc(tx(s.d[0], s.d[1]))}</span></button>`).join('')}</div></fieldset>
    <p class="tiny muted">${esc(tx('The on-device and free cloud AI tutors follow this style. The offline tutor always answers from your course\'s own lessons.', 'Los tutores de IA siguen este estilo. El tutor sin conexión responde con las lecciones del curso.'))}</p>
    <h3>${esc(tx('Your tutor', 'Tu tutor'))}</h3>
    <ul class="list small enengines"><li><b>${esc(tx('Offline tutor', 'Tutor sin conexión'))}</b>: ${esc(tx('always on, answers from your lessons, private.', 'siempre activo, responde con tus lecciones, privado.'))}</li>
      <li><b>${esc(tx('On-device AI', 'IA en el dispositivo'))}</b>: ${esc(tx('used automatically when your browser has one built in (nothing leaves your device).', 'se usa sola cuando tu navegador la incluye (nada sale de tu dispositivo).'))}</li>
      <li><b>${esc(tx('Free cloud tutor', 'Tutor gratis en la nube'))}</b>: ${u13 ? esc(tx('for learners 13 and older, so it stays off for you. The offline tutor still answers every question.', 'para mayores de 13, así que queda apagado. El tutor sin conexión responde todo.')) : S.tutorCloud ? esc(tx('on. You can turn it off on any tutor page.', 'activado. Puedes apagarlo en cualquier página del tutor.')) : `${esc(tx('fuller, conversational answers. Off until you allow it.', 'respuestas más completas. Apagado hasta que lo permitas.'))} <button class="link ilink" data-act="tutorCloudOn">${esc(tx('Turn it on', 'Activarlo'))}</button>`}</li></ul>
    ${p ? `<h3>${esc(tx('Your AI study helpers for each class', 'Tus ayudas de estudio con IA para cada clase'))}</h3><ul class="enlist">${p.items.map(x => `<li class="enrow"><span><b>${esc(x.c.title)}</b><small class="muted">${esc(tx('AI lecture helper: explains any topic from this class another way. AI tutor: answers your questions any time. Both are AI, not people.', 'Ayuda de clase con IA: explica de otra forma. Tutor de IA: responde tus preguntas. Ambos son IA, no personas.'))}</small></span><span class="row"><a class="btn sm quiet" href="#professor-${esc(x.c.slug)}">${esc(tx('AI lecture', 'Clase IA'))}<span class="sr"> ${esc(x.c.title)}</span></a><a class="btn sm quiet" href="#tutor-${esc(x.c.slug)}">${esc(tx('Tutor', 'Tutor'))}<span class="sr"> ${esc(x.c.title)}</span></a></span></li>`).join('')}</ul>` : ''}
    <p class="small">${esc(tx('Prefer a live person?', '¿Prefieres una persona?'))} <a href="#request">${esc(tx('Send McLearn Media a class or tutoring request', 'Envía una solicitud de clase o tutoría a McLearn Media'))}</a>. ${esc(tx('Live sessions are arranged by request and are not guaranteed.', 'Las sesiones en vivo se organizan por solicitud y no están garantizadas.'))}</p>
    ${enNav(e, `<button class="btn" data-act="enGo" data-k="6">${esc(tx('Continue: first-day checklist', 'Continuar: lista del primer día'))}</button>`)}`;
  },
  firstday(e){
    const p = enPlan(), first = p && p.items[0] && p.items[0].c, ex = first && EXAMS[first.id];
    const items = [
      ['profile', tx('Register your student profile', 'Registrar tu perfil'), !!e.role, '', ''],
      ['sched', tx('Confirm your class schedule', 'Confirmar tu horario'), !!p, '#enroll', ''],
      ['daily', tx('Set a daily goal', 'Fijar una meta diaria'), !!S.dailyGoal, '', `<span class="row">${[3, 5, 10].map(n => `<button class="btn sm ${+S.dailyGoal === n ? '' : 'quiet'}" data-act="setDaily" data-n="${n}" aria-pressed="${+S.dailyGoal === n}">${tx(`${n} a day`, `${n} al día`)}</button>`).join('')}</span>`],
      ex ? ['diag', tx(`Take the ${first.title} diagnostic to find your starting point`, `Hacer el diagnóstico de ${first.title}`), !!(S.diag && S.diag[first.id]), `#diagnostic-${first.slug}`, ''] : first ? ['over', tx(`Read the ${first.title} overview`, `Leer la introducción de ${first.title}`), !!e.check.over, `#course-${first.slug}`, ''] : null,
      ['help', tx('Find Study help (counselor, professor, tutor, coach)', 'Encontrar Ayuda para estudiar'), !!e.check.help, '#studyhelp', ''],
      ['backup', tx('Protect your progress: download a backup, or create a free account to sync', 'Protege tu progreso: descarga una copia o crea una cuenta gratis'), !!(S.lastBackup || (typeof signedIn === 'function' && signedIn()) || e.check.backup), '#preferences', '']
    ].filter(Boolean);
    const nDone = items.filter(x => x[2]).length, n0 = first ? nextLesson(first) : null;
    return `<p class="reading">${esc(tx('A few small things good students do on day one. None are required.', 'Algunas cosas que hacen los buenos estudiantes el primer día. Ninguna es obligatoria.'))}</p>
    <p class="small" role="status"><b>${nDone}</b> ${esc(tx(`of ${items.length} done`, `de ${items.length} hechas`))}</p>
    <ol class="steps enchecks">${items.map(([k, t, ok, href, extra], i) => `<li class="${ok ? 'done' : ''}"><span class="dot" aria-hidden="true">${ok ? '✓' : i + 1}</span><span>${esc(t)}${ok ? `<span class="sr"> (${esc(tx('done', 'hecho'))})</span>` : ''}${extra ? '<br>' + extra : ''}</span>
      ${href && !ok ? `<a class="btn sm quiet" href="${href}" data-act="enCheck" data-k="${k}">${esc(tx('Open', 'Abrir'))}<span class="sr"> ${esc(t)}</span></a>` : '<span></span>'}</li>`).join('')}</ol>
    ${enNav(e, first ? `<button class="btn" data-act="enFinish" data-go="#lesson-${esc(first.slug)}-${n0 === null ? 0 : n0}">${esc(tx(`Start my first class: ${first.title}`, `Empezar mi primera clase: ${first.title}`))}</button><button class="btn quiet" data-act="enFinish" data-go="#schedule">${esc(tx('Finish and see my schedule', 'Terminar y ver mi horario'))}</button>`
      : `<button class="btn" data-act="enFinish" data-go="#home">${esc(tx('Finish and go to my dashboard', 'Terminar e ir a mi panel'))}</button>`, {noLater:true})}`;
  }
};
function enTable(p, edit){
  return `<div class="tablewrap"><table class="entable"><caption class="sr">${esc(tx('My class schedule', 'Mi horario de clases'))}</caption><thead><tr><th scope="col">#</th><th scope="col">${esc(tx('Class', 'Clase'))}</th><th scope="col">${esc(tx('Dates', 'Fechas'))}</th><th scope="col">${esc(tx('Weekly pace', 'Ritmo semanal'))}</th>${edit ? `<th scope="col"><span class="sr">${esc(tx('Change order', 'Cambiar orden'))}</span></th>` : `<th scope="col">${esc(tx('Status', 'Estado'))}</th>`}</tr></thead><tbody>
  ${p.items.map((x, k) => { const pc = edit ? null : enPace(x);
    return `<tr><td>${k + 1}</td><td><b>${esc(x.c.title)}</b><br><span class="tiny muted">${esc(schName(schoolOf(x.c)))} · ~${x.hrs} h · ${nLessons(x.c)} ${esc(tx('lessons', 'lecciones'))}</span></td>
    <td class="small">${esc(enFmtDay(x.start))} – ${esc(enFmtDay(x.end))}<br><span class="tiny muted">${x.weeks} ${esc(tx(x.weeks === 1 ? 'week' : 'weeks', x.weeks === 1 ? 'semana' : 'semanas'))}</span></td>
    <td class="small">${x.lpw} ${esc(tx(x.lpw === 1 ? 'lesson' : 'lessons', x.lpw === 1 ? 'lección' : 'lecciones'))}<br><span class="tiny muted">~${x.hpw} h</span></td>
    ${edit ? `<td class="enord"><button class="btn sm quiet" data-act="enMove" data-k="${k}" data-d="-1" ${k ? '' : 'disabled'} aria-label="${esc(tx('Move ' + x.c.title + ' earlier', 'Mover ' + x.c.title + ' antes'))}">↑</button><button class="btn sm quiet" data-act="enMove" data-k="${k}" data-d="1" ${k < p.items.length - 1 ? '' : 'disabled'} aria-label="${esc(tx('Move ' + x.c.title + ' later', 'Mover ' + x.c.title + ' después'))}">↓</button><button class="btn sm ghost" data-act="enDrop" data-id="${esc(x.c.id)}" aria-label="${esc(tx('Remove ' + x.c.title, 'Quitar ' + x.c.title))}">✕</button></td>`
      : `<td><span class="enpill ${pc.k}">${esc(pc.t)}</span>${pc.k !== 'done' && pc.k !== 'soon' ? `<br><a class="link small" href="#lesson-${esc(x.c.slug)}-${nextLesson(x.c) === null ? 0 : nextLesson(x.c)}">${esc(tx('Next lesson', 'Siguiente lección'))}<span class="sr"> ${esc(x.c.title)}</span></a>` : ''}</td>`}</tr>`; }).join('')}
  </tbody></table></div>`;
}
function enExamWarn(p){
  const e = EN(), g = enGoal(); if (!e.date || !g || !g.exam) return '';
  const x = p.items.find(y => EXAMS[y.c.id]); if (!x) return '';
  return x.end > e.date ? `<p class="note small">${esc(tx(`${x.c.title} would finish on ${enFmtDay(x.end)}, after your date (${enFmtDay(e.date)}). Move it to the top, take fewer classes at once, or add hours.`, `${x.c.title} terminaría el ${enFmtDay(x.end)}, después de tu fecha (${enFmtDay(e.date)}). Súbela al principio, toma menos clases a la vez o agrega horas.`))}</p>`
    : `<p class="small ok-note">${esc(tx(`${x.c.title} finishes ${enFmtDay(x.end)}, before your date (${enFmtDay(e.date)}). Use the time left for timed practice exams.`, `${x.c.title} termina el ${enFmtDay(x.end)}, antes de tu fecha (${enFmtDay(e.date)}).`))}</p>`;
}

/* ---------- My class schedule (#schedule) ---------- */
V.schedule = () => {
  const e = EN(), p = enDone() || e.courses.length ? enPlan() : null;
  if (!p) return `<header class="pagehead"><h1 tabindex="-1">${esc(tx('My class schedule', 'Mi horario de clases'))}</h1><p class="muted lead">${esc(tx('You don\'t have a class schedule yet. Meet your counselor and set one up in a few minutes.', 'Todavía no tienes horario. Habla con tu consejero y arma uno en pocos minutos.'))}</p></header>
    <div class="row"><a class="btn" href="#enroll" data-act="enGo" data-k="${enDone() ? 3 : e.step}">${esc(tx('Start here', 'Empieza aquí'))}</a><a class="btn quiet" href="#explore">${esc(tx('Browse the catalog', 'Ver el catálogo'))}</a></div>`;
  const w = enWeekNow(), wk = Math.max(0, Math.min(p.weeks - 1, w)), active = p.items.filter(x => w >= x.startW && w < x.endW && !isDone(x.c));
  return `<header class="pagehead"><p class="eyebrow">${esc(tx('Term plan', 'Plan del periodo'))} · ${esc(enFmtDay(e.start))} – ${esc(enFmtDay(p.end))}</p><h1 tabindex="-1">${esc(tx('My class schedule', 'Mi horario de clases'))}</h1>
    <p class="muted lead">${w < 0 ? esc(tx(`Classes start ${enFmtDay(e.start)}. You can begin early any time.`, `Las clases empiezan el ${enFmtDay(e.start)}. Puedes empezar antes.`)) : w >= p.weeks ? esc(tx('Your planned term is over. Add classes or plan a new term with your counselor.', 'Tu periodo terminó. Agrega clases o planifica otro con tu consejero.')) : esc(tx(`Week ${w + 1} of ${p.weeks}. ${active.length} class${active.length === 1 ? '' : 'es'} in session.`, `Semana ${w + 1} de ${p.weeks}. ${active.length} clase${active.length === 1 ? '' : 's'} en curso.`))}</p></header>
  ${enTable(p, false)}
  <section class="sec"><h2 class="h3">${esc(tx(w >= 0 && w < p.weeks ? 'This week' : 'A typical week', w >= 0 && w < p.weeks ? 'Esta semana' : 'Una semana típica'))}</h2>${enWeek(p, wk)}</section>
  <div class="row noprint"><button class="btn" data-act="enGo" data-k="4">${esc(tx('Change my schedule', 'Cambiar mi horario'))}</button><button class="btn quiet" data-act="enGo" data-k="3">${esc(tx('Talk to my counselor again', 'Hablar otra vez con mi consejero'))}</button><button class="btn quiet" data-act="enIcs">${esc(tx('Add to my calendar', 'Agregar a mi calendario'))}</button><button class="btn ghost" data-act="print">${esc(tx('Print', 'Imprimir'))}</button></div>
  <p class="tiny muted">${esc(tx('Your schedule is a personal study plan saved on this device. It is not a registration with any school, and McLearn Media is not an accredited institution.', 'Tu horario es un plan de estudio personal guardado en este dispositivo. No es una inscripción en ninguna escuela, y McLearn Media no es una institución acreditada.'))}</p>`;
};

/* ---------- Actions ---------- */
const enRedraw = () => { save(); if (location.hash !== '#enroll') location.hash = 'enroll'; else { render(); const h = $('#ensh'); if (h) h.focus(); } };
Object.assign(A, {
  enGo(b){ const e = EN(); e.step = Math.max(0, Math.min(EN_STEPS.length - 1, +b.dataset.k)); e.seen = Math.max(e.seen, e.step); enRedraw(); },
  enLater(){ save(); location.hash = 'home'; toast(tx('Saved. Pick up where you left off from Start here.', 'Guardado. Continúa desde Empieza aquí.')); },
  enSkip(){ const e = EN(); e.skipped = true; save(); location.hash = 'home'; toast(tx('No problem. Start here is always in the menu.', 'Sin problema. Empieza aquí siempre está en el menú.')); },
  enPick(t){ const e = EN(), id = t.dataset.id; e.shortlist = t.checked ? [...new Set([...e.shortlist, id])] : e.shortlist.filter(x => x !== id); if (t.checked && enGoal() && !e.courses.includes(id)) e.courses.push(id); save(); redraw(); },
  enCourse(t){ const e = EN(), id = t.dataset.id; e.courses = t.checked ? [...new Set([...e.courses, id])] : e.courses.filter(x => x !== id); e.cleared = !e.courses.length; save(); redraw(); },
  enMove(b){ const e = EN(), k = +b.dataset.k, j = k + +b.dataset.d, ids = enPlan().items.map(x => x.c.id); if (j < 0 || j >= ids.length) return; [ids[k], ids[j]] = [ids[j], ids[k]]; e.courses = ids; save(); redraw(); },
  enDrop(b){ const e = EN(); e.courses = e.courses.filter(x => x !== b.dataset.id); save(); redraw(); },
  enLoad(t){ EN().load = +t.value || 0; save(); redraw(); },
  enHours(t){ EN().hours = +t.value || 5; save(); redraw(); },
  enStyle(b){ S.tutorStyle = b.dataset.id; save(); redraw(); toast(tx('Teaching style saved.', 'Estilo guardado.')); },
  enCheck(b){ EN().check[b.dataset.k] = true; save(); location.hash = b.getAttribute('href').slice(1); },
  enIcs(){ enIcs(); },
  enFinish(b){ enFinish(); location.hash = b.dataset.go || 'home'; }
});
function enFinish(){
  const e = EN(), g = enGoal(), first = !e.done; e.done = true; e.doneAt = e.doneAt || new Date().toISOString(); e.seen = EN_STEPS.length - 1;
  if (g) {
    if (EN_GOAL_AIM[g.id]) S.aim = EN_GOAL_AIM[g.id];
    if (!S.goals.some(x => x.text === g.label)) S.goals.unshift({id:uid(), text:g.label, due:e.date || '', done:false, created:new Date().toISOString()});
    const rp = S.regionalPlan; rp.targetCredential = rp.targetCredential || g.label; if (e.state && e.state !== 'Outside the U.S.') rp.jurisdictionName = rp.jurisdictionName || e.state;
    if (e.date) { const x = e.courses.map(byId).find(c => c && EXAMS[c.id]); if (x && !S.examDate[x.id]) S.examDate[x.id] = e.date; }
  }
  S.regionalPlan.bundledCourses = [...new Set([...S.regionalPlan.bundledCourses, ...e.courses])];
  if (!S.dailyGoal) S.dailyGoal = 3;
  if (first) log(tx('Finished enrollment: ', 'Inscripción terminada: ') + e.courses.map(byId).filter(Boolean).map(c => c.title).join(', '));
  save(); toast(tx('You\'re all set. Welcome to class!', '¡Todo listo! Bienvenido a clase.'));
}
document.addEventListener('submit', ev => { const f = ev.target, k = f.dataset.form; if (k !== 'enReg' && k !== 'enCounsel') return; ev.preventDefault();
  const d = Object.fromEntries(new FormData(f)), e = EN();
  if (k === 'enReg') {
    const nm = String(d.name || '').trim().slice(0, 40); if (nm) S.name = nm;
    e.role = d.role || e.role || ''; e.age = d.age || e.age || ''; e.hours = Math.min(40, Math.max(1, +d.hours || 5)); e.time = /^\d\d:\d\d$/.test(d.time) ? d.time : '18:00';
    e.start = /^\d{4}-\d\d-\d\d$/.test(d.start) ? d.start : localDay();
    const days = EN_DAYS.map(x => x[0]).filter(v => d['d_' + v]); e.days = days.length ? days : ['MO', 'WE', 'FR'];
    if (e.age === 'u13') S.tutorCloud = false;
    if (!e.regAt) { e.regAt = new Date().toISOString(); log(tx('Registered a student profile', 'Registró un perfil de estudiante')); }
    e.step = 1; e.seen = Math.max(e.seen, 1); enRedraw(); return;
  }
  const changed = e.goal !== d.goal; e.goal = d.goal; e.state = d.state || ''; e.date = d.date || '';
  if (changed) { e.courses = []; e.cleared = false; }
  save(); render(); const m = document.querySelectorAll('.enmsg'); if (m.length) { const last = m[m.length - 1]; last.setAttribute('tabindex', '-1'); last.focus(); }
});

/* Calendar file: one weekly event per class, on the study days, for the weeks it runs. Times are "floating" (local). */
function enIcs(){
  const e = EN(), p = enPlan(); if (!p) { toast(tx('Set up a schedule first.', 'Primero arma un horario.')); return; }
  const days = EN_DAYS.filter(d => e.days.includes(d[0])), mins = Math.max(15, Math.round(p.H * 60 / Math.max(1, days.length) / 5) * 5);
  const ymd = s => s.replace(/-/g, ''), [hh, mm] = e.time.split(':').map(Number), pad = n => String(n).padStart(2, '0');
  const slot = Math.max(15, Math.round(mins / p.load / 5) * 5), stamp = new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d+/, '');
  const escI = t => String(t).replace(/[\\;,]/g, m => '\\' + m).replace(/\n/g, '\\n');
  const L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//McLearn Media//Learning Headquarters//EN', 'CALSCALE:GREGORIAN'];
  p.items.forEach((x, k) => {
    // Classes in session share each study session: each gets its share of the time, back to back.
    const off = (k % p.load) * slot, st = new Date(2000, 0, 1, hh, mm + off), en = new Date(2000, 0, 1, hh, mm + off + slot);
    let first = x.start; for (let i = 0; i < 7; i++) { const d = enAddDays(x.start, i), wd = ['SU', 'MO', 'TU', 'WE', 'TH', 'FR', 'SA'][new Date(d + 'T00:00').getDay()]; if (e.days.includes(wd)) { first = d; break; } }
    L.push('BEGIN:VEVENT', `UID:${x.c.id}-${ymd(e.start)}@mclearn-learn`, `DTSTAMP:${stamp}`, `DTSTART:${ymd(first)}T${pad(st.getHours())}${pad(st.getMinutes())}00`, `DTEND:${ymd(first)}T${pad(en.getHours())}${pad(en.getMinutes())}00`,
      `RRULE:FREQ=WEEKLY;BYDAY=${days.map(d => d[0]).join(',')};UNTIL=${ymd(x.end)}T235959`, `SUMMARY:${escI('Study: ' + x.c.title)}`,
      `DESCRIPTION:${escI(`McLearn class plan: about ${x.lpw} lesson${x.lpw === 1 ? '' : 's'} a week. Open ${location.origin + location.pathname}#course-${x.c.slug}`)}`, 'END:VEVENT');
  });
  L.push('END:VCALENDAR');
  const blob = new Blob([L.join('\r\n') + '\r\n'], {type:'text/calendar'}), url = URL.createObjectURL(blob), a = document.createElement('a');
  a.href = url; a.download = 'mclearn-class-schedule.ics'; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 1000);
  toast(tx('Calendar file created. Open it to add your study times to your calendar.', 'Archivo de calendario creado. Ábrelo para agregar tus horas de estudio.'));
}

/* ---------- The tutor follows the chosen teaching style ---------- */
const enStyleNote = () => { const s = TSTYLES.find(x => x.id === S.tutorStyle); return s ? '\n\nTEACHING STYLE (chosen by the learner): ' + s.prompt : ''; };
if (typeof askDevice === 'function') { const _ad = askDevice; askDevice = function(sys, prompt, o){ return _ad.call(this, sys + enStyleNote(), prompt, o); }; }
if (typeof askCloud === 'function') { const _ac = askCloud; askCloud = function(c, ctx, msgs, o){ return _ac.call(this, c, (ctx || '') + enStyleNote(), msgs, o); }; }

/* ---------- Home and menu ---------- */
/* Brand-new learners see "Start here" as the main step on Home; a learner part-way through sees "Continue";
   enrolled learners see this week's classes. Learners with progress from before are never sent through it. */
if (typeof homeFocus === 'function') {
  const _hf = homeFocus;
  homeFocus = function(r){
    const e = S.enroll || {}, fresh = !S.completedLessons.length && !S.questionAttempts && !courses.some(c => prog(c.id).started);
    if (!enDone() && !e.skipped && !S.aim && fresh) {
      const going = +e.step > 0 || e.regAt;
      return `<div class="focus next enfocus"><p class="eyebrow">${esc(tx('Start here', 'Empieza aquí'))}</p><b>${esc(going ? tx(`Continue your first day: step ${(+e.step || 0) + 1} of ${EN_STEPS.length}`, `Continúa tu primer día: paso ${(+e.step || 0) + 1} de ${EN_STEPS.length}`) : tx('Start school the right way, in 7 short steps', 'Empieza bien, en 7 pasos cortos'))}</b>
        <span>${esc(tx('Register, see every class, meet your counselor, set your class schedule, choose your professor and tutor, then start your first class.', 'Regístrate, mira las clases, habla con tu consejero, arma tu horario, elige profesor y tutor, y empieza tu primera clase.'))}</span>
        <div class="row"><a class="btn on-dark" href="#enroll">${esc(going ? tx('Continue', 'Continuar') : tx('Begin enrollment', 'Empezar la inscripción'))} ${ico('arrow')}</a><button class="btn ghost on-dark" data-act="tour">${esc(tx('Take the 1-minute tour', 'Recorrido de 1 minuto'))}</button></div>
        <p class="tiny enalt"><button class="link ilink on-dark" data-act="aimGo">${esc(tx('Or just choose a goal and start learning', 'O solo elige una meta y empieza'))}</button></p></div>`;
    }
    return _hf.apply(this, arguments);
  };
}
AFTER.push(() => {
  const h = location.hash.slice(1) || 'home';
  if (h === 'home' && enDone() && !$('#homesched')) { const p = enPlan(), b = $('#main .bento');
    if (p && b) { const w = enWeekNow(), act = p.items.filter(x => w >= x.startW && w < x.endW && !isDone(x.c)).slice(0, 3);
      b.insertAdjacentHTML('afterend', `<section class="sec" id="homesched"><div class="sech"><div><h2>${esc(tx('My classes this week', 'Mis clases esta semana'))}</h2><p>${esc(w < 0 ? tx(`Classes start ${enFmtDay(EN().start)}.`, `Las clases empiezan el ${enFmtDay(EN().start)}.`) : w >= p.weeks ? tx('Your planned term is over.', 'Tu periodo terminó.') : tx(`Week ${w + 1} of ${p.weeks}`, `Semana ${w + 1} de ${p.weeks}`))}</p></div><a class="link" href="#schedule">${esc(tx('My class schedule', 'Mi horario'))}</a></div>
        ${act.length ? `<div class="enhome">${act.map(x => { const pc = enPace(x), n = nextLesson(x.c); return `<a class="tile enclass ${schoolOf(x.c).tint}" href="#lesson-${esc(x.c.slug)}-${n === null ? 0 : n}"><b>${esc(x.c.title)}</b><span class="enpill ${pc.k}">${esc(pc.t)}</span><small class="muted">${esc(tx(`${x.lpw} lesson${x.lpw === 1 ? '' : 's'} a week`, `${x.lpw} lección${x.lpw === 1 ? '' : 'es'} por semana`))}</small></a>`; }).join('')}</div>` : `<p class="muted">${esc(tx('No classes in session this week.', 'No hay clases esta semana.'))} <a href="#schedule">${esc(tx('See my schedule', 'Ver mi horario'))}</a></p>`}</section>`); } }
  if (h === 'enroll' || h === 'schedule') { const ns = $('#main > .nextstep'); if (ns) ns.remove(); }
  if (h === 'enroll') { const g = $('#main .enstepper [aria-current=step]'); if (g && g.scrollIntoView && window.innerWidth < 700) g.scrollIntoView({block:'nearest', inline:'center'}); }
});
/* The main menu shows "Start here" until enrollment is done, then "My schedule". */
if (typeof campusNav === 'function') {
  const _cn = campusNav;
  campusNav = function(groups, extra, links){
    const k = enDone() ? ['schedule', 'My schedule'] : ['enroll', 'Start here'];
    return _cn.apply(this, arguments).replace(/(<div class="nav navmain"><a href="#home">[\s\S]*?<\/a>)/, `$1<a href="#${k[0]}">${ico(k[0])}<span>${esc(navT(k[1]))}</span></a>`);
  };
  /* After finishing, rebuild the menu once so it shows "My schedule". */
  window.addEventListener('hashchange', () => { const want = enDone() ? '#schedule' : '#enroll', nav = $('#nav .navmain');
    if (nav && !nav.querySelector(`a[href="${want}"]`)) { $('#nav').innerHTML = campusNav(NAVG, NAVX, navLinks); } });
}
