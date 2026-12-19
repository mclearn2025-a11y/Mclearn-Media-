/* ---------- #careers: Discover your career path (added 2026-12-14) ----------
   A short, weighted interest quiz shared by every school. Each answer adds points to career fields; the top three
   fields are shown with the McLearn courses that fit them and an official outlook page. Started from the person's
   own 5-question draft, rewritten in McLearn's voice, with a sixth question and McLearn's real courses.
   To add a field: add it to CQ_FIELDS (courses must be real course ids; set soon:true for a planned course) and give
   it weights in CQ_QUESTIONS. Exploration only: it predicts nothing and grants nothing. */
I.careers = '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>';
NAV.push(['careers', 'Discover your career path']);
if (typeof ES_NAV === 'object') Object.assign(ES_NAV, {'Discover your career path':'Descubre tu camino profesional'});

const CQ_FIELDS = {
  electrical:{n:['Electrical work', 'Trabajo eléctrico'], d:['Wiring homes and buildings, troubleshooting circuits and keeping power safe.', 'Cablear casas y edificios, diagnosticar circuitos y mantener la electricidad segura.'], courses:['electrician', 'jobsite_safety'], bls:'https://www.bls.gov/ooh/construction-and-extraction/electricians.htm'},
  plumbing:{n:['Plumbing', 'Plomería'], d:['Water, drains, gas piping and fixtures that keep buildings healthy.', 'Agua, drenajes, tuberías de gas y aparatos que mantienen sanos los edificios.'], courses:['plumbing', 'jobsite_safety'], bls:'https://www.bls.gov/ooh/construction-and-extraction/plumbers-pipefitters-and-steamfitters.htm'},
  hvac:{n:['Heating, air conditioning and refrigeration', 'Calefacción, aire acondicionado y refrigeración'], d:['Installing and servicing the systems that keep people comfortable and food cold.', 'Instalar y reparar los sistemas que dan confort y mantienen fría la comida.'], courses:['hvac', 'jobsite_safety'], bls:'https://www.bls.gov/ooh/installation-maintenance-and-repair/heating-air-conditioning-and-refrigeration-mechanics-and-installers.htm'},
  construction:{n:['Construction and carpentry', 'Construcción y carpintería'], d:['Framing, finishing and building projects you can see when the day is done.', 'Estructuras, acabados y obras que puedes ver al final del día.'], courses:['carpentry', 'jobsite_safety'], bls:'https://www.bls.gov/ooh/construction-and-extraction/carpenters.htm'},
  welding:{n:['Welding and metal fabrication', 'Soldadura y fabricación de metal'], d:['Joining and shaping metal in shops, plants and on job sites.', 'Unir y dar forma al metal en talleres, plantas y obras.'], courses:['welding', 'jobsite_safety'], bls:'https://www.bls.gov/ooh/production/welders-cutters-solderers-and-brazers.htm'},
  industrial:{n:['Industrial maintenance and manufacturing', 'Mantenimiento industrial y manufactura'], d:['Keeping machines, production lines and automated equipment running.', 'Mantener en marcha máquinas, líneas de producción y equipos automatizados.'], courses:['industrial', 'jobsite_safety', 'workkeys'], bls:'https://www.bls.gov/ooh/installation-maintenance-and-repair/industrial-machinery-mechanics-and-maintenance-workers-and-millwrights.htm'},
  automotive:{n:['Automotive and transportation', 'Automotriz y transporte'], d:['Diagnosing and repairing cars, trucks and the systems inside them.', 'Diagnosticar y reparar autos, camiones y sus sistemas.'], courses:['automotive', 'workkeys'], bls:'https://www.bls.gov/ooh/installation-maintenance-and-repair/automotive-service-technicians-and-mechanics.htm'},
  utility:{n:['Water, utilities and infrastructure', 'Agua, servicios públicos e infraestructura'], d:['Clean water, wastewater, power and the public systems communities depend on.', 'Agua potable, aguas residuales, energía y los sistemas públicos de los que depende la comunidad.'], courses:['utility', 'jobsite_safety', 'civil_service'], bls:'https://www.bls.gov/ooh/production/water-and-wastewater-treatment-plant-and-system-operators.htm'},
  safety:{n:['Safety and inspection', 'Seguridad e inspección'], d:['Spotting hazards, checking work against the rules and helping crews go home safe.', 'Detectar peligros, revisar el trabajo según las reglas y ayudar a que todos vuelvan a casa sanos.'], courses:['jobsite_safety', 'workkeys'], bls:'https://www.bls.gov/ooh/healthcare/occupational-health-and-safety-specialists.htm'},
  healthcare:{n:['Healthcare and nursing', 'Salud y enfermería'], d:['Caring for patients and supporting nurses, doctors and families.', 'Cuidar pacientes y apoyar a enfermeros, médicos y familias.'], courses:['medterm', 'cna', 'lpn', 'rn', 'medical_assistant', 'patient_care_tech', 'phlebotomy', 'imaging', 'mental_health', 'pt', 'ot', 'sterile_processing'], bls:'https://www.bls.gov/ooh/healthcare/home.htm'},
  technology:{n:['Technology and AI', 'Tecnología e IA'], d:['Computers, software, data and the AI tools employers now use every day.', 'Computadoras, programas, datos y las herramientas de IA que hoy usan los empleadores.'], courses:['tech_plus', 'it_support', 'networking', 'cybersecurity', 'web_dev', 'data_analytics', 'cloud_foundations', 'database', 'ai', 'workkeys'], bls:'https://www.bls.gov/ooh/computer-and-information-technology/home.htm'},
  business:{n:['Business and management', 'Negocios y administración'], d:['Starting, running and leading a business or a team, and managing the money.', 'Crear, dirigir y liderar un negocio o un equipo, y manejar el dinero.'], courses:['entrepreneurship', 'small_biz_money', 'leadership', 'management'], bls:'https://www.bls.gov/ooh/business-and-financial/home.htm'},
  education:{n:['Teaching and education', 'Docencia y educación'], d:['Helping children, teens or adults learn, in schools, homes or training programs.', 'Ayudar a niños, jóvenes o adultos a aprender, en escuelas, hogares o programas de formación.'], courses:['praxis5001', 'praxis_plt', 'praxis5752'], bls:'https://www.bls.gov/ooh/education-training-and-library/home.htm'},
  creative:{n:['Creative arts and media', 'Artes creativas y medios'], d:['Film, music, writing and publishing, built from real projects.', 'Cine, música, escritura y publicación, con proyectos reales.'], courses:['filmmaking', 'music', 'publishing'], bls:'https://www.bls.gov/ooh/media-and-communication/home.htm'},
  public:{n:['Government and public service', 'Gobierno y servicio público'], d:['Federal, state and city jobs that serve the public, often hired through exams.', 'Empleos federales, estatales y municipales al servicio del público, a menudo por examen.'], courses:['civil_service', 'workkeys'], bls:'https://www.usajobs.gov/', blsName:['USAJOBS: federal jobs', 'USAJOBS: empleos federales'], extra:['govjobs', ['Government jobs in my state', 'Empleos de gobierno en mi estado']]},
};

