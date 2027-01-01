/* ===================== Campus: the 2028 layout (campus.js, y28.css) =====================
   McLearn is organized like a campus: six schools, each with its own front page (#schools, #schools/<id>).
   This file also draws the new navigation (a short main menu with everything else under More), the
   bento-style Home dashboard, the Study help hub (#studyhelp) and the search palette (Ctrl+K, / or the
   search button in the top bar). It is built in LAST (see buildpage.py), so it wraps what came before.
   Every older screen and link still works: nothing here removes a route.
   To move a course to another school, edit SCHOOLS below. A course that is in no school is placed by its
   division (academic -> College and Career Prep, original -> Humanities and Life, finance -> Business and Money),
   so a new course never disappears. */
const SCHOOLS = [
  {id:'education', icon:'academic', tint:'s-edu', name:['School of Education', 'Escuela de Educación'],
    blurb:['Teacher licensing exams, reading certification and National Board preparation.', 'Exámenes de licencia docente, certificación de lectura y preparación para National Board.'],
    ids:['praxis5752', 'praxis5001', 'praxis_plt', 'for890', 'praxis5205', 'praxis5355', 'praxis5358', 'praxis5362', 'praxis5412', 'nbpts_ens', 'nbpts_ens_portfolio', 'nbpts_gifted'],
    tools:[['roadmap', 'My exam roadmap'], ['testday', 'Test-day toolkit'], ['classkit', 'Class kit (printables)']]},
  {id:'prep', icon:'target', tint:'s-prep', name:['College and Career Prep', 'Preparación universitaria y profesional'],
    blurb:['ACT, Digital SAT, WorkKeys, civil service exams for government jobs and the AI skills employers ask for.', 'ACT, SAT digital, WorkKeys, exámenes de servicio civil para empleos de gobierno y las habilidades de IA que piden los empleadores.'],
    ids:['act', 'sat', 'workkeys', 'civil_service'],
    tools:[['govjobs', 'Government jobs in my state'], ['aidfinder', 'Grant and scholarship finder'], ['mystate', 'My state'], ['testday', 'Test-day toolkit']]},
  {id:'trades', icon:'trades', tint:'s-trade', name:['School of Skilled Trades', 'Escuela de Oficios Calificados'],
    blurb:['Jobsite safety, carpentry and construction, electrical, plumbing and heating and air: safety, code, hands-on theory and preparation for OSHA classes and your state\'s license exams. Preparation only; cards and licenses come from authorized trainers and your state.', 'Seguridad en la obra, carpintería y construcción, electricidad, plomería y climatización: seguridad, códigos, teoría práctica y preparación para las clases de OSHA y los exámenes de licencia de tu estado. Solo preparación; las tarjetas y licencias las otorgan instructores autorizados y tu estado.'],
    ids:['jobsite_safety', 'carpentry', 'electrician', 'plumbing', 'hvac', 'automotive', 'industrial', 'utility', 'welding'],
    tools:[['mystate', 'My state'], ['testday', 'Test-day toolkit'], ['portfolio', 'My portfolio']],
    /* "Four things we keep separate": shown as a box under the school's header. Each row: [title EN, title ES, text EN, text ES]. */
    keep:[['McLearn learning', 'Aprendizaje en McLearn', 'Free online lessons, practice questions, practice exams and projects you study at your own pace. Finishing earns a McLearn Course Completion Record, not a credential.', 'Lecciones en línea gratis, preguntas y exámenes de práctica y proyectos a tu ritmo. Al terminar recibes un Registro de Finalización de McLearn, no una credencial.'],
      ['Industry certification preparation', 'Preparación para certificaciones de la industria', 'Some McLearn courses help you prepare for industry credentials, such as the EPA Section 608 exam. The organization that issues a credential runs its own exam or training; OSHA 10 and 30 cards come only from an OSHA-authorized trainer.', 'Algunos cursos de McLearn te ayudan a prepararte para credenciales de la industria, como el examen EPA Sección 608. La organización que emite cada credencial dirige su propio examen o capacitación; las tarjetas OSHA 10 y 30 solo las da un instructor autorizado por OSHA.'],
      ['Apprenticeship and practical training', 'Aprendizaje práctico y prácticas supervisadas', 'Hands-on hours come from a registered apprenticeship, an employer or a school, with a qualified person supervising and signing off your work. McLearn courses do not count as apprenticeship hours.', 'Las horas prácticas vienen de un programa de aprendizaje registrado, un empleador o una escuela, con una persona calificada que supervisa y aprueba tu trabajo. Los cursos de McLearn no cuentan como horas de aprendizaje.'],
      ['Government licensing', 'Licencias del gobierno', 'Trade licenses are issued by your state, and sometimes your city or county, after you meet their experience and exam rules. Check yours on My state.', 'Las licencias de oficio las otorga tu estado, y a veces tu ciudad o condado, cuando cumples sus requisitos de experiencia y examen. Revisa los tuyos en Mi estado.']]},
  {id:'business', icon:'finance', tint:'s-biz', name:['School of Business and Money', 'Escuela de Negocios y Dinero'],
    blurb:['Start and lead a business, and manage money for life: budgets, credit, college, investing and taxes.', 'Empieza y dirige un negocio, y maneja tu dinero: presupuesto, crédito, universidad, inversión e impuestos.'],
    ids:['entrepreneurship', 'leadership', 'management', 'small_biz_money', 'financial_literacy', 'money_basics', 'credit_debt', 'college_pay', 'investing_basics', 'taxes101'],
    tools:[['moneytools', 'Money tools'], ['aidfinder', 'Grant and scholarship finder']]},
  {id:'arts', icon:'original', tint:'s-arts', name:['School of Creative Arts', 'Escuela de Artes Creativas'],
    blurb:['Film, music and writing, taught through real projects you can finish and share.', 'Cine, música y escritura, con proyectos reales que puedes terminar y compartir.'],
    ids:['filmmaking', 'music', 'publishing'], tools:[['reading', 'Reading Room'], ['portfolio', 'My portfolio']]},
  {id:'humanities', icon:'book', tint:'s-hum', name:['School of Humanities and Life', 'Escuela de Humanidades y Vida'],
    blurb:['History, culture, civics, faith and understanding people: U.S. citizenship and green card prep, Black history, and ministry and preaching.', 'Historia, cultura, civismo, fe y comprender a las personas: preparación para la ciudadanía y la residencia permanente, historia afroamericana, y ministerio y predicación.'],
    ids:['citizenship', 'black_history', 'ministry'], tools:[['reading', 'Reading Room'], ['professor', 'Virtual professor']]},
  {id:'health', icon:'health', tint:'s-health', name:['Healthcare and Nursing Academy', 'Academia de Salud y Enfermería'],
    blurb:['Start with medical terminology, then prepare for healthcare careers and their knowledge exams, including CNA prep and short foundations for nursing, allied health and healthcare technology. Hands-on training and licensure come from approved programs and the appropriate authority.', 'Empieza con terminología médica y luego prepárate para carreras de salud y sus exámenes, comenzando con asistente de enfermería (CNA). La práctica y las licencias vienen de programas aprobados y de tu estado.'],
    ids:['medterm', 'cna', 'adn', 'billing_coding', 'biomed_tech', 'bloodborne', 'bsn', 'community_health', 'dental_assistant', 'ekg', 'ems', 'health_admin', 'hipaa', 'home_health', 'imaging', 'lab_tech', 'long_term_care', 'lpn', 'medical_assistant', 'mental_health', 'ot', 'patient_care_tech', 'patient_rights', 'patient_safety', 'pharmacy_tech', 'phlebotomy', 'pt', 'respiratory', 'rn', 'rn_bsn', 'sterile_processing', 'surgical_tech'], tools:[['mystate', 'My state'], ['roadmap', 'My exam roadmap'], ['testday', 'Test-day toolkit']]},
  {id:'wellness', icon:'health', tint:'s-well', name:['School of Wellness and Neurodiversity', 'Escuela de Bienestar y Neurodiversidad'],
    blurb:['Mental health, substance use and recovery, living with both at once, and autism: how to notice, how to cope, how to get help and how to help someone else. Education, not medical care.', 'Salud mental, uso de sustancias y recuperación, vivir con ambas cosas y autismo: cómo notar, sobrellevar, pedir ayuda y ayudar a otros. Educación, no atención médica. Los cursos están en inglés.'],
    ids:['mental_wellness', 'substance_recovery', 'autism'], tools:[['wellcenter', 'Wellness Center'], ['gethelp', 'Get help'], ['wellness', 'Applied classes and labs']]},
  {id:'technology', icon:'tools', tint:'s-prep', name:['Technology and Digital Careers','Tecnología y carreras digitales'],
    blurb:['The McLearn School of Technology: start with the full Computer and IT Fundamentals course (CompTIA Tech+ prep), then IT support, networking, cybersecurity, data, software, cloud, AI and project foundations. Certification prep is independent education; McLearn does not issue industry certifications.','La Escuela de Tecnología de McLearn: empiece con el curso completo de Fundamentos de computación y TI (preparación para CompTIA Tech+) y siga con soporte, redes, ciberseguridad, datos, software, nube, IA y proyectos. La preparación es educación independiente; McLearn no otorga certificaciones.'],
    ids:['tech_plus', 'ai', 'prompting', 'cloud_foundations', 'cybersecurity', 'data_analytics', 'database', 'it_support', 'networking', 'project_management', 'web_dev'], tools:[['careers','Discover your career path'], ['pathway','My pathway'], ['portfolio','My portfolio']]},
  {id:'family', icon:'family', tint:'s-fam', name:['Family and Homeschool', 'Familia y educación en casa'],
    blurb:['Plan a homeschool year, keep records and choose courses for the whole family.', 'Planifica un año de educación en casa, lleva registros y elige cursos para toda la familia.'],
    ids:[], picks:['money_basics', 'black_history', 'autism', 'publishing'],
    tools:[['grades', 'Grades, Pre-K to 12'], ['k12', 'Pre-K to 12 practice'], ['homeschool', 'Homeschool'], ['homelaw', 'Homeschool rules by state'], ['homecover', 'Homeschool subjects and gaps'], ['packs', 'Study packs']]}
];
const SCH_DEFAULT = {academic:'prep', original:'humanities', finance:'business'};
const schName = s => tx(s.name[0], s.name[1]), schBlurb = s => tx(s.blurb[0], s.blurb[1]);
const schoolOf = c => SCHOOLS.find(s => s.ids.includes(c.id)) || SCHOOLS.find(s => s.id === SCH_DEFAULT[c.division]) || SCHOOLS[1];
const schCourses = s => s.id === 'family' ? s.picks.map(byId).filter(Boolean) : courses.filter(c => schoolOf(c) === s);
Object.assign(I, {
  schools:'<path d="M3 21h18M5 21V10l7-5 7 5v11"/><path d="M9 21v-5h6v5M12 9.5v.01"/>',
  studyhelp:'<path d="M12 3a6 6 0 0 0-3.5 10.9V17h7v-3.1A6 6 0 0 0 12 3z"/><path d="M9.5 21h5"/>',
  more:'<circle cx="5" cy="12" r="1.5"/><circle cx="12" cy="12" r="1.5"/><circle cx="19" cy="12" r="1.5"/>',
  search:'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>', target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
  health:'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/><path d="M12 9v5M9.5 11.5h5"/>',
  book:'<path d="M4 4h6a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H4z"/><path d="M20 4h-6a3 3 0 0 0-3 3"/><path d="M20 4v14h-7"/>',
  trades:'<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
  family:'<circle cx="8" cy="7" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M2 20c0-3.3 2.7-6 6-6s6 2.7 6 6M13 20c.3-2.6 1.9-4.6 4-4.6s3.7 2 4 4.6"/>',
  finance:'<circle cx="12" cy="12" r="9"/><path d="M15 9.5c-.6-1-1.7-1.5-3-1.5-1.7 0-3 .9-3 2.2 0 3 6 1.6 6 4.6 0 1.3-1.3 2.2-3 2.2-1.4 0-2.5-.6-3.1-1.6M12 6v2M12 16v2"/>',
  spark:'<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
  arrow:'<path d="M5 12h14M13 6l6 6-6 6"/>'
});
I.wellness=I.health;
NAV.push(['schools', 'Schools'], ['studyhelp', 'Study help'], ['wellness', 'Mental health & wellness']);
const ES_NAV = {'Home':'Inicio', 'Schools':'Escuelas', 'Course catalog':'Catálogo de cursos', 'Practice':'Práctica', 'Study help':'Ayuda para estudiar', 'My progress':'Mi progreso', 'My account':'Mi cuenta', 'More':'Más', 'Everything else':'Todo lo demás', 'Learn':'Aprender', 'Mental health & wellness':'Salud mental y bienestar'};
const navT = t => tx(t, ES_NAV[t] || t);

