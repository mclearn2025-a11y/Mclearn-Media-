{
/* ===================== Setup & data merge ===================== */
const STORAGE_KEY = 'mclearn_learning_headquarters_v1';
const APP_NAME = 'McLearn Media Learning Headquarters';
const LESSON_MIN = 5;           // fallback minutes for a lesson with no text
const Q_MIN = 1.5;              // estimated minutes credited per practice question
const ID_MAP = {'praxis-5358':'praxis5358','praxis-5412':'praxis5412','praxis-5362':'praxis5362','praxis-5355':'praxis5355','act-prep':'act','sat-prep':'sat','entrepreneurship':'entrepreneurship','filmmaking':'filmmaking','music':'music','writing':'publishing','ai-productivity':'ai','leadership':'leadership'};
const PUBLISHER = {tech_plus:'CompTIA',praxis5358:'ETS',praxis5412:'ETS',praxis5362:'ETS',praxis5355:'ETS',praxis_plt:'ETS',praxis5752:'ETS',praxis5205:'ETS',praxis5001:'ETS',nbpts_ens:'NBPTS',nbpts_ens_portfolio:'NBPTS',nbpts_gifted:'NBPTS',for890:'Pearson',act:'ACT, Inc.',sat:'College Board',workkeys:'ACT, Inc.',cna:'State nurse aide exam (NNAAP and others)',civil_service:'Federal, state and local agencies (no single exam)'};
const EXTRA_DEFAULTS = {
  medterm:{tags:['healthcare','medical terminology','anatomy','nursing','medical assistant','career','high school']},
  civil_service:{tags:['career','government jobs','civil service','federal jobs','postal','state jobs','police','firefighter','clerical','certification prep'],refs:[['USAJOBS','https://www.usajobs.gov/'],['USPS careers','https://about.usps.com/careers/'],['USA.gov: Help with your job search','https://www.usa.gov/job-help'],['CareerOneStop: license finder','https://www.careeronestop.org/Toolkit/Training/find-licenses.aspx']],
    projects:[{title:'My government job plan',prompt:'Use the Government jobs in my state page to find three government jobs you could apply for (federal, state, county or city). For each, write the exam or assessment it uses, the minimum qualifications, the closing date and any license it requires.'},{title:'Interview stories',prompt:'Write five STAR stories (Situation, Task, Action, Result) that show teamwork, handling an upset person, following a rule under pressure, fixing a mistake and serving the public. Practice each aloud in about two minutes.'}]},
  tech_plus:{tags:['technology','IT','computers','CompTIA Tech+','FC0-U71','career','certification prep'],refs:[['CompTIA Tech+ certification page and exam objectives (FC0-U71)','https://www.comptia.org/en-us/certifications/tech/'],['NIST SP 800-63B: Digital identity guidelines (passwords and MFA)','https://pages.nist.gov/800-63-4/sp800-63b.html'],['CISA: Secure Our World (basic cyber hygiene)','https://www.cisa.gov/secure-our-world'],['BLS Occupational Outlook: Computer support specialists','https://www.bls.gov/ooh/computer-and-information-technology/computer-support-specialists.htm']],
    projects:[{title:'Build a home tech kit',prompt:'Inventory every device in your home: type, operating system, storage, how it connects and how it is backed up. Note one security fix for each (update, stronger sign-in, backup) and do it.'},{title:'Troubleshoot like a technician',prompt:'Pick a real computer or phone problem you or a friend had. Write it up with the troubleshooting steps from Unit 1: identify, theory, test, plan, fix, verify, document.'}]},
  cna:{tags:['healthcare','nursing','CNA','nurse aide','career','certification prep'],refs:[['Credentia: NNAAP Nurse Aide Candidate Handbooks and Written Exam Content Outline','https://credentia.com/test-takers/nnaap'],['42 CFR 483.152: Nurse aide training program requirements','https://www.law.cornell.edu/cfr/text/42/483.152'],['CDC: Hand hygiene in healthcare settings','https://www.cdc.gov/clean-hands/hcp/index.html'],['CareerOneStop: Nursing assistants','https://www.careeronestop.org/']],
    projects:[{title:'My state checklist',prompt:'Find your state\'s nurse aide registry and testing page. Write down the approved training programs near you, the exam company, the fees, what to bring on test day, and how long you have to test after training.'},{title:'Skills practice log',prompt:'Pick five skills from the skills-test lesson. For each, write the steps from memory, practice them with a partner or instructor watching, and log what you missed until you can do each one without the list.'},{title:'Report like a pro',prompt:'Write three short reports to a nurse using what you observed in a practice scenario: one routine, one about a change in condition, and one about a possible abuse concern. Keep each to facts you saw or heard.'}]},
  small_biz_money:{tags:['finance', 'small business', 'entrepreneurship', 'pricing', 'cash flow', 'business taxes', 'Mississippi', 'high school', 'homeschool']},
  taxes101:{tags:['finance', 'personal finance', 'taxes', 'income tax', 'W-4', 'EITC', 'Mississippi', 'high school', 'homeschool']},
  investing_basics:{tags:['finance', 'personal finance', 'investing', 'retirement', '401k', 'IRA', 'index funds', 'high school', 'homeschool']},
  college_pay:{tags:['finance', 'personal finance', 'college', 'FAFSA', 'financial aid', 'scholarships', 'student loans', 'Mississippi', 'high school', 'homeschool']},
  credit_debt:{tags:['finance', 'personal finance', 'credit', 'debt', 'credit score', 'loans', 'high school', 'homeschool']},
  financial_literacy:{tags:['finance', 'personal finance', 'budgeting', 'credit', 'taxes', 'investing', 'high school', 'homeschool']},
  money_basics:{tags:['finance', 'personal finance', 'budgeting', 'saving', 'high school', 'homeschool', 'career']},
  workkeys:{tags:['career','workforce','math','reading'],refs:[['ACT WorkKeys assessments','https://www.act.org/content/act/en/products-and-services/act-workkeys/act-workkeys-assessments.html'],['ACT WorkKeys National Career Readiness Certificate','https://www.act.org/certificate/'],['CareerOneStop: find an American Job Center','https://www.careeronestop.org/']],
    projects:[{title:'Job posting match',prompt:'Find three job postings you want that mention WorkKeys or the NCRC. Write the level each asks for, your current practice estimate on each test, and the gap you will close first.'},{title:'Workplace math from a real project',prompt:'Plan a real task (painting a room, ordering supplies, a delivery route). Write a level 6 or 7 problem with two options and at least two unit conversions, solve it, and show every step.'},{title:'Read and apply a policy',prompt:'Take a real policy from work or school. Write three situations it does not describe directly and decide each one using its wording and purpose, as in Unit 6.'}]},
  thinking:{tags:['thinking skills','logic','reasoning','patterns','memory','problem solving','critical thinking','puzzles','study skills']},
  prompting:{tags:['AI','prompting','prompt engineering','ChatGPT','Claude','Gemini','tokens','writing','productivity','career','study skills']},
  black_history:{tags:['history','social studies','high school','homeschool']},
  electrician:{tags:['electrician','electrical','skilled trades','NEC','apprenticeship','licensing exam','career','safety','OSHA']},
  carpentry:{tags:['carpentry','construction','framing','carpenter','NCCER','building codes','skilled trades','remodeling','apprenticeship','career']},
  jobsite_safety:{tags:['jobsite safety','OSHA','OSHA 10','OSHA 30','construction safety','fall protection','skilled trades','supervisor','career','safety']},
  hvac:{tags:['hvac','heating','air conditioning','refrigeration','EPA 608','heat pump','skilled trades','licensing exam','career','safety']},
  plumbing:{tags:['plumbing','plumber','skilled trades','IPC','UPC','apprenticeship','licensing exam','career','safety','backflow','water heater','gas piping']},
  management:{tags:['management','leadership','business','operations','finance for managers','strategy','coaching','change management','AI']},
  citizenship:{tags:['citizenship','naturalization','green card','permanent resident','civics test','N-400','USCIS','immigration','English test','ESL','civics','U.S. history']},
  ministry:{tags:['ministry','preaching','pastor','minister','sermon','Bible study','pastoral care','chaplain','ordination','church leadership','faith']},
  mental_wellness:{tags:['mental health','wellness','stress','burnout','anxiety','depression','coping','therapy','self-care','caregivers','suicide prevention','parents','teens']},
  substance_recovery:{tags:['addiction','substance use','drugs','alcohol','recovery','overdose','naloxone','opioids','treatment','families','co-occurring','dual diagnosis']},
  autism:{tags:['autism','neurodiversity','special education','parents','teachers','AAC','disability rights','Mississippi','homeschool']},
  nbpts_gifted:{tags:['teaching','educator','gifted','twice-exceptional','special education'],refs:[['National Board: Exceptional Needs Standards (PDF)','https://www.nbpts.org/wp-content/uploads/2021/09/ECYA-ENS.pdf'],['National Association for Gifted Children','https://nagc.org/'],['National Center for Research on Gifted Education','https://ncrge.uconn.edu/']]},
  nbpts_ens_portfolio:{tags:['teaching','educator','special education','gifted','portfolio'],refs:[['National Board: The four components of certification','https://www.nbpts.org/certification/components/'],['National Board: General Portfolio Instructions (PDF)','https://www.nbpts.org/wp-content/uploads/2023/01/General-Portfolio-Instructions-1.1.pdf'],['National Board: Scoring Guide (PDF)','https://www.nbpts.org/wp-content/uploads/2021/05/NBPTS_Scoring_Guide.pdf']]},
  nbpts_ens:{tags:['teaching','educator','special education','gifted'],refs:[['NBPTS: National Board Certification components','https://www.nbpts.org/certification/components/'],['NBPTS: Exceptional Needs Standards (PDF)','https://www.nbpts.org/wp-content/uploads/2021/09/ECYA-ENS.pdf'],['IRIS Center: free special education modules','https://iris.peabody.vanderbilt.edu/']],
    projects:[{title:'Student profile for the written exercises',prompt:'Write a one-page profile of a real or composite student you teach: strengths, needs, interests, communication, and data you have. Then list which measurement concept, which behavior and which medical scenario you could write about for each of the three Component 1 exercises.'},{title:'Two-assessment comparison',prompt:'Choose a behavior that interferes with a student\'s learning. Pick two assessments, and write one advantage and one limitation of each for this student, then the information you expect to gain.'}]},
  praxis5001:{tags:['teaching','educator','elementary','reading','math','science','social studies'],refs:[['ETS Praxis Elementary Education: Multiple Subjects (5001)','https://praxis.ets.org/test/5001.html'],['ETS: Passing score requirements by state','https://praxis.ets.org/scores']]},
  praxis5205:{tags:['teaching','educator','reading'],refs:[['ETS Praxis Teaching Reading: Elementary (5205)','https://praxis.ets.org/test/5205.html'],['What Works Clearinghouse: Foundational reading skills practice guide','https://ies.ed.gov/ncee/wwc/PracticeGuide/21']],
    projects:[{title:'Analyze a running record',prompt:'Take a running record of a student (or use one from the course). Calculate accuracy, group the errors by pattern, and write one need and one strategy with steps.'},{title:'Vocabulary routine',prompt:'Choose three Tier 2 words from a read-aloud. Write student-friendly definitions, two examples each and one activity where students use the words.'},{title:'Writing conference plan',prompt:'Read a student writing sample. Name one strength with a quote, the most important need, and the minilesson you would teach next.'}]},
  for890:{tags:['teaching','educator'],refs:[['Pearson Evaluation Systems: Foundations of Reading (find your state\'s testing site)','https://www.evaluationsystems.pearson.com/'],['What Works Clearinghouse: Foundational reading skills practice guide','https://ies.ed.gov/ncee/wwc/PracticeGuide/21']],
    projects:[{title:'Phonemic awareness routine',prompt:'Plan a 10-minute oral phonemic awareness routine for a small group: blending, segmenting and substituting sounds. List the exact words you would use.'},{title:'Decodable text check',prompt:'Choose a decodable text and list three sound-spelling patterns it practices. Note one word a student would have to guess, and how you would pre-teach it.'},{title:'Diagnose and plan',prompt:'Describe a reader who is accurate but slow. Name the likely need, the assessment you would use to confirm it, and a 3-week intervention plan.'}]},
  praxis_plt:{tags:['teaching','educator'],refs:[['ETS Praxis: Principles of Learning and Teaching','https://www.ets.org/praxis.html']],
    projects:[{title:'Backward-designed mini lesson',prompt:'Write one measurable objective, the formative check that proves it, and two activities that lead to it.'},{title:'Transition routine',prompt:'Script a classroom transition routine: the cue, the steps, how you will model it, and how you will reinforce it.'},{title:'Family update',prompt:'Draft a short, positive message to a family about a student\'s progress that includes one next step and invites a reply.'}]},
  praxis5752:{tags:['teaching','educator','college'],refs:[['ETS Praxis Core Academic Skills for Educators','https://www.ets.org/praxis.html']],
    projects:[{title:'Error log',prompt:'Take a timed set of 15 mixed questions. Log each miss by skill (for example, percent, inference, comma use) and the fix you will practice.'},{title:'Argument paragraph',prompt:'Write a 250-word argument with a clear claim, two reasons and evidence. Then revise it for transitions and sentence boundaries.'},{title:'Formula sheet from memory',prompt:'Write every math formula you expect to need from memory, then check it against a trusted source and correct it.'}]}
};
const REVIEW_STATUS = 'Starter outline. A complete course is planned. This outline has not been checked against official sources yet.';
const REVIEWED_ON = '2026-12-07';

// Fix a garbled scoring claim in the prototype's SAT lesson.
(() => {const s = courses.find(c => c.id === 'sat'); if (s) s.lessons[0].content = 'The Digital SAT uses a two-module adaptive structure in both Reading and Writing and Math. Your performance on Module 1 decides whether Module 2 is easier or harder, and the harder Module 2 is needed to reach the top of the 400 to 1600 score range.\n\nCheck current College Board guidelines for Bluebook app setup, approved devices and test rules.';})();

EXTRAS.forEach(x => {
  const c = courses.find(k => k.id === ID_MAP[x.id]); if (!c) return;
  Object.assign(c, {tagline:x.tagline, objectives:x.objectives, refs:x.refs, tags:x.tags,
    examples:x.lessons.map(l => ({title:l.t, text:l.show})),
    projects:x.lessons.map(l => ({title:l.t, prompt:l.apply}))});
  x.quiz.forEach(q => c.questions.push({q:q.q, choices:q.c, answer:q.a, explanation:q.why}));
});
courses.forEach(c => {
  Object.assign(c, EXTRA_DEFAULTS[c.id] || {});
  c.slug = c.id.replace(/_/g, '-');
  c.examples = c.examples || [];
  c.projects = c.projects || [];
  c.objectives = c.objectives || c.lessons.map(l => l.objective);
  c.tags = c.tags || [];
  c.refs = c.refs || [];
  c.questions = c.questions || []; // courses that exist only as full files have no starter questions until opened
  c.reviewed = REVIEWED_ON; c.reviewStatus = REVIEW_STATUS;
  c.publisher = PUBLISHER[c.id] || null;
  c.lessons.forEach(l => l.min = Math.max(2, Math.round((l.content || '').split(/\s+/).length / 150) + 2)); // reading at a study pace plus reflection
  c.readMin = c.lessons.reduce((n, l) => n + l.min, 0);
});
/* Complete courses live in their own JSON file and load when a learner opens them.
   COURSE_VERSIONS is the only hand-kept course data: list each complete course once, in display order. Bump a
   course's version only when its lessons change in a way that should reset learners' lesson progress (adding bank
   questions does not need a bump). Every count (lessons, questions, media, rationales, outline coverage) comes from
   CATALOG, which buildpage.py generates from learn/courses/*.json, so counts can never drift from the course files. */
const COURSE_VERSIONS = {
  praxis5358:2,
  praxis5412:2,
  praxis5362:2,
  praxis5355:2,
  act:2,
  sat:2,
  entrepreneurship:2,
  filmmaking:2,
  music:2,
  publishing:2,
  ai:2,
  leadership:2,
  for890:2,
  praxis_plt:2,
  praxis5752:2,
  praxis5205:2,
  praxis5001:1,
  workkeys:1,
  nbpts_ens:2,
  nbpts_ens_portfolio:1,
  nbpts_gifted:1,
  black_history:1,
  autism:1,
  mental_wellness:1,
  substance_recovery:1,
  ministry:1,
  citizenship:1,
  management:1,
  financial_literacy:1,
  money_basics:2,
  credit_debt:1,
  college_pay:1,
  investing_basics:2,
  taxes101:2,
  small_biz_money:2,
  electrician:1,
  plumbing:1,
  hvac:1,
  jobsite_safety:1,
  carpentry:1,
  cna:1,
  tech_plus:1,
  civil_service:1,
  medterm:1,
  adn:1,
  automotive:1,
  billing_coding:1,
  biomed_tech:1,
  bloodborne:1,
  bsn:1,
  cloud_foundations:1,
  community_health:1,
  cybersecurity:1,
  data_analytics:1,
  database:1,
  dental_assistant:1,
  ekg:1,
  ems:1,
  health_admin:1,
  hipaa:1,
  home_health:1,
  imaging:1,
  industrial:1,
  it_support:1,
  lab_tech:1,
  long_term_care:1,
  lpn:1,
  medical_assistant:1,
  mental_health:1,
  networking:1,
  ot:1,
  patient_care_tech:1,
  patient_rights:1,
  patient_safety:1,
  pharmacy_tech:1,
  phlebotomy:1,
  project_management:1,
  pt:1,
  respiratory:1,
  rn:1,
  rn_bsn:1,
  sterile_processing:1,
  surgical_tech:1,
  utility:1,
  web_dev:1,
  welding:1,
  prompting:1,
  thinking:1
};
const FULL = Object.fromEntries(Object.keys(COURSE_VERSIONS).filter(id => CATALOG[id]).map(id => [id, {file:CATALOG[id].file, steps:CATALOG[id].steps, version:COURSE_VERSIONS[id], lessons:CATALOG[id].lessons, questions:CATALOG[id].questions}]));
const loading = {};
function applyFull(c, d){
  c.units = d.units;
  c.lessons = d.units.flatMap(u => u.lessons.map(l => ({...l, unit:u.title})));
  c.goals2 = d.goals2 || null;
  c.questions = d.questions; c.passages = d.passages || null;
  c.objectives = d.objectives || c.objectives;
  c.description = d.description || c.description;
  c.tagline = d.tagline || c.tagline;
  c.refs = d.refs || c.refs;
  c.outline = d.outline || null;
  c.blueprint = d.blueprint || null;
  c.crosswalk = d.crosswalk || null;
  c.syllabus = d.syllabus || null;
  c.finalTest = d.finalTest || null;
  c.starterTerms = d.starterTerms || null;
  c.pacing = Array.isArray(d.pacing) ? d.pacing : null;
  c.written = d.written || null;
  c.writtenIntro = d.writtenIntro || null;
  c.reviewStatus = d.reviewStatus || c.reviewStatus;
  c.extension = d.extension || null; c.translationCoverage = d.translationCoverage || null;
  c.reviewed = d.reviewed || c.reviewed;
  c.projects = d.units.flatMap(u => u.lessons.filter(l => l.apply).map(l => ({title:l.title, prompt:l.apply})));
  c.examples = [];
  const lmin = l => Math.max(3, Math.round(((l.content || '') + ' ' + (l.deeper || '')).split(/\s+/).length / 150) + 3 + 4 * (l.practice || []).length);
  d.units.forEach(u => u.lessons.forEach(l => l.min = lmin(l)));
  c.lessons.forEach(l => l.min = lmin(l));
  c.readMin = c.lessons.reduce((n, l) => n + l.min, 0);
  c.full = true;
  if (S.courseVersion[c.id] !== FULL[c.id].version) {
    if (S.progress[c.id]) {
      S.completedLessons = S.completedLessons.filter(k => k.split(':')[0] !== c.id);
      S.progress[c.id] = {started:true, completed:[], startedAt:S.progress[c.id].startedAt || new Date().toISOString()};
      c.rebuilt = true;
    }
    S.courseVersion[c.id] = FULL[c.id].version; save();
  }
}
/* Short career foundations get a plain opener and key words from primer-*.txt, laid over the unchanged course file. */
function primerLayer(d){
  const L = typeof PRIMER_LAYER === 'object' && PRIMER_LAYER[d.id]; if (!L) return d; let i = 0;
  d.units.forEach(u => u.lessons.forEach(l => { const x = L[i++]; if (!x) return; if (!l.teach) l.teach = {talk:x[0]}; if (!(l.terms || []).length) l.terms = x[1].map(([t, m]) => ({t, d:m})); if (x[2]) l.plain = x[2]; if (x[3]) plainPair(d, l, i - 1, x[3]); }));
  if (L.every(x => x[3])) d.goals2 = [d.objectives, L.map(x => x[3][0]).concat(d.objectives.slice(L.length))];
  setWording(d); return d;
}
/* The plain-words set for a whole lesson: goal, example, task, sample answer, question, choices and reasons. Both wordings are kept
   (x.two = [plain, original]) and setWording puts the chosen one in place. The choices keep their order, so scores and saved answers hold. */
function plainPair(d, l, n, [g, e, t, a, q, ch]){
  const pair = (x, p) => { x.two = [p, Object.fromEntries(Object.keys(p).map(k => [k, x[k]]))]; };
  pair(l, {objective:g, example:e, apply:t + '\n\nUse only made-up facts, or facts that anyone may look up. Write down what you know, what you still need to check, and what you will do next.',
    ...(l.deeper ? {deeper:'Look back at the lesson. What do you know for sure? What would you still need to check?\n\nBefore you use this outside of class, read the source listed below and follow its rules. Then write down one thing you will learn next.'} : {})});
  pair(l.practice[0], {task:t, answer:a});
  [l.quiz[0], d.questions[n]].forEach(o => pair(o, {q, choices:ch.map(c => c[0]), explanation:ch[o.answer][1], whyNot:ch.filter((_, k) => k !== o.answer)}));
}
/* Worked steps for math questions (learn/steps/<id>.json, keyed by the question). Course files stay as they are. */
function stepLayer([d, st]){ const go = o => { if (Array.isArray(o)) return o.forEach(go); if (!o || typeof o !== 'object') return;
  if (o.q && o.choices) { if (st && st[o.q] && !(o.steps || []).length) o.steps = st[o.q]; if (o.explanation) o.explanation = o.explanation.replace(/, choice [A-E],/, ','); return; } Object.values(o).forEach(go); };
  go([d.units, d.questions]); return d; }
function setWording(d){ const w = S.fullWords ? 1 : 0, put = x => { if (x && x.two) Object.assign(x, x.two[w]); };
  d.units.flatMap(u => u.lessons).concat(d.lessons || []).forEach(l => { put(l); (l.practice || []).forEach(put); (l.quiz || []).forEach(put); });
  (d.questions || []).forEach(put); if (d.goals2) d.objectives = d.goals2[1 - w];
  if (d.projects) d.projects = d.lessons.filter(l => l.apply).map(l => ({title:l.title, prompt:l.apply})); }
function ensureFull(c){
  if (!FULL[c.id] || c.full) return null;
  if (!loading[c.id]) loading[c.id] = Promise.all([fetch(FULL[c.id].file).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }), FULL[c.id].steps ? fetch(FULL[c.id].steps).then(r => r.ok ? r.json() : null).catch(() => null) : null]).then(stepLayer).then(primerLayer)
    .then(d => typeof withLang === 'function' ? withLang(c, d) : d).then(d => withPlain(c, d)).then(d => applyFull(c, d)).catch(e => { loading[c.id] = null; throw e; });
  return loading[c.id];
}
const nLessons = c => c.full || !FULL[c.id] ? c.lessons.length : FULL[c.id].lessons;
const nQuestions = c => c.full || !FULL[c.id] ? c.questions.length : FULL[c.id].questions;
const byId = id => courses.find(c => c.id === id);
const bySlug = s => courses.find(c => c.slug === s);
const DIV = {
  academic:{name:'Academic Learning & Exam Readiness', short:'Academic & exam prep', blurb:'School subjects, standardized test preparation, educator development and professional knowledge. Exam programs are independent study materials, not official exam products.'},
  original:{name:'Original McLearn Media Learning', short:'McLearn Media originals', blurb:'Courses created and owned by McLearn Media: entrepreneurship, filmmaking, music, publishing, AI, leadership, advanced management and Black history, built around real projects.'},
  finance:{name:'Financial Literacy', short:'Financial literacy', blurb:'Money skills for real life: budgeting and saving, credit and debt, paying for college, investing basics, taxes and money for small business, with free calculators that run on your device. Education only, not financial, tax or legal advice.'}
};
const DIVCLS = d => d === 'academic' ? 'acad' : d === 'finance' ? 'fin' : 'orig';
const PATHS = [
  {id:'teacher-start', name:'Teacher Certification Starter', who:'Future teachers working toward their first license', steps:['praxis5752','praxis5001','praxis_plt','for890','praxis5205','praxis5355'], tags:['teaching']},
  {id:'educator', name:'Educator Advancement', who:'Teachers adding endorsements or moving into leadership', steps:['praxis5362','praxis5358','praxis5412','leadership'], tags:['teaching','leadership']},
  {id:'college', name:'College Bound', who:'Students preparing for entrance tests and college writing', steps:['sat','act','publishing','ai'], tags:['college']},
  {id:'creator', name:'Creator Entrepreneur', who:'Artists turning creative work into a business', steps:['entrepreneurship','music','filmmaking','ai'], tags:['business','music','film']},
  {id:'storyteller', name:'Storyteller', who:'Writers and filmmakers developing their voice', steps:['publishing','filmmaking','entrepreneurship','leadership'], tags:['writing','film']},
  {id:'career-ready', name:'Career Ready (WorkKeys NCRC)', who:'Job seekers, career changers and students earning a National Career Readiness Certificate', steps:['workkeys','ai','leadership','entrepreneurship'], tags:['career','workforce']},
  {id:'public-service', name:'Public Service Careers', who:'Job seekers aiming for federal, Postal Service, state, county or city government jobs', steps:['civil_service','workkeys','leadership'], tags:['career','government']},
  {id:'clear-thinker', name:'Clear Thinker', who:'Anyone who wants stronger patterns, reasoning, memory and problem solving', steps:['thinking','workkeys','prompting','leadership'], tags:['study skills','logic','career']},
  {id:'prompt-pro', name:'Prompt Pro', who:'Anyone who wants to get better answers from AI at school, at work or at home', steps:['prompting','ai','publishing','entrepreneurship'], tags:['technology','career','writing']},
  {id:'future-ready', name:'Future-Ready Professional', who:'Anyone building modern workplace skills', steps:['ai','prompting','leadership','entrepreneurship'], tags:['technology','leadership','business']}
];
const VERIFY_STEPS = [
  'Confirm current exam codes, passing scores and score-validity windows directly with your state board, ministry of education or university.',
  'Verify degree, prerequisite coursework or supervised experience rules where you plan to work or study.',
  'Complete your bundled McLearn Media study lessons and practice sets to build familiarity with the content.',
  'Check whether your jurisdiction accepts basic-skills exemptions (for example, qualifying ACT or SAT scores, or GPA rules).',
  'Make sure your legal name and candidate ID match across your testing account and official application.',
  'Arrange official transcripts, experience verification and background checks through authorized channels.',
  'Submit your application to the official licensing agency or admissions office, and note any renewal dates.'
];