const CQ_QUESTIONS = [
  {q:['Which kind of work sounds best to you?', '¿Qué tipo de trabajo te suena mejor?'], a:[
    [['Fixing things and solving hands-on problems', 'Arreglar cosas y resolver problemas prácticos'], {hvac:2, plumbing:2, electrical:2, automotive:2, industrial:1}],
    [['Building something you can see at the end of the day', 'Construir algo que puedes ver al final del día'], {construction:3, welding:2, electrical:1}],
    [['Working with machines, computers and technology', 'Trabajar con máquinas, computadoras y tecnología'], {technology:3, industrial:2, automotive:1}],
    [['Helping, caring for or teaching people', 'Ayudar, cuidar o enseñar a otras personas'], {healthcare:3, education:2}],
    [['Creating stories, music, videos or designs', 'Crear historias, música, videos o diseños'], {creative:3, business:1}],
    [['Organizing, planning or leading others', 'Organizar, planear o dirigir a otros'], {business:3, safety:1, public:1}]]},
  {q:['Where would you most like to work?', '¿Dónde te gustaría más trabajar?'], a:[
    [['Outdoors and on job sites', 'Al aire libre y en obras'], {construction:2, utility:2, welding:1, safety:1}],
    [['Somewhere different every day', 'En un lugar distinto cada día'], {hvac:2, plumbing:2, electrical:2}],
    [['A shop, garage, plant or factory', 'Un taller, garaje, planta o fábrica'], {industrial:2, welding:2, automotive:2}],
    [['A clinic, hospital or school', 'Una clínica, hospital o escuela'], {healthcare:3, education:2}],
    [['An office, a studio or from home', 'Una oficina, un estudio o desde casa'], {technology:2, business:2, creative:2, public:1}]]},
  {q:['Which strength sounds most like you?', '¿Qué fortaleza se parece más a ti?'], a:[
    [['I understand how machines work', 'Entiendo cómo funcionan las máquinas'], {automotive:3, industrial:2, hvac:1}],
    [['I am good with numbers and measuring', 'Soy bueno con los números y las medidas'], {electrical:2, construction:2, utility:1, technology:1}],
    [['I follow rules and notice details', 'Sigo las reglas y noto los detalles'], {safety:3, public:2, plumbing:1, welding:1}],
    [['I listen well and people trust me', 'Sé escuchar y la gente confía en mí'], {healthcare:3, education:2, business:1}],
    [['I like figuring out why something broke', 'Me gusta averiguar por qué algo falló'], {technology:3, electrical:1, hvac:1, automotive:1}],
    [['I have lots of ideas and imagination', 'Tengo muchas ideas e imaginación'], {creative:3, business:1}]]},
  {q:['How much training time can you give before you start working?', '¿Cuánto tiempo de formación puedes dedicar antes de empezar a trabajar?'], a:[
    [['A few weeks to a few months', 'Unas semanas o unos meses'], {safety:2, healthcare:2, welding:1, public:1, technology:1}],
    [['About 6 to 12 months', 'Entre 6 y 12 meses'], {hvac:1, automotive:1, industrial:1, welding:1}],
    [['About 1 to 2 years', 'Entre 1 y 2 años'], {utility:1, healthcare:1, construction:1, technology:1, creative:1}],
    [['Several years, such as an apprenticeship or a degree', 'Varios años, como un aprendizaje o un título'], {electrical:2, plumbing:2, education:2, construction:1, business:1}]]},
  {q:['What matters most to you right now?', '¿Qué es lo que más te importa ahora?'], a:[
    [['Start earning as soon as I can', 'Empezar a ganar dinero lo antes posible'], {safety:1, welding:1, industrial:1, construction:1, healthcare:1}],
    [['Earn a recognized certification', 'Obtener una certificación reconocida'], {hvac:2, automotive:2, industrial:1, healthcare:1, technology:1}],
    [['Get licensed or run my own business someday', 'Obtener una licencia o tener mi propio negocio algún día'], {electrical:2, plumbing:2, hvac:2, business:2, construction:1, creative:1}],
    [['Steady work that serves my community', 'Un trabajo estable que sirva a mi comunidad'], {utility:3, public:3, education:1, safety:1}]]},
  {q:['How physical do you want your workday to be?', '¿Qué tan físico quieres que sea tu día de trabajo?'], a:[
    [['Very physical, outdoors in all kinds of weather', 'Muy físico, al aire libre con cualquier clima'], {construction:2, utility:2, welding:1, plumbing:1}],
    [['Some lifting and climbing, mostly indoors', 'Algo de cargar y subir, sobre todo bajo techo'], {hvac:1, electrical:1, automotive:1, industrial:1, healthcare:1}],
    [['On my feet with people most of the day', 'De pie y con gente casi todo el día'], {healthcare:2, education:2, safety:1}],
    [['Mostly at a desk or a computer', 'Casi todo en un escritorio o una computadora'], {technology:2, business:2, creative:1, public:1}]]},
];