/* ---------- Navigation ---------- */
/* Called from Boot in app.js. groups = the older five areas, kept whole under More so every link stays one click away. */
function campusNav(groups, extra, links){
  const cur = (location.hash.slice(1).split(/[\/-]/)[0]) || 'home', inSchool = cur === 'schools';
  const main = [['home', 'Home'], ['schools', 'Schools'], ['explore', 'Course catalog'], ['wellness', 'Mental health & wellness'], ['jobs', 'Jobs and careers'], ['practice', 'Practice'], ['studyhelp', 'Study help'], ['learning', 'My progress'], ['account', 'My account']];
  const a = ([k, t]) => `<a href="#${k}">${ico(I[k] ? k : k === 'account' ? 'settings' : 'home')}<span>${navT(t)}</span></a>`;
  const sub = `<div class="nav navsub${inSchool ? ' open' : ''}" aria-label="${esc(tx('Schools', 'Escuelas'))}">${SCHOOLS.map(s => `<a href="#schools/${s.id}" class="${s.tint}"><i aria-hidden="true"></i><span>${esc(schName(s))}</span></a>`).join('')}</div>`;
  const more = groups.map(([h, ks]) => `<div class="navh">${h}</div><div class="nav">${links(ks)}</div>`).join('');
  const openMore = !inSchool && !main.some(m => m[0] === cur) && groups.some(g => g[1].includes(cur));
  return `<div class="nav navmain">${main.slice(0, 2).map(a).join('')}${sub}${main.slice(2).map(a).join('')}</div>
  <details class="navmore"${openMore ? ' open' : ''}><summary class="navh">${ico('more')}<span>${navT('More')}</span></summary><p class="tiny muted navxp">${esc(tx('Every tool and page in McLearn', 'Todas las herramientas y páginas de McLearn'))}</p>${more}</details>
  <details class="navx"${extra[1].includes(cur) ? ' open' : ''}><summary class="navh">${extra[0]}</summary><p class="tiny muted navxp">For teachers, tutors and course authors</p><div class="nav">${links(extra[1])}</div></details>`;
}
const campusTabs = () => [['home', 'Home', 'home'], ['schools', 'Learn', 'schools'], ['practice', 'Practice', 'practice'], ['learning', 'My progress', 'learning'], ['account', 'My account', 'settings']]
  .map(([k, t, i]) => `<a href="#${k}">${ico(i)}<span>${navT(t)}</span></a>`).join('');

