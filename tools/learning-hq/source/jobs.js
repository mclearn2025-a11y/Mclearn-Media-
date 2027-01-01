/* ---------- McLearn Job Center (added 2026-12-21) ----------
   #jobs        Job Center home: your job profile, your best job matches and where to find openings
   #jobsearch   Search any job: one search, sent to every free public job service and the big job boards
   #careermatch Career match score: a 36-statement interest profile (six Holland interest areas) that scores
                how compatible each job is with you, using your interests, your McLearn courses and your training
   #jobtracker  My applications: saved jobs, applied, interview, offer, with a weekly goal
   #jobsfor/<course id>  Jobs a course can lead to, with ready-made searches (linked from every course page)
   McLearn never collects job listings or applications. Each search opens the official site in a new tab with
   the words filled in where the site supports it (USAJOBS, Indeed, LinkedIn, Google, ZipRecruiter); for public
   sites whose search address McLearn could not confirm (CareerOneStop, Apprenticeship.gov, state job banks) the
   page copies the search words so the learner can paste them. Everything stays in the learner's saved progress.
   Edit freely: JB_JOBS (jobs, interest codes, typical entry education and training, related courses),
   JB_EXTRA (extra jobs for a course), JB_SERVICES (free public job services). Interest codes are McLearn's
   estimates from the Holland interest areas; O*NET has the official ones. */
I.jobs = '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>';
I.jobsearch = '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>';
I.careermatch = '<path d="M12 21s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.5-7 10-7 10z"/>';
I.jobtracker = '<path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h9"/>';
NAV.push(['jobs', 'Job Center'], ['jobsearch', 'Search any job'], ['careermatch', 'Career match score'], ['jobtracker', 'My job applications']);
if (typeof ES_NAV === 'object') Object.assign(ES_NAV, {'Job Center':'Centro de empleo', 'Search any job':'Buscar cualquier empleo', 'Career match score':'Puntaje de compatibilidad profesional', 'My job applications':'Mis solicitudes de empleo', 'Jobs and careers':'Empleos y carreras'});

const JB_CHECKED = '2026-12-21';
/* Extra career fields for jobs the career quiz does not cover. Labels for the quiz's own fields come from CQ_FIELDS. */
const JB_FIELDS = {office:['Office, sales and customer service', 'Oficina, ventas y atención al cliente'], money:['Banking, accounting and finance', 'Banca, contabilidad y finanzas'],
  community:['Community, ministry and human services', 'Comunidad, ministerio y servicios humanos'], language:['Languages and interpreting', 'Idiomas e interpretación'], transport:['Driving and transportation', 'Conducción y transporte']};
const jbField = f => (typeof CQ_FIELDS === 'object' && CQ_FIELDS[f]) ? cqT(CQ_FIELDS[f].n) : JB_FIELDS[f] ? tx(JB_FIELDS[f][0], JB_FIELDS[f][1]) : f;
/* [id, title, field, interest code, entry education 0-5, training time 0-3, related course ids, flags]
   Education: 0 none, 1 high school or GED, 2 certificate or short program, 3 associate degree, 4 bachelor's, 5 master's.
   Training: 0 weeks to months, 1 about 6-12 months, 2 about 1-2 years, 3 several years (apprenticeship or degree).
   Flags: g = often a government employer, a = apprenticeships common, e = good first job. */