const CQ = {i:0, picks:[]};
const cqScores = picks => { const s = {}; picks.forEach((k, qi) => { const w = CQ_QUESTIONS[qi].a[k][1]; for (const f in w) s[f] = (s[f] || 0) + w[f]; }); return s; };
const cqTop = s => Object.entries(s).sort((a, b) => b[1] - a[1]).slice(0, 3);
const cqT = p => tx(p[0], p[1]);

V.careers = () => {
  const head = `<header class="pagehead"><p class="eyebrow">${esc(tx('All schools', 'Todas las escuelas'))}</p><h1 tabindex="-1">${esc(tx('Discover your career path', 'Descubre tu camino profesional'))}</h1>
    <p class="muted lead">${esc(tx('Six quick questions about what you like and how you want to work. You will see the three career fields that fit you best and the McLearn courses that help you get started.', 'Seis preguntas rápidas sobre lo que te gusta y cómo quieres trabajar. Verás los tres campos que mejor te quedan y los cursos de McLearn que te ayudan a empezar.'))}</p></header>`;
  const saved = S.careerQuiz;
  if (CQ.i < CQ_QUESTIONS.length) {
    const q = CQ_QUESTIONS[CQ.i], pct = Math.round(CQ.i / CQ_QUESTIONS.length * 100);
    return head + `<section class="band cq" aria-labelledby="cqq">
      <p class="small muted">${esc(tx(`Question ${CQ.i + 1} of ${CQ_QUESTIONS.length}`, `Pregunta ${CQ.i + 1} de ${CQ_QUESTIONS.length}`))}</p>
      <div class="cq-bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${pct}" aria-label="${esc(tx('Quiz progress', 'Avance del cuestionario'))}"><i style="width:${pct}%"></i></div>
      <h2 id="cqq">${esc(cqT(q.q))}</h2>
      <div class="cq-opts">${q.a.map((o, k) => `<button class="btn quiet cq-opt${CQ.picks[CQ.i] === k ? ' on' : ''}" data-act="cqPick" data-k="${k}">${esc(cqT(o[0]))}</button>`).join('')}</div>
      <div class="row">${CQ.i > 0 ? `<button class="btn quiet sm" data-act="cqBack">${esc(tx('Previous question', 'Pregunta anterior'))}</button>` : ''}</div>
      </section>
      ${saved && CQ.i === 0 ? `<p class="small">${esc(tx('You took this quiz before.', 'Ya hiciste este cuestionario.'))} <a href="#careers" data-act="cqShowSaved">${esc(tx('See your last results', 'Ver tus últimos resultados'))}</a></p>` : ''}
      <p class="tiny muted">${esc(tx('Exploration only. Your answers stay on this device with the rest of your progress.', 'Solo para explorar. Tus respuestas se guardan en este dispositivo con el resto de tu progreso.'))}</p>`;
  }
  const s = cqScores(CQ.picks), top = cqTop(s), max = top.length ? top[0][1] : 1;
  return head + `<section class="sec" aria-labelledby="cqr" id="cqres" tabindex="-1"><h2 id="cqr">${esc(tx('Your top matches', 'Tus mejores opciones'))}</h2>
    <div class="cq-res">${top.map(([f, n], r) => { const F = CQ_FIELDS[f], list = F.courses.map(byId).filter(Boolean), pct = Math.round(n / max * 100);
      return `<article class="band cq-field"><div class="cq-fh"><span class="cq-rank">${r + 1}</span><div><h3>${esc(cqT(F.n))}</h3><p class="small muted">${esc(cqT(F.d))}</p></div></div>
        <div class="cq-bar" aria-hidden="true"><i style="width:${pct}%"></i></div><p class="tiny muted">${esc(tx(`Match: ${pct}% of your top score`, `Coincidencia: ${pct}% de tu puntaje más alto`))}</p>
        ${F.soon ? `<p class="small note">${esc(tx('A full McLearn course for this trade is on the way. Start with these:', 'Pronto habrá un curso completo de McLearn para este oficio. Empieza con estos:'))}</p>` : `<p class="small"><b>${esc(tx('Start with these McLearn courses:', 'Empieza con estos cursos de McLearn:'))}</b></p>`}
        <ul class="list small">${list.map(c => `<li><a href="#course-${c.slug}">${esc(c.title)}</a></li>`).join('')}${F.extra ? `<li><a href="#${F.extra[0]}">${esc(cqT(F.extra[1]))}</a></li>` : ''}</ul>
        <p class="small">${ext(F.bls, F.blsName ? cqT(F.blsName) : tx('Pay, training and job outlook (U.S. Bureau of Labor Statistics)', 'Salario, formación y perspectivas (Oficina de Estadísticas Laborales de EE. UU.)'))}</p></article>`; }).join('')}</div>
    <div class="note small"><b>${esc(tx('Keep these separate:', 'Mantén esto separado:'))}</b> ${esc(tx('McLearn courses teach and prepare you. Certifications come from the organizations that issue them, hands-on hours come from apprenticeships, employers and schools, and licenses come from your state or city. This quiz is a starting point, not a prediction.', 'Los cursos de McLearn enseñan y preparan. Las certificaciones las otorgan las organizaciones que las emiten, las horas prácticas vienen de programas de aprendizaje, empleadores y escuelas, y las licencias las da tu estado o ciudad. Este cuestionario es un punto de partida, no una predicción.'))}</div>
    <div class="row"><button class="btn" data-act="cqSave">${esc(tx('Save to my goals', 'Guardar en mis metas'))}</button><a class="btn quiet" href="#counselor">${esc(tx('Talk it through with the course counselor', 'Hablarlo con el consejero de cursos'))}</a><a class="btn quiet" href="#mystate">${esc(tx('Rules in my state', 'Reglas en mi estado'))}</a><button class="btn quiet" data-act="cqAgain">${esc(tx('Take it again', 'Hacerlo de nuevo'))}</button></div></section>`;
};
A.cqPick = b => { CQ.picks[CQ.i] = +b.dataset.k; CQ.picks.length = CQ.i + 1; CQ.i++;
  if (CQ.i >= CQ_QUESTIONS.length) { const top = cqTop(cqScores(CQ.picks)).map(x => x[0]); S.careerQuiz = {picks:CQ.picks.slice(), top, date:localDay()}; save(); }
  redraw(); const t = $(CQ.i >= CQ_QUESTIONS.length ? '#cqres' : '#cqq'); if (t) { t.setAttribute('tabindex', '-1'); t.focus(); } };
