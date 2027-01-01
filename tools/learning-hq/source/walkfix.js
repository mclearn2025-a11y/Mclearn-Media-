/* ===================== Walkthrough fixes (walkfix.js, walkfix.css) =====================
   From the 2026-12-12 walkthrough as a new teacher, an experienced teacher and a professor. Built in LAST
   (see buildpage.py), so it wraps what came before. What it does:
   1  Courses that belong together link to each other: a "3-part path" strip on each National Board for Gifted
      course, "Up next" when the last lesson is done, and a Related courses row on every course page.
   2  The School of Education lists courses in the order teachers take tests, in three groups.
   3  A "National Board for Gifted" pathway, and the pathways shown on the School of Education page.
   4  Course pages put the actions and the outline first and fold the long reference sections.
   5  Lessons show the title first, keep Mark complete and Next lesson in reach (a bar that stays on screen),
      and fold the extras after the lesson.
   7  Schools are the one way the catalog is organized (the old divisions stay reachable from More).
   8  Course cards no longer show "Preview" beside "Complete course" (the status stays on the course page).
   9  Home is simpler for brand-new learners (Start here asks for the state; the division boxes are gone).
   12 Choosing a goal in the course catalog filters the list.
   13 Every course says what it is for and who needs it, on the course page and on catalog cards (FORWHO).
   To link more courses, edit SERIES and RELATED below. */

/* ---------- Data: series and related courses ---------- */
const SERIES = [
  {id:'nbgifted', name:['National Board for Gifted', 'National Board para dotados'],
   sub:['Three parts toward National Board Certification as an Exceptional Needs Specialist, with a gifted focus. Take them in order.', 'Tres partes hacia la certificación del National Board como especialista en necesidades excepcionales, con enfoque en dotados. Tómalas en orden.'],
   ids:['nbpts_ens', 'nbpts_ens_portfolio', 'nbpts_gifted'],
   short:[['Component 1 test', 'Prueba del Componente 1'], ['The portfolio', 'El portafolio'], ['Gifted education mastery', 'Dominio de la educación de dotados']]}
];
/* Related courses, best first. A course not listed here gets the next courses in its own school. */
const RELATED = {
  praxis5752:['praxis_plt', 'praxis5001', 'for890'], praxis_plt:['praxis5752', 'praxis5001', 'praxis5355'], praxis5001:['praxis5752', 'praxis_plt', 'for890'],
  for890:['praxis5205', 'praxis5001', 'praxis_plt'], praxis5205:['for890', 'praxis5001', 'praxis5362'],
  praxis5355:['praxis5358', 'praxis_plt', 'nbpts_ens'], praxis5358:['nbpts_gifted', 'nbpts_ens', 'praxis5355'], praxis5362:['praxis5205', 'praxis_plt', 'praxis5355'],
  praxis5412:['leadership', 'management', 'praxis_plt'],
  nbpts_ens:['praxis5358', 'praxis5355'], nbpts_ens_portfolio:['praxis5358', 'praxis_plt'], nbpts_gifted:['praxis5358', 'praxis5355'],
  act:['sat', 'workkeys', 'college_pay'], sat:['act', 'college_pay', 'publishing'], workkeys:['ai', 'leadership', 'act'],
  entrepreneurship:['small_biz_money', 'management', 'leadership'], management:['leadership', 'entrepreneurship', 'small_biz_money'], leadership:['management', 'entrepreneurship', 'praxis5412'],
  financial_literacy:['money_basics', 'credit_debt', 'investing_basics'], money_basics:['financial_literacy', 'credit_debt', 'college_pay'],
  electrician:['workkeys', 'entrepreneurship', 'small_biz_money'],
  plumbing:['electrician', 'workkeys', 'small_biz_money'],
  hvac:['electrician', 'plumbing', 'small_biz_money'],
  jobsite_safety:['carpentry', 'electrician', 'plumbing', 'hvac'],
  carpentry:['jobsite_safety', 'electrician', 'small_biz_money'],
  thinking:['workkeys', 'prompting', 'leadership'],
  mental_wellness:['substance_recovery', 'autism', 'thinking'], substance_recovery:['mental_wellness', 'community_health', 'autism'],
  prompting:['ai', 'publishing', 'entrepreneurship'], ai:['prompting', 'tech_plus', 'leadership'],
  black_history:['publishing', 'autism'], autism:['praxis5355', 'mental_wellness'], citizenship:['black_history', 'civil_service', 'financial_literacy'], ministry:['black_history', 'leadership', 'autism'], cna:['medterm', 'workkeys', 'autism'], medterm:['cna', 'autism', 'workkeys'], civil_service:['workkeys', 'cna', 'electrician']
};
/* School of Education, grouped in the order teachers usually take the tests. */
const EDU_GROUPS = [
  {name:['Getting licensed', 'Obtener la licencia'], d:['Basic skills, teaching principles, elementary subjects and reading: the tests most new teachers take, in the usual order.', 'Habilidades básicas, principios de enseñanza, materias de primaria y lectura: las pruebas que toman la mayoría de los maestros nuevos, en el orden habitual.'],
   ids:['praxis5752', 'praxis5001', 'praxis_plt', 'for890', 'praxis5205']},
  {name:['Adding an area', 'Agregar un área'], d:['Endorsement and specialty tests for teachers who already hold a license.', 'Pruebas de especialidad para maestros que ya tienen licencia.'],
   ids:['praxis5355', 'praxis5358', 'praxis5362', 'praxis5412']},
  {name:['National Board for Gifted', 'National Board para dotados'], d:['Three parts toward National Board Certification (Exceptional Needs Specialist) with a gifted focus. Take them in order.', 'Tres partes hacia la certificación del National Board (especialista en necesidades excepcionales) con enfoque en dotados. Tómalas en orden.'],
   ids:['nbpts_ens', 'nbpts_ens_portfolio', 'nbpts_gifted']}
];
if (!PATHS.some(p => p.id === 'nb-gifted')) PATHS.splice(2, 0, {id:'nb-gifted', name:'National Board for Gifted', who:'Experienced teachers working toward National Board Certification in Exceptional Needs, with a gifted focus', steps:['nbpts_ens', 'nbpts_ens_portfolio', 'nbpts_gifted'], tags:['teaching']});