/* ===================== State ===================== */
function fresh(){
  return {version:2, name:'', since:new Date().toISOString(), progress:{}, completedLessons:[], lessonDates:{}, questionAttempts:0, correctAnswers:0,
    estimatedMinutes:0, goals:[], notes:[], lessonNotes:{}, lastCourse:null, theme:'system', textSize:'device', speechRate:1, voice:'', soundEnabled:false, keepAwake:true, vibrate:true, activity:[], interests:[], path:null,
    practiceHistory:[], qLast:{}, projects:[], lastBackup:null, courseVersion:{}, examHistory:[], plan:{}, examLive:null,
    srs:{}, examDate:{}, passScore:{}, diag:{}, conf:[], errs:{}, requests:[], tdChecked:{}, reviewDays:[], recall:{},
    regionalPlan:{regionType:'us_state', jurisdictionName:'', targetCredential:'', localBenchmark:'', bundledCourses:[], checked:{}}};
}
function normalize(p){
  const b = fresh(), o = {...b, ...(p && typeof p === 'object' ? p : {})};
  const arr = k => Array.isArray(o[k]) ? o[k] : b[k], obj = k => (o[k] && typeof o[k] === 'object' && !Array.isArray(o[k])) ? o[k] : b[k];
  ['completedLessons','goals','notes','activity','interests','practiceHistory','projects','examHistory','conf','requests','reviewDays'].forEach(k => o[k] = arr(k));
  ['progress','lessonNotes','qLast','lessonDates','courseVersion','plan','srs','examDate','passScore','diag','errs','tdChecked','recall'].forEach(k => o[k] = obj(k));
  const L = o.examLive; o.examLive = L && typeof L === 'object' && L.exam && Array.isArray(L.list) && Array.isArray(L.answers) && Array.isArray(L.exam.secs) ? L : null;
  o.regionalPlan = {...b.regionalPlan, ...obj('regionalPlan')};
  if (!Array.isArray(o.regionalPlan.bundledCourses)) o.regionalPlan.bundledCourses = [];
  if (!o.regionalPlan.checked || typeof o.regionalPlan.checked !== 'object') o.regionalPlan.checked = {};
  ['questionAttempts','correctAnswers','estimatedMinutes'].forEach(k => o[k] = Number.isFinite(+o[k]) ? +o[k] : 0);
  if (!['light','dark','system'].includes(o.theme)) o.theme = 'system';
  if (!['device','large','xlarge'].includes(o.textSize)) o.textSize = 'device';
  o.speechRate = [0.75, 1, 1.25, 1.5, 1.75].includes(+o.speechRate) ? +o.speechRate : 1;
  o.voice = typeof o.voice === 'string' ? o.voice : ''; o.soundEnabled = o.soundEnabled === true; o.keepAwake = o.keepAwake !== false; o.vibrate = o.vibrate !== false;
  o.name = String(o.name || '').slice(0, 40);
  o.version = 2;
  return o;
}
let storageOK = true, S;
try { S = normalize(JSON.parse(localStorage.getItem(STORAGE_KEY) || 'null')); } catch (e) { storageOK = false; S = fresh(); }
function save(){ try { localStorage.setItem(STORAGE_KEY, JSON.stringify(S)); storageOK = true; } catch (e) { if (storageOK) toast('This browser is not saving your progress. Use Backup in Settings to keep a copy.'); storageOK = false; } }
function persist(){ try { if (navigator.storage && navigator.storage.persist) navigator.storage.persisted().then(p => { if (!p) navigator.storage.persist(); }).catch(() => {}); } catch (e) {} }
function log(message){ if (S.activity.length === 0) persist(); S.activity.unshift({message, date:new Date().toISOString()}); S.activity = S.activity.slice(0, 300); save(); }

/* ===================== Helpers ===================== */
const $ = s => document.querySelector(s);
const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
// Paragraphs split on blank lines; lines starting "- " become a bulleted list and "1. " a numbered list.
const paras = t => String(t || '').split(/\n\s*\n/).map(block => {
  if (/^\s*(\||%chart)/.test(block)) return psgBody(block);
  if (/^\s*#{1,3} [^\n]+\s*$/.test(block)) return `<h3>${esc(block.trim().replace(/^#+ /, ''))}</h3>`;
  let out = '', text = [], list = null, items = [];
  const flushText = () => { if (text.length) out += `<p>${esc(text.join(' '))}</p>`; text = []; };
  const flushList = () => { if (list) out += `<${list} class="lesson-list">${items.map(i => `<li>${esc(i)}</li>`).join('')}</${list}>`; list = null; items = []; };
  block.trim().split('\n').forEach(line => {
    const b = line.match(/^\s*[-•]\s+(.*)$/), n = line.match(/^\s*\d+[.)]\s+(.*)$/);
    const kind = b ? 'ul' : n ? 'ol' : null;
    if (kind) { flushText(); if (list !== kind) flushList(); list = kind; items.push((b || n)[1].trim()); }
    else if (line.trim()) { flushList(); text.push(line.trim()); }
  });
  flushText(); flushList();
  return out;
}).join('');
const pct = (a, b) => b ? Math.round(a / b * 100) : 0;
const localDay = d => { d = d ? new Date(d) : new Date(); return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`; };
const fmtDate = d => new Date(d).toLocaleDateString(undefined, {month:'short', day:'numeric', year:'numeric'});
const fmtMin = m => m < 60 ? `${Math.round(m)} min` : `${Math.floor(m/60)}h ${Math.round(m % 60)}m`;
const prog = id => S.progress[id] || {started:false, completed:[], startedAt:null};
const done = (c, i) => prog(c.id).completed.includes(i);
const cpct = c => pct(prog(c.id).completed.length, nLessons(c));
const isDone = c => prog(c.id).completed.length >= nLessons(c) && nLessons(c) > 0;
const nextLesson = c => { for (let i = 0; i < nLessons(c); i++) if (!done(c, i)) return i; return null; };
const lessonTitle = (c, i) => (c.lessons[i] || {title:'Lesson ' + (i + 1)}).title;
const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
const autoMin = () => S.completedLessons.reduce((n, k) => { const [cid, i] = k.split(':'), c = byId(cid), l = c && c.lessons[+i]; return n + (l ? l.min : LESSON_MIN); }, 0) + S.questionAttempts * Q_MIN;
const totalMin = () => autoMin() + S.estimatedMinutes;
const accuracy = () => pct(S.correctAnswers, S.questionAttempts);
// Missed questions are keyed by position in the full bank, so for a course not opened yet in this visit they come
// from the saved results rather than the short starter list (which has different positions).
const missedIn = c => c.full || !FULL[c.id] ? c.questions.map((q, i) => i).filter(i => S.qLast[c.id + ':' + i] === 0)
  : Object.keys(S.qLast).filter(k => S.qLast[k] === 0 && k.slice(0, k.lastIndexOf(':')) === c.id).map(k => +k.slice(k.lastIndexOf(':') + 1)).sort((a, b) => a - b);
/* Passage-based questions (q.p names a passage in c.passages): the passage shows above the question.
   Blocks are split on blank lines; a block whose lines start with | is a table (first row is the header). */
/* Passage blocks: "%chart ..." draws a chart (charts.js); lines starting with | form a table; "# " is a heading; other lines are text, and a single line break inside a block is kept. */
const psgTable = rows => `<div class="tblwrap"><table class="psgt">${rows.map((r, k) => `<tr>${r.trim().replace(/^\||\|$/g, '').split('|').map(x => k ? `<td>${esc(x.trim())}</td>` : `<th>${esc(x.trim())}</th>`).join('')}</tr>`).join('')}</table></div>`;
const psgBody = t => t.split(/\n\s*\n/).map(b => { if (/^\s*%chart/.test(b)) return chartSvg(b);
  const out = [], lines = b.trim().split('\n'); let run = [], kind = null;
  const flush = () => { if (run.length) out.push(kind === 't' ? psgTable(run) : `<p>${run.map(esc).join('<br>')}</p>`); run = []; };
  lines.forEach(l => { const ln = l.trim(); if (/^#{1,3} /.test(ln)) { flush(); out.push(`<h3>${esc(ln.replace(/^#+ /, ''))}</h3>`); kind = null; return; }
    const k = /^\|/.test(ln) ? 't' : 'p'; if (k !== kind) flush(); kind = k; run.push(ln); });
  flush(); return out.join(''); }).join('');