A.cqBack = () => { if (CQ.i > 0) CQ.i--; redraw(); const t = $('#cqq'); if (t) { t.setAttribute('tabindex', '-1'); t.focus(); } };
A.cqAgain = () => { CQ.i = 0; CQ.picks = []; redraw(); const t = $('#cqq'); if (t) { t.setAttribute('tabindex', '-1'); t.focus(); } };
A.cqShowSaved = () => { const sv = S.careerQuiz; if (!sv || !Array.isArray(sv.picks) || sv.picks.length !== CQ_QUESTIONS.length) return; CQ.picks = sv.picks.slice(); CQ.i = CQ_QUESTIONS.length; redraw(); };
A.cqSave = () => { const top = cqTop(cqScores(CQ.picks)); if (!top.length) return; const F = CQ_FIELDS[top[0][0]], text = tx('Explore a career in ', 'Explorar una carrera en ') + cqT(F.n).toLowerCase();
  if (!S.goals.some(x => x.text === text)) S.goals.unshift({id:uid(), text, due:'', done:false, created:new Date().toISOString()});
  log('Career quiz: ' + top.map(x => x[0]).join(', ')); save(); toast(tx('Saved to your goals.', 'Guardado en tus metas.')); };

/* Point to the quiz from the Schools page, the trades and college-and-career schools, Study help and the counselor. */
(() => { const sch = SCHOOLS.filter(s => ['trades', 'prep', 'health'].includes(s.id));
  sch.forEach(s => { s.tools = s.tools || []; if (!s.tools.some(t => t[0] === 'careers')) s.tools.unshift(['careers', 'Discover your career path']); }); })();