/* ---------- 13: What each course is for and who needs it (course page header and catalog cards) ----------
   [what it is for, who needs it, short line for cards, true = requirements differ by state (adds a My state link)].
   Keep these general and accurate: never name a state requirement here; My state shows the official ones. */
const FORWHO = {
  praxis5752:['A basic-skills test in reading, writing and math for people entering teaching.', 'Future teachers whose state or teacher-preparation program requires Praxis Core. Many programs and states accept other proof instead, such as ACT or SAT scores or a GPA, and some do not use it at all.', 'Future teachers who must pass Praxis Core', true],
  praxis5001:['The elementary education subject test: reading and language arts, math, social studies and science.', 'Future elementary teachers (about grades K to 6) in states that use Praxis 5001 for an elementary license.', 'Future elementary teachers', true],
  praxis_plt:['The teaching-principles test: how students learn, planning, classroom management and assessment.', 'New teachers in states that require a Principles of Learning and Teaching test. You take the grade band you will teach: Early Childhood (5621), K-6 (5622), 5-9 (5623) or 7-12 (5624).', 'New teachers who must pass a PLT test', true],
  for890:['The Pearson Foundations of Reading test (890): phonics, fluency, vocabulary, comprehension and reading assessment.', 'Elementary, early childhood and special education teachers in states that require a foundations of reading test for their license.', 'Teachers who need a reading foundations test', true],
  praxis5205:['The Praxis Teaching Reading: Elementary test (5205): the science of reading and how to teach it.', 'Elementary teachers and reading teachers in states that use Praxis 5205 for a license or reading endorsement.', 'Elementary and reading teachers', true],
  praxis5355:['The Praxis Special Education: Foundational Knowledge test (5355).', 'Teachers seeking a special education license or endorsement in states that use this test.', 'Future special education teachers', true],
  praxis5358:['The Praxis Gifted Education test (5358).', 'Teachers adding a gifted and talented endorsement in states that use this test, and anyone who teaches gifted learners.', 'Teachers adding a gifted endorsement', true],
  praxis5362:['The Praxis English to Speakers of Other Languages test (5362).', 'Teachers adding an ESL or ESOL endorsement in states that use this test, and teachers of English learners.', 'Teachers adding an ESL endorsement', true],
  praxis5412:['The Praxis Educational Leadership: Administration and Supervision test (5412).', 'Teachers moving into school leadership, such as assistant principal or principal, in states that use this test for an administrator license.', 'Future principals and school leaders', true],
  nbpts_ens:['Part 1 of 3: the Component 1 computer-based assessment for National Board Certification as an Exceptional Needs Specialist, with a gifted focus.', 'Experienced teachers working toward National Board Certification. The National Board asks candidates for a bachelor\'s degree, three years of teaching and a valid license where one is required: confirm on nbpts.org.', 'Experienced teachers seeking National Board Certification', false],
  nbpts_ens_portfolio:['Part 2 of 3: how to plan and write the three National Board portfolio components (2, 3 and 4).', 'National Board candidates in Exceptional Needs, especially teachers of gifted students, building their portfolio.', 'National Board candidates building the portfolio', false],
  nbpts_gifted:['Part 3 of 3: the gifted education knowledge underneath National Board Component 1 and the portfolio.', 'Teachers of gifted students, National Board candidates, and teachers preparing for the Praxis Gifted Education test (5358).', 'Teachers of gifted students', false],
  act:['Preparation for the ACT college admissions test.', 'High school students applying to colleges that use ACT scores, or taking the ACT at school.', 'High school students taking the ACT', false],
  sat:['Preparation for the digital SAT college admissions test.', 'High school students applying to colleges that use SAT scores, or taking the SAT at school.', 'High school students taking the SAT', false],
  workkeys:['Practice for the ACT WorkKeys tests behind the National Career Readiness Certificate (NCRC).', 'Job seekers, career changers and students whose employer, school or job program asks for WorkKeys scores or an NCRC.', 'Job seekers who need WorkKeys or an NCRC', false],
  entrepreneurship:['Turning an idea into a business people will pay for.', 'Anyone starting a business, side hustle or creative venture.', 'New business owners and side hustlers', false],
  filmmaking:['Writing, shooting and finishing short films.', 'Beginning filmmakers, screenwriters and content creators.', 'Beginning filmmakers', false],
  music:['Producing music and running a music career as a business.', 'Independent artists, producers and songwriters.', 'Independent artists and producers', false],
  publishing:['Writing a book and publishing it yourself.', 'New writers and anyone planning to self-publish.', 'New writers', false],
  thinking:['How to think a problem through: patterns, logic, memory, order and good choices.', 'Students, workers, parents and anyone who likes to figure things out. No experience needed.', 'Beginners of any age from middle school up', false],
  prompting:['How to ask AI for what you need, in any subject or job.', 'Students, workers, teachers, parents and business owners. No experience needed.', 'Beginners of any age from middle school up', false],
  ai:['Using AI and digital tools well at school and work.', 'Students and working adults who want to work faster and smarter with AI.', 'Students and working adults', false],
  leadership:['Leading people and communicating clearly.', 'New supervisors, team leads and anyone who leads a group.', 'New leaders and team leads', false],
  electrician:['Electrical theory, safety, the NEC and wiring practice, with preparation for state electrician licensing exams.', 'Future and new electricians, apprentices, career changers and anyone preparing for a journeyman exam. Licenses come from your state, not this course.', 'Future electricians and apprentices', true],
  carpentry:['Carpentry from tools, safety and construction math through foundations, framing, roofs, stairs, flashing, finishes, remodeling and decks, with estimating, licensing and exam prep.', 'Future carpenters, construction apprentices, career changers and DIY homeowners getting ready for an apprenticeship or NCCER program. Credentials and contractor licenses come from official programs and your state, not this course.', 'Future carpenters and apprentices', true],
  jobsite_safety:['Construction safety at the depth of OSHA 10 and 30 topics: your rights, falls, struck-by, trenching, electrical, health hazards, PPE, tools, fire, emergencies and leading safety as a supervisor.', 'Construction workers, apprentices, new and future supervisors, career changers and anyone getting ready for an OSHA 10- or 30-hour class. OSHA cards come only from OSHA-authorized trainers, not this course.', 'Construction workers and supervisors', true],
  hvac:['Heating, air conditioning and refrigeration: safety, the refrigeration cycle, EPA Section 608 rules, controls, furnaces and heat pumps, airflow, installation and service.', 'Future and new HVAC technicians, helpers, career changers and anyone preparing for the EPA 608 exam or a state HVAC license. Certifications and licenses come from approved organizations and your state, not this course.', 'Future HVAC technicians', true],
  plumbing:['Plumbing safety, water supply, drainage and venting, fixtures, gas piping and service work, with preparation for state plumbing licensing exams.', 'Future and new plumbers, apprentices, career changers and anyone preparing for a journeyman exam. Licenses come from your state, not this course.', 'Future plumbers and apprentices', true],
  management:['Managing teams, projects and results at an advanced level.', 'Managers and business owners ready to grow as leaders.', 'Managers and business owners', false],
  black_history:['A high school course in Black history and culture.', 'High school students, homeschool families and adult learners.', 'High school and adult learners', false],
  civil_service:['Preparation for the written tests used to hire federal, Postal Service, state, county and city workers, plus the licenses those jobs ask for.', 'Job seekers and career changers aiming for government jobs: office and clerical, postal, public works, and police, fire or corrections. Rules differ by agency and state.', 'Government job seekers', true],
  medterm:['The foundation of every healthcare career: how medical words are built, and the body systems they describe.', 'Anyone starting in health care (future CNAs, medical assistants, phlebotomists, pharmacy technicians, coders) and high school students exploring health careers.', 'Anyone starting a health care career', false],
  cna:['Preparation for the state nurse aide (CNA) knowledge exam, plus what the skills test asks for. Your approved training program gives the hands-on practice.', 'People in or finishing a state-approved nurse aide training program, and anyone exploring a first job in healthcare.', 'Future nurse aides (CNAs)', true],
  citizenship:['Becoming a U.S. citizen and getting a green card: naturalization eligibility, Form N-400, honest legal help, green card paths, civics (2008 and 2025 tests), the English test, the interview and the oath.', 'Permanent residents preparing to naturalize, people working toward a green card, and families helping them. Education only, not legal advice; only USCIS decides cases.', 'Future citizens and green card applicants', true],
  ministry:['Calling and ordination paths, Bible study and interpretation, preaching, pastoral care, worship, church leadership, ethics and safeguarding, respectful across Christian traditions.', 'People sensing a call to ministry, licensed and lay ministers, deacons and chaplains in training. Ordination comes from your church, not this course.', 'Future and new ministers', true],
  mental_wellness:['Understanding mental health, coping, finding care, supporting others and crisis help (education, not therapy).', 'Teens, adults, families, teachers and anyone who leads people.', 'Teens and adults', false],
  substance_recovery:['Addiction, overdose response, treatment, recovery and helping someone (education, not medical care).', 'People who use, people in recovery, families, teachers and coworkers.', 'Teens and adults', false],
  autism:['Understanding autism and supporting autistic people (education, not diagnosis).', 'Families, teachers, caregivers and autistic learners.', 'Families, teachers and caregivers', false],
  financial_literacy:['Building, managing and protecting your money.', 'Anyone who wants a complete money foundation, from teens to adults.', 'Anyone building money skills', false],
  money_basics:['Budgeting and saving.', 'Anyone starting to manage their own money.', 'Anyone starting a budget', false],
  credit_debt:['Building credit, borrowing wisely and getting out of debt.', 'Anyone building credit or paying down debt.', 'Anyone building credit or paying off debt', false],
  college_pay:['Paying for college: aid, scholarships and smart borrowing.', 'Students and families planning for college costs.', 'Students and families planning for college', false],
  investing_basics:['Investing for the long term.', 'Beginners ready to start investing.', 'Beginning investors', false],
  taxes101:['Understanding, filing and planning your taxes.', 'First-time filers, workers and freelancers.', 'First-time tax filers', false],
  small_biz_money:['Pricing, funding, records and protecting a small business.', 'Small business owners and freelancers.', 'Small business owners', false]
};
function forWhoHTML(c){
  const f = FORWHO[c.id]; if (!f) return '';
  return `<div class="wf-for" role="note"><p><b>${esc(tx('What it is for', 'Para qué sirve'))}:</b> ${esc(f[0])}</p><p><b>${esc(tx('Who needs it', 'Quién lo necesita'))}:</b> ${esc(f[1])}</p>${f[3] ? `<p class="small">${esc(tx('Requirements differ by state and change over time.', 'Los requisitos cambian según el estado y con el tiempo.'))} <a href="#mystate">${esc(tx(typeof myPlaceName === 'function' && myPlaceName() ? 'See what ' + myPlaceName() + ' requires' : 'Check what your state requires', typeof myPlaceName === 'function' && myPlaceName() ? 'Ver lo que pide ' + myPlaceName() : 'Ver lo que pide tu estado'))}</a>, ${esc(tx('then confirm with your state licensing office.', 'y confírmalo con la oficina de licencias de tu estado.'))}</p>` : ''}</div>`;
}