const psg = (c, q) => { const x = q && q.p && c && c.passages && c.passages[q.p]; return (x ? `<details class="passage" open><summary>${esc(x.title)}</summary><div class="psgtext" tabindex="0">${psgBody(x.text)}</div></details>` : '') + (q && q.audio ? audioBox(q.audio) : ''); };
/* Listening items (q.audio): played with the device's read-aloud voice; the transcript is there for anyone who can't use audio. */
const audioBox = t => `<div class="passage listen"><div class="row" style="align-items:center;padding:10px 14px">${'speechSynthesis' in window ? `<button class="btn" data-act="playAudio" data-a="${esc(t)}">▶ Play the recording</button><span class="small muted">Listen first, then answer, or use the transcript with sound off.</span>` : `<span class="small">This device can't play the recording. Read the transcript below.</span>`}</div>
  <details style="padding:0 14px 10px"${DEV.speech && soundOn() ? '' : ' open'}><summary class="small">Show the transcript</summary><div class="psgtext">${t.split(/(?=\b(?:Teacher|Student(?: \d)?|Parent|Colleague|Counselor|Speaker):)/).map(l => `<p>${esc(l.trim())}</p>`).join('')}</div></details></div>`;
/* Keep the questions of one passage together and in order, wherever the set landed. */
const keepSets = (list, c) => { const seen = {}, out = []; list.forEach(x => { const p = c.questions[x.qi].p; if (!p) out.push(x); else if (!seen[p]) { seen[p] = list.filter(y => c.questions[y.qi].p === p).sort((a, b) => c.questions[a.qi].pn - c.questions[b.qi].pn); out.push(...seen[p]); } }); return out; };
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
// Answer order is shuffled, except that NO CHANGE stays first, as on the real ACT English test.
/* Student-produced response (the SAT's "type your answer" questions): q.spr items show an answer box instead of
   choices. The typed value is matched by numeric value to the keyed answer (an equal fraction or a decimal to three
   places both count, as on the real test). A value that equals a wrong choice counts as that choice, so its "why not"
   note still applies; anything else is stored as -1 (wrong). */
const sprNum = t => { t = String(t == null ? '' : t).replace(/[\u2212\u2013]/g, '-').replace(/[\s,$%]/g, ''); const f = /^(-?\d*\.?\d+)\/(\d*\.?\d+)$/.exec(t); if (f) return +f[2] ? +f[1] / +f[2] : NaN; return t !== '' && isFinite(+t) ? +t : NaN; };
const sprMatch = (q, t) => { const v = sprNum(t); if (isNaN(v)) return -1; const same = x => { const n = sprNum(x); return !isNaN(n) && Math.abs(n - v) <= Math.max(0.0011, Math.abs(n) * 1e-4); };
  return same(q.choices[q.answer]) ? q.answer : q.choices.findIndex(same); };
const sprBox = (mode, typed, locked) => `<form class="row spr" data-form="spr" data-mode="${mode}" style="margin-top:10px"><label for="sprIn">Your answer</label><input id="sprIn" name="v" inputmode="decimal" autocomplete="off" maxlength="6" value="${esc(typed || '')}" ${locked ? 'disabled' : ''} style="flex:1 1 140px"><button class="btn" ${locked ? 'disabled' : ''}>${mode === 'exam' ? 'Save answer' : 'Check'}</button></form>
  <p class="tiny muted">Type your own answer, up to six characters (a negative sign counts as one): a whole number, a fraction such as 7/2 or a decimal such as 3.5. Equal fractions and decimals both count; if a decimal is too long, round or cut it off to fit (2/3 as .6666 or .6667).</p>`;
const sprShown = (q, a, typed) => a === null || a === undefined ? 'No answer' : a >= 0 ? q.choices[a] : (typed || 'an answer that is not correct');
const choiceOrder = q => { const o = shuffle(q.choices.map((_, k) => k)), i = o.findIndex(k => /^NO CHANGE$/i.test(q.choices[k])); if (i > 0) o.unshift(o.splice(i, 1)[0]); return o; };
const meter = p => `<div class="meter" role="progressbar" aria-valuenow="${p}" aria-valuemin="0" aria-valuemax="100" aria-label="${p}% complete"><i style="width:${p}%"></i></div>`;
const divTag = c => `<span class="tag ${DIVCLS(c.division)}">${c.division === 'academic' ? 'Academic' : c.division === 'finance' ? 'Financial literacy' : 'McLearn original'}</span>`;
function bestScore(id){ const h = S.practiceHistory.filter(x => x.course === id); return h.length ? Math.max(...h.map(x => pct(x.score, x.total))) : null; }
function streak(){
  const days = new Set([...S.activity.map(a => localDay(a.date)), ...(S.shieldDays || [])]); let n = 0; const d = new Date();
  if (!days.has(localDay(d))) d.setDate(d.getDate() - 1);
  while (days.has(localDay(d))) { n++; d.setDate(d.getDate() - 1); }
  return n;
}
function startCourse(c){
  const p = prog(c.id);
  if (!p.started) { p.started = true; p.startedAt = new Date().toISOString(); S.progress[c.id] = p; log('Started ' + c.title); }
  S.lastCourse = c.id; save();
}

/* What should I learn next? */
function recommend(){
  const last = S.lastCourse && byId(S.lastCourse);
  if (last && !isDone(last)) { const i = nextLesson(last); return {c:last, i, why:`Continue ${last.title}`, label:`Lesson ${i+1}: ${lessonTitle(last, i)}`}; }
  const path = PATHS.find(p => p.id === S.path);
  if (path) { const c = path.steps.map(byId).find(c => c && !isDone(c)); if (c) { const i = nextLesson(c); return {c, i, why:`Next on your ${path.name} pathway`, label:`${c.title}, lesson ${i+1}`}; } }
  const inProg = courses.find(c => prog(c.id).started && !isDone(c));
  if (inProg) { const i = nextLesson(inProg); return {c:inProg, i, why:`Pick up ${inProg.title}`, label:`Lesson ${i+1}: ${lessonTitle(inProg, i)}`}; }
  const fin = courses.find(c => isDone(c) && bestScore(c.id) === null);
  if (fin) return {c:fin, practice:true, why:'You finished the lessons. Now check yourself', label:`Practice ${fin.title}`};
  const pool = courses.filter(c => !prog(c.id).started);
  if (!S.interests.length && !S.aim && pool.length === courses.length) return null;
  const match = pool.find(c => c.tags.some(t => S.interests.includes(t))) || pool[0];
  if (match) return {c:match, i:0, why:S.interests.length ? 'Matches your interests' : 'A good place to start', label:`Start ${match.title}`};
  return null;
}
function recList(n){
  const started = new Set(courses.filter(c => prog(c.id).started).map(c => c.id));
  const path = PATHS.find(p => p.id === S.path);
  const score = c => (path && path.steps.includes(c.id) ? 3 : 0) + c.tags.filter(t => S.interests.includes(t)).length;
  const ranked = courses.filter(c => !started.has(c.id)).sort((a, b) => score(b) - score(a));
  /* Without a pathway or goal, show both divisions side by side instead of a list of exam courses. */
  if (path || ranked.length < 2 || score(ranked[0]) > 0) return ranked.slice(0, n);
  const a = ranked.filter(c => c.division === 'academic'), o = ranked.filter(c => c.division !== 'academic'), out = [];
  while (out.length < n && (a.length || o.length)) { if (o.length) out.push(o.shift()); if (out.length < n && a.length) out.push(a.shift()); }
  return out;
}
/* Goal-first start: what the learner wants to accomplish, mapped to interests in every school. */
const AIMS = [['academic', 'Academic success', 'College entrance tests, teacher licensing exams and high school history', ['college', 'teaching', 'history']],
  ['career', 'Career preparation', 'Workplace skills, AI tools and leading people', ['career', 'technology', 'leadership']],
  ['business', 'Business ownership', 'Start, run and grow a business', ['business', 'leadership']],
  ['creative', 'Creative development', 'Film, music, writing and publishing', ['film', 'music', 'writing']],
  ['money', 'Money skills', 'Budgeting, credit, paying for college, investing and taxes', ['finance']]];
const aimBox = () => { const a = AIMS.find(x => x[0] === S.aim);
  if (a) return `<p class="small aim-now">Your goal: <b>${esc(a[1])}</b>. <button class="link ilink" data-act="aimClear">Change goal</button></p>`;
  return `<section class="band aims" aria-labelledby="aimh"><h2 id="aimh">What would you like to accomplish?</h2><p class="muted">Choose a destination and we'll match courses from every school. You can change it any time.</p>
    <div class="aimgrid">${AIMS.map(([k, t, d]) => `<button class="aim" data-act="aim" data-k="${k}"><b>${esc(t)}</b><span>${esc(d)}</span></button>`).join('')}</div></section>`; };

/* ===================== Icons & picture ===================== */
const I = {
  home:'<path d="M3 11 12 4l9 7v9h-6v-6H9v6H3z"/>', explore:'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
  academic:'<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 3 9 3 12 0v-5"/>', original:'<path d="M12 3l2.5 6 6.5.5-5 4.2 1.6 6.3L12 16.6 6.4 20l1.6-6.3-5-4.2 6.5-.5z"/>',
  learning:'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>', practice:'<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
  pathway:'<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h6a4 4 0 0 0 0-8h-4a4 4 0 0 1 0-8h6"/>',
  portfolio:'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2"/>',
  settings:'<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>',
  menu:'<path d="M4 6h16M4 12h16M4 18h16"/>', moon:'<path d="M20 15A8 8 0 1 1 9 4a7 7 0 0 0 11 11z"/>'
};
const ico = k => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I[k]}</svg>`;
const HQ = `<svg viewBox="0 0 420 260" role="img" aria-label="Drawing of the McLearn Media headquarters: an academic wing and an original-courses wing joined by a central tower">
<defs><pattern id="win" width="22" height="26" patternUnits="userSpaceOnUse"><rect x="4" y="5" width="12" height="15" rx="2" fill="var(--paper)" opacity=".9"/></pattern></defs>
<circle cx="340" cy="52" r="26" fill="var(--brand-soft)"/>
<ellipse cx="210" cy="236" rx="200" ry="14" fill="var(--clay)"/>
<rect x="30" y="118" width="130" height="112" rx="6" fill="var(--brand)"/><rect x="30" y="118" width="130" height="10" fill="#000" opacity=".12"/>
<rect x="40" y="134" width="112" height="84" fill="url(#win)"/>
<rect x="260" y="118" width="130" height="112" rx="6" fill="var(--sage)"/><rect x="260" y="118" width="130" height="10" fill="#000" opacity=".12"/>
<rect x="270" y="134" width="112" height="84" fill="url(#win)"/>
<rect x="155" y="60" width="110" height="170" rx="6" fill="var(--ink)"/><rect x="155" y="60" width="14" height="170" fill="#fff" opacity=".08"/>
<rect x="168" y="96" width="88" height="80" fill="url(#win)" opacity=".85"/>
<rect x="194" y="186" width="32" height="44" rx="16" fill="var(--paper)"/>
<line x1="210" y1="60" x2="210" y2="22" stroke="var(--ink)" stroke-width="3"/><path d="M210 22h30l-8 8 8 8h-30z" fill="var(--brand)"/>
<text x="210" y="84" text-anchor="middle" font-family="Georgia,serif" font-size="20" fill="var(--paper)">M</text>
<text x="95" y="112" text-anchor="middle" font-size="13" fill="var(--muted)">Academic</text><text x="325" y="112" text-anchor="middle" font-size="13" fill="var(--muted)">Original</text>
</svg>`;

/* ===================== Shared components ===================== */
function card(c){
  const p = cpct(c), st = prog(c.id).started;
  return `<article class="card"><div>${divTag(c)}<span class="tag">${esc(c.category)}</span></div>
  <h3>${esc(c.title)}</h3><p>${esc(c.tagline || c.description)}</p>${FULL[c.id] ? '<span class="tag orig">' + (c.format === 'career-primer' ? 'Introductory class' : 'Extended course') + '</span>' + statusBadge(c) : ''}${meter(p)}
  <div class="meta"><span>${nLessons(c)} lessons · ${nQuestions(c)} questions</span><span>${p}%</span></div>
  <a class="btn ${st ? '' : 'quiet'}" href="#course-${c.slug}" aria-label="${isDone(c) ? 'Review course' : st ? 'Continue' : 'View course'}: ${esc(c.title)}">${isDone(c) ? 'Review course' : st ? 'Continue' : 'View course'}</a></article>`;
}
function goalForm(){ return `<form class="row" data-form="goal" style="margin-top:10px"><label class="sr" for="gText">New learning goal</label><input id="gText" name="text" maxlength="140" placeholder="Add a learning goal, such as: finish ESOL lessons by March" style="flex:3 1 220px" required><label class="sr" for="gDue">Target date</label><input id="gDue" name="due" type="date" style="flex:1 1 150px"><button class="btn">Add goal</button></form>`; }
function goalList(limit){
  const g = limit ? S.goals.slice(0, limit) : S.goals;
  if (!g.length) return `<p class="muted">No goals yet. A goal with a date is easier to keep.</p>`;
  return `<ul class="list">${g.map(x => `<li class="goal"><input type="checkbox" aria-label="Mark goal done: ${esc(x.text)}" data-act="goal" data-id="${esc(x.id)}" ${x.done ? 'checked' : ''}>
  <span class="t ${x.done ? 'done' : ''}">${esc(x.text)}${x.due ? `<small class="muted tiny"> · by ${esc(fmtDate(x.due + 'T12:00'))}</small>` : ''}</span>
  <button class="link" data-act="delgoal" data-id="${esc(x.id)}" aria-label="Remove goal ${esc(x.text)}">Remove</button></li>`).join('')}</ul>`;
}