const JB_JOBS = [
  ['electrician', 'Electrician (apprentice to journeyworker)', 'electrical', 'RIC', 1, 3, ['electrician', 'jobsite_safety', 'workkeys'], 'a'],
  ['elec_helper', 'Electrician helper', 'electrical', 'RCI', 1, 0, ['electrician', 'jobsite_safety'], 'e'],
  ['plumber', 'Plumber (apprentice to journeyworker)', 'plumbing', 'RCI', 1, 3, ['plumbing', 'jobsite_safety', 'workkeys'], 'a'],
  ['plumb_helper', 'Plumber helper', 'plumbing', 'RCI', 1, 0, ['plumbing', 'jobsite_safety'], 'e'],
  ['hvac', 'HVAC technician', 'hvac', 'RCI', 2, 1, ['hvac', 'jobsite_safety', 'workkeys'], 'a'],
  ['carpenter', 'Carpenter', 'construction', 'RCI', 1, 2, ['carpentry', 'jobsite_safety'], 'a'],
  ['laborer', 'Construction laborer', 'construction', 'RCE', 1, 0, ['jobsite_safety', 'carpentry', 'workkeys'], 'e'],
  ['welder', 'Welder', 'welding', 'RCI', 2, 1, ['welding', 'jobsite_safety'], 'a'],
  ['ind_maint', 'Industrial maintenance technician', 'industrial', 'RIC', 2, 1, ['industrial', 'jobsite_safety', 'workkeys', 'electrician'], 'a'],
  ['production', 'Manufacturing production technician', 'industrial', 'RCE', 1, 0, ['industrial', 'workkeys', 'jobsite_safety'], 'e'],
  ['auto_tech', 'Automotive service technician', 'automotive', 'RIC', 2, 1, ['automotive', 'workkeys'], 'a'],
  ['diesel', 'Diesel and heavy equipment mechanic', 'automotive', 'RIC', 2, 1, ['automotive', 'industrial'], 'a'],
  ['cdl', 'Truck driver (CDL)', 'transport', 'RCE', 1, 0, ['workkeys', 'jobsite_safety', 'civil_service'], 'e'],
  ['water_op', 'Water or wastewater treatment operator', 'utility', 'RCI', 1, 1, ['utility', 'jobsite_safety', 'civil_service'], 'g'],
  ['lineworker', 'Electrical lineworker', 'utility', 'RCE', 1, 2, ['utility', 'electrician', 'jobsite_safety'], 'a'],
  ['safety_tech', 'Safety coordinator or technician', 'safety', 'ICR', 2, 1, ['jobsite_safety', 'workkeys', 'management'], ''],
  ['cna', 'Certified nursing assistant (CNA)', 'healthcare', 'SRC', 2, 0, ['cna', 'medterm', 'patient_safety', 'long_term_care', 'bloodborne', 'patient_rights'], 'e'],
  ['home_health', 'Home health or personal care aide', 'healthcare', 'SRC', 1, 0, ['home_health', 'long_term_care', 'cna', 'patient_rights'], 'e'],
  ['lpn', 'Licensed practical nurse (LPN/LVN)', 'healthcare', 'SRC', 2, 1, ['lpn', 'medterm', 'cna', 'patient_safety'], ''],
  ['rn', 'Registered nurse (RN)', 'healthcare', 'SIC', 3, 2, ['rn', 'adn', 'bsn', 'rn_bsn', 'medterm', 'patient_safety'], 'g'],
  ['med_asst', 'Medical assistant', 'healthcare', 'SCR', 2, 1, ['medical_assistant', 'medterm', 'health_admin', 'ekg', 'phlebotomy', 'hipaa'], ''],
  ['phleb', 'Phlebotomist', 'healthcare', 'RSC', 2, 0, ['phlebotomy', 'bloodborne', 'medterm', 'patient_safety'], 'e'],
  ['ekg', 'EKG technician', 'healthcare', 'RSI', 2, 0, ['ekg', 'medterm'], ''],
  ['pharm_tech', 'Pharmacy technician', 'healthcare', 'CRS', 2, 0, ['pharmacy_tech', 'medterm'], 'e'],
  ['dental_asst', 'Dental assistant', 'healthcare', 'SRC', 2, 1, ['dental_assistant', 'bloodborne', 'medterm'], ''],
  ['emt', 'Emergency medical technician (EMT)', 'healthcare', 'SRI', 2, 0, ['ems', 'medterm', 'bloodborne'], 'g'],
  ['pct', 'Patient care technician', 'healthcare', 'SRC', 2, 1, ['patient_care_tech', 'cna', 'phlebotomy', 'ekg'], ''],
  ['rad_tech', 'Radiologic technologist', 'healthcare', 'RSI', 3, 2, ['imaging', 'medterm'], ''],
  ['lab_tech', 'Medical laboratory technician', 'healthcare', 'IRC', 3, 2, ['lab_tech', 'bloodborne', 'medterm'], ''],
  ['surg_tech', 'Surgical technologist', 'healthcare', 'RSC', 2, 1, ['surgical_tech', 'sterile_processing', 'patient_safety'], ''],
  ['sterile', 'Sterile processing technician', 'healthcare', 'RCS', 2, 0, ['sterile_processing', 'patient_safety', 'bloodborne'], 'e'],
  ['resp_ther', 'Respiratory therapist', 'healthcare', 'SIR', 3, 2, ['respiratory', 'medterm'], ''],
  ['pta', 'Physical therapist assistant', 'healthcare', 'SRI', 3, 2, ['pt', 'medterm'], ''],
  ['ota', 'Occupational therapy assistant', 'healthcare', 'SRA', 3, 2, ['ot', 'medterm', 'autism'], ''],
  ['bh_tech', 'Behavioral health technician', 'healthcare', 'SRC', 2, 0, ['mental_health', 'patient_rights'], ''],
  ['chw', 'Community health worker', 'community', 'SEC', 1, 0, ['community_health', 'patient_rights', 'hipaa'], 'g'],
  ['coder', 'Medical billing and coding specialist', 'healthcare', 'CIE', 2, 1, ['billing_coding', 'hipaa', 'medterm', 'health_admin'], ''],
  ['patient_access', 'Medical receptionist or patient access representative', 'healthcare', 'CSE', 1, 0, ['health_admin', 'hipaa', 'patient_rights', 'medterm'], 'e'],
  ['biomed', 'Biomedical equipment technician', 'healthcare', 'RIC', 3, 2, ['biomed_tech', 'networking'], ''],
  ['help_desk', 'IT help desk or computer support specialist', 'technology', 'RIC', 2, 0, ['tech_plus', 'it_support', 'networking', 'ai'], 'e'],
  ['network', 'Network technician', 'technology', 'IRC', 3, 1, ['networking', 'tech_plus', 'cloud_foundations'], ''],
  ['cyber', 'Cybersecurity analyst', 'technology', 'ICR', 4, 2, ['cybersecurity', 'networking', 'tech_plus'], 'g'],
  ['web_dev', 'Web developer', 'technology', 'IAC', 3, 2, ['web_dev', 'database'], ''],
  ['data_analyst', 'Data analyst', 'technology', 'CIE', 4, 2, ['data_analytics', 'database', 'ai'], ''],
  ['dba', 'Database administrator', 'technology', 'CIR', 4, 2, ['database', 'data_analytics', 'cloud_foundations'], ''],
  ['cloud', 'Cloud support associate', 'technology', 'IRC', 3, 1, ['cloud_foundations', 'networking', 'tech_plus'], ''],
  ['admin_asst', 'Administrative assistant', 'office', 'CES', 1, 0, ['ai', 'leadership', 'workkeys', 'health_admin'], 'e'],
  ['csr', 'Customer service representative', 'office', 'CES', 1, 0, ['leadership', 'workkeys', 'ai'], 'e'],
  ['retail', 'Retail sales associate', 'office', 'ESC', 0, 0, ['money_basics', 'leadership', 'act', 'sat'], 'e'],
  ['sales', 'Sales representative', 'office', 'ECS', 1, 0, ['leadership', 'entrepreneurship', 'management'], ''],
  ['proj_coord', 'Project coordinator', 'business', 'ECS', 3, 1, ['project_management', 'leadership', 'management', 'ai'], ''],
  ['ops_manager', 'Operations or office manager', 'business', 'ECS', 3, 2, ['management', 'leadership', 'project_management', 'small_biz_money'], ''],
  ['owner', 'Small business owner', 'business', 'ECA', 1, 1, ['entrepreneurship', 'small_biz_money', 'management', 'taxes101'], ''],
  ['marketing', 'Social media or marketing coordinator', 'creative', 'EAC', 4, 1, ['publishing', 'entrepreneurship', 'ai', 'filmmaking'], ''],
  ['bookkeeper', 'Bookkeeping clerk', 'money', 'CEI', 1, 0, ['small_biz_money', 'financial_literacy', 'money_basics', 'taxes101'], 'e'],
  ['teller', 'Bank teller', 'money', 'CES', 1, 0, ['money_basics', 'financial_literacy', 'credit_debt'], 'e'],
  ['tax_prep', 'Tax preparer', 'money', 'CEI', 2, 0, ['taxes101', 'financial_literacy', 'small_biz_money'], ''],
  ['fin_counsel', 'Financial or credit counselor', 'money', 'SEC', 4, 1, ['credit_debt', 'financial_literacy', 'investing_basics', 'money_basics'], ''],
  ['aid_advisor', 'Financial aid assistant', 'money', 'CSE', 4, 0, ['college_pay', 'financial_literacy'], 'g'],
  ['teacher', 'Elementary school teacher', 'education', 'SAC', 4, 3, ['praxis5001', 'praxis_plt', 'praxis5752', 'praxis5205', 'for890'], 'g'],
  ['sped', 'Special education teacher', 'education', 'SAI', 4, 3, ['praxis5355', 'autism', 'praxis_plt', 'nbpts_ens'], 'g'],
  ['esl', 'ESL / English learner teacher', 'education', 'SAC', 4, 3, ['praxis5362', 'praxis_plt', 'citizenship'], 'g'],
  ['gifted', 'Gifted and talented teacher', 'education', 'SAI', 4, 3, ['praxis5358', 'nbpts_ens', 'nbpts_ens_portfolio', 'nbpts_gifted'], 'g'],
  ['reading', 'Reading specialist or interventionist', 'education', 'SAI', 5, 3, ['praxis5205', 'for890', 'praxis5001'], 'g'],
  ['principal', 'Assistant principal or principal', 'education', 'ESC', 5, 3, ['praxis5412', 'management', 'leadership'], 'g'],
  ['para', 'Teacher assistant (paraprofessional)', 'education', 'SCA', 1, 0, ['praxis5752', 'autism', 'praxis5355', 'workkeys'], 'ge'],
  ['sub', 'Substitute teacher', 'education', 'SAE', 2, 0, ['praxis5752', 'praxis_plt', 'praxis5001'], 'ge'],
  ['tutor', 'Tutor', 'education', 'SIA', 1, 0, ['act', 'sat', 'praxis5752', 'workkeys'], 'e'],
  ['rbt', 'Registered behavior technician (RBT)', 'education', 'SIC', 1, 0, ['autism', 'praxis5355', 'mental_health'], ''],
  ['history_teacher', 'History or social studies teacher', 'education', 'SAE', 4, 3, ['black_history', 'praxis_plt', 'citizenship'], 'g'],
  ['museum', 'Museum, archive or library assistant', 'creative', 'CAS', 1, 0, ['black_history', 'publishing'], 'g'],
  ['video_editor', 'Video editor', 'creative', 'ARC', 3, 2, ['filmmaking', 'ai'], ''],
  ['prod_asst', 'Production assistant (film and TV)', 'creative', 'ARE', 1, 0, ['filmmaking'], 'e'],
  ['audio', 'Audio engineer or sound technician', 'creative', 'RAI', 2, 1, ['music', 'filmmaking'], ''],
  ['musician', 'Musician or music producer', 'creative', 'AES', 1, 3, ['music', 'entrepreneurship'], ''],
  ['writer', 'Writer or content writer', 'creative', 'AIE', 4, 2, ['publishing', 'ai'], ''],
  ['editor', 'Editor or proofreader', 'creative', 'ACE', 4, 1, ['publishing'], ''],
  ['postal', 'Postal Service mail carrier or clerk', 'public', 'CRS', 1, 0, ['civil_service', 'workkeys'], 'ge'],
  ['gov_clerk', 'Government office clerk', 'public', 'CES', 1, 0, ['civil_service', 'workkeys', 'citizenship'], 'ge'],
  ['eligibility', 'Eligibility interviewer (government programs)', 'public', 'CSE', 1, 0, ['civil_service', 'financial_literacy'], 'g'],
  ['police', 'Police officer', 'public', 'SRE', 1, 1, ['civil_service'], 'g'],
  ['firefighter', 'Firefighter', 'public', 'RSE', 1, 1, ['civil_service', 'ems'], 'g'],
  ['corrections', 'Correctional officer', 'public', 'RSC', 1, 0, ['civil_service'], 'g'],
  ['pastor', 'Pastor, minister or chaplain', 'community', 'SEA', 4, 3, ['ministry', 'leadership'], ''],
  ['nonprofit_admin', 'Church or nonprofit administrator', 'community', 'ECS', 3, 1, ['ministry', 'management', 'small_biz_money'], ''],
  ['case_aide', 'Social and human service assistant', 'community', 'SCE', 1, 1, ['community_health', 'mental_health', 'autism'], 'g'],
  ['immig_asst', 'Immigration services assistant or paralegal', 'community', 'CSE', 3, 1, ['citizenship'], ''],
  ['interpreter', 'Interpreter or translator', 'language', 'ASC', 4, 2, ['citizenship'], ''],
  ['bilingual_csr', 'Bilingual customer service representative', 'language', 'CES', 1, 0, ['citizenship', 'leadership'], 'e'],
].map(([id, t, f, code, edu, train, courses, fl]) => ({id, t, f, code, edu, train, courses, gov:fl.includes('g'), appr:fl.includes('a'), entry:fl.includes('e')}));
const JB_BY = Object.fromEntries(JB_JOBS.map(j => [j.id, j]));
/* A course with fewer than three jobs above gets these too, so every course has a job list. */
const JB_EXTRA = {act:['tutor', 'csr', 'admin_asst'], sat:['tutor', 'csr', 'admin_asst'], workkeys:['production', 'cdl', 'admin_asst'], citizenship:['gov_clerk', 'bilingual_csr', 'interpreter', 'immig_asst'],
  black_history:['history_teacher', 'museum', 'tutor'], ministry:['pastor', 'nonprofit_admin', 'case_aide'], publishing:['writer', 'editor', 'marketing'], music:['musician', 'audio', 'marketing'],
  filmmaking:['video_editor', 'prod_asst', 'marketing'], ai:['admin_asst', 'help_desk', 'data_analyst'], thinking:['admin_asst', 'help_desk', 'data_analyst'], prompting:['marketing', 'admin_asst', 'writer'], college_pay:['aid_advisor', 'fin_counsel', 'teller'], investing_basics:['fin_counsel', 'teller', 'bookkeeper'],
  money_basics:['teller', 'bookkeeper', 'retail'], credit_debt:['fin_counsel', 'teller', 'bookkeeper'], taxes101:['tax_prep', 'bookkeeper', 'owner'], ekg:['ekg', 'pct', 'med_asst'], biomed_tech:['biomed', 'ind_maint', 'help_desk'],
  respiratory:['resp_ther', 'pct', 'cna'], imaging:['rad_tech', 'patient_access', 'pct'], pt:['pta', 'cna', 'home_health'], ot:['ota', 'cna', 'home_health'], lab_tech:['lab_tech', 'phleb', 'med_asst'],
  dental_assistant:['dental_asst', 'patient_access', 'sterile'], pharmacy_tech:['pharm_tech', 'patient_access', 'cna'], surgical_tech:['surg_tech', 'sterile', 'pct'], ems:['emt', 'firefighter', 'pct'],
  carpentry:['carpenter', 'laborer', 'owner'], welding:['welder', 'production', 'ind_maint'], automotive:['auto_tech', 'diesel', 'cdl'], utility:['water_op', 'lineworker', 'gov_clerk'], hvac:['hvac', 'ind_maint', 'owner'],
  electrician:['electrician', 'elec_helper', 'lineworker'], plumbing:['plumber', 'plumb_helper', 'owner'], adn:['rn', 'lpn', 'cna'], bsn:['rn', 'lpn', 'cna'], rn_bsn:['rn', 'case_aide', 'chw'], rn:['rn', 'lpn', 'cna'],
  praxis5412:['principal', 'teacher', 'ops_manager'], praxis5358:['gifted', 'teacher', 'tutor'], praxis5362:['esl', 'teacher', 'bilingual_csr'], praxis5355:['sped', 'para', 'rbt'],
  nbpts_ens:['gifted', 'sped', 'teacher'], nbpts_ens_portfolio:['gifted', 'sped', 'teacher'], nbpts_gifted:['gifted', 'teacher', 'tutor'], for890:['reading', 'teacher', 'tutor'], praxis5205:['reading', 'teacher', 'tutor'],
  praxis5001:['teacher', 'sub', 'para'], praxis_plt:['teacher', 'sub', 'history_teacher'], praxis5752:['para', 'sub', 'teacher'], management:['ops_manager', 'proj_coord', 'principal'], leadership:['ops_manager', 'csr', 'sales'],
  project_management:['proj_coord', 'ops_manager', 'admin_asst'], entrepreneurship:['owner', 'sales', 'marketing'], small_biz_money:['owner', 'bookkeeper', 'nonprofit_admin'], financial_literacy:['fin_counsel', 'teller', 'bookkeeper'],
  autism:['rbt', 'para', 'sped'], mental_wellness:['case_aide', 'chw', 'rbt'], substance_recovery:['case_aide', 'chw', 'rbt'], billing_coding:['coder', 'patient_access', 'med_asst'], community_health:['chw', 'case_aide', 'patient_access'], cybersecurity:['cyber', 'network', 'help_desk'],
  data_analytics:['data_analyst', 'dba', 'proj_coord'], home_health:['home_health', 'cna', 'chw'], it_support:['help_desk', 'network', 'cloud'], long_term_care:['cna', 'home_health', 'lpn'], lpn:['lpn', 'cna', 'rn'],
  medical_assistant:['med_asst', 'phleb', 'patient_access'], patient_care_tech:['pct', 'cna', 'phleb'], sterile_processing:['sterile', 'surg_tech', 'cna'], web_dev:['web_dev', 'data_analyst', 'marketing'], medterm:['patient_access', 'coder', 'cna'], civil_service:['gov_clerk', 'postal', 'police']};