const seriesOf = c => c && SERIES.find(s => s.ids.includes(c.id));
function relatedOf(c){
  const s = seriesOf(c), skip = new Set([c.id, ...(s ? s.ids : [])]);
  let ids = (RELATED[c.id] || []).filter(id => !skip.has(id));
  if (!RELATED[c.id] && ids.length < 3) { const sch = typeof schoolOf === 'function' ? schoolOf(c) : null, sib = sch ? (sch.ids.length ? sch.ids : courses.filter(x => schoolOf(x) === sch).map(x => x.id)) : [];
    const k = sib.indexOf(c.id); sib.slice(k + 1).concat(sib.slice(0, Math.max(0, k))).forEach(id => { if (ids.length < 3 && !skip.has(id) && !ids.includes(id)) ids.push(id); }); }
  return ids.map(byId).filter(Boolean).slice(0, 3);
}
/* The course that comes after this one: next in its series, else next on the learner's chosen pathway. */
function nextCourse(c){
  const s = seriesOf(c); if (s) { const k = s.ids.indexOf(c.id); if (k >= 0 && k + 1 < s.ids.length) return byId(s.ids[k + 1]); }
  const p = PATHS.find(x => x.id === S.path); if (p) { const k = p.steps.indexOf(c.id); if (k >= 0 && k + 1 < p.steps.length) return byId(p.steps[k + 1]); }
  return null;
}
const wfShort = (s, k) => tx(s.short[k][0], s.short[k][1]);
function seriesHTML(c){
  const s = seriesOf(c); if (!s) return '';
  return `<nav class="wf-series noprint" aria-label="${esc(tx(s.name[0] + ': the 3-part path', s.name[1] + ': la ruta de 3 partes'))}">
    <p class="eyebrow">${esc(tx(s.name[0], s.name[1]))} · ${esc(tx(`${s.ids.length}-part path`, `ruta de ${s.ids.length} partes`))}</p><p class="small muted wf-sub">${esc(tx(s.sub[0], s.sub[1]))}</p>
    <ol>${s.ids.map((id, k) => { const x = byId(id); if (!x) return ''; const here = x.id === c.id, p = cpct(x);
      return `<li class="${here ? 'here' : ''}${isDone(x) ? ' done' : ''}"><a href="#course-${x.slug}"${here ? ' aria-current="page"' : ''}><span class="wf-n" aria-hidden="true">${isDone(x) ? '✓' : k + 1}</span><span><b>${esc(tx('Part ' + (k + 1), 'Parte ' + (k + 1)))}: ${esc(wfShort(s, k))}</b><small>${here ? esc(tx('You are here', 'Estás aquí')) + ' · ' : ''}${p}% ${esc(tx('done', 'hecho'))}</small></span></a></li>`; }).join('')}</ol></nav>`;
}
function relatedHTML(c){
  const l = relatedOf(c); if (!l.length) return '';
  return `<section class="wf-related noprint" aria-labelledby="wfrel"><h2 id="wfrel" class="h3">${esc(tx('Related courses', 'Cursos relacionados'))}</h2>
    <div class="wf-rel">${l.map(x => `<a class="wf-relc" href="#course-${x.slug}"><b>${esc(x.title)}</b><small>${nLessons(x)} ${esc(tx('lessons', 'lecciones'))}${prog(x.id).started ? ' · ' + cpct(x) + '% ' + esc(tx('done', 'hecho')) : ''}</small></a>`).join('')}</div></section>`;
}
const upNextHTML = (n, cls) => n ? `<a class="btn ${cls || ''}" href="#course-${n.slug}">${esc(tx('Up next', 'Sigue'))}: ${esc(n.title)}</a>` : '';