/* ---------- Home: a bento dashboard ---------- */
function homeToday(){
  const n = typeof todayCount === 'function' ? todayCount() : 0, g = typeof dailyGoal === 'function' ? dailyGoal() : 3, p = Math.min(100, Math.round(n / g * 100)), st = streak();
  return `<div class="tile b-today"><p class="eyebrow">${esc(tx('Today', 'Hoy'))}</p>
    <div class="today-row">${ring(p, tx(`Today's goal: ${Math.min(n, g)} of ${g} activities`, `Meta de hoy: ${Math.min(n, g)} de ${g} actividades`), 'lg')}
    <div><b class="bignum">${Math.min(n, g)}<small>/${g}</small></b><span class="muted small">${esc(tx('activities toward today\'s goal', 'actividades hacia la meta de hoy'))}</span></div></div>
    <p class="small streakline">${st ? `<span class="flame" aria-hidden="true"></span><b>${st}</b> ${esc(tx(st === 1 ? 'day in a row' : 'days in a row', st === 1 ? 'día seguido' : 'días seguidos'))}` : esc(tx('Study today to start a streak.', 'Estudia hoy para empezar una racha.'))}</p>
    <a class="link small" href="#achievements">${esc(tx('Streaks and badges', 'Rachas e insignias'))}</a></div>`;
}
function homeFocus(r){
  if (r) {
    const href = r.practice ? `#practice-${r.c.slug}` : `#lesson-${r.c.slug}-${r.i}`, go = r.practice ? tx('Start practice', 'Empezar práctica') : prog(r.c.id).started ? tx('Continue', 'Continuar') : tx('Start', 'Empezar');
    return `<div class="focus next"><p class="eyebrow">${esc(tx('Your next step', 'Tu siguiente paso'))}</p><b>${esc(r.why)}</b><span>${esc(r.label)}</span>
      <div class="row"><a class="btn on-dark" href="${href}">${esc(go)} ${ico('arrow')}</a><a class="btn ghost on-dark" href="#pathway">${esc(tx('See my pathway', 'Ver mi ruta'))}</a></div></div>`;
  }
  if (courses.every(isDone)) return `<div class="focus next"><b>${esc(tx('You finished every course here.', 'Terminaste todos los cursos.'))}</b><span>${esc(tx('Review with practice, or explore a new school.', 'Repasa con práctica o explora otra escuela.'))}</span></div>`;
  return `<div class="focus next"><p class="eyebrow">${esc(tx('Start here', 'Empieza aquí'))}</p><b>${esc(tx('Your next step: choose your goal', 'Tu siguiente paso: elige tu meta'))}</b><span>${esc(tx('Pick what you want to accomplish below and we\'ll point you to your first lesson.', 'Elige abajo lo que quieres lograr y te llevaremos a tu primera lección.'))}</span>
    <div class="row"><button class="btn on-dark" data-act="aimGo">${esc(tx('Choose my goal', 'Elegir mi meta'))}</button><button class="btn ghost on-dark" data-act="tour">${esc(tx('Take the 1-minute tour', 'Recorrido de 1 minuto'))}</button></div></div>`;
}
function schoolTile(s, big){
  const list = schCourses(s), n = list.length, done = list.filter(c => prog(c.id).started).length;
  return `<a class="school ${s.tint}${big ? ' big' : ''}" href="#schools/${s.id}"><span class="sch-ico" aria-hidden="true">${ico(s.icon)}</span>
    <b>${esc(schName(s))}</b><span class="sch-b">${esc(schBlurb(s))}</span>
    <span class="sch-n">${s.id === 'family' ? esc(tx('Homeschool tools + family picks', 'Herramientas y cursos para la familia')) : esc(tx(`${n} course${n === 1 ? '' : 's'}`, `${n} curso${n === 1 ? '' : 's'}`))}${done ? ` · ${esc(tx(`${done} started`, `${done} empezado${done === 1 ? '' : 's'}`))}` : ''}</span><span class="sch-go" aria-hidden="true">${ico('arrow')}</span></a>`;
}
const schoolGrid = () => `<div class="schools">${SCHOOLS.map(s => schoolTile(s)).join('')}</div>`;
V.home = () => {
  const r = recommend(), started = courses.filter(c => prog(c.id).started && !isDone(c)), isNew = !S.completedLessons.length && !S.questionAttempts;
  const gr = typeof greetHome === 'function' ? greetHome() : {h:S.name ? `Welcome back, ${esc(S.name)}.` : 'Welcome to your learning headquarters.', sub:''};
  const daysSince = S.lastBackup ? (Date.now() - new Date(S.lastBackup)) / 864e5 : Infinity, remind = S.activity.length >= 5 && daysSince > 14;
  const goalsDone = S.goals.filter(g => g.done).length, nAll = courses.reduce((n, c) => n + nLessons(c), 0);
  const gift = typeof giftReady === 'function' && giftReady() && S.activity.length ? `<a class="giftbar noprint" href="#rewards">🎁 ${S.welcomeBack ? 'Welcome back! A bonus gift is' : 'Your daily gift is'} waiting. Open it in Rewards.</a>` : '';
  const date = new Date().toLocaleDateString(esUI() ? 'es' : 'en-US', {weekday:'long', month:'long', day:'numeric'});
  const stat = (k, label, val, small, href) => `<a class="tile b-stat stat" href="#${href}"><span class="stat-ico" aria-hidden="true">${ico(k)}</span><span>${esc(label)}</span><b>${val}</b><small>${small}</small></a>`;
  return `${remind ? `<p class="note row" style="justify-content:space-between;margin-bottom:16px"><span><b>Protect your progress.</b> ${S.lastBackup ? 'Your last backup was ' + Math.floor(daysSince) + ' days ago.' : 'You have not made a backup yet.'} Progress is saved only in this browser.</span><a class="btn sm" href="#preferences">Back up now</a></p>` : ''}${gift}
  <section class="bento" aria-label="${esc(tx('Your dashboard', 'Tu panel'))}">
    <div class="tile b-hero"><div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div>
      <p class="eyebrow">${esc(date)} · McLearn Media</p><h1 tabindex="-1" class="greet">${gr.h}</h1>${gr.sub}
      ${S.name ? '' : `<form class="namef" data-form="name"><label class="sr" for="nm">Your first name</label><input id="nm" name="name" maxlength="40" placeholder="${esc(tx('What should we call you?', '¿Cómo te llamamos?'))}" autocomplete="given-name"><button class="btn on-dark">${esc(tx('Save', 'Guardar'))}</button></form>`}
      ${homeFocus(r)}
      ${S.activity.length && V.goodbye ? '<p class="byel"><a class="btn ghost sm on-dark" href="#goodbye">Done for today</a></p>' : ''}
    </div>
    ${homeToday()}
    ${isNew ? `<a class="tile b-ask" href="#studyhelp"><span class="stat-ico" aria-hidden="true">${ico('studyhelp')}</span><b>${esc(tx('Stuck? Get study help', '¿Atascado? Pide ayuda'))}</b><small>${esc(tx('Coach, tutor, professor and counselor in one place', 'Entrenador, tutor, profesor y consejero en un solo lugar'))}</small></a>`
      : `<div class="stats tilestats">${stat('learning', tx('Lessons completed', 'Lecciones completadas'), S.completedLessons.length, `of ${nAll} in ${courses.length} courses`, 'learning')}
      ${stat('practice', tx('Practice questions', 'Preguntas de práctica'), S.questionAttempts, S.questionAttempts ? accuracy() + '% correct' : 'None answered yet', 'practice')}
      ${stat('pathway', tx('Study time', 'Tiempo de estudio'), fmtMin(totalMin()), streak() ? `${streak()}-day streak` : 'Start a streak today', 'insights')}
      ${stat('portfolio', tx('Learning goals', 'Metas de aprendizaje'), `${goalsDone}/${S.goals.length}`, 'completed', 'pathway')}</div>`}
  </section>
  ${aimBox()}
  ${started.length ? `<section class="sec"><div class="sech"><div><h2>${esc(tx('Continue learning', 'Continúa aprendiendo'))}</h2><p>${esc(tx('Pick up where you left off.', 'Retoma donde lo dejaste.'))}</p></div><a class="link" href="#learning">${esc(tx('My learning', 'Mi aprendizaje'))}</a></div><div class="grid">${started.slice(0, 3).map(card).join('')}</div></section>` : ''}
  <section class="sec"><div class="sech"><div><h2>${esc(tx('Learning academies, one campus', 'Academias, un campus'))}</h2><p>${esc(tx(`${courses.length} complete courses, organized the way a university is.`, `${courses.length} cursos completos, organizados como una universidad.`))}</p></div><a class="link" href="#schools">${esc(tx('All schools', 'Todas las escuelas'))}</a></div>${schoolGrid()}</section>
  ${isNew ? `<section class="sec divs3" aria-label="${esc(tx('Three learning divisions', 'Tres divisiones'))}"><div class="divs">${['academic', 'original', 'finance'].map(d => `<div class="div ${DIVCLS(d)}"><h3>${DIV[d].name}</h3><p>${DIV[d].blurb}</p><a class="btn quiet" href="#${d}">Browse ${courses.filter(c => c.division === d).length} courses</a></div>`).join('')}</div></section>` : ''}
  <section class="sec"><div class="sech"><div><h2>${esc(tx('Recommended for you', 'Recomendado para ti'))}</h2><p>${S.path || S.interests.length ? 'Based on your pathway and interests.' : 'Choose a goal above for better picks.'}</p></div><a class="link" href="#explore">${esc(tx('Full catalog', 'Catálogo completo'))}</a></div><div class="grid">${recList(3).map(card).join('') || '<p class="muted">You have started every course.</p>'}</div></section>
  <section class="sec two"><div class="band"><div class="sech"><h2>My goals</h2><a class="link" href="#pathway">All goals</a></div>${goalList(4)}${goalForm()}</div>
  <div class="band"><div class="sech"><h2>My portfolio</h2><a class="link" href="#portfolio">Open</a></div>
    <p>${courses.filter(isDone).length} course records · ${S.projects.length} project${S.projects.length === 1 ? '' : 's'} · ${S.practiceHistory.length} practice set${S.practiceHistory.length === 1 ? '' : 's'}</p>
    <h3 style="margin-top:14px">Recent activity</h3>${S.activity.length ? `<ul class="list small">${S.activity.slice(0, 4).map(a => `<li>${esc(a.message)}<br><span class="muted tiny">${esc(fmtDate(a.date))}</span></li>`).join('')}</ul>` : '<p class="muted">Your activity will appear here.</p>'}
  </div></section>`;
};