function jbForCourse(id){ const out = (JB_EXTRA[id] || []).slice(); JB_JOBS.forEach(j => { if (j.courses.includes(id) && !out.includes(j.id)) out.push(j.id); }); return out.map(k => JB_BY[k]).filter(Boolean); }

/* Free public job services (government or nonprofit). [label, url, what it does] */
const JB_SERVICES = [
  ['Find openings', [
    ['CareerOneStop Job Finder (U.S. Department of Labor)', 'https://www.careeronestop.org/Toolkit/Jobs/find-jobs.aspx', 'Searches millions of postings from employer sites and the state job banks. No sign-up.'],
    ['Your state job bank (all 50 states and territories)', 'https://www.careeronestop.org/JobSearch/FindJobs/state-job-banks.aspx', 'Every state runs a free job bank with local employers. Pick your state from this official list.'],
    ['USAJOBS', 'https://www.usajobs.gov/', 'Every federal civilian job in the U.S. and overseas.'],
    ['Apprenticeship.gov Job Finder', 'https://www.apprenticeship.gov/apprenticeship-job-finder', 'Paid apprenticeships: earn while you learn a trade or a career.'],
    ['USPS careers', 'https://about.usps.com/careers/', 'U.S. Postal Service jobs and the free Virtual Entry Assessment.']]],
  ['Free help near you', [
    ['American Job Center Finder', 'https://www.careeronestop.org/LocalHelp/AmericanJobCenters/find-american-job-centers.aspx', 'Free in-person help with job search, résumés, training money and computers. Call 1-877-872-5627.'],
    ['Job Corps', 'https://www.jobcorps.gov/', 'Free career training and housing for ages 16 to 24.'],
    ['Senior Community Service Employment Program (55+)', 'https://www.dol.gov/agencies/eta/seniors', 'Paid part-time training jobs for people 55 and older with low income.'],
    ['AmeriCorps', 'https://americorps.gov/', 'Paid national service with an education award.'],
    ['USA.gov: help with your job search', 'https://www.usa.gov/job-help', 'Government guide to finding work, unemployment and training.']]],
  ['Veterans and people with disabilities', [
    ['FedsHireVets', 'https://www.fedshirevets.gov/', 'Veterans\' preference and federal hiring paths for veterans.'],
    ['DOL Veterans\' Employment and Training Service', 'https://www.dol.gov/agencies/vets', 'Job help for veterans, transitioning service members and spouses.'],
    ['Ticket to Work (Social Security)', 'https://choosework.ssa.gov/', 'Free job services for people who get disability benefits.'],
    ['Job Accommodation Network', 'https://askjan.org/', 'Free answers about workplace accommodations and your rights.']]],
  ['Explore careers and pay', [
    ['O*NET Interest Profiler (My Next Move)', 'https://www.mynextmove.org/explore/ip', 'The Department of Labor\'s official interest profiler.'],
    ['CareerOneStop Salary Finder', 'https://www.careeronestop.org/Toolkit/Wages/find-salary.aspx', 'What a job pays in your state and city.'],
    ['Occupational Outlook Handbook (BLS)', 'https://www.bls.gov/ooh/', 'Pay, training and job outlook for hundreds of jobs.'],
    ['CareerOneStop license finder', 'https://www.careeronestop.org/Toolkit/Training/find-licenses.aspx', 'Which licenses your state requires for a job.'],
    ['CareerOneStop certification finder', 'https://www.careeronestop.org/Toolkit/Training/find-certifications.aspx', 'Industry certifications employers ask for.']]],
];

/* ---------- Saved state: S.jobs ---------- */
function jbS(){
  const d = {profile:{where:'', radius:'25', edu:'', train:'', titles:'', remote:false, veteran:false}, ip:null, apps:[], goal:5, searches:[]};
  if (!S.jobs || typeof S.jobs !== 'object') S.jobs = d;
  const J = S.jobs; J.profile = {...d.profile, ...(J.profile && typeof J.profile === 'object' ? J.profile : {})};
  if (!Array.isArray(J.apps)) J.apps = []; if (!Array.isArray(J.searches)) J.searches = []; if (!(J.goal >= 0)) J.goal = 5;
  if (J.ip && !(J.ip.r && typeof J.ip.r === 'object')) J.ip = null;
  return J;
}
const jbKid = () => typeof isU13 === 'function' && isU13();
const jbWhere = () => { const p = jbS().profile.where.trim(); if (p) return p; const pl = typeof myPlace === 'function' ? myPlace() : null; return pl && !pl.out ? pl.name : ''; };

/* ---------- Career match score ---------- */
const JB_AREAS = {
  R:[['Realistic', 'Realista'], ['Hands-on: building, fixing, tools, machines, the outdoors.', 'Práctico: construir, arreglar, herramientas, máquinas, aire libre.']],
  I:[['Investigative', 'Investigador'], ['Thinking: solving problems, science, data, figuring out why.', 'Pensar: resolver problemas, ciencia, datos, descubrir el porqué.']],
  A:[['Artistic', 'Artístico'], ['Creating: writing, music, video, design, new ideas.', 'Crear: escribir, música, video, diseño, ideas nuevas.']],
  S:[['Social', 'Social'], ['Helping: teaching, caring for, serving and guiding people.', 'Ayudar: enseñar, cuidar, servir y guiar a las personas.']],
  E:[['Enterprising', 'Emprendedor'], ['Leading: persuading, selling, starting and running things.', 'Liderar: convencer, vender, iniciar y dirigir cosas.']],
  C:[['Conventional', 'Convencional'], ['Organizing: records, numbers, schedules, accuracy, clear rules.', 'Organizar: registros, números, horarios, precisión, reglas claras.']]};
/* Six original McLearn statements per interest area, mixed so neighbors differ. */
const JB_ITEMS = [
  ['R', 'Repair a leaking pipe or a broken appliance', 'Reparar una tubería que gotea o un electrodoméstico'], ['I', 'Figure out why a computer network keeps dropping', 'Averiguar por qué una red de computadoras se cae'],
  ['A', 'Write a short story or song lyrics', 'Escribir un cuento o la letra de una canción'], ['S', 'Help a classmate understand a hard lesson', 'Ayudar a un compañero a entender una lección difícil'],
  ['E', 'Convince a group to try your plan', 'Convencer a un grupo de probar tu plan'], ['C', 'Keep a spreadsheet of supplies accurate and up to date', 'Mantener al día y sin errores una hoja de cálculo de materiales'],
  ['R', 'Build a deck, shed or piece of furniture', 'Construir una terraza, un cobertizo o un mueble'], ['I', 'Run an experiment and record what happens', 'Hacer un experimento y anotar lo que pasa'],
  ['A', 'Edit a video so it tells a story', 'Editar un video para que cuente una historia'], ['S', 'Care for someone who is sick or injured', 'Cuidar a alguien enfermo o herido'],
  ['E', 'Start a small business and sell a product', 'Empezar un pequeño negocio y vender un producto'], ['C', 'Process forms and check that every detail is correct', 'Procesar formularios y revisar que cada dato esté correcto'],
  ['R', 'Operate heavy equipment or drive a large truck', 'Manejar maquinaria pesada o un camión grande'], ['I', 'Study data to find a pattern nobody noticed', 'Estudiar datos para hallar un patrón que nadie vio'],
  ['A', 'Design a logo, flyer or web page', 'Diseñar un logo, un volante o una página web'], ['S', 'Teach a group of children a new skill', 'Enseñar una nueva habilidad a un grupo de niños'],
  ['E', 'Lead a team to finish a project on time', 'Dirigir un equipo para terminar un proyecto a tiempo'], ['C', 'Organize files, schedules or records', 'Organizar archivos, horarios o registros'],
  ['R', 'Wire a light switch or install a ceiling fan', 'Instalar un interruptor de luz o un ventilador de techo'], ['I', 'Diagnose what is wrong from the symptoms', 'Diagnosticar qué está mal a partir de los síntomas'],
  ['A', 'Perform music, act or speak in front of an audience', 'Tocar música, actuar o hablar frente a un público'], ['S', 'Listen to someone\'s problem and help them find support', 'Escuchar el problema de alguien y ayudarle a encontrar apoyo'],
  ['E', 'Negotiate a price or a deal', 'Negociar un precio o un acuerdo'], ['C', 'Balance a budget and track every dollar', 'Cuadrar un presupuesto y seguir cada dólar'],
  ['R', 'Work outdoors on a crew in all kinds of weather', 'Trabajar al aire libre en una cuadrilla con cualquier clima'], ['I', 'Learn how the human body or a machine works in detail', 'Aprender en detalle cómo funciona el cuerpo humano o una máquina'],
  ['A', 'Come up with a brand-new idea for a product or event', 'Inventar una idea nueva para un producto o un evento'], ['S', 'Serve people in your community or congregation', 'Servir a la gente de tu comunidad o congregación'],
  ['E', 'Speak up for your group at a meeting', 'Hablar en nombre de tu grupo en una reunión'], ['C', 'Follow a checklist exactly so nothing is missed', 'Seguir una lista al pie de la letra para que nada falte'],
  ['R', 'Weld, cut or shape metal', 'Soldar, cortar o dar forma al metal'], ['I', 'Write code or solve a hard math problem', 'Escribir código o resolver un problema difícil de matemáticas'],
  ['A', 'Take photos or make art', 'Tomar fotos o hacer arte'], ['S', 'Coach or mentor someone toward a goal', 'Entrenar o guiar a alguien hacia una meta'],
  ['E', 'Manage a store, office or department', 'Dirigir una tienda, una oficina o un departamento'], ['C', 'Enter data quickly and without mistakes', 'Ingresar datos rápido y sin errores'],
];
const JB_SCALE = [['Strongly dislike', 'Me disgusta mucho'], ['Dislike', 'Me disgusta'], ['Not sure', 'No estoy seguro'], ['Like', 'Me gusta'], ['Strongly like', 'Me gusta mucho']];
const JB_EDU = [['Still in school, no diploma yet', 'Aún en la escuela, sin diploma'], ['High school diploma or GED', 'Diploma de preparatoria o GED'], ['Certificate or short training program', 'Certificado o programa corto'], ['Associate degree', 'Título de asociado'], ['Bachelor\'s degree', 'Licenciatura'], ['Master\'s degree or higher', 'Maestría o más']];
const JB_TRAIN = [['A few weeks to a few months', 'Unas semanas o meses'], ['About 6 to 12 months', 'Entre 6 y 12 meses'], ['About 1 to 2 years', 'Entre 1 y 2 años'], ['Several years (apprenticeship or degree)', 'Varios años (aprendizaje o título)']];
const JB_IP = {i:0, a:[]};