/* ---------- Fold helper: long sections become closed <details>, remembering what the learner opened ---------- */
const WF_OPEN = new Set();
function wfFold(el, label, open){
  if (!el || el.closest('details.wf-fold')) return;
  const h = el.querySelector('h2'), name = label || (h ? h.textContent.trim() : ''); if (!name) return;
  const key = location.hash.split('-')[0] + '|' + name, d = document.createElement('details');
  d.className = 'wf-fold'; d.open = open || WF_OPEN.has(key);
  d.innerHTML = `<summary><span>${esc(name)}</span></summary>`;
  d.addEventListener('toggle', () => d.open ? WF_OPEN.add(key) : WF_OPEN.delete(key));
  el.replaceWith(d); d.appendChild(el); el.classList.add('wf-in'); if (h) h.classList.add('sr');
}
const _jumpWF = A.jump;
A.jump = b => { const el = document.getElementById(b.dataset.id), d = el && el.closest('details.wf-fold'); if (d) d.open = true; _jumpWF(b); };

/* ---------- 1 + 4: course page ---------- */
function wfCoursePage(c){
  const main = $('#main'), head = main && main.querySelector('.chead'); if (!head || main.querySelector('.wf-series,.wf-related')) return;
  /* Objectives fold into one line so the start buttons sit near the top. */
  const h3 = [...head.querySelectorAll('h3')].find(x => /You will be able to|Podrás/.test(x.textContent)), ul = h3 && h3.nextElementSibling;
  if (h3 && ul && ul.tagName === 'UL') { const d = document.createElement('details'); d.className = 'wf-obj';
    d.innerHTML = `<summary>${esc(tx(`What you will be able to do (${ul.children.length})`, `Lo que podrás hacer (${ul.children.length})`))}</summary>`; h3.replaceWith(d); d.appendChild(ul); }
  const h1c = head.querySelector('h1'); if (h1c && !head.querySelector('.wf-for')) h1c.insertAdjacentHTML('afterend', forWhoHTML(c));
  /* Extra quick links in the start row: the outline and, for exam courses, the timed exam. */
  const row = head.querySelector('.row'), ex = main.querySelector('#exam');
  if (row && !row.querySelector('.wf-jump')) row.insertAdjacentHTML('beforeend', `<button class="btn ghost wf-jump" data-act="jump" data-id="lessons">${esc(tx('Course outline', 'Temario'))}</button>${ex ? `<button class="btn ghost wf-jump" data-act="jump" data-id="exam">${esc(tx('Timed practice exam', 'Examen cronometrado'))}</button>` : ''}`);
  /* Order: header, the series strip, related courses, the outline, then everything else. */
  const anchor = head.closest('#main > *') || head;
  anchor.insertAdjacentHTML('afterend', seriesHTML(c) + relatedHTML(c));
  const after = main.querySelector('.wf-related') || main.querySelector('.wf-series') || anchor, out = main.querySelector('#lessons');
  if (out) after.after(out);
  if (out && ex) out.after(ex);   /* the timed exam stays open: its start buttons are what most learners come back for */
  main.querySelectorAll('#main > .capgrid').forEach(e => e.remove());
  const intro = main.querySelector('#intro'); if (intro) anchor.after(intro);
  if (c.full) { const sm = main.querySelector('#examples'); if (sm) sm.remove(); }
  /* Long reference sections fold closed; the learner opens what they need. */
  const tools = main.querySelector('section.tools'); if (tools) wfFold(tools, null, false);
  ['#written', '#plan', '#syllabus', '#projects', 'section.verify-stamp'].forEach(sel => wfFold(main.querySelector(sel)));
  const about = [...main.querySelectorAll('#main > section')].find(s => { const h = s.querySelector(':scope > h2'); return h && /^About this course|^Acerca de este curso/.test(h.textContent); });
  if (about) wfFold(about);
  const last = main.querySelector('#main > details.wf-fold:last-of-type') || main.lastElementChild;
  if (isDone(c) && nextCourse(c) && !main.querySelector('.wf-upnext')) last.insertAdjacentHTML('afterend', `<p class="wf-upnext">${upNextHTML(nextCourse(c))}</p>`);
}