/* ---------- Schools ---------- */
/* The animated, narrated campus tour is its own page (tour.html, made by tour_page.py). It is spoken in English. */
/* The GED starter is its own page (ged-prep.html): first drafted with ChatGPT, every answer checked before release. A starter, not the full course. */
const gedLink = () => `<section class="sec band sd-card noprint"><div><h2 class="h3">${esc(tx('GED starter', 'Inicio para el GED (en inglés)'))}</h2><p>${esc(tx('For teens and adults who did not finish high school: 12 beginning lessons and 24 explained questions in math, language arts, science and social studies.', 'Para jóvenes y adultos que no terminaron la secundaria: 12 lecciones iniciales y 24 preguntas explicadas.'))}</p></div><a class="btn" href="ged-prep.html">${esc(tx('Open the GED starter', 'Abrir'))}</a></section>`;
/* The licensing guide (licensing-prep.html, made by licensing/build.py) shows the route and the official office for each license. It is a guide, not a course. */
const licLink = () => `<section class="sec band sd-card noprint"><div><h2 class="h3">${esc(tx('Licensing guide', 'Guía de licencias (en inglés)'))}</h2><p>${esc(tx('Driver, CDL, boating, maritime, pilot, drone and airline careers: what each license takes, the official office for your state, and 30 warm-up questions. A guide to begin with, not a full course yet.', 'Conducir, CDL, navegación, marina mercante, piloto, dron y aerolíneas: qué pide cada licencia y la oficina oficial de tu estado. Es una guía, todavía no un curso completo.'))}</p></div><a class="btn" href="licensing-prep.html">${esc(tx('Open the licensing guide', 'Abrir'))}</a></section>`;
/* The Academic Learning Studio (academy.html, made by academy/build.py) holds opening lessons for grade-level and high school courses. Starters, not full courses. */
const acaLink = () => `<section class="sec band sd-card noprint"><div><h2 class="h3">${esc(tx('Academic Learning Studio', 'Estudio académico (en inglés)'))}</h2><p>${esc(tx('A full set of Grade 5 lessons, plus opening lessons for 35 more school courses. Every question explains every answer.', 'Lecciones de 5.º grado y lecciones de inicio para 35 cursos más. Cada pregunta explica cada respuesta.'))}</p></div><div class="row"><a class="btn" href="academy.html">${esc(tx('Open the studio', 'Abrir el estudio'))}</a></div></section>`;
/* Standalone applied mental-health literacy and autism support academy; no clinical or credential claims. */
const wellnessLink = () => `<section class="sec band sd-card noprint" aria-label="${esc(tx('Mental Health, Wellness & Neurodiversity', 'Salud mental, bienestar y neurodiversidad'))}"><div><h2 class="h3">${esc(tx('Mental Health, Wellness & Neurodiversity', 'Salud mental, bienestar y neurodiversidad (en inglés)'))}</h2><p>${esc(tx('Learn mental health literacy, wellness, addiction and recovery support, co-occurring disorders, and autism inclusion through instructor lessons, applied scenarios, visual walkthroughs and explained class tests. Educational only, not diagnosis or therapy.', 'Aprende sobre salud mental y apoyo respetuoso para personas autistas mediante actividades y preguntas explicadas. Material educativo, no diagnóstico ni terapia.'))}</p></div><a class="btn" href="wellness.html">${esc(tx('Open the wellness academy', 'Abrir la academia'))}</a></section>`;
V.wellness = () => `<header class="pagehead"><h1 tabindex="-1">${esc(tx('Mental Health, Wellness & Neurodiversity', 'Salud mental, bienestar y neurodiversidad'))}</h1><p class="lead muted">${esc(tx('Applied learning for learners, caregivers and educators. Independent education and respectful support, not professional medical advice.', 'Aprendizaje para estudiantes, cuidadores y docentes. Educación independiente, no asesoramiento médico.'))}</p></header>${wellnessLink()}<p><a href="#course-mental-wellness">Mental Health and Wellness</a> · <a href="#course-substance-recovery">Substance Use, Addiction and Recovery</a> · <a href="#wellcenter">Wellness Center</a> · <a href="#course-autism">Understanding and Living with Autism</a> · <a href="#course-mental-health">Behavioral and Mental Health Technician Foundations</a> · <a href="#gethelp">Get help</a></p>`;
V.cod_dual_diagnosis = () => `<header class="pagehead"><h1 tabindex="-1">${esc(tx("Co-Occurring Disorders: Navigating Mental Illness & Substance Use Together","Trastornos concurrentes (curso en inglés)"))}</h1><p class="lead muted">${esc(tx("Five applied classes on recognition, coordinated professional care, coping and helping a loved one. Education only, not diagnosis or treatment.","Cinco clases sobre apoyo y atención profesional. Material educativo, no diagnóstico ni terapia."))}</p></header><section class="band sec"><a class="btn" href="wellness.html#cod_dual_diagnosis">${esc(tx("Open the co-occurring disorders course","Abrir el curso"))}</a> <a class="btn quiet" href="wellness.html#help">${esc(tx("Find support","Encontrar ayuda"))}</a></section>`;
const tourLink = s => `<a class="campustour noprint" href="tour.html${s ? '#' + s.id : ''}"><svg viewBox="0 0 640 200" aria-hidden="true"><path d="M36 62C36 42 52 30 74 30H548C578 30 598 48 604 78L612 132C614 150 604 166 588 166H48C36 166 28 156 28 144V84C28 72 32 66 36 62Z" fill="#f5eee0"/><path d="M28 108H609L612 132C614 150 604 166 588 166H48C36 166 28 156 28 144Z" fill="#8a2a42"/><path d="M28 104H608V116H28Z" fill="#d89b87"/><path d="M48 46h76v46H48zM140 46h76v46h-76zM232 46h76v46h-76zM324 46h76v46h-76zM416 46h100v46H416zM536 46h48q12 4 16 20l4 26h-68z" fill="#3c0d19"/><g fill="#1f1b18" stroke="#d89b87" stroke-width="12"><circle cx="152" cy="168" r="22"/><circle cx="508" cy="168" r="22"/></g></svg><span><b>${esc(s ? tx('Watch this school’s tour', 'Ver el recorrido de esta escuela') : tx('Take the animated campus tour', 'Recorrido animado del campus'))}</b><small>${esc(s ? tx('Animated, with a voice guide', 'Animado, con guía de voz en inglés') : tx('Ride the bus through every school and hear about every course', 'Recorre en autobús cada escuela y cada curso; la voz es en inglés'))}</small></span><i aria-hidden="true">▶</i></a>`;
V.schools = () => `<header class="pagehead"><p class="eyebrow">McLearn Media · ${esc(tx('Learning Headquarters', 'Centro de aprendizaje'))}</p><h1 tabindex="-1">${esc(tx('Schools', 'Escuelas'))}</h1>
  <p class="muted lead">${esc(tx(`Every McLearn course belongs to a school, like departments at a university. ${courses.length} learning courses and foundations, free to study. Open or download a course online before using it offline.`, `Cada curso de McLearn pertenece a una escuela, como los departamentos de una universidad. ${courses.length} cursos y fundamentos gratuitos. Abre o descarga un curso antes de usarlo sin conexión.`))}</p></header>
  ${tourLink()}
  ${wellnessLink()}
  <div class="schools big">${SCHOOLS.map(s => schoolTile(s, true)).join('')}</div>
  <p class="muted small">${esc(tx('McLearn Media is not an accredited school or university. Courses are independent study materials; completion records are not academic credit.', 'McLearn Media no es una escuela ni universidad acreditada. Los cursos son materiales de estudio independiente; los registros de finalización no son créditos académicos.'))} <a href="#explore">${esc(tx('Browse the full catalog', 'Ver el catálogo completo'))}</a></p>`;