function jbInterest(j){
  const J = jbS();
  if (J.ip) { const w = [1, .6, .35]; let s = 0, t = 0; j.code.split('').forEach((L, k) => { s += w[k] * (J.ip.r[L] || 0); t += w[k]; }); return Math.round(s / t * 100); }
  const cq = S.careerQuiz && Array.isArray(S.careerQuiz.top) ? S.careerQuiz.top : null;
  if (cq) { const k = cq.indexOf(j.f); return k === 0 ? 90 : k === 1 ? 78 : k === 2 ? 66 : 35; }
  return null;
}
function jbLearning(j){
  let best = 0, why = null;
  j.courses.forEach(id => { const c = byId(id); if (!c) return; const p = prog(id); const v = isDone(c) ? 100 : p.started || p.completed.length ? Math.min(95, 20 + Math.round(cpct(c) * .75)) : 0;
    if (v > best) { best = v; why = c; } });
  return {v:best, c:why};
}
function jbReady(j){
  const P = jbS().profile; if (P.edu === '' && P.train === '') return null;
  const parts = [];
  if (P.edu !== '') parts.push(Math.max(0, 100 - Math.max(0, j.edu - +P.edu) * 30));
  if (P.train !== '') parts.push(Math.max(0, 100 - Math.max(0, j.train - +P.train) * 35));
  return Math.round(parts.reduce((a, b) => a + b, 0) / parts.length);
}
function jbWant(j){ const t = jbS().profile.titles.toLowerCase().split(/[,;\n]+/).map(x => x.trim()).filter(x => x.length > 2);
  const h = (j.t + ' ' + jbField(j.f)).toLowerCase(); return t.some(w => h.includes(w) || w.split(/\s+/).filter(x => x.length > 3).some(x => h.includes(x))); }
function jbScore(j){
  const I1 = jbInterest(j), L = jbLearning(j), R = jbReady(j), parts = [];
  if (I1 !== null) parts.push([I1, .5]); parts.push([L.v, .2]); if (R !== null) parts.push([R, .3]);
  const tw = parts.reduce((a, p) => a + p[1], 0); let v = Math.round(parts.reduce((a, p) => a + p[0] * p[1], 0) / tw);
  const want = jbWant(j); if (want) v = Math.min(100, v + 10);
  if (I1 === null && R === null) v = Math.min(v, 60);
  return {v, I:I1, L, R, want};
}
const jbLabel = v => v >= 80 ? tx('Strong match', 'Muy compatible') : v >= 65 ? tx('Good match', 'Buena opción') : v >= 50 ? tx('Possible match', 'Posible opción') : tx('A stretch for now', 'Por ahora es un reto');
function jbRanked(filter){ return JB_JOBS.filter(j => !filter || filter(j)).map(j => ({j, s:jbScore(j)})).sort((a, b) => b.s.v - a.s.v || a.j.t.localeCompare(b.j.t)); }