/* ---------- 1 + 5: lesson page ---------- */
function wfLessonPage(c, i){
  const main = $('#main'), art = main && main.querySelector('article.band.reading'), h1 = art && art.querySelector('h1');
  if (!art || main.querySelector('.wf-lbar')) return;
  /* Title first: the 60-second preview moves under the lesson title. */
  const pv = main.querySelector('#main > section.preview'); if (pv && h1) { pv.classList.remove('band'); pv.classList.add('wf-prev'); h1.after(pv); }
  /* The extras after the lesson fold into one closed section. */
  const extras = ['#lessontutor', '#recall'].map(s => main.querySelector(s)).concat([...main.querySelectorAll('#main > section.band.reading')].filter(s => s.querySelector('textarea#ln'))).filter(Boolean);
  if (extras.length) { const key = 'lessonextras', d = document.createElement('details'); d.className = 'wf-fold wf-extras'; d.open = WF_OPEN.has(key);
    d.innerHTML = `<summary><span>${esc(tx('Keep learning: ask the tutor, explain it back, my notes', 'Sigue aprendiendo: pregunta al tutor, explícalo, mis notas'))}</span></summary>`;
    d.addEventListener('toggle', () => d.open ? WF_OPEN.add(key) : WF_OPEN.delete(key));
    extras[0].before(d); extras.forEach(e => d.appendChild(e)); }
  /* A bar that stays on screen: lesson position, Mark complete and the next step. */
  const n = c.lessons.length, d = done(c, i), last = i + 1 >= n, nx = last ? nextCourse(c) : null;
  const next = !last ? `<a class="btn sm" href="#lesson-${c.slug}-${i + 1}">${esc(tx('Next lesson', 'Siguiente lección'))}</a>` : nx && d ? upNextHTML(nx, 'sm') : `<a class="btn sm${d ? '' : ' quiet'}" href="#practice-${c.slug}">${esc(tx('Practice this course', 'Practicar este curso'))}</a>`;
  main.insertAdjacentHTML('beforeend', `<div class="wf-lbar noprint" role="region" aria-label="${esc(tx('Lesson controls', 'Controles de la lección'))}"><span class="small wf-pos">${esc(tx(`Lesson ${i + 1} of ${n}`, `Lección ${i + 1} de ${n}`))}</span>
    <button class="btn sm ${d ? 'quiet' : ''}" data-act="toggleLesson" data-c="${c.id}" data-i="${i}" aria-pressed="${d}" ${d || ltMayMark(c, i) ? '' : 'hidden'}>${d ? esc(tx('✓ Completed', '✓ Completada')) : esc(tx('Mark complete', 'Marcar completa'))}</button>${next}</div>`);
  document.body.classList.add('wf-lesson');
  /* Last lesson of a course with a next part: say so in the Next step bar and the lesson navigation. */
  if (last && nx) {
    const nav = main.querySelector('nav.lessonnav'); if (nav && !nav.querySelector('.wf-up')) nav.insertAdjacentHTML('beforeend', upNextHTML(nx, 'quiet wf-up'));
    const ns = main.querySelector('.nextstep'); if (ns && d && !ns.querySelector('.wf-up')) ns.insertAdjacentHTML('beforeend', upNextHTML(nx, 'sm wf-up'));
  }
}

