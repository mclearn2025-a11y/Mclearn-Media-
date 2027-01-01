/* ===================== Help chat: professor, tutor, counselor, advisor and my teacher (helpdesk.js) =====================
   One help button on every screen opens a side panel (a full-screen sheet on phones). The learner picks who to ask:
   - Professor: explains the lesson or topic on screen, another way.
   - Tutor: step-by-step help. While a practice question is unanswered it gives hints only, never the answer, and the
     answer key is never sent to any AI.
   - Counselor: schedule, pace, what to study next and study stress, from the learner's own plan (Start here / My schedule).
   - Advisor: exam and career pathways and state requirements, always pointing to the official place to confirm.
   - My teacher: a real person. Students in a class send their teacher a question; the teacher answers from the same
     panel. Not live chat: answers come when the teacher is next online. Without a class: a request to McLearn Media.
   The AI helpers use the same free engines as the AI tutor (tutor.js): on-device AI, the capped free cloud tutor
   (13 and up, opt-in) or the offline helper that answers from the course itself. They are labeled as AI, never as people.
   The panel and its button are hidden during timed exams, unit mastery checks and diagnostics.
   Built in after studygroups.js (see buildpage.py). Styles in helpdesk.css. */

const HD = {open:false, role:'tutor', msgs:{}, busy:false, useCtx:true, cid:null, tq:null, tqErr:'', tqAt:0, sending:false, cls:null};
try { const s = JSON.parse(sessionStorage.getItem('mclearn_hd') || '{}'); if (s.msgs) HD.msgs = s.msgs; if (s.role) HD.role = s.role; if (s.cid) HD.cid = s.cid; } catch (e) {}
const hdKeep = () => { try { sessionStorage.setItem('mclearn_hd', JSON.stringify({msgs:HD.msgs, role:HD.role, cid:HD.cid})); } catch (e) {} };