PV.schools = id => {
  const s = SCHOOLS.find(x => x.id === id); if (!s) return V.schools();
  const list = schCourses(s), tools = (s.tools || []).filter(([k]) => V[k] || NAV.some(n => n[0] === k));
  return `<nav class="crumbs small" aria-label="${esc(tx('Breadcrumb', 'Ruta'))}"><a href="#schools">${esc(tx('Schools', 'Escuelas'))}</a> <span aria-hidden="true">/</span> <span aria-current="page">${esc(schName(s))}</span></nav>
  <header class="schoolhead ${s.tint}"><span class="sch-ico" aria-hidden="true">${ico(s.icon)}</span><div><h1 tabindex="-1">${esc(schName(s))}</h1><p class="lead">${esc(schBlurb(s))}</p>
    <p class="small sch-facts"><b>${list.length}</b> ${esc(tx(s.id === 'family' ? 'family picks' : 'courses and foundations', s.id === 'family' ? 'cursos para la familia' : 'cursos y fundamentos'))} · <b>${list.reduce((n, c) => n + nLessons(c), 0)}</b> ${esc(tx('lessons', 'lecciones'))} · ${esc(tx('free', 'gratis'))}</p></div></header>
  ${tourLink(s)}${s.id === 'prep' ? acaLink() + gedLink() + licLink() : ''}${s.id === 'trades' ? '<p class="noprint"><a href="trades-tour.html">' + esc(tx('Ride the skilled trades loop: nine stops, one for each course', 'Recorrido animado de los nueve oficios (en inglés)')) + '</a></p>' : ''}${s.id === 'family' ? sdCard() : ''}${['wellness','health','humanities','family','education'].includes(s.id) ? wellnessLink() : ''}
  ${s.keep ? `<section class="sec keepsep ${s.tint}" aria-labelledby="keepsep"><h2 class="h3" id="keepsep">${esc(tx('Four things we keep separate', 'Cuatro cosas que mantenemos separadas'))}</h2><ul class="keepsep-list">${s.keep.map(k => `<li><b>${esc(tx(k[0], k[1]))}</b><span>${esc(tx(k[2], k[3]))}</span></li>`).join('')}</ul></section>` : ''}
  ${tools.length ? `<section class="sec"><h2 class="h3">${esc(tx('Tools for this school', 'Herramientas de esta escuela'))}</h2><div class="chips toolchips">${tools.map(([k, t]) => `<a class="chip" href="#${k}">${esc((NAV.find(n => n[0] === k) || [k, t])[1])}</a>`).join('')}</div></section>` : ''}
  <section class="sec"><h2>${esc(s.id === 'family' ? tx('Courses families start with', 'Cursos para empezar en familia') : tx('Courses', 'Cursos'))}</h2>${list.length ? `<div class="grid">${list.map(card).join('')}</div>` : `<p class="muted">${esc(tx('Courses for this school are coming soon.', 'Pronto habrá cursos en esta escuela.'))}</p>`}</section>
  <section class="sec"><h2 class="h3">${esc(tx('Other schools', 'Otras escuelas'))}</h2><div class="schools mini">${SCHOOLS.filter(x => x !== s).map(x => schoolTile(x)).join('')}</div></section>`;
};