/* ---------- Search links ---------- */
const enc = encodeURIComponent;
function jbLinks(q, where, o){
  o = o || {}; const W = where || '', pl = typeof myPlace === 'function' ? myPlace() : null, st = pl && !pl.out ? pl : null;
  const boards = [
    ['Indeed', `https://www.indeed.com/jobs?q=${enc(q)}&l=${enc(o.remote ? 'Remote' : W)}`],
    ['LinkedIn Jobs', `https://www.linkedin.com/jobs/search/?keywords=${enc(q)}&location=${enc(o.remote ? 'Remote' : W || 'United States')}`],
    ['Google job search', `https://www.google.com/search?q=${enc(q + (o.remote ? ' remote jobs' : ' jobs' + (W ? ' near ' + W : '')))}&ibp=htl;jobs`],
    ['ZipRecruiter', `https://www.ziprecruiter.com/jobs-search?search=${enc(q)}&location=${enc(o.remote ? 'Remote' : W)}`]];
  const pub = [
    ['CareerOneStop Job Finder', 'https://www.careeronestop.org/Toolkit/Jobs/find-jobs.aspx', true],
    [st ? `${st.name} job bank (from the official list)` : 'Your state job bank (official list)', 'https://www.careeronestop.org/JobSearch/FindJobs/state-job-banks.aspx', true]];
  if (o.appr) pub.push(['Apprenticeship.gov Job Finder', 'https://www.apprenticeship.gov/apprenticeship-job-finder', true]);
  const gov = [['USAJOBS (federal)', `https://www.usajobs.gov/Search/Results?k=${enc(q)}${W && !o.remote ? '&l=' + enc(W) : ''}`]];
  if (st && typeof GOV_JOBS === 'object' && GOV_JOBS[st.code]) gov.push([GOV_JOBS[st.code][0], GOV_JOBS[st.code][1], true]);
  else if (st && typeof usaGov === 'function') gov.push([`${st.name} government (USA.gov)`, usaGov(st), true]);
  gov.push(['City, county and school district postings (.gov search)', `https://www.google.com/search?q=${enc(q + ' jobs ' + (W || (st ? st.name : '')) + ' site:.gov')}`]);
  if (o.postal) gov.push(['USPS careers', 'https://about.usps.com/careers/', true]);
  return {boards, pub, gov};
}
function jbLinkList(q, where, o){
  const L = jbLinks(q, where, o), a = (r) => `<li>${ext(r[1], r[0])}${r[2] ? ` <span class="tiny muted">${esc(tx('(paste your search words)', '(pega tus palabras de búsqueda)'))}</span>` : ''}</li>`;
  return `<div class="jb-links">
    <div><h4>${esc(tx('Free public job services', 'Servicios públicos de empleo gratuitos'))}</h4><ul class="list small">${L.pub.map(a).join('')}</ul></div>
    <div><h4>${esc(tx('Government jobs', 'Empleos de gobierno'))}</h4><ul class="list small">${L.gov.map(a).join('')}</ul></div>
    <div><h4>${esc(tx('Job boards', 'Bolsas de trabajo'))}</h4><ul class="list small">${L.boards.map(a).join('')}</ul></div></div>
    <p class="row jb-copyrow"><button class="btn sm quiet" data-act="jbCopy" data-t="${esc(q)}">${esc(tx('Copy search words', 'Copiar palabras de búsqueda'))}: <b>${esc(q)}</b></button>${where ? `<span class="tiny muted">${esc(tx('Location', 'Ubicación'))}: ${esc(where)}</span>` : ''}</p>`;
}
A.jbCopy = b => copy(b.dataset.t, tx('Search words copied. Paste them into the site\'s search box.', 'Palabras copiadas. Pégalas en el buscador del sitio.'));
const jbQ = j => j.t.replace(/\s*\(.*?\)\s*/g, ' ').split(/ or |\//)[0].trim();

/* ---------- Job card ---------- */
const lc1 = t => t.replace(/^[A-Z][a-z]/, m => m.toLowerCase());
function jbCard(j, s, open){
  const W = jbWhere(), cs = j.courses.map(byId).filter(Boolean).slice(0, 4);
  const why = [];
  if (s.I !== null) why.push(tx(`interests ${s.I}%`, `intereses ${s.I}%`));
  why.push(s.L.c ? tx(`McLearn learning ${s.L.v}% (${s.L.c.title})`, `aprendizaje en McLearn ${s.L.v}% (${s.L.c.title})`) : tx('no related McLearn course started yet', 'aún no empiezas un curso relacionado'));
  if (s.R !== null) why.push(tx(`training fit ${s.R}%`, `preparación ${s.R}%`));
  if (s.want) why.push(tx('one of the jobs you want', 'uno de los empleos que buscas'));
  const tags = [j.gov ? tx('Government', 'Gobierno') : '', j.appr ? tx('Apprenticeships', 'Aprendizajes') : '', j.entry ? tx('Good first job', 'Buen primer empleo') : ''].filter(Boolean);
  return `<article class="band jb-card"><div class="jb-ch"><div class="jb-score" style="--p:${s.v}" role="img" aria-label="${esc(tx(`Compatibility ${s.v} percent`, `Compatibilidad ${s.v} por ciento`))}"><b>${s.v}%</b></div>
    <div><h3>${esc(j.t)}</h3><p class="small muted">${esc(jbField(j.f))} · <b>${esc(jbLabel(s.v))}</b></p>${tags.length ? `<p class="jb-tags">${tags.map(t => `<span>${esc(t)}</span>`).join('')}</p>` : ''}</div></div>
    <p class="tiny muted">${esc(tx('Why', 'Por qué'))}: ${esc(why.join(' · '))}. ${esc(tx('Usual start', 'Inicio usual'))}: ${esc(lc1(tx(JB_EDU[Math.max(1, j.edu)][0], JB_EDU[Math.max(1, j.edu)][1])))}; ${esc(lc1(tx(JB_TRAIN[j.train][0], JB_TRAIN[j.train][1])))}.</p>
    ${cs.length ? `<p class="small">${esc(tx('McLearn courses', 'Cursos de McLearn'))}: ${cs.map(c => `<a href="#course-${c.slug}">${esc(c.title)}</a>`).join(', ')}</p>` : ''}
    <details class="jb-find"${open ? ' open' : ''}><summary>${esc(tx('Find openings', 'Buscar vacantes'))}${W ? ' · ' + esc(W) : ''}</summary>${jbLinkList(jbQ(j), W, {appr:j.appr, postal:j.id === 'postal', remote:jbS().profile.remote})}</details>
    <div class="row jb-acts"><button class="btn sm quiet" data-act="jbSaveJob" data-j="${j.id}">${esc(tx('Save to my applications', 'Guardar en mis solicitudes'))}</button>${ext('https://www.onetonline.org/find/quick?s=' + enc(jbQ(j)), tx('What the job is like (O*NET)', 'Cómo es el empleo (O*NET)'))}${ext('https://www.careeronestop.org/Toolkit/Wages/find-salary.aspx', tx('Pay in my area', 'Salario en mi zona'))}</div></article>`;
}
A.jbSaveJob = b => { const j = JB_BY[b.dataset.j]; if (!j) return; const J = jbS();
  if (J.apps.some(a => a.title === j.t && a.status === 'saved' && !a.org)) { toast(tx('Already in your applications.', 'Ya está en tus solicitudes.')); return; }
  J.apps.unshift({id:uid(), title:j.t, org:'', link:'', status:'saved', date:localDay(), next:'', notes:''}); save(); toast(tx('Saved. Add the employer when you find an opening.', 'Guardado. Agrega el empleador cuando encuentres una vacante.')); };

/* ---------- Page pieces ---------- */
function jbHead(eyebrow, h, lead){ return `<header class="pagehead"><p class="eyebrow">${esc(eyebrow)}</p><h1 tabindex="-1">${esc(h)}</h1>${lead ? `<p class="muted lead">${esc(lead)}</p>` : ''}</header>`; }
function jbTabs(cur){
  const t = [['jobs', 'jobs', tx('Job Center', 'Centro de empleo')], ['careermatch', 'careermatch', tx('Match score', 'Compatibilidad')], ['jobsearch', 'jobsearch', tx('Search any job', 'Buscar empleo')],
    ['resume', 'resume', tx('Résumé', 'Currículum')], ['coverletter', 'coverletter', tx('Cover letter', 'Carta de presentación')], ['jobtracker', 'jobtracker', tx('Applications', 'Solicitudes')]];
  return `<nav class="jb-tabs noprint" aria-label="${esc(tx('Job Center', 'Centro de empleo'))}">${t.map(([k, i, l]) => `<a href="#${k}"${k === cur ? ' aria-current="page"' : ''}>${ico(I[i] ? i : 'jobs')}<span>${esc(l)}</span></a>`).join('')}</nav>`;
}
const jbKidNote = () => `<section class="band"><p>${esc(tx('The Job Center is for learners 13 and older. Ask a parent, guardian or teacher to help you explore careers with the career path quiz.', 'El Centro de empleo es para mayores de 13 años. Pide a un adulto que te ayude a explorar carreras con el cuestionario.'))}</p><a class="btn" href="#careers">${esc(tx('Discover your career path', 'Descubre tu camino profesional'))}</a></section>`;
const jbScam = () => `<p class="note small"><b>${esc(tx('Stay safe:', 'Cuídate:'))}</b> ${esc(tx('Real employers never charge you to apply, to train or to get hired, and never ask for your bank login or to cash a check for them. Give your Social Security number only after an offer, on the employer\'s official forms.', 'Los empleadores reales nunca cobran por solicitar, capacitar o contratar, ni piden tu acceso bancario o cobrar cheques por ellos. Da tu número de Seguro Social solo después de una oferta, en formularios oficiales.'))} ${ext('https://consumer.ftc.gov/articles/job-scams', tx('FTC: job scams', 'FTC: estafas de empleo'))}</p>`;
const jbFoot = () => `<p class="tiny muted">${esc(tx(`McLearn is independent and not affiliated with or endorsed by any employer, job board or government agency. Searches open the official sites in a new tab; McLearn does not see or store listings or applications. Links checked ${JB_CHECKED}.`, `McLearn es independiente y no está afiliado ni avalado por ningún empleador, bolsa de trabajo o agencia. Las búsquedas abren los sitios oficiales en otra pestaña; McLearn no ve ni guarda vacantes ni solicitudes. Enlaces revisados el ${JB_CHECKED}.`))}</p>`;
const jbOpt = (arr, v) => `<option value="">${esc(tx('Choose…', 'Elige…'))}</option>` + arr.map((o, k) => `<option value="${k}"${String(v) === String(k) ? ' selected' : ''}>${esc(tx(o[0], o[1]))}</option>`).join('');
function jbProfileForm(){
  const P = jbS().profile;
  return `<form class="form jb-prof" data-jbform="profile">
    <div><label for="jbWhere">${esc(tx('Where do you want to work? (city and state, or ZIP)', '¿Dónde quieres trabajar? (ciudad y estado, o código postal)'))}</label><input id="jbWhere" name="where" maxlength="60" value="${esc(P.where)}" placeholder="${esc(jbWhere() || 'Jackson, MS')}" autocomplete="postal-code"></div>
    <div><label for="jbTitles">${esc(tx('Jobs you want (optional, separate with commas)', 'Empleos que buscas (opcional, separados por comas)'))}</label><input id="jbTitles" name="titles" maxlength="160" value="${esc(P.titles)}" placeholder="${esc(tx('nurse aide, electrician', 'asistente de enfermería, electricista'))}"></div>
    <div><label for="jbEdu">${esc(tx('Your education so far', 'Tu educación hasta ahora'))}</label><select id="jbEdu" name="edu">${jbOpt(JB_EDU, P.edu)}</select></div>
    <div><label for="jbTrain">${esc(tx('How much training time can you give?', '¿Cuánto tiempo de formación puedes dar?'))}</label><select id="jbTrain" name="train">${jbOpt(JB_TRAIN, P.train)}</select></div>
    <div class="jb-checks"><label class="check"><input type="checkbox" name="remote"${P.remote ? ' checked' : ''}><span>${esc(tx('Show remote jobs', 'Mostrar empleos remotos'))}</span></label><label class="check"><input type="checkbox" name="veteran"${P.veteran ? ' checked' : ''}><span>${esc(tx('I am a veteran or military spouse', 'Soy veterano o cónyuge militar'))}</span></label></div>
    <div style="align-self:end"><button class="btn">${esc(tx('Save my job profile', 'Guardar mi perfil'))}</button></div></form>`;
}

/* ---------- #jobs: Job Center ---------- */
V.jobs = () => {
  const head = jbHead(tx('Jobs and careers', 'Empleos y carreras'), tx('Job Center', 'Centro de empleo'), tx('Find jobs that fit you: local, state, federal and remote. Get a compatibility score for every job, search any job across the free public job services, and build your résumé and cover letter.', 'Encuentra empleos a tu medida: locales, estatales, federales y remotos. Obtén un puntaje de compatibilidad, busca cualquier empleo en los servicios públicos gratuitos y crea tu currículum y carta.'));
  if (jbKid()) return head + jbKidNote();
  const J = jbS(), W = jbWhere(), ranked = jbRanked(), top = ranked.slice(0, 8);
  const hasI = !!J.ip || !!(S.careerQuiz && S.careerQuiz.top);
  const mine = courses.filter(c => prog(c.id).started || prog(c.id).completed.length).slice(0, 6);
  const steps = `<div class="st-grid jb-steps">
    <a class="st-tile" href="#careermatch"><span class="st-ico" aria-hidden="true">${ico('careermatch')}</span><b>${esc(tx('1. Get your match score', '1. Tu puntaje de compatibilidad'))}</b><small>${esc(J.ip ? tx(`Your interest code: ${J.ip.code}`, `Tu código de intereses: ${J.ip.code}`) : tx('36 quick statements, about 5 minutes', '36 frases rápidas, unos 5 minutos'))}</small></a>
    <a class="st-tile" href="#resume"><span class="st-ico" aria-hidden="true">${ico('resume')}</span><b>${esc(tx('2. Build your résumé', '2. Crea tu currículum'))}</b><small>${esc(tx('Step by step, with a live preview', 'Paso a paso, con vista previa'))}</small></a>
    <a class="st-tile" href="#coverletter"><span class="st-ico" aria-hidden="true">${ico('coverletter')}</span><b>${esc(tx('3. Write a cover letter', '3. Escribe tu carta'))}</b><small>${esc(tx('Built from your résumé for each job', 'Hecha con tu currículum para cada empleo'))}</small></a>
    <a class="st-tile" href="#jobsearch"><span class="st-ico" aria-hidden="true">${ico('jobsearch')}</span><b>${esc(tx('4. Search any job', '4. Busca cualquier empleo'))}</b><small>${esc(tx('Every free public job service at once', 'Todos los servicios públicos a la vez'))}</small></a>
    <a class="st-tile" href="#jobtracker"><span class="st-ico" aria-hidden="true">${ico('jobtracker')}</span><b>${esc(tx('5. Track applications', '5. Sigue tus solicitudes'))}</b><small>${esc(tx(`${J.apps.length} saved · goal ${J.goal} a week`, `${J.apps.length} guardadas · meta ${J.goal} por semana`))}</small></a></div>`;
  const prof = `<section class="sec band" aria-labelledby="jbp"><h2 id="jbp">${esc(tx('My job profile', 'Mi perfil de empleo'))}</h2><p class="small muted">${esc(tx('Your matches use this, your interest profile and the McLearn courses you are taking. It stays with your saved progress.', 'Tus coincidencias usan esto, tu perfil de intereses y tus cursos de McLearn. Se guarda con tu progreso.'))}</p>${jbProfileForm()}</section>`;
  const matches = `<section class="sec" aria-labelledby="jbm"><div class="st-hrow"><h2 id="jbm">${esc(tx('Jobs that fit you best', 'Los empleos que mejor te quedan'))}</h2><a class="link small" href="#careermatch">${esc(tx('See all scores', 'Ver todos los puntajes'))}</a></div>
    ${hasI ? '' : `<p class="note small">${esc(tx('These are rough until you take the career match score. Your scores get sharper with your interests and job profile.', 'Son aproximados hasta que hagas el puntaje de compatibilidad. Mejoran con tus intereses y tu perfil.'))} <a href="#careermatch">${esc(tx('Take it now', 'Hazlo ahora'))}</a></p>`}
    <div class="jb-grid">${top.map((x, k) => jbCard(x.j, x.s, false)).join('')}</div></section>`;
  const gov = `<section class="sec band" aria-labelledby="jbg"><h2 id="jbg">${esc(tx('Government jobs that fit you', 'Empleos de gobierno a tu medida'))}</h2>
    <ul class="list">${ranked.filter(x => x.j.gov).slice(0, 5).map(x => `<li><b>${esc(x.j.t)}</b> <span class="small muted">${x.s.v}%</span> · ${ext(`https://www.usajobs.gov/Search/Results?k=${enc(jbQ(x.j))}${W ? '&l=' + enc(W) : ''}`, tx('USAJOBS', 'USAJOBS'))} · ${ext(`https://www.google.com/search?q=${enc(jbQ(x.j) + ' jobs ' + W + ' site:.gov')}`, tx('state, city and county', 'estado, ciudad y condado'))}</li>`).join('')}</ul>
    <p class="row"><a class="btn quiet" href="#govjobs">${esc(tx('Government jobs in my state', 'Empleos de gobierno en mi estado'))}</a>${J.profile.veteran ? ext('https://www.fedshirevets.gov/', 'FedsHireVets') : ''}</p></section>`;
  const fromCourses = mine.length ? `<section class="sec band" aria-labelledby="jbc"><h2 id="jbc">${esc(tx('Jobs from my courses', 'Empleos de mis cursos'))}</h2><ul class="list">${mine.map(c => `<li><a href="#jobsfor/${c.id}">${esc(c.title)}</a>: <span class="small">${esc(jbForCourse(c.id).slice(0, 3).map(j => j.t).join(', '))}</span></li>`).join('')}</ul></section>` : '';
  const svc = `<section class="sec band" aria-labelledby="jbs"><h2 id="jbs">${esc(tx('Free public job services', 'Servicios públicos de empleo gratuitos'))}</h2>${JB_SERVICES.map(([h, rows]) => `<h3>${esc(h)}</h3><ul class="list small">${rows.map(r => `<li>${ext(r[1], r[0])}<br><span class="muted">${esc(r[2])}</span></li>`).join('')}</ul>`).join('')}</section>`;
  return head + jbTabs('jobs') + steps + prof + matches + gov + fromCourses + svc + jbScam() + jbFoot();
};
document.addEventListener('submit', e => {
  const f = e.target; if (f.dataset.jbform !== 'profile') return; e.preventDefault();
  const d = Object.fromEntries(new FormData(f)), P = jbS().profile;
  P.where = String(d.where || '').trim().slice(0, 60); P.titles = String(d.titles || '').trim().slice(0, 160); P.edu = d.edu || ''; P.train = d.train || '';
  P.remote = !!d.remote; P.veteran = !!d.veteran; save(); log('Saved job profile'); redraw(); toast(tx('Job profile saved. Your matches are updated.', 'Perfil guardado. Tus coincidencias se actualizaron.'));
});

/* ---------- #careermatch ---------- */
V.careermatch = () => {
  const head = jbHead(tx('Jobs and careers', 'Empleos y carreras'), tx('Career match score', 'Puntaje de compatibilidad profesional'), tx('Rate 36 activities. McLearn finds your top interest areas, then scores how compatible you are with each job using your interests, the McLearn courses you are taking and the training time you have.', 'Califica 36 actividades. McLearn encuentra tus áreas de interés y calcula tu compatibilidad con cada empleo según tus intereses, tus cursos y tu tiempo de formación.'));
  if (jbKid()) return head + jbKidNote();
  const J = jbS(), n = JB_ITEMS.length;
  if (JB_IP.i < n && (JB_IP.run || !J.ip)) {
    const it = JB_ITEMS[JB_IP.i], p = Math.round(JB_IP.i / n * 100);
    return head + jbTabs('careermatch') + `<section class="band cq jb-ip" aria-labelledby="jbq"><p class="small muted">${esc(tx(`Statement ${JB_IP.i + 1} of ${n}`, `Frase ${JB_IP.i + 1} de ${n}`))}</p>
      <div class="cq-bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${p}" aria-label="${esc(tx('Progress', 'Avance'))}"><i style="width:${p}%"></i></div>
      <p class="small">${esc(tx('How much would you enjoy this? Don\'t worry about training or pay.', '¿Cuánto disfrutarías esto? No pienses en la formación ni el sueldo.'))}</p>
      <h2 id="jbq">${esc(tx(it[1], it[2]))}</h2>
      <div class="cq-opts jb-scale">${JB_SCALE.map((s, k) => `<button class="btn quiet cq-opt${JB_IP.a[JB_IP.i] === k ? ' on' : ''}" data-act="jbIp" data-k="${k}">${esc(tx(s[0], s[1]))}</button>`).join('')}</div>
      <div class="row">${JB_IP.i > 0 ? `<button class="btn quiet sm" data-act="jbIpBack">${esc(tx('Previous', 'Anterior'))}</button>` : ''}${J.ip ? `<button class="btn quiet sm" data-act="jbIpCancel">${esc(tx('Keep my last results', 'Conservar mis resultados'))}</button>` : ''}</div></section>
      <p class="tiny muted">${esc(tx('Exploration only, not a test you pass or fail. McLearn\'s own statements, built on the six Holland interest areas the U.S. Department of Labor also uses.', 'Solo para explorar, no se aprueba ni se reprueba. Frases propias de McLearn, basadas en las seis áreas de interés de Holland.'))}</p>`;
  }
  const r = J.ip.r, order = Object.keys(JB_AREAS).sort((a, b) => r[b] - r[a]);
  const bars = `<div class="jb-bars">${order.map(L => `<div class="jb-bar"><span><b>${esc(tx(JB_AREAS[L][0][0], JB_AREAS[L][0][1]))}</b> <small class="muted">${esc(tx(JB_AREAS[L][1][0], JB_AREAS[L][1][1]))}</small></span><i style="--w:${Math.round(r[L] * 100)}%" aria-hidden="true"></i><em>${Math.round(r[L] * 100)}</em></div>`).join('')}</div>`;
  const ranked = jbRanked(), fields = {};
  ranked.forEach(x => { (fields[x.j.f] = fields[x.j.f] || []).push(x.s.v); });
  const fieldTop = Object.entries(fields).map(([f, v]) => [f, Math.round(v.slice(0, 3).reduce((a, b) => a + b, 0) / Math.min(3, v.length))]).sort((a, b) => b[1] - a[1]).slice(0, 5);
  const P = J.profile;
  return head + jbTabs('careermatch') + `<section class="sec band" aria-labelledby="jbr" id="jbres" tabindex="-1"><h2 id="jbr">${esc(tx(`Your interest code: ${J.ip.code}`, `Tu código de intereses: ${J.ip.code}`))}</h2>
    <p class="small">${esc(tx('Your top three areas, in order. Jobs that share them tend to feel like a good fit.', 'Tus tres áreas principales, en orden. Los empleos que las comparten suelen sentirse bien.'))} <span class="muted">${esc(tx('Taken', 'Hecho'))} ${esc(J.ip.date)}</span></p>${bars}
    <div class="row"><button class="btn quiet sm" data-act="jbIpAgain">${esc(tx('Take it again', 'Hacerlo de nuevo'))}</button>${ext('https://www.mynextmove.org/explore/ip', tx('Also try the official O*NET Interest Profiler', 'Prueba también el perfil oficial de O*NET'))}</div></section>
    ${P.edu === '' || P.train === '' ? `<p class="note small">${esc(tx('Add your education and training time to your job profile so the score knows what you can start now.', 'Agrega tu educación y tiempo de formación a tu perfil para que el puntaje sepa qué puedes empezar ya.'))} <a href="#jobs">${esc(tx('Edit my job profile', 'Editar mi perfil'))}</a></p>` : ''}
    <section class="sec band" aria-labelledby="jbf"><h2 id="jbf">${esc(tx('Career fields for you', 'Campos profesionales para ti'))}</h2><ol class="jb-fields">${fieldTop.map(([f, v]) => `<li><b>${esc(jbField(f))}</b> <span class="jb-pill">${v}%</span></li>`).join('')}</ol></section>
    <section class="sec" aria-labelledby="jbt"><h2 id="jbt">${esc(tx('Your most compatible jobs', 'Tus empleos más compatibles'))}</h2><div class="jb-grid">${ranked.slice(0, 10).map(x => jbCard(x.j, x.s)).join('')}</div></section>
    <section class="sec band" aria-labelledby="jba"><h2 id="jba">${esc(tx(`Every job, scored (${ranked.length})`, `Todos los empleos con puntaje (${ranked.length})`))}</h2><div class="tablewrap"><table><thead><tr><th scope="col">${esc(tx('Job', 'Empleo'))}</th><th scope="col">${esc(tx('Field', 'Campo'))}</th><th scope="col">${esc(tx('Score', 'Puntaje'))}</th><th scope="col">${esc(tx('Code', 'Código'))}</th></tr></thead><tbody>
      ${ranked.map(x => `<tr><td>${esc(x.j.t)}</td><td>${esc(jbField(x.j.f))}</td><td><b>${x.s.v}%</b> <span class="tiny muted">${esc(jbLabel(x.s.v))}</span></td><td>${esc(x.j.code)}</td></tr>`).join('')}</tbody></table></div></section>
    <div class="note small"><b>${esc(tx('How the score works:', 'Cómo funciona el puntaje:'))}</b> ${esc(tx('half comes from how well the job\'s interest areas match yours, a fifth from your progress in related McLearn courses, and the rest from whether your education and training time fit how people usually start. Jobs you list in your profile get a small boost. Job interest codes are McLearn estimates; O*NET lists the official ones. This is a guide for exploring, not a prediction or a hiring test.', 'la mitad viene de cuánto coinciden las áreas de interés del empleo con las tuyas, una quinta parte de tu avance en cursos relacionados de McLearn y el resto de si tu educación y tiempo de formación encajan con cómo se empieza. Los empleos que anotas en tu perfil suben un poco. Los códigos son estimaciones de McLearn; O*NET tiene los oficiales. Es una guía, no una predicción ni una prueba de contratación.'))}</div>` + jbFoot();
};
A.jbIp = b => { JB_IP.run = true; JB_IP.a[JB_IP.i] = +b.dataset.k; JB_IP.a.length = JB_IP.i + 1; JB_IP.i++;
  if (JB_IP.i >= JB_ITEMS.length) { const sum = {}, cnt = {}; JB_ITEMS.forEach((it, k) => { sum[it[0]] = (sum[it[0]] || 0) + JB_IP.a[k]; cnt[it[0]] = (cnt[it[0]] || 0) + 1; });
    const r = {}; Object.keys(JB_AREAS).forEach(L => r[L] = +(sum[L] / (cnt[L] * 4)).toFixed(3));
    const code = Object.keys(r).sort((a, b) => r[b] - r[a]).slice(0, 3).join('');
    jbS().ip = {r, code, a:JB_IP.a.slice(), date:localDay()}; JB_IP.run = false; log('Career match score: ' + code); save(); }
  redraw(); const t = $(JB_IP.i >= JB_ITEMS.length ? '#jbres' : '#jbq'); if (t) { t.setAttribute('tabindex', '-1'); t.focus(); } };
A.jbIpBack = () => { if (JB_IP.i > 0) JB_IP.i--; redraw(); const t = $('#jbq'); if (t) { t.setAttribute('tabindex', '-1'); t.focus(); } };
A.jbIpAgain = () => { JB_IP.i = 0; JB_IP.a = []; JB_IP.run = true; redraw(); const t = $('#jbq'); if (t) { t.setAttribute('tabindex', '-1'); t.focus(); } };
A.jbIpCancel = () => { JB_IP.i = JB_ITEMS.length; JB_IP.run = false; redraw(); };

/* ---------- #jobsearch ---------- */
const JB_SRCH = {q:'', where:null, remote:false, appr:false};
V.jobsearch = () => {
  const head = jbHead(tx('Jobs and careers', 'Empleos y carreras'), tx('Search any job', 'Buscar cualquier empleo'), tx('Type any job, skill or employer. McLearn builds the search for every free public job service, government job site and major job board, so one search covers them all.', 'Escribe cualquier empleo, habilidad o empleador. McLearn arma la búsqueda para cada servicio público, sitio de gobierno y bolsa de trabajo.'));
  if (jbKid()) return head + jbKidNote();
  const J = jbS(), W = JB_SRCH.where === null ? jbWhere() : JB_SRCH.where;
  const form = `<form class="form jb-sform" data-jbform="search" role="search"><div><label for="jbsq">${esc(tx('Job, skill or employer', 'Empleo, habilidad o empleador'))}</label><input id="jbsq" name="q" maxlength="80" value="${esc(JB_SRCH.q)}" placeholder="${esc(tx('for example: pharmacy technician', 'por ejemplo: técnico de farmacia'))}" required></div>
    <div><label for="jbsw">${esc(tx('Where', 'Dónde'))}</label><input id="jbsw" name="where" maxlength="60" value="${esc(W)}" placeholder="${esc(tx('City, state or ZIP', 'Ciudad, estado o código postal'))}"></div>
    <div class="jb-checks"><label class="check"><input type="checkbox" name="remote"${JB_SRCH.remote ? ' checked' : ''}><span>${esc(tx('Remote only', 'Solo remoto'))}</span></label><label class="check"><input type="checkbox" name="appr"${JB_SRCH.appr ? ' checked' : ''}><span>${esc(tx('Include apprenticeships', 'Incluir aprendizajes'))}</span></label></div>
    <div style="align-self:end"><button class="btn">${ico('jobsearch')}<span>${esc(tx('Search', 'Buscar'))}</span></button></div></form>`;
  const res = JB_SRCH.q ? `<section class="sec band" aria-labelledby="jbsr" id="jbsres" tabindex="-1"><h2 id="jbsr">${esc(tx(`Open "${JB_SRCH.q}" on each site`, `Abrir "${JB_SRCH.q}" en cada sitio`))}</h2>${jbLinkList(JB_SRCH.q, W, {remote:JB_SRCH.remote, appr:JB_SRCH.appr, postal:/postal|usps|mail carrier/i.test(JB_SRCH.q)})}
    <div class="row"><button class="btn sm quiet" data-act="jbSaveSearch">${esc(tx('Save this search', 'Guardar esta búsqueda'))}</button>${ext('https://www.onetonline.org/find/quick?s=' + enc(JB_SRCH.q), tx('Learn about this job (O*NET)', 'Conoce este empleo (O*NET)'))}</div>
    ${(() => { const like = JB_JOBS.filter(j => (j.t + ' ' + jbField(j.f)).toLowerCase().includes(JB_SRCH.q.toLowerCase().split(/\s+/)[0] || '~')).slice(0, 3); return like.length ? `<p class="small">${esc(tx('McLearn courses for this:', 'Cursos de McLearn para esto:'))} ${[...new Set(like.flatMap(j => j.courses))].map(byId).filter(Boolean).slice(0, 4).map(c => `<a href="#course-${c.slug}">${esc(c.title)}</a>`).join(', ')}</p>` : ''; })()}</section>` : '';
  const saved = J.searches.length ? `<section class="sec band"><h2>${esc(tx('My saved searches', 'Mis búsquedas guardadas'))}</h2><ul class="list">${J.searches.map((s, k) => `<li><button class="link ilink" data-act="jbRunSearch" data-k="${k}">${esc(s.q)}${s.where ? ' · ' + esc(s.where) : ''}${s.remote ? ' · ' + esc(tx('remote', 'remoto')) : ''}</button> <button class="btn sm quiet" data-act="jbDelSearch" data-k="${k}" aria-label="${esc(tx('Remove', 'Quitar'))} ${esc(s.q)}">${esc(tx('Remove', 'Quitar'))}</button></li>`).join('')}</ul></section>` : '';
  const ideas = `<section class="sec band"><h2>${esc(tx('Quick searches', 'Búsquedas rápidas'))}</h2><div class="jb-chips">${jbRanked().slice(0, 12).map(x => `<button class="btn sm quiet" data-act="jbQuick" data-q="${esc(jbQ(x.j))}" data-a="${x.j.appr ? 1 : 0}">${esc(jbQ(x.j))}</button>`).join('')}</div><p class="tiny muted">${esc(tx('Your best matches, from your career match score.', 'Tus mejores coincidencias, según tu puntaje.'))}</p></section>`;
  const tips = `<section class="sec band"><h2>${esc(tx('Search like a pro', 'Busca como profesional'))}</h2><ul class="list small">
    <li>${esc(tx('Try two or three job titles for the same work (for example: "medical assistant", "clinical assistant", "patient care assistant").', 'Prueba dos o tres nombres para el mismo trabajo (por ejemplo: "asistente médico", "asistente clínico").'))}</li>
    <li>${esc(tx('Search your skills too ("forklift", "Excel", "bilingual Spanish"), not only titles.', 'Busca también tus habilidades ("montacargas", "Excel", "bilingüe"), no solo puestos.'))}</li>
    <li>${esc(tx('Government jobs post closing dates. Apply early and answer every question in the announcement.', 'Los empleos de gobierno tienen fecha de cierre. Solicita pronto y responde cada pregunta del anuncio.'))}</li>
    <li>${esc(tx('Match each résumé to the posting: use the Job posting check in the résumé builder.', 'Ajusta cada currículum a la vacante con la revisión de vacante del creador de currículum.'))} <a href="#resume">${esc(tx('Open the résumé builder', 'Abrir el creador de currículum'))}</a></li>
    <li>${esc(tx('Your local American Job Center helps for free, in person.', 'Tu American Job Center local ayuda gratis y en persona.'))} ${ext('https://www.careeronestop.org/LocalHelp/AmericanJobCenters/find-american-job-centers.aspx', tx('Find one near you', 'Encuentra uno cerca'))}</li></ul></section>`;
  return head + jbTabs('jobsearch') + `<section class="band">${form}</section>` + res + ideas + saved + tips + jbScam() + jbFoot();
};
document.addEventListener('submit', e => {
  const f = e.target; if (f.dataset.jbform !== 'search') return; e.preventDefault(); const d = Object.fromEntries(new FormData(f));
  JB_SRCH.q = String(d.q || '').trim().slice(0, 80); JB_SRCH.where = String(d.where || '').trim().slice(0, 60); JB_SRCH.remote = !!d.remote; JB_SRCH.appr = !!d.appr;
  redraw(); const t = $('#jbsres'); if (t) t.focus();
});
A.jbQuick = b => { JB_SRCH.q = b.dataset.q; JB_SRCH.appr = b.dataset.a === '1'; redraw(); const t = $('#jbsres'); if (t) t.focus(); };
A.jbSaveSearch = () => { const J = jbS(), s = {q:JB_SRCH.q, where:JB_SRCH.where === null ? jbWhere() : JB_SRCH.where, remote:JB_SRCH.remote, appr:JB_SRCH.appr};
  if (!s.q) return; if (!J.searches.some(x => x.q === s.q && x.where === s.where && x.remote === s.remote)) J.searches.unshift(s); J.searches = J.searches.slice(0, 20); save(); redraw(); toast(tx('Search saved.', 'Búsqueda guardada.')); };
A.jbRunSearch = b => { const s = jbS().searches[+b.dataset.k]; if (!s) return; Object.assign(JB_SRCH, s); redraw(); const t = $('#jbsres'); if (t) t.focus(); };
A.jbDelSearch = b => { jbS().searches.splice(+b.dataset.k, 1); save(); redraw(); };

/* ---------- #jobtracker ---------- */
const JB_STAT = [['saved', 'Saved', 'Guardado'], ['applied', 'Applied', 'Solicitado'], ['interview', 'Interview', 'Entrevista'], ['offer', 'Offer', 'Oferta'], ['closed', 'Not selected', 'No seleccionado']];
const jbWeekStart = () => { const d = new Date(); d.setHours(0, 0, 0, 0); d.setDate(d.getDate() - d.getDay()); return localDay(d); };
V.jobtracker = () => {
  const head = jbHead(tx('Jobs and careers', 'Empleos y carreras'), tx('My job applications', 'Mis solicitudes de empleo'), tx('Keep every job you save or apply for in one place, with the next step and a weekly goal.', 'Guarda cada empleo en un solo lugar, con el siguiente paso y una meta semanal.'));
  if (jbKid()) return head + jbKidNote();
  const J = jbS(), wk = jbWeekStart(), thisWeek = J.apps.filter(a => a.status !== 'saved' && (a.applied || '') >= wk).length, p = J.goal ? Math.min(100, Math.round(thisWeek / J.goal * 100)) : 0;
  const counts = JB_STAT.map(([k, en, es]) => `<div class="stat"><span>${esc(tx(en, es))}</span><b>${J.apps.filter(a => a.status === k).length}</b></div>`).join('');
  const form = `<form class="form" data-jbform="app"><div><label for="jaT">${esc(tx('Job title', 'Puesto'))}</label><input id="jaT" name="title" maxlength="100" required></div><div><label for="jaO">${esc(tx('Employer', 'Empleador'))}</label><input id="jaO" name="org" maxlength="100"></div>
    <div><label for="jaL">${esc(tx('Link to the posting', 'Enlace a la vacante'))}</label><input id="jaL" name="link" type="url" maxlength="400" placeholder="https://"></div><div><label for="jaS">${esc(tx('Status', 'Estado'))}</label><select id="jaS" name="status">${JB_STAT.map(([k, en, es]) => `<option value="${k}">${esc(tx(en, es))}</option>`).join('')}</select></div>
    <div><label for="jaN">${esc(tx('Next step and date', 'Siguiente paso y fecha'))}</label><input id="jaN" name="next" maxlength="120" placeholder="${esc(tx('Follow up on Friday', 'Dar seguimiento el viernes'))}"></div><div style="align-self:end"><button class="btn">${esc(tx('Add', 'Agregar'))}</button></div></form>`;
  const rows = J.apps.map(a => `<tr><td><b>${a.link && /^https:\/\//.test(a.link) ? ext(a.link, a.title) : esc(a.title)}</b>${a.org ? `<br><span class="small muted">${esc(a.org)}</span>` : ''}</td>
    <td><label class="sr" for="st${a.id}">${esc(tx('Status', 'Estado'))}</label><select id="st${a.id}" data-act="jbAppStatus" data-id="${a.id}">${JB_STAT.map(([k, en, es]) => `<option value="${k}"${a.status === k ? ' selected' : ''}>${esc(tx(en, es))}</option>`).join('')}</select></td>
    <td class="small">${esc(a.next || '')}${a.applied ? `<br><span class="tiny muted">${esc(tx('Applied', 'Solicitado'))} ${esc(a.applied)}</span>` : ''}</td>
    <td><a class="btn sm quiet" href="#coverletter" data-act="jbLetterFor" data-id="${a.id}">${esc(tx('Cover letter', 'Carta'))}</a> <button class="btn sm quiet" data-act="jbAppDel" data-id="${a.id}">${esc(tx('Remove', 'Quitar'))}</button></td></tr>`).join('');
  return head + jbTabs('jobtracker') + `<section class="sec band"><h2>${esc(tx('This week', 'Esta semana'))}</h2><div class="row jb-week">${typeof ring === 'function' ? ring(p, tx(`${thisWeek} of ${J.goal} applications this week`, `${thisWeek} de ${J.goal} solicitudes esta semana`), 'lg') : ''}<div><b class="bignum">${thisWeek}<small>/${J.goal}</small></b><span class="muted small">${esc(tx('applications this week', 'solicitudes esta semana'))}</span>
    <form class="row" data-jbform="goal"><label for="jbGoal" class="small">${esc(tx('Weekly goal', 'Meta semanal'))}</label><input id="jbGoal" name="goal" type="number" min="0" max="50" value="${J.goal}" style="width:5em"><button class="btn sm quiet">${esc(tx('Save', 'Guardar'))}</button></form></div></div><div class="stats jb-stats">${counts}</div></section>
    <section class="sec band"><h2>${esc(tx('Add a job', 'Agregar un empleo'))}</h2>${form}</section>
    <section class="sec band"><h2>${esc(tx('My list', 'Mi lista'))}</h2>${J.apps.length ? `<div class="tablewrap"><table class="jb-table"><thead><tr><th scope="col">${esc(tx('Job', 'Empleo'))}</th><th scope="col">${esc(tx('Status', 'Estado'))}</th><th scope="col">${esc(tx('Next step', 'Siguiente paso'))}</th><th scope="col"><span class="sr">${esc(tx('Actions', 'Acciones'))}</span></th></tr></thead><tbody>${rows}</tbody></table></div>` : `<p class="muted">${esc(tx('Nothing yet. Save jobs from your matches or add one here.', 'Aún nada. Guarda empleos de tus coincidencias o agrega uno aquí.'))}</p>`}</section>
    <section class="sec band"><h2>${esc(tx('After you apply', 'Después de solicitar'))}</h2><ul class="list small"><li>${esc(tx('Follow up by email about a week after applying, unless the posting says not to.', 'Da seguimiento por correo una semana después, salvo que la vacante diga lo contrario.'))}</li><li>${esc(tx('Before an interview, practice telling three short stories: a problem you solved, a time you helped a customer or teammate, and something you learned fast.', 'Antes de una entrevista, practica tres historias: un problema que resolviste, una vez que ayudaste a alguien y algo que aprendiste rápido.'))}</li><li>${esc(tx('Send a thank-you note within a day of every interview.', 'Envía una nota de agradecimiento el día de cada entrevista.'))}</li></ul></section>` + jbFoot();
};
document.addEventListener('submit', e => {
  const f = e.target, k = f.dataset.jbform; if (k !== 'app' && k !== 'goal') return; e.preventDefault(); const d = Object.fromEntries(new FormData(f)), J = jbS();
  if (k === 'goal') { J.goal = Math.max(0, Math.min(50, Math.round(+d.goal) || 0)); save(); redraw(); toast(tx('Weekly goal saved.', 'Meta guardada.')); return; }
  const title = String(d.title || '').trim().slice(0, 100); if (!title) return;
  const a = {id:uid(), title, org:String(d.org || '').trim().slice(0, 100), link:String(d.link || '').trim().slice(0, 400), status:JB_STAT.some(s => s[0] === d.status) ? d.status : 'saved', date:localDay(), next:String(d.next || '').trim().slice(0, 120), notes:''};
  if (a.status !== 'saved') a.applied = localDay(); J.apps.unshift(a); log('Job application: ' + title); save(); redraw(); toast(tx('Added to your list.', 'Agregado a tu lista.'));
});
A.jbAppStatus = t => { const a = jbS().apps.find(x => x.id === t.dataset.id); if (!a) return; a.status = t.value; if (a.status !== 'saved' && !a.applied) a.applied = localDay(); save(); redraw(); };
A.jbAppDel = b => { const J = jbS(), a = J.apps.find(x => x.id === b.dataset.id); if (!a) return; ask(tx(`Remove "${a.title}" from your list?`, `¿Quitar "${a.title}" de tu lista?`), () => { J.apps = J.apps.filter(x => x !== a); save(); redraw(); }, tx('Remove', 'Quitar')); };

/* ---------- #jobsfor/<course id>: jobs a course leads to ---------- */
PV.jobsfor = id => {
  const c = byId(id); if (!c) return V.notFound('jobsfor/' + id);
  const head = jbHead(tx('Jobs and careers', 'Empleos y carreras'), tx(`Jobs for ${c.title}`, `Empleos para ${c.title}`), tx('Jobs this course can help you prepare for, scored for you, with ready-made searches near you and in government.', 'Empleos para los que este curso te ayuda a prepararte, con tu puntaje y búsquedas listas cerca de ti y en el gobierno.'));
  if (jbKid()) return head + jbKidNote();
  const list = jbForCourse(c.id).map(j => ({j, s:jbScore(j)})).sort((a, b) => b.s.v - a.s.v);
  return head + jbTabs('') + `<p class="row"><a class="btn quiet" href="#course-${c.slug}">${esc(tx('Back to the course', 'Volver al curso'))}</a><a class="btn quiet" href="#resume">${esc(tx('Add this course to my résumé', 'Agregar este curso a mi currículum'))}</a></p>
    <div class="jb-grid">${list.map((x, k) => jbCard(x.j, x.s, k === 0)).join('')}</div>
    <p class="note small">${esc(tx('A McLearn course prepares you; it is not a license, certification or college credit. Employers and your state set the actual requirements, so read each posting.', 'Un curso de McLearn te prepara; no es licencia, certificación ni crédito universitario. Los empleadores y tu estado fijan los requisitos; lee cada vacante.'))}</p>` + jbScam() + jbFoot();
};
/* Every course page gets a "Jobs this course can lead to" card on its home area. */
const _jbCourse = V.course;
V.course = c => { const h = _jbCourse(c); if (jbKid()) return h; const js = jbForCourse(c.id).slice(0, 4); if (!js.length) return h;
  return h + `<section class="sec band jb-cjobs" id="jbcourse" aria-labelledby="jbch"><h2 id="jbch">${ico('jobs')}<span>${esc(tx('Jobs this course can lead to', 'Empleos a los que lleva este curso'))}</span></h2>
    <p class="small">${js.map(j => `<span class="jb-chip">${esc(j.t)}</span>`).join(' ')}</p><p class="row"><a class="btn sm" href="#jobsfor/${c.id}">${esc(tx('See jobs and openings near me', 'Ver empleos y vacantes cerca'))}</a><a class="btn sm quiet" href="#resume">${esc(tx('Build my résumé', 'Crear mi currículum'))}</a></p></section>`; };
if (typeof chArea === 'function') { const _jbArea = chArea; chArea = el => el.id === 'jbcourse' ? 'home' : _jbArea(el); }

/* Point to the Job Center from the career quiz, Study help, the schools and My state. */
if (typeof V.careers === 'function') { const _jbCq = V.careers; V.careers = () => { const h = _jbCq(); return h.includes('id="cqres"') ? h.replace('<div class="note small"><b>', `<p class="row"><a class="btn" href="#careermatch">${esc(tx(`Get my career match score for ${JB_JOBS.length} jobs`, `Mi puntaje de compatibilidad con ${JB_JOBS.length} empleos`))}</a><a class="btn quiet" href="#jobs">${esc(tx('Open the Job Center', 'Abrir el Centro de empleo'))}</a></p><div class="note small"><b>`) : h; }; }
if (typeof V.studyhelp === 'function') { const _jbStudy = V.studyhelp; V.studyhelp = () => _jbStudy().replace('<div class="helpgrid">', `<div class="helpgrid"><a class="tile helpi" href="#jobs"><span class="stat-ico" aria-hidden="true">${ico('jobs')}</span><b>${esc(tx('Job Center', 'Centro de empleo'))}</b><span class="muted small">${esc(tx('Job matches, search, résumé and cover letter builders.', 'Empleos para ti, búsqueda, currículum y carta.'))}</span></a>`); }
if (typeof SCHOOLS === 'object') SCHOOLS.forEach(s => { s.tools = s.tools || []; if (!s.tools.some(t => t[0] === 'jobs')) s.tools.unshift(['jobs', 'Job Center']); });