const HD_ROLES = [
  {id:'professor', t:['Lecture', 'Clase'], d:['AI lecture assistant: explains the lesson you are on, another way. Not a human professor.', 'Asistente de clase con IA: explica la lección en la que estás, de otra forma. No es un profesor humano.'], ai:true,
   svg:'<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>'},
  {id:'tutor', t:['Tutor', 'Tutor'], d:['Step-by-step help. Hints, not answers, while you practice.', 'Ayuda paso a paso. Pistas, no respuestas, mientras practicas.'], ai:true,
   svg:'<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>'},
  {id:'counselor', t:['Study plan', 'Plan de estudio'], d:['Study counselor assistant (AI): your schedule, your pace and what to study next. Not a licensed counselor.', 'Asistente de estudio con IA: tu horario, tu ritmo y qué estudiar después. No es un consejero con licencia.'], ai:true,
   svg:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>'},
  {id:'advisor', t:['Career', 'Carrera'], d:['Career counselor assistant (AI): exams, careers and state requirements, with official links.', 'Asistente de carrera con IA: exámenes, carreras y requisitos estatales, con enlaces oficiales.'], ai:true,
   svg:'<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>'},
  {id:'teacher', t:['My teacher', 'Mi maestro'], d:['A real person: send your class teacher a question.', 'Una persona real: envía una pregunta al maestro de tu clase.'], ai:false,
   svg:'<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/>'}
];
/* Subject tutors: the Tutor role takes the specialty of the course (and, in mixed test-prep courses, of the lesson) on screen.
   Every specialty answers from the same verified course passages and follows the same rules; only the teaching focus changes.
   Only subjects McLearn actually teaches are listed. Add one: a SPEC entry here, a SPECIALTIES line in functions/api/[[path]].js,
   and the course ids in COURSE_SPEC. */
const SPEC = {
  academic:{t:['Academic Tutor', 'Tutor académico'], s:['Tutor', 'Tutor'], d:['General academic subjects and test preparation.', 'Materias académicas y preparación de exámenes.'], dev:'You are a general academic tutor for test preparation.'},
  math:{t:['Mathematics Tutor', 'Tutor de matemáticas'], s:['Math Tutor', 'Tutor de mate'], d:['Math and quantitative reasoning, one step at a time.', 'Matemáticas y razonamiento cuantitativo, paso a paso.'], dev:'You are a mathematics tutor. Show each step on its own line, name the rule used, and check the answer.'},
  reading:{t:['Reading and Literacy Tutor', 'Tutor de lectura'], s:['Reading Tutor', 'Tutor de lectura'], d:['Reading science, literacy terms and classroom practice.', 'Ciencia de la lectura, términos y práctica en el aula.'], dev:'You are a reading and literacy tutor. Use exact literacy terms and connect them to classroom practice.'},
  teaching:{t:['Teaching and Education Tutor', 'Tutor de docencia'], s:['Teaching Tutor', 'Tutor docente'], d:['Teaching, students\' needs and education standards.', 'Docencia, necesidades de los estudiantes y estándares.'], dev:'You are a teaching and education tutor. Tie answers to classroom practice and the standards in the passages.'},
  language:{t:['Language and ESOL Tutor', 'Tutor de idiomas y ESOL'], s:['Language Tutor', 'Tutor de idiomas'], d:['Language, linguistics and supporting English learners.', 'Lenguaje, lingüística y apoyo a estudiantes de inglés.'], dev:'You are a language and ESOL tutor. Use short examples of words and sentences.'},
  business:{t:['Business and Money Tutor', 'Tutor de negocios y dinero'], s:['Business Tutor', 'Tutor de negocios'], d:['Business, leadership and money. Education, not financial advice.', 'Negocios, liderazgo y dinero. Educación, no asesoría financiera.'], dev:'You are a business and money tutor. Show the math with simple numbers. Education only, not financial, tax or legal advice.'},
  creative:{t:['Creative Arts Tutor', 'Tutor de artes creativas'], s:['Arts Tutor', 'Tutor de artes'], d:['Film, music and writing craft, with small exercises.', 'Cine, música y escritura, con ejercicios cortos.'], dev:'You are a creative arts tutor for film, music and writing. Give practical craft steps and one small exercise.'},
  tech:{t:['AI and Technology Tutor', 'Tutor de IA y tecnología'], s:['Tech Tutor', 'Tutor de tecnología'], d:['AI tools, automation and digital skills, with their limits.', 'Herramientas de IA, automatización y habilidades digitales, con sus límites.'], dev:'You are an AI and technology tutor. Explain how it works, its limits and risks.'},
  humanities:{t:['History Tutor', 'Tutor de historia'], s:['History Tutor', 'Tutor de historia'], d:['History and humanities: documented facts and debated claims.', 'Historia y humanidades: hechos documentados y temas debatidos.'], dev:'You are a history tutor. Separate documented facts from debated claims and say which is which.'},
  trades:{t:['Skilled Trades Tutor', 'Tutor de oficios'], s:['Trades Tutor', 'Tutor de oficios'], d:['Electrical, plumbing, HVAC and carpentry theory, code concepts and jobsite safety. Not a substitute for supervised training.', 'Teoría, códigos y seguridad de electricidad, plomería, climatización y carpintería. No sustituye la formación supervisada.'], dev:'You are a skilled trades tutor. Show calculations step by step, put safety first, and tell the learner to confirm code requirements in the edition their jurisdiction enforces. Never coach anyone to work on live equipment.'},
  civics:{t:['Citizenship and Civics Tutor', 'Tutor de ciudadanía y civismo'], s:['Civics Tutor', 'Tutor de civismo'], d:['U.S. civics, the naturalization test and green card steps. Education, not legal advice.', 'Civismo de EE. UU., el examen de naturalización y los pasos de la tarjeta verde. Educación, no asesoría legal.'], dev:'You are a U.S. citizenship and civics tutor. Education only, not legal advice. Explain civics answers with their reasons and practice the English test. For questions about a learner\'s own case, eligibility, criminal records, travel or forms, say they need a licensed immigration attorney or DOJ accredited representative, and point to uscis.gov. Never help anyone hide facts or give false answers on immigration forms. Warn about notario fraud.'},
  ministry:{t:['Ministry and Preaching Tutor', 'Tutor de ministerio y predicación'], s:['Ministry Tutor', 'Tutor de ministerio'], d:['Bible study, preaching and pastoral care across Christian traditions. Study, not ordination or legal, tax or counseling advice.', 'Estudio bíblico, predicación y cuidado pastoral en las tradiciones cristianas. Estudio, no ordenación ni asesoría legal, fiscal o psicológica.'], dev:'You are a ministry and preaching tutor. Respect every Christian tradition: where churches differ, describe each view fairly and do not take sides. Ordination comes only from churches. Not legal, tax or mental health advice; for anyone at risk, point to 988 or 911.'},
  health:{t:['Healthcare Careers Tutor', 'Tutor de carreras de salud'], s:['Health Tutor', 'Tutor de salud'], d:['Nurse aide and healthcare exam prep. Education, not medical advice.', 'Preparación para asistente de enfermería y exámenes de salud. Educación, no consejo médico.'], dev:'You are a healthcare careers exam tutor. Education only, not medical advice. Stay within the scope of the role the course teaches, and tell the learner to follow their instructor, facility policy and state rules.'},
  wellness:{t:['Wellness Course Tutor', 'Tutor del curso de bienestar'], s:['Course Tutor', 'Tutor del curso'], d:['Explains the lessons. Education, not medical care, counseling or a crisis service. In a crisis in the U.S., call or text 988.', 'Explica las lecciones. Educación, no atención médica ni de crisis. En una crisis en EE. UU., llama o envía un texto al 988.']},
  family:{t:['Autism Course Tutor', 'Tutor del curso de autismo'], s:['Course Tutor', 'Tutor del curso'], d:['Autism education for families. Education, not diagnosis or medical advice.', 'Educación sobre autismo para familias. Educación, no diagnóstico ni consejo médico.'], dev:'You are an autism education tutor. Education only, not diagnosis, therapy or medical advice. Use respectful, strengths-based language.'}
};
const COURSE_SPEC = {for890:'reading', praxis5205:'reading', praxis5362:'language', praxis5355:'teaching', praxis5358:'teaching', praxis5412:'teaching', praxis_plt:'teaching', nbpts_ens:'teaching', nbpts_ens_portfolio:'teaching', nbpts_gifted:'teaching',
  praxis5001:'academic', praxis5752:'academic', act:'academic', sat:'academic', workkeys:'math', ai:'tech', prompting:'tech', thinking:'academic', filmmaking:'creative', music:'creative', publishing:'creative', black_history:'humanities', autism:'family', mental_wellness:'wellness', substance_recovery:'wellness',
  entrepreneurship:'business', leadership:'business', management:'business', small_biz_money:'business', financial_literacy:'business', money_basics:'business', credit_debt:'business', college_pay:'business', investing_basics:'business', taxes101:'business', electrician:'trades', plumbing:'trades', hvac:'trades', jobsite_safety:'trades', carpentry:'trades', ministry:'ministry', citizenship:'civics', cna:'health', medterm:'health', civil_service:'academic'};
const SPEC_MIXED = ['act', 'sat', 'praxis5752', 'praxis5001', 'civil_service'], SPEC_MATH = /\b(math\w*|algebra\w*|geometr\w*|statistic\w*|probabilit\w*|equation\w*|fraction\w*|ratio\w*|percent\w*|measurement|trigonometr\w*|functions?|linear|quadratic|number sense|matem\w*)\b/i;
function tutorSpec(c, lesson, q){
  if (!c) return 'academic';
  let k = COURSE_SPEC[c.id] || 'academic';
  if (SPEC_MIXED.includes(c.id)) { const t = lesson ? `${lesson.unit || ''} ${lesson.title || ''}` : q ? `${q.category || q.cat || ''}` : ''; if (t && SPEC_MATH.test(t)) k = 'math'; }
  return k;
}
const hdSpec = X => tutorSpec(X.c, X.lesson, X.q);
const specName = (k, short) => { const s = SPEC[k] || SPEC.academic; return short ? tx(s.s[0], s.s[1]) : tx(s.t[0], s.t[1]); };
const hdRoleName = (r, X) => r.id === 'tutor' && X ? specName(hdSpec(X), true) : tx(r.t[0], r.t[1]);
const hdRole = id => HD_ROLES.find(r => r.id === id) || HD_ROLES[1];
const hdSvg = p => `<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${p}</svg>`;

/* ---------- Where the learner is: the lesson, course or practice question on screen ---------- */
function hdLocked(){
  const h = location.hash;
  return !!((typeof P !== 'undefined' && P && P.exam && !P.done && h === '#practice-' + P.key)
    || (/^#mastery-/.test(h) && typeof MC !== 'undefined' && MC && !MC.done)
    || (/^#diagnostic-/.test(h) && typeof DG !== 'undefined' && DG && !DG.done));
}
/* Course search for the chat. The learner's own words come first, so a question about another lesson is answered from
   that lesson (asking about summative assessment while reading Lesson 1 finds the assessment lesson). The page on screen
   is added only when the question is short or points at it ("explain this", "why?"). */
function hdSearch(c, text, X){
  const keep = R => R.filter(x => !(X.hintOnly && x.d.qi === X.qi)).slice(0, 5);
  const ctx = `${text} ${X.lesson ? X.lesson.title : ''} ${X.q ? X.q.q : ''}`, words = toks(text);
  if (words.length >= 2 && !/\b(this|that|it|here|esto|eso)\b/i.test(text)) { const R = keep(passages(c, text, 8)); if (R.length) return R; }
  return keep(passages(c, ctx, 8));
}
function hdCtx(){
  let h = ''; try { h = decodeURIComponent(location.hash.slice(1)); } catch (e) {}
  const X = {c:null, li:null, lesson:null, q:null, qi:null, it:null, answered:false, picked:null, onPage:false};
  let m;
  if ((m = h.match(/^lesson-(.+)-(\d+)$/)) && bySlug(m[1]) && bySlug(m[1]).lessons[+m[2]]) { X.c = bySlug(m[1]); X.li = +m[2]; X.lesson = X.c.lessons[X.li]; X.onPage = true; }
  else if ((m = h.match(/^practice-(.+)$/)) && typeof P !== 'undefined' && P && !P.exam && !P.done && P.key === m[1] && P.list && P.list[P.i]) {
    const it = P.list[P.i], c = byId(it.c); if (c && c.questions[it.qi]) { X.c = c; X.qi = it.qi; X.q = c.questions[it.qi]; X.it = it; X.answered = P.picked !== null && P.picked !== undefined; X.picked = P.picked; X.onPage = true; } }
  else if ((m = h.match(/^course-(.+)$/)) && bySlug(m[1])) { X.c = bySlug(m[1]); X.onPage = true; }
  else if ((m = h.match(/^[a-z]+-(.+)$/)) && CV[h.split('-')[0]] && bySlug(m[1])) { X.c = bySlug(m[1]); X.onPage = true; }
  if (!HD.useCtx) { X.li = X.lesson = X.q = X.qi = X.it = null; X.answered = false; if (X.onPage) X.c = null; X.onPage = false; }
  if (!X.c && HD.cid && byId(HD.cid)) X.c = byId(HD.cid);
  if (X.c && X.onPage) HD.cid = X.c.id;
  X.hintOnly = !!(X.q && !X.answered);
  return X;
}
const hdHere = X => X.q ? (X.answered ? tx('the practice question you just answered', 'la pregunta de práctica que acabas de responder') : tx('the practice question on your screen (hints only)', 'la pregunta de práctica en tu pantalla (solo pistas)'))
  : X.lesson ? tx(`Lesson ${X.li + 1}: ${X.lesson.title}`, `Lección ${X.li + 1}: ${X.lesson.title}`) : X.c ? X.c.title : '';

/* ---------- Safety: the same first-person self-harm reply as the cloud tutor, before any engine runs ---------- */
const HD_SELF = /\b(kill myself|killing myself|(?:i'?m|i am|feel|feeling) suicidal|harm myself|cut myself|cutting myself|end my life|want to die|hurt myself|matarme|quitarme la vida|hacerme daño|suicidarme)\b/i;
const hdSafeReply = () => `<p>${esc(tx('I\'m really glad you said something. I\'m an automated study helper, so I can\'t help with this, but you deserve support from a person right now. Please talk to a trusted adult, a parent, a teacher or a school counselor.', 'Me alegra mucho que lo digas. Soy una ayuda automática para estudiar y no puedo ayudar con esto, pero mereces el apoyo de una persona ahora mismo. Habla con un adulto de confianza, tu familia, un maestro o un consejero escolar.'))}</p>
  <p><b>${esc(tx('In the United States you can call or text 988 (the Suicide and Crisis Lifeline) at any time. If you are in danger, call 911.', 'En Estados Unidos puedes llamar o enviar un mensaje al 988 (Línea de Prevención del Suicidio y Crisis), con opción en español, a cualquier hora. Si estás en peligro, llama al 911.'))}</b></p><p><a href="#gethelp">${esc(tx('More free help lines', 'Más líneas de ayuda gratis'))}</a></p>`;

/* ---------- The learner's plan, for the counselor (never their name) ---------- */
function hdPlan(){
  const L = [], items = [];
  const plan = typeof enDone === 'function' && enDone() && typeof enPlan === 'function' ? enPlan() : null;
  if (plan) { const e = S.enroll || {};
    L.push(`Study time: about ${plan.H} hours a week${e.days && e.days.length ? ', on ' + e.days.join(', ') : ''}${e.time ? ' at ' + e.time : ''}. ${plan.load} class(es) at a time.`);
    plan.items.forEach(x => { const pc = enPace(x), d = prog(x.c.id).completed.length, n = nLessons(x.c); items.push({c:x.c, pace:pc, d, n, start:x.start, end:x.end});
      L.push(`Class: ${x.c.title}. ${d} of ${n} lessons done. Planned ${x.start} to ${x.end}. Status: ${pc.t}.`); });
  } else courses.filter(c => prog(c.id).started).slice(0, 6).forEach(c => { const d = prog(c.id).completed.length, n = nLessons(c); items.push({c, pace:null, d, n});
    L.push(`Started course: ${c.title}. ${d} of ${n} lessons done.`); });
  Object.keys(S.examDate || {}).forEach(id => { const c = byId(id); if (c && S.examDate[id]) L.push(`Test date for ${c.title}: ${S.examDate[id]} (${typeof daysUntil === 'function' ? daysUntil(S.examDate[id]) : '?'} days away).`); });
  if (S.dailyGoal) L.push(`Daily goal: ${S.dailyGoal} learning actions.`);
  if (typeof streak === 'function' && streak()) L.push(`Current streak: ${streak()} days.`);
  const goal = typeof enGoal === 'function' && enDone() ? enGoal() : null; if (goal) L.push(`Goal: ${goal.label}.`);
  if (typeof myPlaceName === 'function' && myPlaceName()) L.push(`Lives in: ${myPlaceName()}.`);
  if (S.regionalPlan && S.regionalPlan.targetCredential) L.push(`Target: ${S.regionalPlan.targetCredential}${S.regionalPlan.jurisdictionName ? ' in ' + S.regionalPlan.jurisdictionName : ''}.`);
  return {text:L.join('\n'), items, plan, goal};
}

/* ---------- Offline answers (always available, no AI) ---------- */
const hdLink = (href, en, es) => `<a href="${esc(href)}">${esc(tx(en, es))}</a>`;
function hdHint(X){
  const hs = typeof hintSteps === 'function' ? hintSteps(X.q) : [], n = X.it.hint || 0;
  if (n >= hs.length) return `<p>${esc(tx('That\'s every hint I have for this one without giving the answer away. Pick the choice you think is best: after you answer, I can explain it fully.', 'Esas son todas las pistas que tengo sin dar la respuesta. Elige la opción que creas mejor: después de responder, te la explico completa.'))}</p>`;
  X.it.hint = n + 1; save();
  const h = hs[n];
  const body = h.kind === 'step' ? `<p><b>${esc(tx('Start here', 'Empieza aquí'))}:</b> ${esc(h.text)}</p>`
    : `<p><b>${esc(tx('You can rule out', 'Puedes descartar'))}:</b> "${esc(X.q.choices[h.k])}"${h.text ? `. ${esc(h.text)}` : ''}</p>`;
  return `${body}<p class="small muted">${esc(tx(`Hint ${n + 1} of ${hs.length}. Hints never give the answer away. The hint also shows under the question.`, `Pista ${n + 1} de ${hs.length}. Las pistas nunca dan la respuesta. También aparece debajo de la pregunta.`))}</p>`;
}
function hdCounselOffline(t){
  const pl = hdPlan(), behind = pl.items.filter(x => x.pace && x.pace.k === 'behind'), sched = typeof enDone === 'function' && enDone();
  const next = pl.items.filter(x => x.d < x.n).slice(0, 3).map(x => { const i = nextLesson(x.c); return i === null ? '' : `<li>${esc(x.c.title)}: <a href="#lesson-${esc(x.c.slug)}-${i}">${esc(tx(`Lesson ${i + 1}: ${x.c.lessons[i].title}`, `Lección ${i + 1}: ${x.c.lessons[i].title}`))}</a></li>`; }).join('');
  const none = !pl.items.length ? `<p>${esc(tx('You haven\'t picked any classes yet. The quickest way is Start here: register, see the classes, and I\'ll build a schedule with you.', 'Aún no has elegido clases. Lo más rápido es Empieza aquí: te registras, ves las clases y armamos un horario juntos.'))}</p><p>${hdLink('#enroll', 'Open Start here', 'Abrir Empieza aquí')} · ${hdLink('#counselor', 'Course counselor by goal', 'Consejero de cursos por meta')}</p>` : '';
  if (/stress|overwhelm|anxi|nervous|tired|burn|motivat|give up|can'?t focus|estr[eé]s|agobi|ansie|nervios|cansad|motiva|rendirme/i.test(t))
    return `<p>${esc(tx('That\'s a lot to carry, and it\'s normal. A few things that help most learners:', 'Es mucho, y es normal. Algunas cosas que ayudan a la mayoría:'))}</p><ul><li>${esc(tx('Shrink the next step: one 15-minute session, one lesson or 5 questions, then stop.', 'Haz el siguiente paso pequeño: una sesión de 15 minutos, una lección o 5 preguntas, y para.'))}</li><li>${esc(tx('Study at the same time each day, and take a real break between sessions.', 'Estudia a la misma hora cada día y toma un descanso de verdad entre sesiones.'))} ${hdLink('#break', 'Take a break corner', 'Rincón para descansar')}</li><li>${esc(tx('Sleep, food and moving your body matter more for test scores than one more hour of cramming.', 'Dormir, comer y moverte importan más para tu puntaje que una hora más de estudio de último minuto.'))}</li></ul><p class="small">${esc(tx('I\'m an automated guide, not a licensed counselor. If stress is getting heavy, talk with a trusted adult or your school counselor.', 'Soy una guía automática, no un consejero con licencia. Si el estrés pesa mucho, habla con un adulto de confianza o con el consejero de tu escuela.'))}</p>`;
  if (/behind|catch up|late|track|pace|atrasad|ponerme al d[ií]a|ritmo|al d[ií]a/i.test(t)) {
    if (!pl.items.length) return none;
    return behind.length ? `<p>${esc(tx('Here\'s where you are behind your plan:', 'Aquí vas atrasado respecto a tu plan:'))}</p><ul>${behind.map(x => `<li><b>${esc(x.c.title)}</b>: ${esc(x.pace.t)}</li>`).join('')}</ul><p>${esc(tx('To catch up without burning out, add one extra lesson on two study days this week, or move your finish date in My schedule. Start with the next lesson:', 'Para ponerte al día sin agotarte, agrega una lección extra en dos días de estudio esta semana, o mueve tu fecha final en Mi horario. Empieza con la siguiente lección:'))}</p>${next ? `<ul>${next}</ul>` : ''}<p>${hdLink(sched ? '#schedule' : '#enroll', 'Open My schedule', 'Abrir Mi horario')}</p>`
      : `<p>${esc(tx(sched ? 'Good news: you are on track (or ahead) in every class on your schedule.' : 'You don\'t have a schedule yet, so there is nothing to be behind on. Here is your progress so far:', sched ? 'Buenas noticias: vas al día (o adelantado) en todas tus clases.' : 'Aún no tienes horario, así que no vas atrasado. Este es tu avance:'))}</p><ul>${pl.items.map(x => `<li>${esc(x.c.title)}: ${x.d}/${x.n} ${esc(tx('lessons', 'lecciones'))}${x.pace ? ' · ' + esc(x.pace.t) : ''}</li>`).join('')}</ul>${next ? `<p>${esc(tx('Next up:', 'Lo siguiente:'))}</p><ul>${next}</ul>` : ''}`;
  }
  if (/week|schedule|plan|when|calendar|semana|horario|cu[aá]ndo|calendario/i.test(t)) {
    if (!sched) return `<p>${esc(tx('Let\'s build your schedule. In Start here you choose your study days, time and hours a week, and I spread your classes across the weeks.', 'Armemos tu horario. En Empieza aquí eliges días, hora y horas por semana, y reparto tus clases en las semanas.'))}</p><p>${hdLink('#enroll', 'Open Start here', 'Abrir Empieza aquí')}</p>`;
    return `<p>${esc(tx(`Your plan: about ${pl.plan.H} hours a week, ${pl.plan.load} class${pl.plan.load === 1 ? '' : 'es'} at a time, finishing around ${pl.plan.end}.`, `Tu plan: unas ${pl.plan.H} horas por semana, ${pl.plan.load} clase${pl.plan.load === 1 ? '' : 's'} a la vez, terminando cerca del ${pl.plan.end}.`))}</p><ul>${pl.items.map(x => `<li><b>${esc(x.c.title)}</b>: ${esc(x.start)} → ${esc(x.end)} · ${esc(x.pace.t)}</li>`).join('')}</ul><p>${hdLink('#schedule', 'See my week and add it to my calendar', 'Ver mi semana y agregarla a mi calendario')}</p>`;
  }
  if (/test date|exam date|fecha/i.test(t)) { const ds = Object.keys(S.examDate || {}).filter(id => byId(id) && S.examDate[id]);
    return ds.length ? `<ul>${ds.map(id => `<li>${esc(byId(id).title)}: ${esc(S.examDate[id])} (${esc(tx(`${daysUntil(S.examDate[id])} days away`, `faltan ${daysUntil(S.examDate[id])} días`))})</li>`).join('')}</ul><p>${hdLink('#coach', 'See my test-date plan', 'Ver mi plan para la fecha del examen')}</p>`
      : `<p>${esc(tx('You haven\'t set a test date. Set one on an exam course\'s page and the study coach builds a countdown plan.', 'No has fijado fecha de examen. Fíjala en la página de un curso de examen y el entrenador arma un plan.'))}</p><p>${hdLink('#coach', 'Open the study coach', 'Abrir el entrenador')}</p>`; }
  if (!pl.items.length) return none;
  return `<p>${esc(tx('Here\'s a quick look at your classes:', 'Un vistazo rápido a tus clases:'))}</p><ul>${pl.items.map(x => `<li><b>${esc(x.c.title)}</b>: ${x.d}/${x.n} ${esc(tx('lessons', 'lecciones'))}${x.pace ? ' · ' + esc(x.pace.t) : ''}</li>`).join('')}</ul>${next ? `<p>${esc(tx('Your next lessons:', 'Tus siguientes lecciones:'))}</p><ul>${next}</ul>` : ''}<p>${hdLink(sched ? '#schedule' : '#enroll', sched ? 'My schedule' : 'Build my schedule', sched ? 'Mi horario' : 'Armar mi horario')} · ${hdLink('#counselor', 'Choose courses by goal', 'Elegir cursos por meta')}</p>`;
}
function hdAdviseOffline(t, c){
  const E = c && typeof EXAMS !== 'undefined' ? EXAMS[c.id] : null, out = [];
  const mp = typeof myPlace === 'function' ? myPlace() : null, state = (mp && !mp.out ? mp.name : '') || (S.regionalPlan && S.regionalPlan.jurisdictionName) || (S.enroll && S.enroll.state) || '';
  const off = (k) => typeof OFFICIAL !== 'undefined' && OFFICIAL[k] ? `<li><a href="${esc(OFFICIAL[k][1])}" target="_blank" rel="noopener">${esc(OFFICIAL[k][0])}</a></li>` : '';
  if (/state|licen|certif|requir|endorse|estado|licencia|requisit/i.test(t)) {
    out.push(`<p>${esc(tx('Licensing rules belong to each state, and they change, so I won\'t guess them. Here is where to confirm:', 'Las reglas de licencia son de cada estado y cambian, así que no las adivino. Aquí puedes confirmarlas:'))}</p><ul>${mp && !mp.out && V.mystate ? `<li><a href="#mystate">${esc(tx(`My state guide: ${mp.name} (official offices and Praxis passing scores from ETS)`, `Guía de mi estado: ${mp.name} (oficinas oficiales y puntajes de Praxis de ETS)`))}</a></li>` : V.mystate ? `<li><a href="#mystate">${esc(tx('Choose my state to see its official offices', 'Elegir mi estado para ver sus oficinas oficiales'))}</a></li>` : ''}${off('ets')}${off('scores')}</ul>`);
    if (state && typeof OWN_TESTS !== 'undefined' && OWN_TESTS[state]) out.push(`<p>${esc(tx(`${state} runs its own educator tests for most licenses (${OWN_TESTS[state]}), so check its education department first.`, `${state} tiene sus propios exámenes para la mayoría de licencias (${OWN_TESTS[state]}); revisa primero su departamento de educación.`))}</p>`);
    else out.push(`<p class="small">${esc(tx('Your state education department\'s licensure page is always the final word.', 'La página de licencias del departamento de educación de tu estado siempre tiene la última palabra.'))}${state === 'Mississippi' ? ' ' + hdLink('#mississippi', 'Mississippi pathways', 'Rutas en Misisipi') : ''}</p>`);
  } else if (/college|sat\b|act\b|admission|universidad|admisi/i.test(t)) {
    out.push(`<p>${esc(tx('Most colleges accept either the SAT or the ACT, and many are test-optional. Each college\'s admissions page says what it requires and the scores it admits.', 'La mayoría de universidades aceptan el SAT o el ACT, y muchas no exigen examen. La página de admisiones de cada una dice qué pide y qué puntajes admite.'))}</p><ul>${off('sat')}${off('act')}</ul>`);
  } else if (/career|job|work|pay|salary|carrera|trabajo|empleo|sueldo/i.test(t)) {
    const G = typeof GOALS !== 'undefined' ? GOALS : [];
    out.push(`<p>${esc(tx('Pick the goal closest to yours. Each one lists the McLearn courses that build toward it:', 'Elige la meta más cercana a la tuya. Cada una muestra los cursos de McLearn que te acercan:'))}</p><ul>${G.slice(0, 9).map(g => `<li><b>${esc(g.label)}</b>: ${g.courses.map(byId).filter(Boolean).map(x => `<a href="#course-${esc(x.slug)}">${esc(x.title)}</a>`).join(', ')}</li>`).join('')}</ul><p>${hdLink('#counselor', 'Get a plan for my goal', 'Obtener un plan para mi meta')} · ${hdLink('#schools', 'Browse the schools', 'Ver las escuelas')}</p>`);
  }
  const pub = c && typeof PUBLISHER !== 'undefined' ? PUBLISHER[c.id] : '', offs = E && (E.official || []).length ? E.official.slice(0, 3).map(o => `<li><a href="${esc(o[1])}" target="_blank" rel="noopener">${esc(o[0])}</a></li>`).join('')
    : pub === 'ETS' ? off('ets') + off('scores') : pub === 'ACT, Inc.' ? off('act') : pub === 'College Board' ? off('sat') : '';
  if (E) out.push(`<p><b>${esc(E.name || c.title)}</b></p>${E.pass ? `<p>${esc(E.pass)}</p>` : ''}${offs ? `<p>${esc(tx('Official sources:', 'Fuentes oficiales:'))}</p><ul>${offs}</ul>` : ''}<p>${hdLink('#roadmap-' + c.slug, 'My exam roadmap for this test', 'Mi ruta para este examen')}</p>`);
  if (!out.length) { const goal = typeof enGoal === 'function' && enDone() ? enGoal() : null;
    out.push(goal ? `<p>${esc(tx(`Your goal: ${goal.label}.`, `Tu meta: ${goal.label}.`))} ${esc(goal.why || '')}</p><p>${esc(tx('Courses on this path:', 'Cursos de esta ruta:'))} ${goal.courses.map(byId).filter(Boolean).map(x => `<a href="#course-${esc(x.slug)}">${esc(x.title)}</a>`).join(', ')}</p>`
      : `<p>${esc(tx('Tell me your goal (a teaching license, college, a career, a business) and I\'ll map the courses and official steps. The course counselor can also build a plan from your goal and state.', 'Cuéntame tu meta (una licencia de maestro, la universidad, una carrera, un negocio) y te muestro los cursos y los pasos oficiales. El consejero de cursos también arma un plan con tu meta y estado.'))}</p><p>${hdLink('#counselor', 'Open the course counselor', 'Abrir el consejero de cursos')}</p>`); }
  out.push(`<p class="small muted">${esc(tx('Always confirm requirements with the official organization: your state education department, ETS, ACT or College Board.', 'Confirma siempre los requisitos con la organización oficial: el departamento de educación de tu estado, ETS, ACT o College Board.'))}</p>`);
  return out.join('');
}

/* ---------- Answering ---------- */
const HD_DEVICE_ROLE = {
  professor:'ROLE: You are an AI lecture assistant, not a human professor. Explain like a short, clear lecture: the big idea, why it matters, one concrete example, then a one-line summary.',
  tutor:'ROLE: You are a step-by-step tutor. Work one step at a time and check understanding with a short question.',
  counselor:'ROLE: You are an automated study counselor, not a licensed counselor or therapist. Help with schedules, pacing, motivation and choosing courses using the LEARNER PLAN. If the learner sounds stressed, give two or three gentle tips and suggest a trusted adult or school counselor.',
  advisor:'ROLE: You are an automated academic and career pathway advisor. Never state licensing rules, required tests or passing scores as fact unless the passages give them. Always end by naming the official place to confirm.'
};
const HD_AI_RULE = 'You are an AI study helper: never claim to be a human, teacher, professor, licensed counselor, nurse, doctor or other licensed professional. If you are not sure, or the passages do not cover it, say so instead of guessing. Education only: for medical, mental-health, legal or financial needs, point to a qualified professional and the McLearn Get help page.';
const HD_HINT = 'The learner is in the middle of an unanswered practice question. Do NOT say which choice is correct, do not narrow it to one choice, and do not solve it for them, even if asked. Give one hint or one guiding question at a time.';
const HD_DRAFT = /\b(write|draft|rewrite|re-write|edit|proofread|revise|improve|polish|fix|translate|review|critique|feedback|grade|score|evaluate|check)\b.{0,60}\b(my|our)\b.{0,40}\b(commentary|draft|entry|portfolio|profile|reflection|response|paragraph|essay|form|writing|analysis|section|answer|submission|evidence|component)\b|\b(redacta|escribe|reescribe|corrige|revisa|mejora|traduce|eval[uú]a|califica)\b.{0,60}\b(mi|mis)\b/i;
const HD_PORTFOLIO = 'NATIONAL BOARD PORTFOLIO RULE: The learner is in a National Board portfolio course. The National Board forbids AI from drafting, rewriting, editing, translating, scoring or giving feedback on any portfolio writing, form, plan or evidence. Only explain the requirements and lesson content in general terms. If asked to write, improve, review or score any part of their submission, or if the message contains their draft, politely decline and suggest a colleague or candidate support provider.';
async function hdAnswer(role, text, live){
  if (HD_SELF.test(text)) return {html:hdSafeReply(), eng:'safety'};
  let X = hdCtx(); const c = X.c, requestHash=location.hash;
  if(c && FULL[c.id] && !c.full) {
    try { await aiLimit(ensureFull(c), 15000); if(!c.full)throw Error('Course unavailable'); }
    catch(_) {return {html:`<p>${esc(tx('The complete course could not be loaded. Please reconnect or open the course before asking again. I will not answer from an outdated outline.','No se pudo cargar el curso completo. Vuelve a conectarte o abre el curso antes de preguntar.'))}</p>`,eng:'offline'};}
    if(location.hash!==requestHash)return {html:'<p>Course context changed. Please ask again on the current page.</p>',eng:'offline'};
    X=hdCtx();
  }
  // Gate every response engine before searching the question bank or sending a prompt.
  if(X.hintOnly && (role==='tutor'||role==='professor'))return {html:hdHint(X),eng:'offline'};
  if (!TUT.ready) await aiLimit(tutorEngines(), AI_WAIT.status + 1000).catch(() => { TUT.ready = true; });
  const eng = engineName(), es = esUI(), lo = live ? {onText:live.onText, signal:live.ctl.signal} : {};
  const hist = (HD.msgs[role] || []).filter(m => m.text).slice(-4).map(m => ({role:m.who === 'ai' ? 'assistant' : 'user', content:m.text}));
  let ctx = '', extra = '', R = [];
  if (role === 'counselor') { const pl = hdPlan(); ctx = 'LEARNER PLAN:\n' + (pl.text || 'No classes chosen yet.'); if (c) ctx += `\nCourse on screen: ${c.title}`; }
  else {
    if (!c && role !== 'advisor') return {html:`<p>${esc(tx('Which course is this about? Pick one above and ask again.', '¿De qué curso se trata? Elige uno arriba y pregunta otra vez.'))}</p>`, eng:'offline', pick:true};
    if (c) { R = hdSearch(c, text, X); ctx = ctxText(R); }
    if (X.lesson) extra += `The learner is reading Lesson ${X.li + 1}: ${X.lesson.title}.\n`;
    if (X.q && X.hintOnly) extra += `CURRENT PRACTICE QUESTION (not answered yet): ${X.q.q}\nChoices: ${X.q.choices.join(' | ')}\n`;
    if (X.q && !X.hintOnly) extra += `PRACTICE QUESTION THE LEARNER JUST ANSWERED: ${X.q.q}\nChoices: ${X.q.choices.join(' | ')}\nLearner chose: ${X.picked >= 0 ? X.q.choices[X.picked] : 'a typed answer'}\nCorrect answer: ${X.q.choices[X.q.answer]}\nExplanation: ${X.q.explanation}\n`;
    if (role === 'advisor' && typeof myPlaceName === 'function' && myPlaceName()) extra += `Learner's state or territory: ${myPlaceName()}.\n`;
    if (role === 'advisor' && c && typeof EXAMS !== 'undefined' && EXAMS[c.id]) { const E = EXAMS[c.id]; extra += `EXAM FACTS FROM THE COURSE: ${E.name || ''}. ${E.pass || ''} Official pages: ${(E.official || []).map(o => o[0] + ' ' + o[1]).join('; ')}\n`; }
  }
  /* National Board portfolio: decline drafting, editing, translating or critiquing portfolio writing (NBPTS rule). */
  if (c && aiNoDraft(c)) {
    if (HD_DRAFT.test(text) || text.length > 350) return {html:`<p>${esc(tx('I can\'t help with that one. The National Board does not allow AI to draft, rewrite, edit, translate or give feedback on portfolio writing, forms or evidence, so I won\'t look at or write any part of your submission.', 'No puedo ayudar con eso. El National Board no permite que la IA redacte, reescriba, edite, traduzca ni comente textos, formularios o evidencia del portafolio, así que no reviso ni escribo ninguna parte de tu entrega.'))}</p><p>${esc(tx('What I can do: explain a requirement, a rubric idea or a lesson in this course. For feedback on your draft, ask a colleague or a National Board candidate support provider, who must also follow the National Board\'s ethics rules.', 'Lo que sí puedo hacer: explicar un requisito, una idea de la rúbrica o una lección del curso. Para comentarios sobre tu borrador, pide ayuda a un colega o a un programa de apoyo a candidatos, que también debe seguir las reglas éticas del National Board.'))}</p>`, eng:'offline'};
    extra += `${HD_PORTFOLIO}\n`;
  }
  /* Offline-first shortcuts: a hint request on an unanswered question always uses the course's own safe hints. */
  if (X.hintOnly && role === 'tutor' && /^(give me a )?hint|pista|another hint|otra pista/i.test(text.trim())) return {html:hdHint(X), eng:'offline'};
  try {
    if (eng === 'device') {
      const t = await askDevice(`${HD_DEVICE_ROLE[role]}${role === 'tutor' ? '\n' + (SPEC[hdSpec(X)] || SPEC.academic).dev : ''}\n${HD_AI_RULE}${X.hintOnly ? '\n' + HD_HINT : ''}${es ? '\nAnswer in Spanish.' : ''}\nCOURSE: ${c ? c.title : ''}\n${role === 'counselor' ? ctx : 'COURSE PASSAGES:\n' + ctx}`, `${extra}Learner: ${text}`, lo);
      return {html:mdToHtml(t), text:t, src:R, c, eng:'device'};
    }
    if (eng === 'cloud') {
      const t = await askCloud(c, ctx + (extra ? '\n\n' + extra : ''), [...hist, {role:'user', content:text}], {role, hintOnly:X.hintOnly, lang:es ? 'es' : 'en', specialty:role === 'tutor' ? hdSpec(X) : role === 'advisor' ? 'career' : '', ...lo});
      return {html:mdToHtml(t), text:t, src:R, c, eng:'cloud'};
    }
  } catch (e) { const o = hdOffline(role, text, X, R); o.note = e && e.stopped ? tx('You asked for the answer now, so here it is from your course.', 'Pediste la respuesta ya, así que aquí está con tu curso.') : (e && e.message ? e.message + ' ' : '') + tx('Here is the answer from your course instead.', 'Aquí está la respuesta con tu curso.'); return o; }
  return hdOffline(role, text, X, R);
}
function hdOffline(role, text, X, R){
  const c = X.c;
  if (role === 'counselor') return {html:hdCounselOffline(text), eng:'offline'};
  if (role === 'advisor') return {html:hdAdviseOffline(text, c), eng:'offline'};
  if (X.hintOnly) {
    if (/why|explain|answer|correct|right|which|por qu[eé]|respuesta|correcta|cu[aá]l/i.test(text)) return {html:`<p>${esc(tx('I\'ll keep the answer secret until you choose, so the practice counts. Here\'s a nudge instead:', 'Guardo la respuesta hasta que elijas, para que la práctica cuente. Aquí va una ayuda:'))}</p>${hdHint(X)}`, eng:'offline'};
    const o = offlineAnswer(c, text, R); return {...o, html:`<p class="small muted">${esc(tx('From your lessons (the answer to the question on screen is held back until you choose):', 'De tus lecciones (la respuesta de la pregunta en pantalla se guarda hasta que elijas):'))}</p>` + o.html, c, eng:'offline'};
  }
  if (X.q && X.answered && /why|explain|mistake|wrong|por qu[eé]|explica|error/i.test(text)) {
    const right = X.q.choices[X.q.answer], ok = X.picked === X.q.answer;
    return {html:`<p><b>${esc(tx(ok ? 'You got it.' : 'Here\'s the key idea.', ok ? 'Lo lograste.' : 'Esta es la idea clave.'))}</b> ${esc(tx(`The answer is "${right}".`, `La respuesta es "${right}".`))}</p><p>${esc(X.q.explanation)}</p>${!ok && X.picked >= 0 && Array.isArray(X.q.whyNot) ? (w => w ? `<p><b>${esc(tx('Why your choice is tempting but wrong:', 'Por qué tu opción tienta pero no es correcta:'))}</b> ${esc(w[1])}</p>` : '')(X.q.whyNot.find(x => x && x[0] === X.q.choices[X.picked])) : ''}`, src:R, c, eng:'offline'};
  }
  const o = offlineAnswer(c, text, R); return {...o, c, eng:'offline'};
}

/* ---------- Starters ---------- */
function hdStarters(role, X){
  const S2 = (en, es) => tx(en, es);
  if (role === 'professor') return X.lesson ? [S2('Explain this lesson simply', 'Explícame esta lección de forma sencilla'), S2('Give me a real-world example', 'Dame un ejemplo de la vida real'), S2('What are the key terms here?', '¿Cuáles son los términos clave aquí?')]
    : X.c ? [S2(`What are the big ideas in ${X.c.title}?`, `¿Cuáles son las grandes ideas de ${X.c.title}?`), S2('Where should I start?', '¿Por dónde empiezo?')] : [];
  if (role === 'tutor') return X.hintOnly ? [S2('Give me a hint', 'Dame una pista'), S2('What is this question really asking?', '¿Qué pide realmente esta pregunta?'), S2('Which key idea does this test?', '¿Qué idea clave evalúa?')]
    : X.q ? [S2('Explain why that is the answer', 'Explica por qué esa es la respuesta'), S2('How can I remember this?', '¿Cómo puedo recordarlo?')]
    : X.lesson ? [S2('Walk me through this step by step', 'Explícamelo paso a paso'), S2('Check my understanding with a question', 'Comprueba lo que entendí con una pregunta')] : X.c ? [S2('Help me with the part I find hardest', 'Ayúdame con la parte más difícil')] : [];
  if (role === 'counselor') return [S2('Am I on track?', '¿Voy al día?'), S2('Plan my week', 'Planea mi semana'), S2('What should I study next?', '¿Qué estudio ahora?'), S2('I feel stressed about studying', 'Me siento estresado con el estudio')];
  if (role === 'advisor') return [...(X.c && typeof EXAMS !== 'undefined' && EXAMS[X.c.id] ? [S2('What do I need to know about this exam?', '¿Qué necesito saber de este examen?')] : []), S2('What are my state\'s requirements?', '¿Cuáles son los requisitos de mi estado?'), S2('Which careers fit my goal?', '¿Qué carreras van con mi meta?'), S2('Help me with college admissions tests', 'Ayúdame con los exámenes de admisión')];
  return [];
}

/* ---------- Drawing ---------- */
function hdMsgs(role){
  const L = HD.msgs[role] || [];
  return L.map((m, k) => m.who === 'me' ? `<div class="hdm me"><p>${esc(m.text)}</p></div>`
    : `<div class="hdm ai"${k === L.length - 1 ? ' id="hdlast"' : ''}>${m.html}${m.note ? `<p class="tiny note">${esc(m.note)}</p>` : ''}${m.src && m.cid && byId(m.cid) && byId(m.cid).lessons ? srcLine(byId(m.cid), m.src) : ''}<p class="tiny muted hdeng">${esc(m.spec ? specName(m.spec) : hdRole(role).t[esUI() ? 1 : 0])} · ${esc(m.eng === 'safety' ? tx('Safety message', 'Mensaje de seguridad') : m.eng === 'offline' ? tx('Offline helper (answers from your course, no AI)', 'Ayuda sin conexión (responde con tu curso, sin IA)') : (m.eng === 'device' ? tx('On-device AI', 'IA en el dispositivo') : tx('Free cloud AI', 'IA gratis en la nube')) + ' · ' + tx('AI can be wrong: check it against your lesson', 'La IA puede equivocarse: compárala con tu lección'))}</p></div>`).join('')
    + (HD.busy ? `<div class="hdm ai" id="hdlive" aria-busy="true">${HD.live ? aiLiveHTML(HD.live, 'hdStop') : `<p class="muted">${esc(tx('Thinking…', 'Pensando…'))}</p>`}</div>` : '');
}
function hdCoursePick(X){
  const list = courses.slice().sort((a, b) => !!prog(b.id).started - !!prog(a.id).started);
  return `<div class="hdpick"><label for="hdcourse" class="small">${esc(tx('Course', 'Curso'))}</label><select id="hdcourse" data-act="hdCourse">${opt('', X.c ? X.c.id : '', tx('Choose a course', 'Elige un curso'))}${list.map(c => opt(c.id, X.c ? X.c.id : '', c.title)).join('')}</select></div>`;
}
function hdBody(){
  const r = HD.role, X = hdCtx(), R = hdRole(r);
  if (r === 'teacher') return hdTeacherHTML(X);
  const L = HD.msgs[r] || [], eng = TUT.ready ? engineName() : null, here = hdHere(X), st = hdStarters(r, X);
  const cloudOffer = TUT.ready && eng === 'offline' && TUT.cloud && S.tutorMode !== 'offline' && !S.tutorCloud && !(typeof isU13 === 'function' && isU13());
  const sp = r === 'tutor' ? SPEC[hdSpec(X)] || SPEC.academic : null;
  return `<p class="hdintro small">${sp ? `<b>${esc(specName(hdSpec(X)))} (${esc(tx('AI', 'IA'))})</b>: ${esc(tx(sp.d[0], sp.d[1]))} ${esc(tx('Answers from this course\'s lessons. Hints, not answers, while you practice.', 'Responde con las lecciones del curso. Pistas, no respuestas, mientras practicas.'))}` : esc(tx(R.d[0], R.d[1]))}</p>
  ${here && HD.useCtx ? `<div class="hdctx small"><span>${esc(tx('Helping with', 'Ayudando con'))}: <b>${esc(here)}</b></span><button class="link tiny" data-act="hdCtxToggle">${esc(tx('Don\'t use this page', 'No usar esta página'))}</button></div>`
    : !HD.useCtx ? `<div class="hdctx small"><span>${esc(tx('Not using the page you are on.', 'Sin usar la página en la que estás.'))}</span><button class="link tiny" data-act="hdCtxToggle">${esc(tx('Use this page', 'Usar esta página'))}</button></div>` : ''}
  ${X.c && aiNoDraft(X.c) && r !== 'teacher' ? aiRuleNote() : ''}
  ${(r === 'professor' || r === 'tutor' || r === 'advisor') && !(X.onPage && X.c) ? hdCoursePick(X) : ''}
  <div class="hdlog" id="hdlog" aria-live="polite" aria-relevant="additions">${L.length ? hdMsgs(r) : `<p class="muted small">${esc(tx('Ask anything, or tap a suggestion:', 'Pregunta lo que quieras o toca una sugerencia:'))}</p>`}</div>
  ${st.length ? `<div class="chips hdchips">${st.map(s => `<button class="chip" data-act="hdAsk" data-q="${esc(s)}">${esc(s)}</button>`).join('')}</div>` : ''}
  ${cloudOffer ? `<div class="note tiny hdcloud">${esc(tx('Want fuller, conversational answers? The free cloud AI (ages 13 and up) sends your question and related lesson text to McLearn\'s server and Cloudflare\'s AI. Personal details are removed first and nothing is stored.', '¿Quieres respuestas más completas? La IA gratis en la nube (13 años o más) envía tu pregunta y el texto de la lección al servidor de McLearn y a la IA de Cloudflare. Se quitan los datos personales y no se guarda nada.'))} <button class="link tiny" data-act="tutorCloudOn">${esc(tx('Turn it on', 'Activarla'))}</button></div>` : ''}
  <form data-form="hd" class="hdform"><label class="sr" for="hdq">${esc(tx(`Message the ${R.t[0].toLowerCase()}`, `Mensaje para el ${R.t[1].toLowerCase()}`))}</label>
    <textarea id="hdq" name="q" rows="2" maxlength="600" placeholder="${esc(tx(X.hintOnly && r === 'tutor' ? 'Ask for a hint, or say what confuses you…' : 'Type your question…', X.hintOnly && r === 'tutor' ? 'Pide una pista o di qué te confunde…' : 'Escribe tu pregunta…'))}" enterkeyhint="send"></textarea>
    <div class="row hdsend">${typeof SR !== 'undefined' && SR ? `<button type="button" class="btn sm quiet" data-act="hdMic" aria-label="${esc(tx('Ask by voice', 'Preguntar por voz'))}">🎤</button>` : ''}${L.length ? `<button type="button" class="btn sm ghost" data-act="hdClear">${esc(tx('Clear', 'Borrar'))}</button>` : ''}${DEV.speech && L.some(m => m.who === 'ai') ? `<button type="button" class="btn sm ghost" data-act="hdRead">${esc(tx('Read aloud', 'Leer en voz alta'))}</button><button type="button" class="btn sm ghost" data-act="hdStopRead">${esc(tx('Stop voice','Detener voz'))}</button>` : ''}<button class="btn sm">${esc(tx('Send', 'Enviar'))}</button></div></form>
  <p class="tiny muted hdfoot">${esc(eng ? tx(`Now answering: ${ENGINE_LABEL[eng]}.`, `Responde: ${{device:'IA en el dispositivo', 'device-dl':'IA en el dispositivo', cloud:'IA gratis en la nube', offline:'ayuda sin conexión con tu curso'}[eng]}.`) : '')} ${esc(tx('These helpers are AI and automated guides, not live people. Need a person?', 'Estas ayudas son IA y guías automáticas, no personas en vivo. ¿Necesitas a una persona?'))} <button class="link tiny" data-act="hdRole" data-r="teacher">${esc(tx('Message my teacher', 'Escribir a mi maestro'))}</button> · <a class="tiny" href="#gethelp">${esc(tx('Get help (crisis, health, disability)', 'Obtener ayuda (crisis, salud, discapacidad)'))}</a></p>`;
}

/* ---------- My teacher (a real person) ---------- */
const hdSigned = () => typeof signedIn === 'function' && signedIn();
async function hdTeacherLoad(force){
  if (!hdSigned()) { HD.tq = null; return; }
  if (!force && HD.tq && Date.now() - HD.tqAt < 60000) return;
  try { HD.tq = await api('askteacher'); HD.tqErr = ''; HD.tqAt = Date.now(); } catch (e) { HD.tqErr = e.message; }
  hdBadge();
}
const hdUnseen = () => HD.tq ? HD.tq.mine.filter(q => q.answer && !q.seen).length + HD.tq.inbox.filter(q => !q.answer).length : 0;
const hdWhen = t => new Date(t).toLocaleString(esUI() ? 'es' : 'en-US', {month:'short', day:'numeric', hour:'numeric', minute:'2-digit'});
function hdTeacherHTML(X){
  const req = `<p class="small">${esc(tx('No teacher in McLearn yet? You can ask McLearn Media for live tutoring or a class.', '¿Aún no tienes maestro en McLearn? Puedes pedir a McLearn Media tutoría en vivo o una clase.'))} <a href="#request">${esc(tx('Send a request', 'Enviar una solicitud'))}</a>. <span class="muted">${esc(tx('Live help is arranged by request and is not guaranteed.', 'La ayuda en vivo se organiza por solicitud y no está garantizada.'))}</span></p>`;
  const honest = `<p class="hdintro small">${esc(tx('This goes to a real person: the teacher of a class you joined. Teachers answer when they are next online, so it is not instant. For help right now, ask the AI tutor.', 'Esto le llega a una persona real: el maestro de una clase a la que te uniste. Responde cuando esté en línea, así que no es inmediato. Para ayuda ahora mismo, pregunta al tutor de IA.'))}</p>`;
  if (!hdSigned()) return honest + `<div class="band hdcard"><p>${esc(tx('To message your teacher, sign in with a free McLearn account and join your teacher\'s class with the class code they give you.', 'Para escribir a tu maestro, entra con una cuenta gratis de McLearn y únete a su clase con el código que te dé.'))}</p><div class="row"><a class="btn sm" href="#account">${esc(tx('Sign in or create an account', 'Entrar o crear una cuenta'))}</a><a class="btn sm quiet" href="#groups">${esc(tx('Join a class', 'Unirme a una clase'))}</a></div></div>` + req;
  if (!HD.tq) { hdTeacherLoad().then(() => HD.open && HD.role === 'teacher' && hdDraw()); return honest + `<p class="muted small" role="status">${esc(HD.tqErr || tx('Loading your classes…', 'Cargando tus clases…'))}</p>`; }
  const T = HD.tq, learn = T.classes.filter(c => !c.mine), teach = T.classes.filter(c => c.mine);
  let h = honest;
  if (teach.length) {
    const open = T.inbox.filter(q => !q.answer), done = T.inbox.filter(q => q.answer);
    h += `<h3 class="h4">${esc(tx('Questions from my students', 'Preguntas de mis estudiantes'))}</h3>${open.length ? open.map(q => `<div class="hdq"><p class="tiny muted">${esc(q.name)} · ${esc(q.gname)} · ${esc(hdWhen(q.created))}${q.ctx ? ' · ' + esc(q.ctx) : ''}</p><p>${esc(q.text)}</p>
      <form data-form="hdReply" data-g="${esc(q.group_id)}" data-id="${esc(q.id)}" class="hdform"><label class="sr" for="hr-${esc(q.id)}">${esc(tx('Your answer to', 'Tu respuesta a'))} ${esc(q.name)}</label><textarea id="hr-${esc(q.id)}" name="a" rows="2" maxlength="2000"></textarea><div class="row hdsend"><button class="btn sm">${esc(tx('Send answer', 'Enviar respuesta'))}</button></div></form></div>`).join('')
      : `<p class="muted small">${esc(tx('No open questions. New ones show up here and on the help button.', 'No hay preguntas abiertas. Las nuevas aparecen aquí y en el botón de ayuda.'))}</p>`}
      ${done.length ? `<details><summary class="small">${esc(tx(`Answered (${done.length})`, `Respondidas (${done.length})`))}</summary>${done.slice(0, 30).map(q => `<div class="hdq"><p class="tiny muted">${esc(q.name)} · ${esc(q.gname)}</p><p>${esc(q.text)}</p><p class="hdans"><b>${esc(tx('You', 'Tú'))}:</b> ${esc(q.answer)}</p></div>`).join('')}</details>` : ''}`;
  }
  if (learn.length) {
    const cur = learn.find(c => c.id === HD.cls) || learn[0], here = hdHere(X);
    h += `<form data-form="hdTeacher" class="hdform band hdcard">${learn.length > 1 ? `<label for="hdcls" class="small">${esc(tx('Send to', 'Enviar a'))}</label><select id="hdcls" name="g">${learn.map(c => opt(c.id, cur.id, `${c.teacher} · ${c.name}`)).join('')}</select>` : `<p class="small" style="margin:0 0 6px">${esc(tx('To', 'Para'))}: <b>${esc(cur.teacher)}</b> · ${esc(cur.name)}<input type="hidden" name="g" value="${esc(cur.id)}"></p>`}
      <label for="hdtq" class="small">${esc(tx('Your question', 'Tu pregunta'))}</label><textarea id="hdtq" name="q" rows="3" maxlength="800" required></textarea>
      ${here ? `<label class="small hdinc"><input type="checkbox" name="ctx" value="1" checked> ${esc(tx(`Include what I'm looking at: ${here}`, `Incluir lo que estoy viendo: ${here}`))}</label>` : ''}
      <p class="tiny muted">${esc(tx('Your teacher sees your name and question. Don\'t include phone numbers, emails or addresses.', 'Tu maestro ve tu nombre y tu pregunta. No incluyas teléfonos, correos ni direcciones.'))}</p>
      <div class="row hdsend"><button class="btn sm"${HD.sending ? ' disabled' : ''}>${esc(tx('Send to my teacher', 'Enviar a mi maestro'))}</button></div></form>
      <h3 class="h4">${esc(tx('My questions', 'Mis preguntas'))}</h3>${T.mine.length ? T.mine.map(q => `<div class="hdq${q.answer && !q.seen ? ' new' : ''}"><p class="tiny muted">${esc(q.gname)} · ${esc(hdWhen(q.created))}${q.answer && !q.seen ? ` · <b>${esc(tx('New answer', 'Respuesta nueva'))}</b>` : ''}</p><p>${esc(q.text)}</p>${q.answer ? `<p class="hdans"><b>${esc(tx('Teacher', 'Maestro'))}:</b> ${esc(q.answer)}</p>` : `<p class="tiny muted">${esc(tx('Waiting for your teacher.', 'Esperando a tu maestro.'))} <button class="link tiny" data-act="hdDelQ" data-g="${esc(q.group_id)}" data-id="${esc(q.id)}">${esc(tx('Take back', 'Retirar'))}</button></p>`}</div>`).join('')
      : `<p class="muted small">${esc(tx('Questions you send, and your teacher\'s answers, show up here.', 'Aquí verás las preguntas que envíes y las respuestas de tu maestro.'))}</p>`}`;
    if (T.mine.some(q => q.answer && !q.seen)) setTimeout(() => api('askteacher/seen', {method:'POST'}).then(() => { T.mine.forEach(q => { if (q.answer) q.seen = 1; }); hdBadge(); }).catch(() => {}), 1500);
  }
  if (!T.classes.length) h += `<div class="band hdcard"><p>${esc(tx('You are not in a class yet. Ask your teacher for their class code, then join the class.', 'Aún no estás en una clase. Pide a tu maestro el código de su clase y únete.'))}</p><a class="btn sm" href="#groups">${esc(tx('Join a class', 'Unirme a una clase'))}</a></div>`;
  return h + (learn.length || !teach.length ? req : '') + `<p class="tiny"><button class="link tiny" data-act="hdRefresh">${esc(tx('Check for new answers', 'Buscar respuestas nuevas'))}</button></p>`;
}

/* ---------- The panel ---------- */
function hdMount(){
  if (document.getElementById('hdfab')) return;
  document.body.insertAdjacentHTML('beforeend', `<button type="button" class="hdfab noprint" id="hdfab" aria-expanded="false" aria-controls="hdpanel" data-act="hdToggle">${hdSvg('<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>')}<span class="hdfab-t">${esc(tx('Help', 'Ayuda'))}</span><span class="hdbadge" id="hdbadge" hidden></span></button>
  <section class="hdpanel noprint" id="hdpanel" role="dialog" aria-modal="false" aria-labelledby="hdtitle" hidden></section>`);
}
function hdDraw(){
  const el = document.getElementById('hdpanel'); if (!el) return;
  const a = document.activeElement, keep = a && el.contains(a) ? a.id : null, typed = (document.getElementById('hdq') || {}).value || '';
  el.innerHTML = `<header class="hdhead"><div><h2 id="hdtitle">${esc(tx('Help chat', 'Chat de ayuda'))}</h2><p class="tiny muted">${esc(tx('AI helpers any time · your teacher when they are online', 'Ayudas de IA a cualquier hora · tu maestro cuando esté en línea'))}</p></div>
    <div class="row"><a class="ibtn hdmore" href="#studyhelp" aria-label="${esc(tx('All study help', 'Toda la ayuda para estudiar'))}" title="${esc(tx('All study help', 'Toda la ayuda para estudiar'))}">${hdSvg('<path d="M4 6h16M4 12h16M4 18h16"/>')}</a><button class="ibtn" data-act="hdClose" aria-label="${esc(tx('Close help chat', 'Cerrar el chat de ayuda'))}">${hdSvg('<path d="M6 6l12 12M18 6L6 18"/>')}</button></div></header>
    <div class="hdroles" role="group" aria-label="${esc(tx('Who do you want to ask?', '¿A quién quieres preguntar?'))}">${HD_ROLES.map(r => `<button type="button" class="hdrole${r.id === HD.role ? ' on' : ''}${r.ai ? '' : ' human'}" data-act="hdRole" data-r="${r.id}" aria-pressed="${r.id === HD.role}">${hdSvg(r.svg)}<span>${esc(hdRoleName(r, r.id === 'tutor' ? hdCtx() : null))}</span>${r.ai ? `<small>${esc(tx('AI', 'IA'))}</small>` : `<small>${esc(tx('Person', 'Persona'))}</small>`}</button>`).join('')}</div>
    <div class="hdbody">${hdBody()}</div>`;
  const q = document.getElementById('hdq'); if (q && typed) q.value = typed;
  if (keep && document.getElementById(keep)) document.getElementById(keep).focus({preventScroll:true});
  const last = document.getElementById('hdlast'); if (last) last.scrollIntoView({block:'nearest'});
}
function hdBadge(){
  const b = document.getElementById('hdbadge'); if (!b) return; const n = hdUnseen();
  b.hidden = !n; b.textContent = n > 9 ? '9+' : String(n || '');
  const f = document.getElementById('hdfab'); if (f) f.setAttribute('aria-label', tx('Help chat', 'Chat de ayuda') + (n ? ' (' + tx(`${n} new from your class`, `${n} nuevo(s) de tu clase`) + ')' : ''));
}
function hdShow(open, focus){
  const p = document.getElementById('hdpanel'), f = document.getElementById('hdfab'); if (!p || !f) return;
  if (open && hdLocked()) { toast(tx('Help is paused during timed exams and checks, so your score stays your own.', 'La ayuda se pausa durante exámenes y pruebas, para que tu resultado sea solo tuyo.')); return; }
  HD.open = open; p.hidden = !open; f.setAttribute('aria-expanded', String(open)); document.body.classList.toggle('hd-open', open);
  if (open) { hdDraw(); if (HD.role === 'teacher') hdTeacherLoad(true).then(() => HD.open && HD.role === 'teacher' && hdDraw()); if (focus !== false) { const q = document.getElementById('hdq') || p.querySelector('.hdrole.on'); if (q) q.focus(); } }
  else if (focus !== false) f.focus();
}
function hdSync(){
  hdMount();
  const f = document.getElementById('hdfab'), locked = hdLocked(); if (!f) return;
  f.hidden = locked; if (locked && HD.open) hdShow(false, false);
  const t = f.querySelector('.hdfab-t'); if (t) t.textContent = tx('Help', 'Ayuda');
  if (HD.open) hdDraw();
  hdBadge();
}
AFTER.push(hdSync);
window.addEventListener('hashchange', () => setTimeout(hdSync, 0));
document.addEventListener('keydown', e => { if (e.key === 'Escape' && HD.open && !document.querySelector('.modal')) { const p = document.getElementById('hdpanel'); if (p && (p.contains(document.activeElement) || window.innerWidth <= 700)) { e.preventDefault(); hdShow(false); } } });
document.addEventListener('keydown', e => { if (e.key === 'Enter' && !e.shiftKey && e.target && e.target.id === 'hdq') { e.preventDefault(); const f = e.target.form; if (f) f.requestSubmit ? f.requestSubmit() : f.dispatchEvent(new Event('submit', {cancelable:true, bubbles:true})); } });
/* Teachers and students hear about new answers without opening the panel: a light check every few minutes while the page is visible. */
setInterval(() => { if (hdSigned() && document.visibilityState === 'visible') hdTeacherLoad(true).then(() => { if (HD.open && HD.role === 'teacher') hdDraw(); }); }, 180000);
setTimeout(() => { if (hdSigned()) hdTeacherLoad(true); }, 4000);

async function hdSend(text){
  text = String(text || '').trim(); if (!text || HD.busy) return; const role = HD.role; if (role === 'teacher') return;
  (HD.msgs[role] = HD.msgs[role] || []).push({who:'me', text}); HD.busy = true;
  HD.live = aiLiveStart({}, () => { const e = document.getElementById('hdlive'); if (e) { const l = document.getElementById('hdlog'); if (l && l.scrollHeight - l.scrollTop - l.clientHeight < 120) l.scrollTop = l.scrollHeight; } return e; }, 'hdStop'); hdDraw();
  let a; try { a = await hdAnswer(role, text, HD.live); } catch (e) { console.error(e); a = {html:`<p>${esc(tx('Something went wrong. Try again in a moment.', 'Algo salió mal. Inténtalo de nuevo en un momento.'))}</p>`, eng:'offline'}; }
  aiLiveEnd(HD.live); HD.live = null; HD.busy = false; const X = hdCtx();
  HD.msgs[role].push({who:'ai', spec:role === 'tutor' ? hdSpec(X) : null, html:a.html, text:a.text || '', note:a.note || '', eng:a.eng, cid:a.c ? a.c.id : (X.c ? X.c.id : null), src:a.src && a.src.length ? a.src.slice(0, 5).map(x => ({d:{li:x.d.li}})) : null});
  HD.msgs[role] = HD.msgs[role].slice(-30); hdKeep(); log(`Help chat (${role}): ${text.slice(0, 80)}`); hdDraw();
  if (X.hintOnly && a.eng === 'offline' && typeof redraw === 'function' && /^#practice-/.test(location.hash)) { const fo = document.activeElement; redraw(); if (fo && fo.id === 'hdq') { const q = document.getElementById('hdq'); if (q) q.focus({preventScroll:true}); } }
}
Object.assign(A, {
  hdToggle(){ hdShow(!HD.open); },
  hdClose(){ hdShow(false); },
  hdStop(){ if (HD.live && HD.live.ctl) HD.live.ctl.abort(); },
  hdRole(b){ HD.role = b.dataset.r; hdKeep(); hdDraw(); if (HD.role === 'teacher') hdTeacherLoad(true).then(() => HD.open && HD.role === 'teacher' && hdDraw()); const t = document.querySelector('#hdpanel .hdrole.on'); if (t) t.focus({preventScroll:true}); },
  hdAsk(b){ hdSend(b.dataset.q); },
  hdClear(){ HD.msgs[HD.role] = []; hdKeep(); hdDraw(); const q = document.getElementById('hdq'); if (q) q.focus(); },
  hdCtxToggle(){ HD.useCtx = !HD.useCtx; hdDraw(); },
  hdCourse(t){ HD.cid = t.value || null; hdKeep(); hdDraw(); },
  hdRefresh(){ hdTeacherLoad(true).then(hdDraw); },
  hdStopRead(){startVoiceChannel();toast(tx('Narration stopped.','Narración detenida.'));},
  hdRead(){ const L = (HD.msgs[HD.role] || []).filter(m => m.who === 'ai'), m = L[L.length - 1]; if (!m || !DEV.speech || !requireSound()) return; const d = document.createElement('div'); d.innerHTML = m.html; startVoiceChannel(); const u=speechConfig(new SpeechSynthesisUtterance(d.textContent),esUI()?'es-US':'en-US');speechPlay(u); },
  hdMic(b){ if (typeof SR === 'undefined' || !SR) return; b.disabled = true; const q = document.getElementById('hdq');
    try { const r = new SR(); r.lang = esUI() ? 'es-US' : 'en-US'; r.interimResults = false; r.onresult = e => { const t = e.results[0][0].transcript; if(q){q.value=t;q.focus();} toast(tx("Review your transcription, then press Send.","Revisa la transcripción y pulsa Enviar.")); }; r.onend = () => { b.disabled = false; }; r.onerror = () => { b.disabled = false; toast(tx('I couldn\'t hear that. Try again or type it.', 'No te escuché. Inténtalo otra vez o escríbelo.')); }; startVoiceChannel(); r.start(); } catch (e) { b.disabled = false; toast(tx("Microphone unavailable. Type your question instead.","Micrófono no disponible. Escribe tu pregunta.")); } },
  hdDelQ(b){ api(`groups/${b.dataset.g}/ask/${b.dataset.id}`, {method:'DELETE'}).then(() => hdTeacherLoad(true)).then(hdDraw).catch(e => toast(e.message)); }
});
document.addEventListener('submit', async e => {
  const f = e.target, d = f.dataset.form; if (!['hd', 'hdTeacher', 'hdReply'].includes(d)) return; e.preventDefault();
  const o = Object.fromEntries(new FormData(f));
  if (d === 'hd') { const q = String(o.q || '').trim(); if (!q) { toast(tx('Type a question first.', 'Escribe una pregunta primero.')); return; } f.reset(); hdSend(q); return; }
  if (d === 'hdTeacher') { const q = String(o.q || '').trim(); if (q.length < 3) { toast(tx('Write your question first.', 'Escribe tu pregunta primero.')); return; }
    HD.cls = o.g; HD.sending = true; hdDraw();
    try { await api(`groups/${o.g}/ask`, {method:'POST', body:{text:q, ctx:o.ctx ? hdHere(hdCtx()) : ''}}); toast(tx('Sent. Your teacher will answer when they are next online.', 'Enviado. Tu maestro responderá cuando esté en línea.')); log('Asked my teacher a question'); await hdTeacherLoad(true); }
    catch (er) { toast(er.message); } HD.sending = false; hdDraw(); return; }
  if (d === 'hdReply') { const a = String(o.a || '').trim(); if (a.length < 2) { toast(tx('Write your answer first.', 'Escribe tu respuesta primero.')); return; }
    try { await api(`groups/${f.dataset.g}/ask/${f.dataset.id}/answer`, {method:'POST', body:{text:a}}); toast(tx('Answer sent.', 'Respuesta enviada.')); await hdTeacherLoad(true); } catch (er) { toast(er.message); } hdDraw(); }
});

/* ---------- Study help hub: the chat comes first ---------- */
if (typeof V.studyhelp === 'function') {
  const _sh = V.studyhelp;
  V.studyhelp = () => _sh().replace('</header>', `</header><section class="band hdhero"><div><h2 class="h3">${esc(tx('Ask now: professor, tutor, counselor or advisor', 'Pregunta ya: profesor, tutor, consejero o asesor'))}</h2><p class="small muted">${esc(tx('One chat for every helper, on every page, even in the middle of a lesson. AI helpers answer any time; your class teacher answers when they are online.', 'Un chat para todas las ayudas, en cada página, incluso a mitad de una lección. Las ayudas de IA responden a cualquier hora; tu maestro responde cuando esté en línea.'))}</p></div><div class="row">${HD_ROLES.map(r => `<button class="btn sm ${r.id === 'tutor' ? '' : 'quiet'}" data-act="hdOpenAs" data-r="${r.id}">${esc(tx(r.t[0], r.t[1]))}</button>`).join('')}</div></section>`);
}
A.hdOpenAs = b => { HD.role = b.dataset.r; hdKeep(); hdShow(true); };