/* ---------- Study help: every helper in one place ---------- */
V.studyhelp = () => {
  const items = [['coach', 'Study coach', 'A plan for today, built from what you studied and what is due.'], ['review', 'Daily review', 'Quick spaced review of what you learned, so it sticks.'], ['games', 'Learning games', 'Short games built from your course questions and key terms.'], ['reading', 'Reading Room', 'Read or listen to the opening of a McLearn Media novel, then check your reading.'],
    ['roadmap', 'My exam roadmap', 'Your level, weakest and strongest areas and a weekly plan for an exam.'], ['tutor', 'AI tutor', 'Ask questions about a lesson and get step-by-step help.'],
    ['professor', 'Virtual professor', 'Short talks that explain a topic another way.'], ['counselor', 'Course counselor', 'Not sure what to take? Answer a few questions and get a plan.'],
    ['insights', 'Insights', 'Charts of your accuracy and time by topic.'], ['testday', 'Test-day toolkit', 'Checklists and pacing for exam day.'], ['help', 'Help and how-to', 'How every part of McLearn works, with answers to common questions.'], ['gethelp', 'Get help', 'Crisis, health, mental-health and disability help outside McLearn, free.']]
    .filter(([k]) => V[k]);
  return `<header class="pagehead"><h1 tabindex="-1">${esc(tx('Study help', 'Ayuda para estudiar'))}</h1><p class="muted lead">${esc(tx('Every helper in one place. Pick the one that fits what you need right now.', 'Todas las ayudas en un solo lugar. Elige la que necesitas ahora.'))}</p></header>
  <div class="helpgrid">${items.map(([k, t, d]) => `<a class="tile helpi" href="#${k}"><span class="stat-ico" aria-hidden="true">${ico(I[k] ? k : 'studyhelp')}</span><b>${esc((NAV.find(n => n[0] === k) || [k, t])[1])}</b><span class="muted small">${esc(d)}</span></a>`).join('')}</div>
  <section class="sec" aria-labelledby="madeby"><h2 id="madeby" style="margin-top:28px">${esc(tx('Made by McLearn', 'Hecho por McLearn'))}</h2><p class="muted">${esc(tx('Free apps, music and books from McLearn Media that open in your browser.', 'Aplicaciones, música y libros de McLearn Media que se abren en el navegador.'))}</p>
  <div class="helpgrid">${MCLEARN_APPS.map(a => `<a class="tile helpi" href="${esc(a.url)}" target="_blank" rel="noopener"><b>${esc(tx(a.name, a.es_name || a.name))}</b><span class="muted small">${esc(tx(a.en, a.es))}</span><span class="sr"> ${esc(tx('(opens in a new tab)', '(se abre en una pestaña nueva)'))}</span></a>`).join('')}</div></section>`;
};
/* Made by McLearn: the person's own apps. Edit this list to add, rename or relink an app. */
const MCLEARN_APPS = [
  {name:"Communara, McLearn's AAC board", es_name:'Communara, el tablero de CAA de McLearn', url:'https://communara.mclearn2025.workers.dev/',
   en:'A communication board for people who do not speak or speak only part of the time: tap words and pictures and it speaks your message aloud.',
   es:'Un tablero de comunicación para personas que no hablan o hablan solo a veces: toca palabras e imágenes y dice tu mensaje en voz alta.'},
  {name:'Music by MP', es_name:'Música de MP', url:'https://mclearn-songs.mclearn2025.workers.dev/',
   en:'Songs by MP and Michael McLaurin from McLearn Media: southern soul, gospel blues and trap-soul out of Brandon, Mississippi. Play 45-second snippets and find each song on streaming.',
   es:'Canciones de MP y Michael McLaurin de McLearn Media: soul sureño, gospel blues y trap-soul desde Brandon, Mississippi. Escucha fragmentos de 45 segundos y encuentra cada canción en streaming.'},
  {name:'Books by Michael Shun McLaurin', es_name:'Libros de Michael Shun McLaurin', url:'https://mclearn-songs.mclearn2025.workers.dev/books/',
   en:'Novels and books from McLearn Media Publishing, including the ones used as examples in the Writing and Publishing course.',
   es:'Novelas y libros de McLearn Media Publishing, incluidos los que sirven de ejemplo en el curso de Escritura y Publicación.'},
  {name:'Faith, Your Way', url:'https://faith-your-way.netlify.app/', en:'Faith-based meditation by McLearn Media.', es:'Meditación basada en la fe de McLearn Media.'},
  {name:'McLearn Business Formation Portal', es_name:'Portal de formación de empresas de McLearn', url:'https://mclearn-formation-portal.mclearn2025.workers.dev/',
   en:'Starting a Mississippi LLC? Answer plain-language questions and McLearn Media prepares your LLC and EIN filing worksheets. Not legal or tax advice; you file at sos.ms.gov and IRS.gov.',
   es:'¿Vas a formar una LLC en Mississippi? Responde preguntas sencillas y McLearn Media prepara tus hojas para la LLC y el EIN. No es asesoría legal ni fiscal; se presenta en sos.ms.gov e IRS.gov.'},
  {name:'McLearn Grant Portal', es_name:'Portal de subvenciones de McLearn', url:'https://mclearn-grants.mclearn2025.workers.dev/',
   en:"McLearn Media's own grant tracker: grants sorted by project, a proposal draft builder and a get-ready checklist. Check each funder's page for current deadlines.",
   es:'El buscador de subvenciones de McLearn Media: subvenciones por proyecto, un generador de borradores y una lista para prepararse. Revisa la página de cada financiador para ver las fechas actuales.'}
];