/* ===================== Views ===================== */
const V = {};
V.home = () => {
  const r = recommend(), started = courses.filter(c => prog(c.id).started && !isDone(c)), gr = typeof greetHome === 'function' ? greetHome() : {h:S.name ? `Welcome back, ${esc(S.name)}.` : 'Welcome to your learning headquarters.', sub:''}, hi = gr.h;
  const nextBtn = r ? (r.practice ? `<a class="btn" href="#practice-${r.c.slug}">Start practice</a>` : `<a class="btn" href="#lesson-${r.c.slug}-${r.i}">${prog(r.c.id).started ? 'Continue' : 'Start'}</a>`) : '';
  const goalsDone = S.goals.filter(g => g.done).length;
  const daysSince = S.lastBackup ? (Date.now() - new Date(S.lastBackup)) / 864e5 : Infinity;
  const remind = S.activity.length >= 5 && daysSince > 14, isNew = !S.completedLessons.length && !S.questionAttempts;
  const divs = `<section class="sec"><div class="sech"><div><h2>Three learning divisions</h2><p>One headquarters, three ways to grow.</p></div></div><div class="divs">
    ${['academic','original','finance'].map(d => `<div class="div ${DIVCLS(d)}"><h3>${DIV[d].name}</h3><p>${DIV[d].blurb}</p><a class="btn quiet" href="#${d}">Browse ${courses.filter(c => c.division === d).length} courses</a></div>`).join('')}
  </div></section>`;
  return `${remind ? `<p class="note row" style="justify-content:space-between;margin-bottom:16px"><span><b>Protect your progress.</b> ${S.lastBackup ? 'Your last backup was ' + Math.floor(daysSince) + ' days ago.' : 'You have not made a backup yet.'} Progress is saved only in this browser.</span><a class="btn sm" href="#preferences">Back up now</a></p>` : ''}<section class="hero"><div>
    <h1 tabindex="-1" class="greet">${hi}</h1>${gr.sub}
    <p class="muted">Discover what to learn, follow a clear path, practice with explanations and keep a record of what you build.</p>
    ${S.name ? '' : `<form class="namef" data-form="name"><label class="sr" for="nm">Your first name</label><input id="nm" name="name" maxlength="40" placeholder="What should we call you?" autocomplete="given-name"><button class="btn quiet">Save</button></form>`}
    ${r ? `<div class="next"><b>${esc(r.why)}</b>${esc(r.label)}<div class="row">${nextBtn}<a class="btn ghost" href="#pathway">See my pathway</a></div></div>` : courses.some(c => !isDone(c)) ? `<div class="next"><b>Your next step: choose your goal</b>Tell us what you want to accomplish below, and we'll point you to your first lesson.</div>` : `<div class="next"><b>You've finished every course here.</b>Review your portfolio or retake practice sets to stay sharp.</div>`}
    ${S.activity.length && V.goodbye ? '<p class="byel"><a class="btn ghost sm" href="#goodbye">Done for today</a></p>' : ''}
  </div>${HQ}</section>
  ${aimBox()}${isNew ? divs : ''}
  <div class="stats">${isNew ? '' : `
    <div class="stat"><span>Lessons completed</span><b>${S.completedLessons.length}</b><small>of ${courses.reduce((n, c) => n + nLessons(c), 0)} in ${courses.length} courses</small></div>
    <div class="stat"><span>Estimated study time</span><b>${fmtMin(totalMin())}</b><small>${streak() ? `${streak()}-day streak` : 'Start a streak today'}</small></div>
    <div class="stat"><span>Practice questions</span><b>${S.questionAttempts}</b><small>${S.questionAttempts ? accuracy() + '% correct' : 'None answered yet'}</small></div>
    <div class="stat"><span>Learning goals</span><b>${goalsDone}/${S.goals.length}</b><small>completed</small></div>`}
  </div>
  ${!S.activity.length ? `<section class="band"><h2>Get started in three steps</h2><ol class="steps">
    <li class="${S.name ? 'done' : 'cur'}"><span class="dot">${S.name ? '✓' : 1}</span><span><b>Tell us your name</b><br><span class="tiny muted">Use the box at the top of this page.</span></span><span></span></li>
    <li class="${S.interests.length ? 'done' : S.name ? 'cur' : ''}"><span class="dot">${S.interests.length ? '✓' : 2}</span><span><b>Choose what you want to do</b><br><span class="tiny muted">We'll match courses and a pathway.</span></span><a class="btn sm ${S.interests.length ? 'quiet' : ''}" href="#explore">Choose interests</a></li>
    <li class="${S.path ? 'done' : ''}"><span class="dot">${S.path ? '✓' : 3}</span><span><b>Pick a pathway or a first course</b><br><span class="tiny muted">You can change it any time.</span></span><a class="btn sm quiet" href="#pathway">See pathways</a></li></ol></section>` : ''}
  ${started.length ? `<section class="sec"><div class="sech"><div><h2>Continue learning</h2><p>Pick up where you left off.</p></div><a class="link" href="#learning">My learning</a></div><div class="grid">${started.slice(0, 3).map(card).join('')}</div></section>` : ''}
  <section class="sec"><div class="sech"><div><h2>Recommended for you</h2><p>${S.path || S.interests.length ? 'Based on your pathway and interests.' : 'Tell us your interests on the Explore page for better picks.'}</p></div><a class="link" href="#explore">Full catalog</a></div><div class="grid">${recList(3).map(card).join('') || '<p class="muted">You have started every course.</p>'}</div></section>
  ${isNew ? '' : divs}
  <section class="sec two"><div class="band"><div class="sech"><h2>My goals</h2><a class="link" href="#pathway">All goals</a></div>${goalList(4)}${goalForm()}</div>
  <div class="band"><div class="sech"><h2>My portfolio</h2><a class="link" href="#portfolio">Open</a></div>
    <p>${courses.filter(isDone).length} course records · ${S.projects.length} project${S.projects.length === 1 ? '' : 's'} · ${S.practiceHistory.length} practice set${S.practiceHistory.length === 1 ? '' : 's'}</p>
    <h3 style="margin-top:14px">Recent activity</h3>${S.activity.length ? `<ul class="list small">${S.activity.slice(0, 4).map(a => `<li>${esc(a.message)}<br><span class="muted tiny">${esc(fmtDate(a.date))}</span></li>`).join('')}</ul>` : '<p class="muted">Your activity will appear here.</p>'}
  </div></section>`;
};

const UI = {q:'', div:'all', cat:'all', level:'all', sort:'default'};
function filtered(){
  const q = UI.q.trim().toLowerCase();
  let list = courses.filter(c => (UI.div === 'all' || c.division === UI.div) && (UI.cat === 'all' || c.category === UI.cat) && (UI.level === 'all' || c.level === UI.level)
    && (!q || [c.title, c.description, c.category, c.level, c.tagline, ...c.lessons.map(l => l.title + ' ' + l.objective + ' ' + l.content), ...c.projects.map(p => p.title)].join(' ').toLowerCase().includes(q)));
  if (UI.sort === 'interest') list.sort((a, b) => b.tags.filter(t => S.interests.includes(t)).length - a.tags.filter(t => S.interests.includes(t)).length);
  if (UI.sort === 'progress') list.sort((a, b) => cpct(b) - cpct(a));
  if (UI.sort === 'az') list.sort((a, b) => a.title.localeCompare(b.title));
  return list;
}
function catalogList(){ const l = filtered(); return `<p class="muted small" aria-live="polite">${l.length} of ${courses.length} courses</p>${l.length ? `<div class="grid">${l.map(card).join('')}</div>` : '<div class="empty">No courses match. Try a shorter search or clear a filter.</div>'}`; }
const opt = (v, cur, t) => `<option value="${esc(v)}" ${v === cur ? 'selected' : ''}>${esc(t)}</option>`;
V.explore = () => {
  const cats = [...new Set(courses.map(c => c.category))], levels = [...new Set(courses.map(c => c.level))];
  return `<h1 tabindex="-1">Explore learning</h1><p class="muted">Not sure where to start? Choose what you want to do, and we'll point you to courses and a pathway.</p>
  <div class="band"><h2>What do you want to do?</h2><div class="chips" role="group" aria-label="Your interests">
    ${INTERESTS.map(([k, t]) => `<button class="chip" data-act="interest" data-k="${k}" aria-pressed="${S.interests.includes(k)}">${esc(t)}</button>`).join('')}</div>
    ${S.interests.length ? (() => { const p = PATHS.map(p => ({p, s:p.tags.filter(t => S.interests.includes(t)).length})).sort((a, b) => b.s - a.s)[0]; return p.s ? `<p style="margin-top:14px">Suggested pathway: <b>${esc(p.p.name)}</b>. ${esc(p.p.who)}. <a href="#pathway">See the pathway</a></p>` : ''; })() : ''}
  </div>
  <div class="filters"><div class="q"><label class="sr" for="fq">Search courses</label><input id="fq" type="search" data-ui="q" value="${esc(UI.q)}" placeholder="Search courses, subjects or skills"></div>
    <div><label class="sr" for="fd">Division</label><select id="fd" data-ui="div">${opt('all', UI.div, 'All divisions')}${opt('academic', UI.div, 'Academic & exam prep')}${opt('original', UI.div, 'McLearn originals')}${opt('finance', UI.div, 'Financial literacy')}</select></div>
    <div><label class="sr" for="fc">Category</label><select id="fc" data-ui="cat">${opt('all', UI.cat, 'All categories')}${cats.map(c => opt(c, UI.cat, c)).join('')}</select></div>
    <div><label class="sr" for="fs">Sort</label><select id="fs" data-ui="sort">${opt('default', UI.sort, 'Default order')}${opt('interest', UI.sort, 'Best match for me')}${opt('progress', UI.sort, 'My progress')}${opt('az', UI.sort, 'A to Z')}</select></div></div>
  <div id="clist">${catalogList()}</div>`;
};
function divisionView(d){ const l = courses.filter(c => c.division === d);
  return `<h1 tabindex="-1">${DIV[d].name}</h1><p class="muted reading">${DIV[d].blurb}</p>
  ${d === 'academic' ? `<p class="note">Exam programs here are independent study materials. They are not affiliated with or endorsed by ETS, Pearson, ACT or College Board, and practice results are not official scores. Always confirm current test requirements with the official organization.</p>` : ''}
  <div class="grid" style="margin-top:18px">${l.map(card).join('')}</div>`; }
V.academic = () => divisionView('academic');
V.original = () => divisionView('original');
V.finance = () => divisionView('finance');

V.course = c => {
  const p = prog(c.id), n = nextLesson(c), miss = missedIn(c).length, best = bestScore(c.id);
  const acad = c.division === 'academic';
  return `<p><a href="#${c.division}" class="small">${esc(DIV[c.division].name)}</a></p>
  <div class="band chead"><div>${divTag(c)}<span class="tag">${esc(c.category)}</span>${acad ? '<span class="tag warn">Study prep · not an official exam product</span>' : ''}
    <h1 tabindex="-1">${esc(c.title)}</h1><p>${esc(c.description)}</p>
    <h3>You will be able to</h3><ul>${c.objectives.map(o => `<li>${esc(o)}</li>`).join('')}</ul>
    <div class="row" style="margin-top:14px">${n === null ? `<a class="btn" href="#practice-${c.slug}">Practice this course</a>` : `<a class="btn" href="#lesson-${c.slug}-${n}">${p.started ? 'Continue with lesson ' + (n + 1) : 'Start lesson 1'}</a>`}
    <button class="btn quiet" data-act="startSet" data-k="${c.slug}">Practice all ${c.questions.length}</button><button class="btn quiet" data-act="startSet" data-k="${c.slug}" data-n="${Math.min(5,c.questions.length)}">Quick ${Math.min(5,c.questions.length)}</button>${miss ? `<button class="btn ghost" data-act="practiceMissed" data-c="${c.slug}">Retry ${miss} missed</button>` : ''}</div></div>
    <dl class="facts"><div><dt>Progress</dt><dd>${cpct(c)}%${meter(cpct(c))}</dd></div>
      <div><dt>Lessons</dt><dd>${p.completed.length} of ${nLessons(c)}</dd></div>
      <div><dt>Reading time</dt><dd>about ${c.readMin} min</dd></div>
      <div><dt>Practice questions</dt><dd>${c.questions.length}</dd></div>
      <div><dt>Best practice score</dt><dd>${best === null ? 'Not yet' : best + '%'}</dd></div>
      <div><dt>Level</dt><dd>${esc(c.level)}</dd></div>
      <div><dt>Recorded source date</dt><dd>${esc(fmtDate(c.reviewed + 'T12:00'))}</dd></div></dl></div>
  <div class="capgrid">
    <button class="cap" data-act="jump" data-id="lessons"><b>Teach me</b><span>${nLessons(c)} guided lessons</span></button>
    <button class="cap" data-act="jump" data-id="examples"><b>Show me</b><span>${c.full ? 'A worked example in every lesson' : c.examples.length ? c.examples.length + ' worked examples' : 'Coming in the next content update'}</span></button>
    <a class="cap" href="#practice-${c.slug}"><b>Let me practice</b><span>${c.questions.length} questions with explanations</span></a>
    <button class="cap" data-act="jump" data-id="projects"><b>Apply it</b><span>${c.projects.length} applied task${c.projects.length === 1 ? '' : 's'}</span></button></div>
  <section class="sec band" id="lessons"><h2>${c.units ? 'Course outline' : 'Lessons'}</h2>${c.units ? (() => { let n = -1; return c.units.map((u, ui) => { const idx = u.lessons.map(() => ++n), ud = idx.filter(i => done(c, i)).length;
    const nx = nextLesson(c); return `<details ${nx !== null && idx.includes(nx) ? 'open' : ''}><summary>Unit ${ui + 1}: ${esc(u.title)} <span class="muted small">· ${ud}/${idx.length} lessons</span>${typeof masteryChip === 'function' ? masteryChip(c, ui) : ''}</summary>
    <p class="muted small" style="margin:10px 0">${esc(u.summary || '')}</p><ol class="lessons">${u.lessons.map((l, k) => { const i = idx[k]; return `<li class="${done(c, i) ? 'done' : ''}"><span class="n" aria-hidden="true">${done(c, i) ? '✓' : i + 1}</span>
      <div><a href="#lesson-${c.slug}-${i}">${esc(l.title)}</a><small>${esc(l.objective)}</small></div><span class="tiny muted">${ltBlocked(c, i) >= 0 ? tx('Locked', 'Bloqueada') : l.min + ' min'}</span></li>`; }).join('')}</ol>${typeof unitMasteryHTML === 'function' ? unitMasteryHTML(c, ui) : ''}${typeof aidsHTML === 'function' ? aidsHTML(c, u, ui, false) : ''}</details>`; }).join(''); })()
    : `<ol class="lessons">${c.lessons.map((l, i) => `<li class="${done(c, i) ? 'done' : ''}"><span class="n" aria-hidden="true">${done(c, i) ? '✓' : i + 1}</span>
    <div><a href="#lesson-${c.slug}-${i}">${esc(l.title)}</a><small>${esc(l.objective)}</small></div><span class="tiny muted">${done(c, i) ? 'Completed' : 'Not started'}</span></li>`).join('')}</ol>`}</section>
  ${typeof bhCourse === 'function' ? bhCourse(c) : ''}
  ${EXAMS[c.id] ? readinessView(c) + writtenView(c) + planView(c) : c.finalTest ? `<section class="sec band"><h2>Final practice test</h2><p>${esc(c.finalTest.note)}</p><button class="btn" data-act="startSet" data-k="${c.slug}" data-n="${c.finalTest.count}">Start the ${c.finalTest.count}-question practice test</button></section>` : ''}
  ${c.full ? `<section class="sec" id="examples"><h2>Show me</h2><div class="empty">Every lesson in this course contains a worked example, shown after the explanation. Open any lesson above.</div></section>`
    : c.examples.length ? `<section class="sec" id="examples"><h2>Show me: worked examples</h2>${c.examples.map(e => `<details><summary>${esc(e.title)}</summary><p style="margin-top:10px">${esc(e.text)}</p></details>`).join('')}</section>`
    : `<section class="sec" id="examples"><h2>Show me</h2><div class="empty">Worked examples for this course are planned for the Phase 2 content update.</div></section>`}
  <section class="sec" id="projects"><h2>Apply it: projects</h2><p class="muted">Your work saves on this device and appears in your portfolio.</p>
    ${c.full ? (() => { const mine = S.projects.filter(p => p.course === c.id);
      return `<div class="empty">Each of the ${nLessons(c)} lessons ends with an applied task. Open a lesson and write your work there.</div>
      ${mine.length ? `<h3 style="margin-top:16px">My saved work (${mine.length})</h3><ul class="list">${mine.map(p => `<li><b>${esc(p.title)}</b> <span class="muted tiny">· ${esc(fmtDate(p.date))}</span><br><a class="small" href="#portfolio">Open in my portfolio</a></li>`).join('')}</ul>` : ''}`; })()
    : c.projects.map((pr, i) => { const ex = S.projects.find(x => x.course === c.id && x.title === pr.title); return `<details ${ex ? '' : ''}><summary>${esc(pr.title)}${ex ? ' · saved' : ''}</summary>
    <p style="margin-top:10px">${esc(pr.prompt)}</p><label for="pj${i}">My work</label><textarea id="pj${i}" maxlength="5000">${esc(ex ? ex.text : '')}</textarea>
    <div class="row" style="margin-top:8px"><button class="btn sm" data-act="saveProject" data-c="${c.id}" data-i="${i}">Save to portfolio</button></div></details>`; }).join('')}</section>
  ${c.syllabus ? syllabusView(c) : ''}
  <section class="sec band"><h2>About this course</h2>
    <h3>What completion means</h3><p>${acad ? `Completing this program means you recorded every lesson as finished on this device. It is a personal study record. It is not an official score, license, certification, endorsement or academic credit, and McLearn Media is not affiliated with ${esc(c.publisher || 'the test publisher')}.` : 'Completing this course means you recorded every lesson as finished and can show your applied projects in your portfolio. It is a personal learning record from McLearn Media, not a certification, license or academic credit.'}</p>
    ${c.crosswalk ? crosswalkView(c) : c.blueprint ? `<h3>How this course maps to the test</h3><p class="muted small">${esc(c.outline || '')}</p><table class="stack"><thead><tr><th>Official content category</th><th class="num">Share of the test</th><th>Units here</th></tr></thead><tbody>
    ${c.blueprint.map(b => `<tr><td>${esc(b.category)}</td><td class="num" data-l="Share of the test">${esc(b.share)}</td><td data-l="Units here">${esc(b.units)}</td></tr>`).join('')}</tbody></table>` : ''}
    <h3>Content status</h3><p>${esc(c.reviewStatus)}</p><p class="small"><b>Recorded source snapshot (not independent review):</b> ${esc(fmtDate(c.reviewed + 'T12:00'))}.</p>
    <h3>Sources and official information</h3>${c.refs.length ? `<ul>${c.refs.map(([t, u]) => `<li><a href="${esc(u)}" target="_blank" rel="noopener">${esc(t)}</a></li>`).join('')}</ul>` : '<p class="muted">Sources will be added during content review.</p>'}
  </section>`;
};

/* Syllabus for original courses: outcomes, a week-by-week schedule built from the units, how work is weighted,
   the capstone project and its rubric (data in src<tag>/syllabus.py). */