/* ---------- 2 + 3: School of Education, grouped, with pathways ---------- */
const _schoolsWF = PV.schools;
PV.schools = id => {
  const html = _schoolsWF(id); if (id !== 'education') return html;
  const grp = EDU_GROUPS.map(g => { const l = g.ids.map(byId).filter(Boolean); return l.length ? `<section class="sec wf-grp"><h2>${esc(tx(g.name[0], g.name[1]))}</h2><p class="muted">${esc(tx(g.d[0], g.d[1]))}</p><div class="grid">${l.map(card).join('')}</div></section>` : ''; }).join('');
  const rest = schCourses(SCHOOLS.find(s => s.id === 'education')).filter(c => !EDU_GROUPS.some(g => g.ids.includes(c.id)));
  const paths = PATHS.filter(p => ['teacher-start', 'nb-gifted', 'educator'].includes(p.id)).map(p => `<article class="tile wf-path"><b>${esc(p.name)}</b><span class="muted small">${esc(p.who)}</span>
    <ol class="tiny">${p.steps.map(byId).filter(Boolean).map(x => `<li><a href="#course-${x.slug}">${esc(x.title)}</a></li>`).join('')}</ol>
    <button class="btn sm ${p.id === S.path ? 'quiet' : ''}" data-act="setPath" data-id="${p.id}" ${p.id === S.path ? 'disabled' : ''}>${esc(p.id === S.path ? tx('Current pathway', 'Ruta actual') : tx('Follow this pathway', 'Seguir esta ruta'))}</button></article>`).join('');
  const block = `<section class="sec"><h2 class="h3">${esc(tx('Pathways: which courses to take, in order', 'Rutas: qué cursos tomar y en qué orden'))}</h2><div class="wf-paths">${paths}</div></section>${grp}${rest.length ? `<section class="sec"><h2>${esc(tx('More courses', 'Más cursos'))}</h2><div class="grid">${rest.map(card).join('')}</div></section>` : ''}`;
  return html.replace(/<section class="sec"><h2>[^<]*<\/h2>(<div class="grid">[\s\S]*?<\/div>|<p class="muted">[\s\S]*?<\/p>)<\/section>/, block);
};