const _cqSchools = V.schools;
V.schools = () => _cqSchools().replace('<div class="schools big">', `<a class="band cq-cta" href="#careers"><b>${esc(tx('Not sure where to start?', '¿No sabes por dónde empezar?'))}</b> <span>${esc(tx('Take the six-question career path quiz and see which schools and courses fit you.', 'Haz el cuestionario de seis preguntas y descubre qué escuelas y cursos te quedan.'))}</span></a><div class="schools big">`);
const _cqStudy = V.studyhelp;
V.studyhelp = () => _cqStudy().replace('<div class="helpgrid">', `<div class="helpgrid"><a class="tile helpi" href="#careers"><span class="stat-ico" aria-hidden="true">${ico('careers')}</span><b>${esc(tx('Discover your career path', 'Descubre tu camino profesional'))}</b><span class="muted small">${esc(tx('Six questions that match you to career fields and courses.', 'Seis preguntas que te conectan con campos profesionales y cursos.'))}</span></a>`);
const _cqCounsel = V.counselor;
V.counselor = () => _cqCounsel().replace('<section class="band"><form data-form="counsel"', `<p class="small">${esc(tx('Not sure what your goal is yet?', '¿Aún no sabes cuál es tu meta?'))} <a href="#careers">${esc(tx('Take the career path quiz first.', 'Haz primero el cuestionario de camino profesional.'))}</a></p><section class="band"><form data-form="counsel"`);