function syllabusView(c){
  const Y = c.syllabus; let n = -1;
  const weeks = c.units.map((u, k) => { const idx = u.lessons.map(() => ++n), min = idx.reduce((a, i) => a + (c.lessons[i].min || 0), 0);
    return `<tr><td>Week ${k + 1}</td><td data-l="Unit"><b>${esc(u.title)}</b><br><span class="tiny">${idx.map(i => `<a href="#lesson-${c.slug}-${i}">${esc(c.lessons[i].title)}</a>`).join('; ')}</span></td><td class="num" data-l="Study time">about ${fmtMin(min)}</td></tr>`; });
  weeks.push(`<tr><td>Week ${c.units.length + 1}</td><td data-l="Unit"><b>Capstone and final test</b><br><span class="tiny">Finish the capstone project, score it with the rubric, then take the ${c.finalTest ? c.finalTest.count : 30}-question final practice test.</span></td><td class="num" data-l="Study time">3 to 5 hours</td></tr>`);
  return `<section class="sec band" id="syllabus"><h2>Syllabus and grading rubric</h2>
    <h3>What you will be able to do</h3><ul class="list">${(c.objectives || []).map(o => `<li>${esc(o)}</li>`).join('')}</ul>
    <h3>Schedule</h3><p class="muted small">One unit a week at about 3 to 5 hours a week. Go faster or slower as you like; your progress saves on this device.</p>
    <table class="stack"><thead><tr><th>When</th><th>Unit and lessons</th><th class="num">Study time</th></tr></thead><tbody>${weeks.join('')}</tbody></table>
    <h3>How your work is weighted</h3><table class="stack"><thead><tr><th>Part</th><th class="num">Weight</th><th>What it involves</th></tr></thead><tbody>${Y.assessment.map(([a, w, d]) => `<tr><td>${esc(a)}</td><td class="num" data-l="Weight">${esc(w)}</td><td data-l="What it involves">${esc(d)}</td></tr>`).join('')}</tbody></table>
    <h3>Capstone project</h3><p>${esc(Y.capstone)}</p>
    <h3>Capstone rubric</h3><div class="tablewrap"><table class="stack"><thead><tr><th>Criterion</th>${Y.levels.map(l => `<th>${esc(l)}</th>`).join('')}</tr></thead><tbody>${Y.rubric.map(([k, ds]) => `<tr><td><b>${esc(k)}</b></td>${ds.map((d, j) => `<td data-l="${esc(Y.levels[j])}">${esc(d)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>
    <p class="tiny muted">${esc(Y.note)} Score each criterion from 1 to 4; ${Y.rubric.length * 3} of ${Y.rubric.length * 4} points or more meets the course standard.</p></section>`;
}

/* Official outline crosswalk: each official category with its share of the real test, the practice questions here
   that are tagged to it, and each official topic with links to the lessons that teach it (built by merge.py). */
function crosswalkView(c){
  const X = c.crosswalk, n = c.questions.length, rows = X.rows.filter(r => !r.group), groups = [...new Set(X.rows.filter(r => r.group).map(r => r.group))];
  const lk = t => t.lessons.map(i => c.lessons[i] ? `<a href="#lesson-${c.slug}-${i}">${esc(c.lessons[i].title)}</a>` : '').filter(Boolean).join('; ');
  return `<h3 id="crosswalk">Official outline crosswalk</h3><p class="small"><b>Checked against:</b> ${esc(X.source)}.</p><p class="muted small">${esc(X.note)} McLearn Media is not affiliated with the test maker.</p>
    <div class="tablewrap"><table class="stack"><thead><tr><th>Official category</th><th class="num">Share of the real test</th><th class="num">Practice questions here</th><th>Official topics and the lessons that teach them</th></tr></thead><tbody>
    ${rows.map(r => `<tr><td><b>${esc(r.cat)}</b>${r.status ? `<br><span class="tiny muted">${esc(r.status)}</span>` : ''}</td><td class="num" data-l="Share of the real test">${esc(r.weight)}</td><td class="num" data-l="Practice questions here">${r.bank.length ? `${r.bankCount} (${pct(r.bankCount, n)}%)` : 'Written practice'}</td>
      <td data-l="Topics and lessons"><ul class="list tight">${r.topics.map(t => `<li>${esc(t.t)}<br><span class="tiny">${lk(t) || '<span class="muted">No lesson yet</span>'}${t.q ? ` <span class="muted">· ${t.q} related questions</span>` : ''}</span></li>`).join('')}</ul></td></tr>`).join('')}</tbody></table></div>
    ${groups.map(g => `<h4>Also aligned to: ${esc(g)}</h4><table class="stack"><thead><tr><th>Standard</th><th>Lessons that address it</th></tr></thead><tbody>${X.rows.filter(r => r.group === g).map(r => `<tr><td>${esc(r.cat)}</td><td data-l="Lessons">${r.topics.map(lk).join('; ')}</td></tr>`).join('')}</tbody></table>`).join('')}
    <p class="tiny muted">"Related questions" counts practice items whose text mentions the topic's key terms, so one question can count toward more than one topic.</p>`;
}

/* Lessons with a plain-words version open with it. The learner's choice of wording (S.fullWords) is kept for every lesson. */
/* Full-length courses with a plain-words version of some lessons: steps/<id>.plain.json. If it cannot load, the original text shows. */
const PLAIN_FULL = ['praxis_plt'];
const withPlain = (c, d) => !PLAIN_FULL.includes(c.id) || d.lang === 'es' ? d : fetch('steps/' + c.id + '.plain.json').then(r => r.ok ? r.json() : null).then(o => { if (o) d.units.forEach(u => u.lessons.forEach(l => { if (o.lessons[l.title]) l.plain = o.lessons[l.title]; })); return d; }, () => d);
const mainText = l => l.plain && !S.fullWords ? l.plain : l.content;
const wordBar = l => !l.plain ? '' : `<div class="pw-bar noprint" role="group" aria-label="${tx('Choose the wording', 'Elige el texto')}">${[[0, tx('Plain words', 'Palabras sencillas')], [1, tx('Original wording', 'Texto original')]].map(([k, t]) => `<button type="button" data-act="wording" data-k="${k}" aria-pressed="${!!S.fullWords === !!k}">${t}</button>`).join('')}</div>`;
V.lesson = (c, i) => {
  const l = c.lessons[i], d = done(c, i), key = c.id + ':' + i;
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a>${l.unit ? ' · ' + esc(l.unit) : ''} · Lesson ${i + 1} of ${c.lessons.length} · about ${l.min} min</p>
  ${meter(pct(i, c.lessons.length))}
  <article class="band reading"><h1 tabindex="-1">${esc(l.title)}</h1>
    ${l.legal ? `<div class="legal-note" role="note"><b>Legal accuracy notice:</b> ${esc(l.legal)}</div>` : ''}
    ${typeof masteryBanner === 'function' ? masteryBanner(c, i) : ''}
    ${typeof goalsHTML === 'function' ? goalsHTML(c, l) : `<div class="objective"><b>${l.lang === 'es' ? 'Objetivo de aprendizaje:' : 'Learning objective:'}</b> ${esc(l.objective)}</div>`}
    ${typeof teachTalk === 'function' ? teachTalk(c, l) : ''}
    <h2 class="sr">Teach me</h2>${wordBar(l)}<div class="teachme">${paras(mainText(l))}</div>
    ${l.example ? `<section class="ok rd-aloud" style="margin:22px 0"><h2 style="margin-top:0">Show me</h2>${paras(l.example)}</section>` : ''}
    ${typeof teachExample2 === 'function' ? teachExample2(l) : ''}
    ${typeof bhLesson === 'function' ? bhLesson(c, i) : ''}
    ${l.catalog && l.catalog.length ? l.catalog.map(cs => `<section class="band mclearn-case" style="margin:22px 0;box-shadow:none;border-left:4px solid var(--brand)"><p class="tiny muted" style="margin:0;letter-spacing:.08em;text-transform:uppercase;font-weight:700">${l.lang === 'es' ? 'Del catálogo McLearn' : 'From the McLearn catalog'}${cs.kind ? ' · ' + esc(cs.kind) : ''}</p><h2 style="margin-top:4px">${esc(cs.work)}</h2>${paras(cs.text)}<p><b>${l.lang === 'es' ? 'Pruébalo:' : 'Try it:'}</b> ${esc(cs.try)}</p>${cs.link ? `<p class="small"><a href="${esc(cs.link)}" target="_blank" rel="noopener">${esc(cs.label || 'Listen to MP on the McLearn songs page')}<span class="sr"> (opens in a new tab)</span></a></p>` : ''}<p class="tiny muted" style="margin-bottom:0">${l.lang === 'es' ? 'Obra original de McLearn Media, usada como ejemplo de enseñanza.' : "McLearn Media's own work, used as a teaching example."}</p></section>`).join('') : ''}
    ${l.deeper ? `<section class="rd-aloud" style="margin:22px 0"><h2>Go deeper</h2>${paras(l.deeper)}</section>` : ''}
    ${l.terms && l.terms.length ? `<section class="rd-aloud" style="margin:22px 0"><h2>Key terms</h2><ul class="list">${l.terms.map(t => `<li><b>${esc(t.t)}</b> — ${esc(t.d)}</li>`).join('')}</ul></section>` : ''}
    ${l.practice && l.practice.length ? `<section style="margin:22px 0"><h2>Practice exercises</h2><p class="muted small">Work each one on paper or in your notes below, then open the model answer to check your thinking.</p>
      ${l.practice.map((p, k) => `<div class="band" style="box-shadow:none;margin-bottom:10px"><p style="font-weight:600">${l.lang === 'es' ? 'Ejercicio' : 'Exercise'} ${k + 1}</p>${paras(p.task)}<details><summary>Show the model answer</summary><div style="margin-top:8px">${paras(p.answer)}</div></details></div>`).join('')}</section>` : ''}
    ${l.quiz && l.quiz.length ? `<section style="margin:22px 0" id="qc"><h2>Quick check</h2><p class="muted small">Answer to see the explanation. These count toward your practice total.</p>
      ${l.quiz.map((q, k) => { const picked = LQ[key + ':' + k]; return `<div class="band" style="box-shadow:none;margin-bottom:10px"><p style="font-weight:600">${k + 1}. ${esc(q.q)}</p><div class="opts">
      ${q.choices.map((ch, n) => { const cls = picked === undefined ? '' : (n === q.answer ? 'right' : n === picked ? 'wrong' : ''); return `<button class="opt ${cls}" data-act="lessonAnswer" data-key="${esc(key + ':' + k)}" data-n="${n}" data-c="${c.id}" data-i="${i}" data-k="${k}" ${picked === undefined ? '' : 'disabled'}><span class="k">${'ABCDE'[n]}</span><span>${esc(ch)}</span></button>`; }).join('')}</div>
      ${picked === undefined ? '' : `<div class="fb ${picked === q.answer ? 'good' : 'bad'}" role="status" tabindex="-1"><b>${picked === q.answer ? 'Correct.' : 'Not quite.'}</b> ${picked === q.answer ? '' : 'The answer is ' + esc(q.choices[q.answer]) + '.'}<p style="margin:8px 0 0">${esc(q.explanation)}</p>${solveHTML(q, picked)}</div>`}</div>`; }).join('')}</section>` : ''}
    ${typeof teachThink === 'function' ? teachThink(c, i) : ''}
    ${l.apply ? `<section style="margin:22px 0"><h2>Apply it</h2><p>${esc(l.apply)}</p><label class="sr" for="ap">My work for this task</label><textarea id="ap" data-note="apply:${esc(key)}" maxlength="5000" placeholder="Write your work here. It saves on this device.">${esc(S.lessonNotes['apply:' + key] || '')}</textarea>
      ${typeof teachApply === 'function' ? teachApply(c, i) : ''}
      <div class="row" style="margin-top:8px"><button class="btn sm quiet" data-act="saveApply" data-c="${c.id}" data-i="${i}">Save to my portfolio</button></div></section>` : ''}
    ${typeof lessonTestHTML === 'function' ? lessonTestHTML(c, i) : ''}
    ${typeof lessonAidsHTML === 'function' ? lessonAidsHTML(c, i) : ''}
    ${typeof lessonClearHTML === 'function' ? lessonClearHTML(c, i) : ''}
    ${l.sources && l.sources.length ? `<section style="margin:22px 0"><h2>Sources and further reading</h2><ul class="list small">${l.sources.map(s => `<li><a href="${esc(s[1])}" target="_blank" rel="noopener">${esc(s[0])}</a></li>`).join('')}</ul></section>` : ''}
    <div class="row" style="margin-top:18px"><button class="btn ${d ? 'quiet' : ''}" data-act="toggleLesson" data-c="${c.id}" data-i="${i}" aria-pressed="${d}" ${d || ltMayMark(c, i) ? '' : 'disabled title="Pass Test your knowledge first"'}>${d ? '✓ Completed (undo)' : ltMayMark(c, i) ? 'Mark lesson complete' : 'Pass the test to complete this lesson'}</button>
    ${l.quiz && l.quiz.length ? '' : `<button class="btn ghost" data-act="startSet" data-k="${c.slug}" data-n="3">Quick check: 3 questions</button>`}</div>
    <p class="tiny muted" style="margin-top:8px">You record your own progress. This does not verify attendance or mastery.${l.quiz && l.quiz.length ? '' : ' The quick check draws from this course\'s question bank.'}</p></article>
  <section class="band reading"><h2>My notes</h2><label class="sr" for="ln">Notes for this lesson</label><textarea id="ln" data-note="${esc(key)}" maxlength="5000" placeholder="Write what you want to remember. Notes save automatically on this device.">${esc(S.lessonNotes[key] || '')}</textarea></section>
  <nav class="lessonnav" aria-label="Lesson navigation">${i > 0 ? `<a class="btn quiet" href="#lesson-${c.slug}-${i - 1}">Previous lesson</a>` : `<a class="btn quiet" href="#course-${c.slug}">Course overview</a>`}
  ${i + 1 < c.lessons.length ? `<a class="btn" href="#lesson-${c.slug}-${i + 1}">Next lesson</a>` : `<a class="btn" href="#practice-${c.slug}">Practice this course</a>`}</nav>`;
};

/* Practice */
let P = null;
const LQ = {};
function newSession(key, items, n){
  let list = items;
  if (!list) {
    if (key === 'mixed') { const all = c => c.questions.map((q, i) => ({c:c.id, qi:i})), mine = shuffle(courses.filter(c => prog(c.id).started).flatMap(all)), rest = shuffle(courses.filter(c => !prog(c.id).started).flatMap(all)); list = [...mine, ...rest].slice(0, n || 10); }
    else { const c = bySlug(key); list = shuffle(c.questions.map((q, i) => ({c:c.id, qi:i}))); }
  }
  if (n) list = list.slice(0, n);
  return {key, list:list.map(x => ({...x, order:choiceOrder(byId(x.c).questions[x.qi])})), i:0, score:0, picked:null, missed:[], done:false};
}
V.practiceHome = () => `<h1 tabindex="-1">Practice lab</h1><p class="muted reading">Answer questions, get an explanation for every answer, and retry the ones you miss. Answer order is shuffled each time. Results are informal practice, not official exam scores.</p>
  <div class="band row" style="justify-content:space-between"><div><h2 style="margin:0">Mixed review</h2><p class="muted" style="margin:4px 0 0">Questions mixed from the courses you've started (or all courses if you haven't started one).</p></div><div class="row"><button class="btn" data-act="startSet" data-k="mixed" data-n="10">10 questions</button><button class="btn quiet" data-act="startSet" data-k="mixed" data-n="20">20 questions</button></div></div>
  <table class="stack"><thead><tr><th>Course</th><th class="num">Questions</th><th class="num">Best</th><th class="num">To retry</th><th></th></tr></thead><tbody>
  ${courses.map(c => { const b = bestScore(c.id), m = missedIn(c).length; return `<tr><td>${esc(c.title)}</td><td class="num" data-l="Questions">${nQuestions(c)}</td><td class="num" data-l="Best">${b === null ? '–' : b + '%'}</td><td class="num" data-l="To retry">${m || '–'}</td>
  <td class="num" data-l=""><a class="btn sm" href="#practice-${c.slug}">Practice</a>${m ? ` <button class="btn sm ghost" data-act="practiceMissed" data-c="${c.slug}">Retry missed</button>` : ''}</td></tr>`; }).join('')}</tbody></table>`;
V.practice = key => {
  if (P && P.exam && P.key === key) return P.done ? V.examResult() : V.exam();
  if (S.examLive && S.examLive.key === key) { P = S.examLive; return V.exam(); }
  if (!P || P.key !== key || P.exam) P = newSession(key);
  const title = key === 'mixed' ? 'Mixed review' : bySlug(key).title, back = key === 'mixed' ? '#practice' : '#course-' + key;
  if (P.view != null && P.list[P.view] && typeof qbPracticeView === 'function') return qbPracticeView(key, title, back);
  if (P.done) {
    const p = pct(P.score, P.list.length);
    return `<p class="small"><a href="${back}">${key === 'mixed' ? 'Practice lab' : esc(title)}</a></p><div class="band qbox"><h1 tabindex="-1">Practice set complete</h1><p class="muted">${esc(title)}</p>
    <div class="score">${P.score}/${P.list.length}</div><p>${p}% correct. ${p >= 80 ? 'Strong work. Try a new course or a mixed review next.' : p >= 50 ? 'Good progress. Review the missed questions below, then retry them.' : 'Revisit the lessons, then retry the questions you missed.'}</p>
    <p class="tiny muted">Informal practice result. Not an official exam score or a measure of professional qualification.</p>
    <div class="row">${P.missed.length ? `<button class="btn" data-act="retrySet">Retry ${P.missed.length} missed</button>` : ''}<button class="btn quiet" data-act="restartSet">Start a new set</button><a class="btn ghost" href="${back}">Done</a></div>${typeof qbResults === 'function' ? qbResults('practice', P, x => byId(x.c).questions[x.qi]) : ''}</div>
    ${P.missed.length ? `<section class="sec qbox"><h2>Review what you missed</h2>${P.missed.map(m => { const q = byId(m.c).questions[m.qi]; return `<details><summary>${esc(q.q)}</summary><p style="margin-top:10px"><b>Answer:</b> ${esc(q.choices[q.answer])}</p><p>${esc(q.explanation)}</p>${solveHTML(q)}</details>`; }).join('')}</section>` : ''}`;
  }
  const it = P.list[P.i], c = byId(it.c), q = c.questions[it.qi], ans = P.picked !== null;
  return `<p class="small"><a href="${back}">${key === 'mixed' ? 'Practice lab' : esc(title)}</a></p><div class="band qbox">
    <div class="row" style="justify-content:space-between"><span class="muted small">Question ${P.i + 1} of ${P.list.length}${key === 'mixed' ? ' · ' + esc(c.title) : ''}</span><span class="muted small">${P.score} correct so far</span></div>
    ${meter(pct(P.i, P.list.length))}
    <p class="tiny muted kbd" style="margin:8px 0 0">Tip: on a keyboard, press A, B, C or D to answer.</p>
    ${psg(c, q)}<h1 class="qtext" tabindex="-1">${esc(q.q)}</h1>
    ${q.spr ? sprBox('practice', ans ? P.typed : '', ans) : `<div class="opts" role="group" aria-label="Answer choices">${it.order.map((k, n) => { const cls = ans ? (k === q.answer ? 'right' : k === P.picked ? 'wrong' : '') : ''; return `<button class="opt ${cls}" data-act="answer" data-k="${k}" ${ans ? 'disabled' : ''}><span class="k">${'ABCDE'[n]}</span><span>${esc(q.choices[k])}</span></button>`; }).join('')}</div>`}
    ${!ans && typeof hintHTML === 'function' ? hintHTML(q, it) : ''}
    ${ans ? `<div class="fb ${P.picked === q.answer ? 'good' : 'bad'}" role="status"><b>${P.picked === q.answer ? 'Correct.' : 'Not quite.'}</b>${it.hint ? ` <span class="muted small">(${it.hint === 1 ? 'with 1 hint' : 'with ' + it.hint + ' hints'})</span>` : ''} ${P.picked === q.answer ? '' : 'The answer is ' + esc(q.choices[q.answer]) + '.'}<p style="margin:8px 0 12px">${esc(q.explanation)}</p>${solveHTML(q, P.picked, {order:it.order, c})}
    <button class="btn" data-act="nextQ" id="nextq" data-qb="next">${P.i + 1 === P.list.length ? 'See results' : 'Next question'}</button></div>` : ''}
    ${typeof qbBar === 'function' ? qbBar('practice') + qbMap('practice') : ''}</div>`;
};

/*EXAM*/
V.learning = () => {
  const days = [...Array(7)].map((_, k) => { const d = new Date(); d.setDate(d.getDate() - (6 - k)); return d; });
  const counts = days.map(d => S.activity.filter(a => localDay(a.date) === localDay(d)).length), mx = Math.max(1, ...counts);
  const started = courses.filter(c => prog(c.id).started);
  return `<h1 tabindex="-1">My learning</h1><p class="muted">Your progress, practice and study time, saved on this device.</p>
  <div class="stats"><div class="stat"><span>Courses started</span><b>${started.length}</b><small>${courses.filter(isDone).length} completed</small></div>
  <div class="stat"><span>Lessons completed</span><b>${S.completedLessons.length}</b><small>credited at reading time</small></div>
  <div class="stat"><span>Practice accuracy</span><b>${S.questionAttempts ? accuracy() + '%' : '–'}</b><small>${S.questionAttempts} answered</small></div>
  <div class="stat"><span>Study time</span><b>${fmtMin(totalMin())}</b><small>${fmtMin(autoMin())} tracked + ${fmtMin(S.estimatedMinutes)} logged</small></div></div>
  <section class="sec two"><div class="band"><h2>This week</h2><p class="muted small">Learning actions per day</p><div class="bars">${days.map((d, k) => `<div><b>${counts[k] || ''}</b><i style="height:${Math.round(counts[k] / mx * 100)}%"></i>${esc(d.toLocaleDateString(undefined, {weekday:'short'}))}</div>`).join('')}</div></div>
  <div class="band"><h2>Log study time</h2><p class="muted small">Add time you spent studying away from the app, such as reading or practice tests.</p><div class="row">${[15, 30, 60].map(m => `<button class="btn quiet sm" data-act="addTime" data-m="${m}">+${m} min</button>`).join('')}</div>
  <form class="row" data-form="time" style="margin-top:10px"><label class="sr" for="tm">Minutes</label><input id="tm" name="m" type="number" min="1" max="600" placeholder="Minutes" style="flex:1 1 120px"><button class="btn sm">Add</button></form></div></section>
  <section class="sec band"><h2>Course progress</h2>${started.length ? `<table class="stack"><thead><tr><th>Course</th><th class="num">Lessons</th><th class="num">Best practice</th><th class="num">Started</th></tr></thead><tbody>
  ${started.map(c => `<tr><td><a href="#course-${c.slug}">${esc(c.title)}</a></td><td class="num" data-l="Lessons">${prog(c.id).completed.length}/${nLessons(c)}</td><td class="num" data-l="Best practice">${bestScore(c.id) === null ? '–' : bestScore(c.id) + '%'}</td><td class="num" data-l="Started">${prog(c.id).startedAt ? esc(fmtDate(prog(c.id).startedAt)) : '–'}</td></tr>`).join('')}</tbody></table>` : '<div class="empty">You have not started a course yet. <a href="#explore">Explore courses</a></div>'}</section>
  <section class="sec band"><h2>My notes</h2>${(() => { const ns = Object.entries(S.lessonNotes).filter(([k, v]) => v && v.trim()); return ns.length ? `<ul class="list">${ns.map(([k, v]) => { const [cid, i] = k.split(':'), c = byId(cid); if (!c || !c.lessons[+i]) return ''; return `<li><a href="#lesson-${c.slug}-${i}">${esc(c.title)} · ${esc(c.lessons[+i].title)}</a><p class="small muted" style="margin:4px 0 0;white-space:pre-line">${esc(v.length > 280 ? v.slice(0, 280) + '…' : v)}</p></li>`; }).join('')}</ul>` : '<p class="muted">Notes you write in lessons collect here.</p>'; })()}</section>
  <section class="sec two"><div class="band"><h2>Practice history</h2>${S.practiceHistory.length ? `<ul class="list">${S.practiceHistory.slice(0, 10).map(h => `<li><b>${esc(h.course === 'mixed' ? 'Mixed review' : (byId(h.course) || {title:'Course'}).title)}</b>: ${h.score}/${h.total} (${pct(h.score, h.total)}%)<br><span class="muted tiny">${esc(fmtDate(h.date))}</span></li>`).join('')}</ul>` : '<p class="muted">No practice sets yet.</p>'}</div>
  <div class="band"><h2>Activity</h2>${S.activity.length ? `<ul class="list small">${S.activity.slice(0, 12).map(a => `<li>${esc(a.message)}<br><span class="muted tiny">${esc(new Date(a.date).toLocaleString())}</span></li>`).join('')}</ul>` : '<p class="muted">No activity yet.</p>'}</div></section>`;
};

V.pathway = () => {
  const rp = S.regionalPlan, sel = courses.filter(c => rp.bundledCourses.includes(c.id));
  const cur = PATHS.find(p => p.id === S.path);
  return `<h1 tabindex="-1">My pathway</h1><p class="muted reading">Choose a guided pathway, set goals, and plan the official steps toward your target. Pathways are planning tools; they do not decide admission, eligibility, licensure or certification.</p>
  ${cur ? (() => { const firstOpen = cur.steps.findIndex(id => !isDone(byId(id))); return `<section class="band"><div class="sech"><div><h2>${esc(cur.name)}</h2><p>${esc(cur.who)}</p></div><button class="link" data-act="setPath" data-id="">Leave pathway</button></div>
    ${meter(pct(cur.steps.filter(id => isDone(byId(id))).length, cur.steps.length))}
    <ol class="steps">${cur.steps.map((id, k) => { const c = byId(id), d = isDone(c); return `<li class="${d ? 'done' : k === firstOpen ? 'cur' : ''}"><span class="dot">${d ? '✓' : k + 1}</span><span><b>${esc(c.title)}</b><br><span class="tiny muted">${cpct(c)}% complete</span></span><a class="btn sm ${k === firstOpen ? '' : 'quiet'}" href="#course-${c.slug}">${d ? 'Review' : k === firstOpen ? 'Next step' : 'Open'}</a></li>`; }).join('')}</ol></section>`; })() : ''}
  <section class="sec"><h2>${cur ? 'Switch pathway' : 'Choose a pathway'}</h2><div class="grid">${PATHS.map(p => `<article class="card pathcard${p.id === S.path ? ' cur' : ''}"><h3>${esc(p.name)}</h3><p>${esc(p.who)}</p>
    <p class="tiny">${p.steps.map(id => esc(byId(id).title)).join(' → ')}</p><button class="btn ${p.id === S.path ? 'quiet' : ''}" data-act="setPath" data-id="${p.id}" ${p.id === S.path ? 'disabled' : ''}>${p.id === S.path ? 'Current pathway' : 'Follow this pathway'}</button></article>`).join('')}</div></section>
  <section class="sec band"><h2>Learning goals</h2>${goalList()}${goalForm()}</section>
  <section class="sec band"><h2>Credential and admissions planner</h2><p class="muted">Record your own target and bundle the courses that help you prepare. McLearn Media does not look up official requirements for you: rules differ by state, country and institution, so confirm everything with the official authority.</p>
    <form data-form="plan" class="form"><div><label for="rt">Planning for</label><select id="rt" name="regionType">${opt('us_state', rp.regionType, 'U.S. state or territory license')}${opt('international', rp.regionType, 'Country or ministry requirement')}${opt('admissions', rp.regionType, 'College or university admission')}${opt('professional', rp.regionType, 'Career skill growth')}</select></div>
    <div><label for="jn">State, country or institution</label><input id="jn" name="jurisdictionName" maxlength="80" value="${esc(rp.jurisdictionName)}" placeholder="For example, Mississippi"></div>
    <div><label for="tc">Target credential or goal</label><input id="tc" name="targetCredential" maxlength="80" value="${esc(rp.targetCredential)}" placeholder="For example, gifted endorsement"></div>
    <div><label for="lb">Official target score (from the authority)</label><input id="lb" name="localBenchmark" maxlength="40" value="${esc(rp.localBenchmark)}" placeholder="Optional"></div>
    <div style="grid-column:1/-1"><button class="btn">Save plan</button></div></form>
    <h3 style="margin-top:20px">Courses in my plan</h3><div class="bundle">${courses.map(c => `<label><input type="checkbox" data-act="bundle" data-id="${c.id}" ${rp.bundledCourses.includes(c.id) ? 'checked' : ''}><span><b>${esc(c.title)}</b><br><span class="muted tiny">${nLessons(c)} lessons · ${nQuestions(c)} questions · ${cpct(c)}% done</span></span></label>`).join('')}</div>
    ${rp.jurisdictionName || rp.targetCredential || sel.length ? `<div class="ok" style="margin-top:14px"><b>${esc(rp.jurisdictionName || 'My plan')}${rp.targetCredential ? ': ' + esc(rp.targetCredential) : ''}</b>${rp.localBenchmark ? ` · target ${esc(rp.localBenchmark)}` : ''}<br>${sel.length} courses · ${sel.reduce((n, c) => n + c.lessons.length, 0)} lessons · ${sel.reduce((n, c) => n + c.questions.length, 0)} practice questions · ${pct(sel.reduce((n, c) => n + prog(c.id).completed.length, 0), sel.reduce((n, c) => n + c.lessons.length, 0))}% of lessons done</div>` : ''}
    <h3 style="margin-top:20px">Official verification checklist</h3>${VERIFY_STEPS.map((s, k) => `<label class="check"><input type="checkbox" data-act="verify" data-k="${k}" ${rp.checked[k] ? 'checked' : ''}><span>${esc(s)}</span></label>`).join('')}
  </section>`;
};

function portfolioText(){
  const L = [`${S.name || 'Learner'}: McLearn Media learning portfolio (${localDay()})`, '', `Lessons completed: ${S.completedLessons.length}`, `Estimated study time: ${fmtMin(totalMin())}`, `Practice: ${S.questionAttempts} questions, ${accuracy()}% correct`, ''];
  const fin = courses.filter(isDone); if (fin.length) { L.push('Course completion records (personal):'); fin.forEach(c => L.push('- ' + c.title)); L.push(''); }
  if (S.projects.length) { L.push('Projects:'); S.projects.forEach(p => L.push(`- ${p.title} (${(byId(p.course) || {title:'Independent'}).title})`)); L.push(''); }
  const g = S.goals.filter(x => x.done); if (g.length) { L.push('Goals achieved:'); g.forEach(x => L.push('- ' + x.text)); L.push(''); }
  L.push('Personal learning record. Not an official transcript, certification, license or academic credit.');
  return L.join('\n');
}
V.portfolio = () => {
  const fin = courses.filter(isDone), started = courses.filter(c => prog(c.id).started && !isDone(c));
  return `<div class="sech"><div><h1 tabindex="-1">${S.name ? esc(S.name) + '’s' : 'My'} learning portfolio</h1><p>Learning since ${esc(fmtDate(S.since))}. A personal record of what you studied, practiced and built.</p></div>
  <div class="row noprint"><button class="btn quiet" data-act="copyPortfolio">Copy summary</button><button class="btn quiet" data-act="print">Print or save PDF</button></div></div>
  <p class="note">This portfolio is a personal record saved on this device. It is not an official transcript, certification, license or academic credit.</p>
  <div class="stats" style="margin-top:16px"><div class="stat"><span>Course records</span><b>${fin.length}</b><small>${started.length} in progress</small></div><div class="stat"><span>Projects</span><b>${S.projects.length}</b><small>applied work</small></div>
  <div class="stat"><span>Practice</span><b>${S.questionAttempts}</b><small>${S.questionAttempts ? accuracy() + '% correct' : 'questions answered'}</small></div><div class="stat"><span>Study time</span><b>${fmtMin(totalMin())}</b><small>estimated</small></div></div>
  <section class="sec band"><h2>Course completion records</h2>${fin.length ? `<ul class="list">${fin.map(c => { const ds = c.lessons.map((_, i) => S.lessonDates[c.id + ':' + i]).filter(Boolean).sort(); return `<li><b>${esc(c.title)}</b> ${divTag(c)}<br><span class="muted small">All ${nLessons(c)} lessons recorded${ds.length ? ' · finished ' + esc(fmtDate(ds[ds.length - 1])) : ''}${bestScore(c.id) !== null ? ' · best practice ' + bestScore(c.id) + '%' : ''}</span></li>`; }).join('')}</ul>` : '<p class="muted">Finish every lesson in a course to add a record here.</p>'}
  ${started.length ? `<h3>In progress</h3><ul class="list">${started.map(c => `<li><a href="#course-${c.slug}">${esc(c.title)}</a> <span class="muted small">· ${cpct(c)}%</span></li>`).join('')}</ul>` : ''}</section>
  <section class="sec band"><h2>Projects and applied work</h2>${S.projects.length ? S.projects.map(p => `<details><summary>${esc(p.title)} <span class="muted small">· ${esc((byId(p.course) || {title:'Independent project'}).title)} · ${esc(fmtDate(p.date))}</span></summary>
    <label class="sr" for="pe-${esc(p.id)}">Edit project</label><textarea id="pe-${esc(p.id)}" maxlength="5000" style="margin-top:10px">${esc(p.text)}</textarea>
    <div class="row noprint" style="margin-top:8px"><button class="btn sm" data-act="updProject" data-id="${esc(p.id)}">Save changes</button><button class="btn sm ghost" data-act="delProject" data-id="${esc(p.id)}">Delete</button></div></details>`).join('') : '<p class="muted">Projects you save from a course\'s Apply it section appear here.</p>'}
    <details class="noprint"><summary>Add an independent project</summary><form data-form="project" class="form" style="margin-top:10px"><div><label for="np">Title</label><input id="np" name="title" maxlength="100" required></div>
    <div><label for="nc">Related course</label><select id="nc" name="course">${opt('', '', 'None')}${courses.map(c => opt(c.id, '', c.title)).join('')}</select></div>
    <div style="grid-column:1/-1"><label for="nt">Description</label><textarea id="nt" name="text" maxlength="5000" required></textarea></div><div><button class="btn">Add project</button></div></form></details></section>
  <section class="sec two"><div class="band"><h2>Goals achieved</h2>${S.goals.filter(g => g.done).length ? `<ul class="list">${S.goals.filter(g => g.done).map(g => `<li>✓ ${esc(g.text)}</li>`).join('')}</ul>` : '<p class="muted">Completed goals will appear here.</p>'}</div>
  <div class="band"><h2>Practice summary</h2>${courses.filter(c => bestScore(c.id) !== null).length ? `<ul class="list">${courses.filter(c => bestScore(c.id) !== null).map(c => `<li>${esc(c.title)} <span class="muted">· best ${bestScore(c.id)}%</span></li>`).join('')}</ul>` : '<p class="muted">Complete a practice set to see results.</p>'}</div></section>`;
};

V.preferences = () => `<h1 tabindex="-1">Settings and backup</h1>
  ${storageOK ? '' : '<p class="note">This browser is not saving your progress right now. Download or copy a backup before you close the page.</p>'}
  <section class="band"><h2>Profile and appearance</h2><form data-form="name" class="form"><div><label for="sn">Your name</label><input id="sn" name="name" maxlength="40" value="${esc(S.name)}" autocomplete="given-name"></div><div style="align-self:end"><button class="btn quiet">Save name</button></div></form>
  <div style="margin-top:14px;max-width:320px"><label for="th">Appearance</label><select id="th" data-act="theme">${opt('system', S.theme, 'Match my device')}${opt('light', S.theme, 'Light')}${opt('dark', S.theme, 'Dark')}</select></div></section>
  ${deviceSettings()}
  <section class="band"><h2>Passing and moving ahead</h2><p>Pass each class with 80% to open the next. A parent or instructor can open one early.</p><a class="btn quiet" href="#overrides">Rules and move-ahead history</a></section>
  <section class="band"><h2>Back up your progress</h2><p>Your progress lives only in this browser on this device. Clearing browser data, or not visiting for a while on iPhone and iPad, can erase it. Keep a backup file, especially before switching devices.</p>
  <p class="muted small">Last backup: ${S.lastBackup ? esc(fmtDate(S.lastBackup)) : 'never'}</p>
  <div class="row"><button class="btn" data-act="exportDl">Download backup file</button><button class="btn quiet" data-act="exportCopy">Copy backup text</button></div>
  <textarea id="bk" class="sr" readonly aria-hidden="true" tabindex="-1"></textarea></section>
  <section class="band"><h2>Restore from a backup</h2><p class="muted">Restoring replaces the progress saved in this browser. Backups from the earlier version of the app also work.</p>
  <label for="rf">Choose a backup file</label><input id="rf" type="file" accept="application/json,.json" data-act="restoreFile">
  <label for="rtxt" style="margin-top:12px">Or paste backup text</label><textarea id="rtxt" placeholder='{"application": "McLearn Media Learning Headquarters", ...}'></textarea>
  <div class="row" style="margin-top:8px"><button class="btn quiet" data-act="restoreText">Restore pasted backup</button></div></section>
  <section class="band"><h2>Course content file</h2><p class="muted">For McLearn Media staff: a copy of every course, lesson and question in one file. To write or edit courses, use the <a href="#instructor">Instructor Studio</a>.</p>
  <div class="row"><button class="btn quiet" data-act="exportCatalog">Download course content</button><button class="btn quiet" data-act="copyCatalog">Copy course content</button></div></section>
  <section class="band"><h2>Start over</h2><p class="muted">Erase all progress, goals, notes and projects in this browser.</p><button class="btn ghost" data-act="reset">Erase everything</button></section>
  <section class="band"><h2>About</h2><p>${APP_NAME}. Everything runs in your browser; nothing is sent to a server.</p>
  <p class="small muted">Exam preparation programs are independent study materials and are not affiliated with or endorsed by ETS, Pearson, ACT or College Board. Practice results are not official scores. Course Completion Records are personal records from McLearn Media, which is not an accredited institution: they are not certifications, licenses or academic credit. McLearn Media Learning Headquarters is free and is not affiliated with other similarly named services or apps.</p></section>`;

/* ===================== Router ===================== */
const NAV = [['home','Home'],['explore','Explore'],['academic','Academic & exam prep'],['original','McLearn originals'],['finance','Financial literacy'],['learning','My learning'],['practice','Practice lab'],['pathway','My pathway'],['portfolio','My portfolio'],['manuals','Print a manual'],['preferences','Settings']];
const TABS = ['home','explore','practice','learning','account'];
const CV = {};   // course tools reached as #<name>-<course slug>, such as #cards-praxis5358
const PV = {};   // screens with a parameter, reached as #<name>/<value>, such as #group/abc or #cert/123
const courseRoute = h => { const m = h.match(/^course-(.+)$/) || h.match(/^lesson-(.+)-\d+$/) || h.match(/^practice-(.+)$/); if (m) return m[1]; const t = h.match(/^([a-z]+)-(.+)$/); return t && CV[t[1]] ? t[2] : null; };
// A screen that fails to draw (for example, an exam link opened after the exam ended) shows a plain message with a
// way out, instead of leaving the previous screen on view.
function render(){
  try { renderScreen(); }
  catch (e) {
    console.error(e); render.ready = true;
    const m = $('#main'); if (m) m.innerHTML = `<div class="band"><h1 tabindex="-1">This page could not be opened</h1><p class="muted">The link may be out of date, or the page needs something you have not started yet. Your progress is safe.</p><div class="row"><a class="btn" href="#home">Go to Home</a><a class="btn quiet" href="#explore">Browse courses</a></div></div>`;
  }
}
/* A link that matches no screen (a typo, an old bookmark, a renamed course) gets a clear message instead of
   silently showing Home. Only links shaped like a course or tool route (course-..., lesson-..., a course tool, group/...) count;
   anything else, such as an in-page anchor, still falls back to Home as before. If it looks like a course link, the closest course is offered ("praxis-5355" finds
   "praxis5355"). */
V.notFound = h => {
  const squash = s => String(s).toLowerCase().replace(/[^a-z0-9]/g, '');
  const m = h.match(/^lesson-(.+)-\d+$/) || h.match(/^[a-z]+-(.+)$/), want = m ? squash(m[1]) : squash(h);
  const guess = want.length > 2 && (courses.find(c => squash(c.slug) === want || squash(c.id) === want)
    || courses.find(c => want.length > 4 && (squash(c.slug).includes(want) || want.includes(squash(c.slug)))));
  return `<section class="band"><h1 tabindex="-1">Page not found</h1>
    <p class="reading">We couldn't find the page <b>${esc(h)}</b>. The link may have a typo, or the page may have moved.</p>
    ${guess ? `<p class="reading">Did you mean <a href="#course-${esc(guess.slug)}">${esc(guess.title)}</a>?</p>` : ''}
    <div class="row"><a class="btn" href="#home">Go to Home</a><a class="btn quiet" href="#explore">Browse all courses</a></div></section>`;
};
function renderScreen(){
  let h; try { h = decodeURIComponent(location.hash.slice(1)) || 'home'; } catch (_) { h = location.hash.slice(1) || 'home'; }
  let html, nav = h, title;
  let m;
  if (V[h] && !['course','lesson','practice'].includes(h)) { html = V[h](); }
  else if (h === 'practice') html = V.practiceHome();
  else if ((m = [0, courseRoute(h)]) && m[1] && bySlug(m[1]) && FULL[bySlug(m[1]).id] && !bySlug(m[1]).full) {
    const c = bySlug(m[1]); nav = c.division; title = c.title;
    html = `<div class="band"><h1 tabindex="-1">${esc(c.title)}</h1><p class="muted" role="status">Opening the full course…</p>${meter(40)}</div>`;
    const requestedHash = location.hash; const p = ensureFull(c); if (p) p.then(() => { if (location.hash === requestedHash) render(); }, () => { if (location.hash !== requestedHash) return; $('#main').innerHTML = `<div class="band"><h1 tabindex="-1">${esc(c.title)}</h1><p class="note">This course could not be loaded. Check your connection and try again.</p><div class="row"><button class="btn" onclick="location.reload()">Try again</button><a class="btn quiet" href="#explore">Back to courses</a></div></div>`; });
  }
  else if ((m = h.match(/^course-(.+)$/)) && bySlug(m[1])) { const c = bySlug(m[1]); html = V.course(c); nav = c.division; title = c.title; }
  else if ((m = h.match(/^lesson-(.+)-(\d+)$/)) && bySlug(m[1]) && bySlug(m[1]).lessons[+m[2]]) { const c = bySlug(m[1]), i = +m[2], b = ltBlocked(c, i); if (b < 0) startCourse(c); html = b < 0 ? V.lesson(c, i) : ltLockedHTML(c, i, b); nav = c.division; title = c.title; }
  else if ((m = h.match(/^practice-(.+)$/)) && (m[1] === 'mixed' || bySlug(m[1]))) { html = V.practice(m[1]); nav = 'practice'; }
  else if ((m = h.match(/^([a-z]+)-(.+)$/)) && CV[m[1]] && bySlug(m[2])) { const c = bySlug(m[2]); html = CV[m[1]](c); nav = m[1] === 'manual' ? 'manuals' : m[1] === 'professor' ? 'professor' : ['tutor','voicequiz'].includes(m[1]) ? 'tutor' : 'coach'; title = c.title; }
  else if ((m = h.match(/^([a-z][a-z0-9]*)\/(.+)$/)) && PV[m[1]]) { html = PV[m[1]](m[2]); nav = ({group:'groups', join:'groups', org:'school', orgjoin:'school', cert:'achievements', bonus:'rewards', schools:'schools', p:'portfolio', instructor:'instructor', hs:'homeschool', read:'reading', lang:'languages', kids:'kids', k12:'k12', k12play:'k12games', k12t:'k12', write:'writing', manuals:'manuals'})[m[1]] || 'home'; }
  else if (((m = h.match(/^([a-z]+)-./)) && (['course','lesson','practice'].includes(m[1]) || CV[m[1]])) || ((m = h.match(/^([a-z][a-z0-9]*)\//)) && PV[m[1]])) { html = V.notFound(h); nav = ''; title = 'Page not found'; }
  else { html = V.home(); nav = 'home'; }
  const main = $('#main'); main.innerHTML = html;
  document.querySelectorAll('.nav a,.tabs a').forEach(a => a.getAttribute('href') === '#' + nav ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  const label = (NAV.find(n => n[0] === nav) || [0, ''])[1];
  $('#crumb').textContent = title || label || 'Learning Headquarters';
  document.title = (title || label || 'Home') + ' · McLearn Media Learning Headquarters';
  $('#who').innerHTML = `<span class="av" aria-hidden="true" data-l="${esc((S.name || 'L')[0].toUpperCase())}"></span><span>${esc(S.name || 'Learner')}</span>`; $('#who').setAttribute('aria-label', (S.name || 'Learner') + ': profile and settings');
  closeMenu();
  if (render.ready) { window.scrollTo(0, 0); const h1 = main.querySelector('h1'); if (h1) h1.focus({preventScroll:true}); }
  render.ready = true;
  afterRender();
}
const redraw = () => { const y = window.scrollY, a = document.activeElement, f = a && a.id, sig = !f && typeof focusSig === 'function' ? focusSig(a) : null; render.ready = false; render(); render.ready = true; window.scrollTo(0, y); if (f && document.getElementById(f)) document.getElementById(f).focus({preventScroll:true}); else if (sig) refocus(sig); };

/* ===================== UI chrome ===================== */
function toast(msg){ const t = document.createElement('div'); t.className = 'toast'; t.setAttribute('role', 'status'); t.textContent = msg; document.body.appendChild(t); setTimeout(() => t.remove(), 3200); }
function ask(msg, yes, label){
  const m = document.createElement('div'); m.className = 'modal';
  m.innerHTML = `<div role="dialog" aria-modal="true" aria-labelledby="mt"><h2 id="mt">Are you sure?</h2><p>${esc(msg)}</p><div class="row"><button class="btn" data-y>${esc(label || 'Yes, continue')}</button><button class="btn quiet" data-n>Cancel</button></div></div>`;
  const from = document.activeElement, close = back => { m.remove(); document.removeEventListener('keydown', key); if (back && from && from.isConnected) from.focus(); };
  const key = e => { if (e.key === 'Escape') close(true); };
  m.addEventListener('click', e => { if (e.target === m || e.target.closest('[data-n]')) close(true); if (e.target.closest('[data-y]')) { close(); yes(); } });
  document.addEventListener('keydown', key); document.body.appendChild(m); m.querySelector('[data-y]').focus();
}
/* Keyboard focus stays inside an open dialog (Tab and Shift+Tab wrap); Escape still closes it. */
document.addEventListener('keydown', e => { if (e.key !== 'Tab') return; const ds = document.querySelectorAll('.modal [aria-modal="true"]'), d = ds[ds.length - 1]; if (!d) return;
  const f = [...d.querySelectorAll('a[href],button:not([disabled]),input:not([disabled]),select,textarea,summary,[tabindex]:not([tabindex="-1"])')].filter(x => x.offsetParent !== null); if (!f.length) return;
  const i = f.indexOf(document.activeElement);
  if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && (i === -1 || i === f.length - 1)) { e.preventDefault(); f[0].focus(); } });
function applyTheme(){
  const dark = S.theme === 'dark' || (S.theme === 'system' && window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches);
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  const mc = document.querySelector('meta[name=theme-color]'); if (mc) mc.content = '#3c0d19';
}
function closeMenu(){ $('#side').classList.remove('open'); $('#scrim').classList.remove('open'); $('#menuBtn').setAttribute('aria-expanded', 'false'); }

/* ===================== Backup ===================== */
const catalogJSON = () => JSON.stringify({application:APP_NAME, kind:'course-catalog', schema:1, exportedAt:new Date().toISOString(), courses:courses.map(({slug, readMin, ...c}) => ({...c, lessons:c.lessons.map(({min, ...l}) => l)}))}, null, 2);
const backupJSON = () => JSON.stringify({application:APP_NAME, version:2, exportedAt:new Date().toISOString(), moveAhead:MLGate.list(), data:S}, null, 2);
function restoreFrom(text){
  let parsed; try { parsed = JSON.parse(text); } catch (e) { toast('That is not valid backup text.'); return; }
  const d = parsed && (parsed.data || parsed);
  if (!d || typeof d !== 'object' || typeof d.progress !== 'object' || !Array.isArray(d.completedLessons)) { toast('This does not look like a McLearn learning backup.'); return; }
  ask('Restoring replaces the progress saved in this browser.', () => { S = normalize(retainDeviceAudio(d)); save(); gtOld(); MLGate.merge(parsed.moveAhead); applyTheme(); applyTextSize(); redraw(); toast('Backup restored.'); }, 'Restore backup');
}

/* ===================== Actions ===================== */
const A = {
  aim(b){ const a = AIMS.find(x => x[0] === b.dataset.k); if (!a) return; S.aim = a[0]; S.interests = [...new Set([...S.interests, ...a[3]])]; UI.sort = 'interest'; log('Chose a goal: ' + a[1]); save(); redraw(); const r = $('.next'); if (r) r.scrollIntoView({block:'center'}); },
  wording(b){ S.fullWords = b.dataset.k === '1'; save(); courses.forEach(c => { if (c.goals2) setWording(c); }); redraw(); const n = document.querySelector(`.pw-bar [data-k="${b.dataset.k}"]`); if (n) n.focus({preventScroll:true}); toast(S.fullWords ? tx('Showing the original wording.', 'Mostrando el texto original.') : tx('Showing plain words.', 'Mostrando palabras sencillas.')); },
  aimClear(){ S.aim = null; redraw(); },
  interest(b){ const k = b.dataset.k; S.interests = S.interests.includes(k) ? S.interests.filter(x => x !== k) : [...S.interests, k]; UI.sort = S.interests.length ? 'interest' : 'default'; save(); redraw(); },
  goal(b){ const g = S.goals.find(x => String(x.id) === b.dataset.id); if (!g) return; g.done = b.checked; if (g.done) log('Achieved goal: ' + g.text); save(); redraw(); },
  delgoal(b){ const g = S.goals.find(x => String(x.id) === b.dataset.id); ask(`Remove the goal "${g ? g.text : ''}"?`, () => { S.goals = S.goals.filter(x => String(x.id) !== b.dataset.id); save(); redraw(); }, 'Remove goal'); },
  toggleLesson(b){ const c = byId(b.dataset.c), i = +b.dataset.i, p = prog(c.id), key = c.id + ':' + i;
    if (p.completed.includes(i)) { p.completed = p.completed.filter(x => x !== i); S.completedLessons = S.completedLessons.filter(x => x !== key); delete S.lessonDates[key]; toast('Marked not complete.'); }
    else if (!ltMayMark(c, i)) { toast(tx('Pass Test your knowledge with 80% first.', 'Primero aprueba la prueba con 80%.')); return; }
    else { p.completed.push(i); if (!S.completedLessons.includes(key)) S.completedLessons.push(key); S.lessonDates[key] = new Date().toISOString(); log('Completed lesson: ' + c.lessons[i].title);
      if (isDone(c)) { log('Finished all lessons in ' + c.title); toast('Course lessons complete. A record was added to your portfolio.'); } else toast('Lesson recorded complete.'); }
    S.progress[c.id] = p; save(); redraw(); },
  practiceMissed(b){ const c = bySlug(b.dataset.c), go = () => { P = newSession(c.slug, missedIn(c).map(qi => ({c:c.id, qi}))); if (location.hash === '#practice-' + c.slug) redraw(); else location.hash = 'practice-' + c.slug; }, w = ensureFull(c); if (w) w.then(go, () => toast('This course could not be loaded. Check your connection and try again.')); else go(); },
  answer(b){ if (!P || P.picked !== null) return; const it = P.list[P.i], q = byId(it.c).questions[it.qi], k = +b.dataset.k, ok = k === q.answer;
    P.picked = k; it.pk = k; it.tp = P.typed; S.questionAttempts++; if (ok) { P.score++; S.correctAnswers++; } else P.missed.push({c:it.c, qi:it.qi}); S.qLast[it.c + ':' + it.qi] = ok ? 1 : 0; save(); redraw(); const n = $('#nextq'); if (n) n.focus(); },
  nextQ(){ P.i++; P.picked = null; P.view = null; P.typed = ''; if (P.i >= P.list.length) { P.done = true; S.practiceHistory.unshift({course:P.key === 'mixed' ? 'mixed' : bySlug(P.key).id, date:new Date().toISOString(), score:P.score, total:P.list.length}); S.practiceHistory = S.practiceHistory.slice(0, 200); if (P.key !== 'mixed') startCourse(bySlug(P.key));
    log(`Practice: ${P.key === 'mixed' ? 'Mixed review' : bySlug(P.key).title}, ${P.score}/${P.list.length}`); }
    save(); render(); },
  startExam(b){ const c = bySlug(b.dataset.k), half = !!b.dataset.half, E = EXAMS[c.id], sk = b.dataset.sec !== undefined && E.sections[+b.dataset.sec] ? +b.dataset.sec : null, s1 = sk === null ? null : E.sections[sk], n = s1 ? s1.count : half ? Math.round(examQ(E) / 2) : examQ(E), m = (s1 ? s1.minutes : half ? examMin(E) / 2 : examMin(E)) * (typeof extTime === 'function' ? extTime() : 1);
    ask(`This is timed like the real test${typeof extTime === 'function' && extTime() !== 1 ? ', with your ' + extTime() + '× extra-time setting' : ''}: ${n} questions in ${fmtMin(m)}. The clock keeps running if you leave this page, and answers are shown only after you submit.`, () => { if (!startExam(c, half, sk)) { toast('There are not enough questions for this exam yet.'); return; } const h = '#practice-' + c.slug; if (location.hash === h) render(); else location.hash = h; }, 'Start the clock'); },
  examPick(b){ if (!P || !P.exam || P.done) return; P.answers[P.i] = +b.dataset.k; save(); redraw(); },
  examReview(){ if (!P || !P.exam || P.done) return; P.review = true; save(); render(); },
  examMove(b){ P.review = false; const s = P.exam.secs[P.exam.sec]; P.i = Math.min(s.to - 1, Math.max(s.from, P.i + +b.dataset.d)); save(); render(); },
  examGo(b){ const s = P.exam.secs[P.exam.sec], n = +b.dataset.i; if (n >= s.from && n < s.to) { P.i = n; P.review = false; save(); render(); } },
  examFlag(){ P.flags = P.flags.includes(P.i) ? P.flags.filter(x => x !== P.i) : [...P.flags, P.i]; save(); redraw(); },
  examEnd(){ const x = P.exam, s = x.secs[x.sec], last = x.sec + 1 === x.secs.length, left = P.answers.slice(s.from, s.to).filter(a => a === null).length;
    ask(`${left ? left + ' question' + (left === 1 ? ' is' : 's are') + ' still unanswered and will count as wrong. ' : ''}${last ? 'Submit the exam and see your results?' : 'You cannot come back to this section once you move on.'}`, () => endSection(false), last ? 'Submit exam' : 'Finish this section'); },
  saveWritten(b){ const c = byId(b.dataset.c), i = +b.dataset.i, T = c.written[i], text = ((S.wrDraft || {})[c.id + ':' + i] || '').trim();
    if (!text) { toast('Write something first.'); return; }
    const title = 'Written response: ' + T.title, ex = S.projects.find(x => x.course === c.id && x.title === title);
    if (ex) { ex.text = text; ex.date = new Date().toISOString(); } else { S.projects.unshift({id:uid(), course:c.id, title, text, date:new Date().toISOString()}); log('Saved written response: ' + T.title); }
    save(); toast('Saved to your portfolio.'); },
  planWeek(t){ const id = t.dataset.c, w = +t.dataset.w, a = (S.plan[id] || []).filter(x => x !== w); if (t.checked) { a.push(w); log(`Finished study plan week ${w + 1}: ${byId(id).title}`); } S.plan[id] = a; save(); redraw(); },
  startSet(b){ const k = b.dataset.k, go = () => { P = newSession(k, null, +b.dataset.n || 0); const h = '#practice-' + k; if (location.hash === h) redraw(); else location.hash = h; };
    // Mixed review uses the full banks of the courses the learner has started, so load those first.
    const waits = (k === 'mixed' ? courses.filter(c => prog(c.id).started) : [bySlug(k)]).map(c => c && ensureFull(c)).filter(Boolean);
    if (waits.length) Promise.allSettled(waits).then(go); else go(); },
  lessonAnswer(b){ const key = b.dataset.key, n = +b.dataset.n, c = byId(b.dataset.c), l = c.lessons[+b.dataset.i], q = l.quiz[+b.dataset.k];
    if (LQ[key] !== undefined) return; LQ[key] = n; S.questionAttempts++; if (n === q.answer) S.correctAnswers++; save(); redraw(); },
  saveApply(b){ const c = byId(b.dataset.c), i = +b.dataset.i, l = c.lessons[i], ta = $('#ap'), text = ta.value.trim();
    if (!text) { toast('Write something first.'); ta.focus(); return; }
    const title = l.title, ex = S.projects.find(x => x.course === c.id && x.title === title);
    if (ex) { ex.text = text; ex.date = new Date().toISOString(); } else { S.projects.unshift({id:uid(), course:c.id, title, text, date:new Date().toISOString()}); log('Saved applied work: ' + title); }
    save(); toast('Saved to your portfolio.'); },
  retrySet(){ P = newSession(P.key, P.missed); redraw(); },
  restartSet(){ P = newSession(P.key, null, P.list.length < 10 ? P.list.length : 0); redraw(); },
  setPath(b){ S.path = b.dataset.id || null; if (S.path) log('Chose the ' + PATHS.find(p => p.id === S.path).name + ' pathway'); save(); redraw(); if (S.path) window.scrollTo(0, 0); },
  saveProject(b){ const c = byId(b.dataset.c), pr = c.projects[+b.dataset.i], ta = $('#pj' + b.dataset.i), text = ta.value.trim();
    if (!text) { toast('Write something first.'); ta.focus(); return; }
    const ex = S.projects.find(x => x.course === c.id && x.title === pr.title);
    if (ex) { ex.text = text; ex.date = new Date().toISOString(); } else { S.projects.unshift({id:uid(), course:c.id, title:pr.title, text, date:new Date().toISOString()}); log('Saved project: ' + pr.title); }
    startCourse(c); save(); toast('Saved to your portfolio.'); },
  updProject(b){ const p = S.projects.find(x => x.id === b.dataset.id), ta = document.getElementById('pe-' + b.dataset.id); if (!p || !ta) return; p.text = ta.value.trim(); p.date = new Date().toISOString(); save(); toast('Project updated.'); },
  delProject(b){ ask('Delete this project from your portfolio?', () => { S.projects = S.projects.filter(x => x.id !== b.dataset.id); save(); redraw(); }, 'Delete project'); },
  addTime(b){ const m = +b.dataset.m; S.estimatedMinutes += m; log(`Logged ${m} minutes of study`); redraw(); toast(`Added ${m} minutes.`); },
  bundle(b){ const rp = S.regionalPlan, id = b.dataset.id; rp.bundledCourses = b.checked ? [...new Set([...rp.bundledCourses, id])] : rp.bundledCourses.filter(x => x !== id); save(); redraw(); },
  verify(b){ S.regionalPlan.checked[b.dataset.k] = b.checked; save(); },
  jump(b){ const el = document.getElementById(b.dataset.id); if (el) { el.scrollIntoView({behavior:'smooth'}); const d = el.querySelector('details'); if (d) d.open = true; } },
  copyPortfolio(){ copy(portfolioText(), 'Portfolio summary copied.'); },
  print(){ try { window.print(); } catch (e) { toast('Printing is not available here.'); } },
  theme(b){ S.theme = b.value; save(); applyTheme(); },
  exportDl(){ const blob = new Blob([backupJSON()], {type:'application/json'}), url = URL.createObjectURL(blob), a = document.createElement('a');
    a.href = url; a.download = `mclearn-learning-backup-${localDay()}.json`; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 1000);
    S.lastBackup = new Date().toISOString(); save(); toast('Backup file created. If nothing downloaded, use Copy backup text.'); },
  exportCopy(){ copy(backupJSON(), 'Backup text copied. Paste it somewhere safe, such as an email to yourself.', () => { S.lastBackup = new Date().toISOString(); save(); }); },
  exportCatalog(){ const blob = new Blob([catalogJSON()], {type:'application/json'}), url = URL.createObjectURL(blob), a = document.createElement('a'); a.href = url; a.download = `mclearn-course-content-${localDay()}.json`; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 1000); toast('Course file created. If nothing downloaded, use Copy course content.'); },
  copyCatalog(){ copy(catalogJSON(), 'Course content copied.'); },
  restoreText(){ const t = $('#rtxt').value.trim(); if (!t) { toast('Paste your backup text first.'); return; } restoreFrom(t); },
  reset(){ ask('This erases all progress, goals, notes and projects in this browser. Download a backup first if you might want them.', () => { const th = S.theme; startVoiceChannel(); soundEpoch++; S = fresh(); S.theme = th; P = null; save(); location.hash = 'home'; redraw(); toast('Everything was erased.'); }, 'Erase everything'); }
};
function copy(text, msg, after){
  const fallback = () => { const t = $('#bk') || document.createElement('textarea'); t.value = text; t.classList.remove('sr'); t.removeAttribute('aria-hidden'); t.style.minHeight = '160px'; if (!t.parentNode) $('#main').appendChild(t); t.focus(); t.select(); toast('Select all and copy the text in the box.'); };
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(() => { toast(msg); after && after(); }, fallback); else fallback();
}

document.addEventListener('click', e => {
  const b = e.target.closest('[data-act]'); if (!b) return;
  if (b.tagName === 'SELECT' || (b.tagName === 'INPUT' && b.type !== 'checkbox' && b.type !== 'button')) return;
  if (b.type === 'checkbox') return; // handled on change
  e.preventDefault(); A[b.dataset.act] && A[b.dataset.act](b, e);
});
document.addEventListener('change', e => {
  const t = e.target;
  if (t.dataset.act === 'restoreFile') { const f = t.files[0]; if (!f) return; if (f.size > 5e6) { toast('That file is too large to be a backup.'); return; } f.text().then(restoreFrom); t.value = ''; return; }
  if (t.dataset.act && (t.type === 'checkbox' || t.tagName === 'SELECT')) { A[t.dataset.act](t, e); return; }
  if (t.dataset.ui) { UI[t.dataset.ui] = t.value; $('#clist').innerHTML = catalogList(); }
});
let noteTimer;
document.addEventListener('input', e => {
  const t = e.target;
  if (t.dataset.ui === 'q') { UI.q = t.value; $('#clist').innerHTML = catalogList(); }
  if (t.dataset.note) { S.lessonNotes[t.dataset.note] = t.value; clearTimeout(noteTimer); noteTimer = setTimeout(save, 400); }
});
document.addEventListener('submit', e => {
  const f = e.target, k = f.dataset.form; if (!k) return; e.preventDefault(); const d = Object.fromEntries(new FormData(f));
  if (k === 'name') { S.name = String(d.name || '').trim().slice(0, 40); save(); redraw(); toast(S.name ? `Nice to meet you, ${S.name}.` : 'Name cleared.'); }
  if (k === 'goal') { const text = String(d.text || '').trim(); if (!text) return; S.goals.unshift({id:uid(), text, due:d.due || '', done:false, created:new Date().toISOString()}); log('Added goal: ' + text); redraw(); toast('Goal added.'); }
  if (k === 'time') { const m = Math.round(+d.m); if (!(m > 0 && m <= 600)) { toast('Enter between 1 and 600 minutes.'); return; } S.estimatedMinutes += m; log(`Logged ${m} minutes of study`); redraw(); toast(`Added ${m} minutes.`); }
  if (k === 'plan') { Object.assign(S.regionalPlan, {regionType:d.regionType, jurisdictionName:String(d.jurisdictionName).trim(), targetCredential:String(d.targetCredential).trim(), localBenchmark:String(d.localBenchmark).trim()}); log('Saved credential plan'); redraw(); toast('Plan saved.'); }
  if (k === 'spr' && P && !P.done) { const v = String(d.v || '').trim(); if (!v) { toast('Type an answer first.'); return; }
    if (f.dataset.mode === 'exam' && P.exam) { const q = bySlug(P.key).questions[P.list[P.i].qi]; P.answers[P.i] = sprMatch(q, v); P.typed = P.typed || {}; P.typed[P.i] = v; save(); redraw(); toast('Answer saved.'); }
    else if (P.picked === null) { const it = P.list[P.i], q = byId(it.c).questions[it.qi]; P.typed = v; A.answer({dataset:{k:sprMatch(q, v)}}); } }
  if (k === 'project') { S.projects.unshift({id:uid(), course:d.course || null, title:String(d.title).trim(), text:String(d.text).trim(), date:new Date().toISOString()}); log('Added project: ' + d.title); redraw(); toast('Project added.'); }
});
document.addEventListener('keydown', e => {
  if (!location.hash.startsWith('#practice-') || !P || P.done || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || document.querySelector('.modal')) return;
  const n = 'abcde'.indexOf(e.key.toLowerCase()); const btns = document.querySelectorAll('.opt');
  if (n >= 0 && btns[n] && !btns[n].disabled) btns[n].click();
});

/*DEVICE*/

/* ===================== Boot ===================== */
/* Five learner areas, then a separate instructor workspace (collapsed unless you are in it). */
const NAVG = [['Home', ['home','enroll','schedule','coach','counselor','break','goodbye']], ['Learn', ['explore','academic','original','finance','languages','moneytools','aidfinder','pathway','mystate','homeschool','grades','kids','k12','k12games','professor','packs','writing','manuals','promptlab','thinkgym']],
  ['Practice', ['practice','games','reading','review','roadmap','tutor','insights','testday']], ['Jobs and careers', ['jobs','careermatch','jobsearch','resume','coverletter','jobtracker','careers','govjobs']], ['My progress', ['learning','record','portfolio','achievements','rewards','groups']],
  ['My account', ['account','plans','preferences','help','request','privacy','terms']]];
const NAVX = ['Instructor workspace', ['instructor','studio','classkit','school']];
const navLabel = k => (NAV.find(n => n[0] === k) || [k, k])[1];
const navLinks = ks => ks.filter(k => NAV.some(n => n[0] === k)).map(k => `<a href="#${k}">${ico(k === 'preferences' ? 'settings' : I[k] ? k : ['terms','privacy'].includes(k) ? 'legal' : 'home')}${navLabel(k)}</a>`).join('');
$('#nav').innerHTML = typeof campusNav === 'function' ? campusNav(NAVG, NAVX, navLinks) : NAVG.map(([h, ks]) => `<div class="navh">${h}</div><div class="nav">${navLinks(ks)}</div>`).join('')
  + (typeof campusNav === 'function' ? '' : `<details class="navx"${NAVX[1].includes((location.hash.slice(1).split(/[\/-]/)[0]) || '') ? ' open' : ''}><summary class="navh">${NAVX[0]}</summary><p class="tiny muted navxp">For teachers, tutors and course authors</p><div class="nav">${navLinks(NAVX[1])}</div></details>`);
$('#tabs').innerHTML = typeof campusTabs === 'function' ? campusTabs() : TABS.map(k => `<a href="#${k}">${ico(I[k] ? k : 'home')}${({home:'Home',explore:'Learn',practice:'Practice',learning:'My progress',account:'My account'})[k]}</a>`).join('');
$('#menuBtn').innerHTML = ico('menu'); $('#themeBtn').innerHTML = ico('moon');
$('#menuBtn').addEventListener('click', () => { const o = !$('#side').classList.contains('open'); $('#side').classList.toggle('open', o); $('#scrim').classList.toggle('open', o); $('#menuBtn').setAttribute('aria-expanded', String(o)); });
$('#scrim').addEventListener('click', closeMenu);
$('#themeBtn').addEventListener('click', () => { S.theme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'; save(); applyTheme(); if (location.hash === '#preferences') redraw(); });
if (window.matchMedia) matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => S.theme === 'system' && applyTheme());
window.addEventListener('hashchange', render);
$('#year').textContent = new Date().getFullYear(); $('.offline-badge').textContent = 'Offline';
if (S.examLive) P = S.examLive;
applyTheme(); applyTextSize(); render(); if (S.activity.length) persist();
if ('serviceWorker' in navigator && /^https?:$/.test(location.protocol) && window.self === window.top) navigator.serviceWorker.register('./sw.js').catch(() => {});
}