/* ---------- 7 + 12: catalog by school, and a goal that filters ---------- */
UI.school = UI.school || 'all';
const INTEREST_TAGS = {teaching:['teaching', 'educator'], college:['college'], business:['business', 'entrepreneurship', 'management'], film:['film'], music:['music'], writing:['writing', 'publishing'], technology:['technology', 'ai'], leadership:['leadership'], finance:['finance', 'money']};
const wfMatches = c => S.interests.some(k => (INTEREST_TAGS[k] || [k]).some(t => (c.tags || []).includes(t)) || (k === 'teaching' && schoolOf(c).id === 'education') || (k === 'finance' && c.division === 'finance'));
const _filteredWF = filtered;
filtered = function(){
  let l = _filteredWF();
  if (UI.school !== 'all') { const s = SCHOOLS.find(x => x.id === UI.school); if (s) { const ids = schCourses(s).map(c => c.id); l = l.filter(c => ids.includes(c.id)); if (UI.sort === 'default' && s.ids.length) l.sort((a, b) => s.ids.indexOf(a.id) - s.ids.indexOf(b.id)); } }
  if (S.interests.length && !UI.allGoals) l = l.filter(wfMatches);
  return l;
};
const _catalogListWF = catalogList;
catalogList = function(){
  const html = _catalogListWF(); if (!S.interests.length) return html;
  const names = INTERESTS.filter(([k]) => S.interests.includes(k)).map(([, t]) => t).join(', ');
  return `<p class="note small wf-goalnote">${UI.allGoals ? esc(tx('Showing every course.', 'Se muestran todos los cursos.')) + ` <button class="link ilink" data-act="wfGoals" data-v="0">${esc(tx('Show only courses for my goals', 'Mostrar solo los cursos de mis metas'))}</button>`
    : `${esc(tx('Showing courses for', 'Cursos para'))}: <b>${esc(names)}</b>. <button class="link ilink" data-act="wfGoals" data-v="1">${esc(tx('Show all courses', 'Mostrar todos los cursos'))}</button>`}</p>${html}`;
};
A.wfGoals = b => { UI.allGoals = b.dataset.v === '1'; const l = $('#clist'); if (l) l.innerHTML = catalogList(); };
const _exploreWF = V.explore;
V.explore = () => _exploreWF().replace(/<div><label class="sr" for="fd">[\s\S]*?<\/select><\/div>/,
  `<div><label class="sr" for="fsch">${esc(tx('School', 'Escuela'))}</label><select id="fsch" data-ui="school">${opt('all', UI.school, tx('All schools', 'Todas las escuelas'))}${SCHOOLS.filter(s => s.id !== 'family').map(s => opt(s.id, UI.school, schName(s))).join('')}</select></div>`);