/* ---------- Search palette: Ctrl+K, Cmd+K or / ---------- */
const PAL = {open:false, i:0, items:[], back:null};
function palIndex(){
  const out = [{t:tx('Mental Health, Wellness & Neurodiversity', 'Salud mental, bienestar y neurodiversidad'), k:tx('Academy', 'Academia'), h:'#wellness', s:tx('Applied mental health, co-occurring disorders, substance use recovery and autism support', 'Salud mental y apoyo al autismo'), x:'mental fatigue burnout anxiety depression autism sensory AAC caregivers coping wellness mental health neurodiversity addiction substance drug alcohol recovery treatment co-occurring dual diagnosis mental illness'}];
  out.push({t:tx("Co-Occurring Disorders: Navigating Mental Illness & Substance Use Together","Trastornos concurrentes (en inglés)"),k:tx("Course","Curso"),h:"#cod_dual_diagnosis",s:tx("Dual diagnosis · five applied classes","Cinco clases aplicadas"),x:"dual diagnosis co-occurring disorders mental illness substance use addiction recovery coping"});
  SCHOOLS.forEach(s => out.push({t:schName(s), k:tx('School', 'Escuela'), h:'#schools/' + s.id, s:schBlurb(s)}));
  courses.forEach(c => out.push({t:c.title, k:tx('Course', 'Curso'), h:'#course-' + c.slug, s:schName(schoolOf(c)) + ' · ' + (c.tagline || c.category || ''), x:(c.tags || []).join(' ') + ' ' + c.category}));
  courses.forEach(c => (c.lessons || []).forEach((l, i) => l && l.title && out.push({t:l.title, k:tx('Lesson', 'Lección'), h:`#lesson-${c.slug}-${i}`, s:c.title, lesson:true})));
  const seen = new Set(['wellness']); NAV.forEach(([k, t]) => { if (seen.has(k)) return; seen.add(k); out.push({t, k:tx('Page', 'Página'), h:'#' + k, s:''}); });
  return out;
}
function palFind(q){
  const all = palIndex(); q = q.trim().toLowerCase();
  if (!q) return all.filter(x => !x.lesson && (x.k === tx('School', 'Escuela') || ['#home', '#explore', '#practice', '#studyhelp', '#learning', '#review', '#coach'].includes(x.h))).slice(0, 12);
  const words = q.split(/\s+/);
  return all.map(x => { const hay = (x.t + ' ' + x.s + ' ' + (x.x || '')).toLowerCase(), t = x.t.toLowerCase();
    if (!words.every(w => hay.includes(w))) return null;
    return {x, sc:(t.startsWith(q) ? 0 : t.includes(q) ? 1 : 2) + (x.lesson ? 1.5 : 0)}; }).filter(Boolean).sort((a, b) => a.sc - b.sc).slice(0, 30).map(r => r.x);
}
function palDraw(){
  const ul = $('#palList'), inp = $('#palQ'); if (!ul) return;
  PAL.items = palFind(inp.value); PAL.i = Math.min(PAL.i, Math.max(0, PAL.items.length - 1));
  ul.innerHTML = PAL.items.length ? PAL.items.map((x, i) => `<li role="option" id="palo${i}" aria-selected="${i === PAL.i}" data-h="${esc(x.h)}"><span class="pk">${esc(x.k)}</span><span class="pt"><b>${esc(x.t)}</b>${x.s ? `<small>${esc(x.s)}</small>` : ''}</span></li>`).join('')
    : `<li class="palnone" role="presentation">${esc(tx('Nothing found. Try a shorter word.', 'No se encontró nada. Prueba con una palabra más corta.'))}</li>`;
  inp.setAttribute('aria-activedescendant', PAL.items.length ? 'palo' + PAL.i : '');
  const sel = $('#palo' + PAL.i); if (sel) sel.scrollIntoView({block:'nearest'});
  $('#palCount').textContent = tx(`${PAL.items.length} result${PAL.items.length === 1 ? '' : 's'}`, `${PAL.items.length} resultado${PAL.items.length === 1 ? '' : 's'}`);
}
function palClose(go){
  const m = $('.modal.pal'); if (!m) return; m.remove(); PAL.open = false;
  if (go) location.hash = go; else if (PAL.back && PAL.back.focus) PAL.back.focus();
}
function palOpen(){
  if (PAL.open || (typeof P !== 'undefined' && P && P.exam && !P.done)) return;
  PAL.open = true; PAL.back = document.activeElement; PAL.i = 0;
  const m = document.createElement('div'); m.className = 'modal pal';
  m.innerHTML = `<div role="dialog" aria-modal="true" aria-label="${esc(tx('Search McLearn', 'Buscar en McLearn'))}"><div class="palbar">${ico('search')}
    <input id="palQ" type="text" role="combobox" aria-expanded="true" aria-controls="palList" aria-autocomplete="list" autocomplete="off" spellcheck="false" placeholder="${esc(tx('Search courses, lessons, schools and tools', 'Busca cursos, lecciones, escuelas y herramientas'))}" aria-label="${esc(tx('Search McLearn', 'Buscar en McLearn'))}">
    <button class="btn sm quiet" data-pal="close">${esc(tx('Close', 'Cerrar'))}</button></div>
    <ul id="palList" role="listbox" aria-label="${esc(tx('Results', 'Resultados'))}"></ul><p class="tiny muted palfoot"><span id="palCount" role="status"></span> · ${esc(tx('Arrow keys to move, Enter to open, Esc to close', 'Flechas para moverte, Enter para abrir, Esc para cerrar'))}</p></div>`;
  document.body.appendChild(m);
  const inp = $('#palQ');
  inp.addEventListener('input', () => { PAL.i = 0; palDraw(); });
  m.addEventListener('keydown', e => {
    if (e.key === 'Escape') { e.preventDefault(); palClose(); }
    else if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); if (PAL.items.length) { PAL.i = (PAL.i + (e.key === 'ArrowDown' ? 1 : -1) + PAL.items.length) % PAL.items.length; palDraw(); } }
    else if (e.key === 'Enter' && e.target === inp) { e.preventDefault(); const x = PAL.items[PAL.i]; if (x) palClose(x.h); }
  });
  m.addEventListener('click', e => { const li = e.target.closest('li[data-h]'); if (li) return palClose(li.dataset.h); if (e.target === m || e.target.closest('[data-pal=close]')) palClose(); });
  palDraw(); inp.focus();
}
A.search = () => palOpen();
document.addEventListener('keydown', e => {
  if ((e.key === 'k' || e.key === 'K') && (e.ctrlKey || e.metaKey) && !e.altKey) { e.preventDefault(); PAL.open ? palClose() : palOpen(); return; }
  if (e.key === '/' && !PAL.open && !/INPUT|TEXTAREA|SELECT/.test(e.target.tagName) && !e.target.isContentEditable && !document.querySelector('.modal')) { e.preventDefault(); palOpen(); }
});
(() => { const t = document.querySelector('.top .tools'); if (!t || $('#searchBtn')) return;
  const mac = /Mac|iPhone|iPad/.test(navigator.platform || '');
  t.insertAdjacentHTML('beforeend', `<button class="searchbtn" id="searchBtn" data-act="search" aria-label="Search or jump to… in McLearn" aria-keyshortcuts="Control+K Meta+K /">${ico('search')}<span class="sb-t">Search or jump to…</span><kbd class="kbd" aria-hidden="true" data-l="${mac ? '⌘' : 'Ctrl'} K"></kbd></button>`); })();