/* ---------- 8: no "Preview" badge on course cards ---------- */
const _cardWF = card;
card = c => { let h = _cardWF(c); const b = typeof statusBadge === 'function' && FULL[c.id] ? statusBadge(c) : '', f = FORWHO[c.id];
  if (b) h = h.replace(b, '');
  if (f) h = h.replace(/(<h3[^>]*>[\s\S]*?<\/h3>)/, `$1<p class="wf-forc small"><b>${esc(tx('For', 'Para'))}:</b> ${esc(f[2])}</p>`);
  return h; };

/* ---------- 9: a simpler Home for brand-new learners ---------- */
const wfIsNew = () => !S.completedLessons.length && !S.questionAttempts && !courses.some(c => prog(c.id).started);

/* ---------- After every screen ---------- */
AFTER.push(() => {
  document.body.classList.remove('wf-lesson');
  const h = decodeURIComponent(location.hash.slice(1)) || 'home', main = $('#main'); if (!main) return;
  let m;
  if ((m = h.match(/^course-(.+)$/)) && bySlug(m[1]) && bySlug(m[1]).full) wfCoursePage(bySlug(m[1]));
  else if ((m = h.match(/^lesson-(.+)-(\d+)$/)) && bySlug(m[1]) && bySlug(m[1]).full && bySlug(m[1]).lessons[+m[2]]) wfLessonPage(bySlug(m[1]), +m[2]);
  else if (h === 'home' && wfIsNew()) {
    main.querySelectorAll('.divs3').forEach(e => e.remove());
    main.querySelectorAll('.placecard').forEach(e => e.remove());   /* Start here asks for the state */
  }
});