/* ---------- One welcome, not four: the tour opens only when asked ---------- */
/* Home now carries the welcome, the next step and the goal picker, so the tour no longer pops up by itself.
   It is one tap away (Home, Help and Settings) and works as before. */
const _tourOpen28 = tourOpen; let tourAsked = false;
tourOpen = function(i){ if (!tourAsked && !i && !document.querySelector('.modal.tour')) return; return _tourOpen28.apply(this, arguments); };
A.tour = () => { tourAsked = true; tourOpen(0); };

AFTER.push(() => {
  const h = location.hash.slice(1) || 'home';
  /* Home shows its own next step inside the dashboard, so the separate banner is dropped there. */
  if (h === 'home') { const ns = $('#main > .nextstep'); if (ns) ns.remove(); }
  /* Course pages: show which school a course belongs to, above the title. */
  const m = h.match(/^course-(.+)$/), c = m && bySlug(m[1]);
  if (c && !$('#main .schoollink')) { const hd = $('#main .chead h1') || $('#main h1'); const s = schoolOf(c);
    if (hd) hd.insertAdjacentHTML('beforebegin', `<a class="schoollink ${s.tint} noprint" href="#schools/${s.id}">${ico(s.icon)}<span>${esc(schName(s))}</span></a>`);
    /* The division link above the course becomes a breadcrumb to its school. */
    const dl = [...document.querySelectorAll('#main a')].find(a => a.getAttribute('href') === '#' + c.division && !a.closest('.chead'));
    if (dl) { dl.href = '#schools/' + s.id; dl.textContent = tx('Schools', 'Escuelas') + ' › ' + schName(s); dl.classList.add('crumblink'); } }
  const sub = $('#nav .navsub'); if (sub) sub.classList.toggle('open', /^schools/.test(h));
  document.querySelectorAll('#nav .navsub a').forEach(a => a.getAttribute('href') === '#' + h ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  const sb = $('#searchBtn .sb-t'); if (sb) { sb.textContent = tx('Search or jump to…', 'Buscar o ir a…'); $('#searchBtn').setAttribute('aria-label', tx('Search or jump to… in McLearn', 'Buscar o ir a… en McLearn')); }
});
A.aimGo = () => { const h = $('#aimh'); if (!h) return; h.setAttribute('tabindex', '-1'); h.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block:'start'}); h.focus({preventScroll:true}); };
