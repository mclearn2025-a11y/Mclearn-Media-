/* ---------- #govjobs: Government jobs in my state (civil service course companion, added 2026-12-13) ----------
   Official state government jobs sites, found by web search on 2026-12-13. A state left out here (no single
   confirmed jobs page) falls back to its USA.gov page, which links every state agency. Edit freely: [label, url]. */
const GOV_JOBS_CHECKED = '2026-12-13';
const GOV_JOBS = {
  AL:['Alabama State Personnel Department', 'https://personnel.alabama.gov/'], AK:['Workplace Alaska (state jobs)', 'https://workplace.alaska.gov/'],
  AZ:['Arizona state jobs', 'https://www.azstatejobs.gov/'], AR:['Arkansas Careers (state jobs)', 'https://arcareers.arkansas.gov/'],
  CA:['CalCareers (California state jobs and exams)', 'https://www.calcareers.ca.gov/'], CO:['Colorado state careers', 'https://careers.colorado.gov/'],
  DE:['Delaware state jobs', 'https://statejobs.delaware.gov/'], FL:['People First: Florida state jobs', 'https://jobs.myflorida.com/'],
  GA:['Georgia state careers', 'https://careers.georgia.gov/'], HI:['Hawaii state jobs', 'https://jobs.hawaii.gov/'],
  ID:['Idaho Division of Human Resources', 'https://dhr.idaho.gov/'], IN:['Indiana State Personnel Department', 'https://www.in.gov/spd/'],
  IA:['Iowa state employment: how to apply', 'https://das.iowa.gov/state-employment/how-do-i-apply-job'], KS:['Kansas state jobs', 'https://jobs.ks.gov/'],
  KY:['Kentucky state careers', 'https://careers.ky.gov/'], LA:['Louisiana State Civil Service', 'https://civilservice.louisiana.gov/'],
  ME:['Maine Bureau of Human Resources', 'https://www.maine.gov/bhr/'], MD:['Maryland Department of Budget and Management: job seekers', 'https://dbm.maryland.gov/jobseekers/'],
  MA:['Massachusetts civil service', 'https://www.mass.gov/topics/civil-service'], MI:['Michigan Civil Service Commission', 'https://www.michigan.gov/mdcs'],
  MN:['Minnesota state careers', 'https://mn.gov/mmb/careers/search-for-jobs/'], MS:['Mississippi State Personnel Board', 'https://www.mspb.ms.gov/'],
  MO:['MoCareers (Missouri state jobs)', 'https://mocareers.mo.gov/'], MT:['Montana state careers', 'https://statecareers.mt.gov/'],
  NE:['Nebraska state jobs', 'https://statejobs.nebraska.gov/'], NV:['Nevada state jobs', 'https://nvjobs.nv.gov/'],
  NH:['New Hampshire state employment', 'https://das.nh.gov/jobsearch/employment.aspx'], NJ:['New Jersey Civil Service Commission', 'https://www.nj.gov/csc/'],
  NM:['New Mexico State Personnel Office', 'https://www.spo.state.nm.us/'], NY:['New York State jobs (StateJobsNY)', 'https://statejobs.ny.gov/'],
  NC:['North Carolina Office of State Human Resources', 'https://oshr.nc.gov/'], ND:['North Dakota state careers', 'https://www.nd.gov/careers'],
  OH:['Ohio state careers', 'https://careers.ohio.gov/'], OK:['Oklahoma state job openings', 'https://oklahoma.gov/omes/omes-careers/job-openings.html'],
  OR:['Oregon state jobs', 'https://www.oregon.gov/jobs/'], PA:['Pennsylvania state employment', 'https://www.employment.pa.gov/'],
  SC:['South Carolina state careers', 'https://careers.sc.gov/'], TN:['Tennessee state careers', 'https://www.tn.gov/careers.html'],
  UT:['Utah state jobs', 'https://statejobs.utah.gov/'], VT:['Vermont state careers', 'https://humanresources.vermont.gov/careers'],
  VA:['Virginia state jobs', 'https://jobs.virginia.gov/'], WA:['Washington state careers', 'https://careers.wa.gov/'],
  WV:['West Virginia Division of Personnel', 'https://personnel.wv.gov/'], WI:['Wisconsin state jobs (WiscJobs)', 'https://wisc.jobs/'],
  WY:['Wyoming state jobs', 'https://www.governmentjobs.com/careers/wyoming'], DC:['D.C. Department of Human Resources', 'https://dchr.dc.gov/'],
};
/* Extra official exam pages for states whose lessons use them as examples. */
const GOV_JOBS_EXTRA = {NY:[['New York State Department of Civil Service: exams', 'https://www.cs.ny.gov/']], CA:[['California POST: entry-level test (PELLETB)', 'https://post.ca.gov/']]};
const L_GJ = {usajobs:'https://www.usajobs.gov/', opm:'https://www.opm.gov/', usps:'https://about.usps.com/careers/', fedvets:'https://www.fedshirevets.gov/',
  jobhelp:'https://www.usa.gov/job-help', lic:'https://www.careeronestop.org/Toolkit/Training/find-licenses.aspx', cert:'https://www.careeronestop.org/Toolkit/Training/find-certifications.aspx',
  tpr:'https://tpr.fmcsa.dot.gov/', nremt:'https://www.nremt.org/', scam:'https://consumer.ftc.gov/articles/job-scams'};
function govJobsState(p){
  const j = GOV_JOBS[p.code];
  const main = j ? `<li>${ext(j[1], j[0])}<br><span class="small muted">${esc(p.name)}'s official place for state job openings, exam announcements and how to apply.</span></li>`
    : `<li>${ext(usaGov(p), p.name + ' on USA.gov')}<br><span class="small muted">McLearn could not confirm one central jobs page for ${esc(p.name)}. USA.gov links its official agencies, and most have a careers or human resources page.</span></li>`;
  return main + (GOV_JOBS_EXTRA[p.code] || []).map(([t, u]) => `<li>${ext(u, t)}</li>`).join('');
}
function govJobsCourse(){ const c = byId('civil_service'); return c ? `<p><a class="btn" href="#course-${c.slug}">${esc(tx('Open Civil Service Exam Prep', 'Abrir el curso de exámenes de servicio civil'))}</a></p>` : ''; }
V.govjobs = () => { const p = myPlace();
  const head = `<h1 tabindex="-1">${esc(p && !p.out ? `Government jobs in ${p.name}` : tx('Government jobs in my state', 'Empleos de gobierno en mi estado'))}</h1>
    <p class="muted reading">${esc(tx('Where to find official federal, Postal Service, state, county and city job openings and exams, and the licenses those jobs ask for. Government agencies never charge you to apply or to take their tests.', 'Dónde encontrar empleos y exámenes oficiales del gobierno federal, del Servicio Postal, del estado, del condado y de la ciudad, y las licencias que piden. Las agencias nunca cobran por solicitar ni por sus exámenes.'))}</p>
    <section class="band">${placeForm('gjpl', tx('Show my state', 'Mostrar mi estado'))}</section>${govJobsCourse()}`;
  const fed = secG('Federal jobs', `<ul class="list"><li>${ext(L_GJ.usajobs, 'USAJOBS')}<br><span class="small muted">Every federal civilian job is posted here. Read who the job is open to, the qualifications and how you will be assessed.</span></li>
    <li>${ext(L_GJ.fedvets, 'FedsHireVets: veterans\' preference')}</li><li>${ext(L_GJ.opm, 'U.S. Office of Personnel Management')}</li></ul>`)
    + secG('U.S. Postal Service jobs', `<ul class="list"><li>${ext(L_GJ.usps, 'USPS careers')}<br><span class="small muted">Apply here, then watch your email for the Virtual Entry Assessment (474 mail carrier, 475 mail handler, 476 mail processing, 477 customer service). It is free.</span></li></ul>`);
  const local = p && !p.out ? `<ul class="list"><li>${ext(usaGov(p), p.name + ' on USA.gov')}<br><span class="small muted">Find your county and city government websites; their human resources or civil service pages post local exams (police, fire, public works, clerical and more).</span></li>
    <li>${ext(L_GJ.jobhelp, 'USA.gov: help with your job search')}</li></ul><p class="small">School districts, transit systems and water or housing authorities often hire on their own too. Check each one you could work for.</p>`
    : `<ul class="list"><li>${ext('https://www.usa.gov/states', 'USA.gov: state and local government websites')}</li><li>${ext(L_GJ.jobhelp, 'USA.gov: help with your job search')}</li></ul>`;
  const certs = secG('Licenses and certifications', `<p class="small">Many government jobs need a license or certificate. Your state usually issues it, so check its rules.</p><ul class="list">
    <li>${ext(L_GJ.lic, 'CareerOneStop: license finder by state')}</li><li>${ext(L_GJ.cert, 'CareerOneStop: certification finder')}</li>
    <li>${ext(L_GJ.tpr, 'FMCSA Training Provider Registry (CDL entry-level driver training)')}</li><li>${ext(L_GJ.nremt, 'National Registry of EMTs')}</li></ul>`);
  const scam = `<p class="note small">Anyone who charges to guarantee a test date, a passing score or a government job is a red flag. ${ext(L_GJ.scam, 'FTC: job scams')}</p>`;
  const foot = `<p class="tiny muted">Official links found by web search on ${esc(fmtDate(GOV_JOBS_CHECKED + 'T12:00:00'))}; agencies sometimes move their pages. McLearn is independent and not affiliated with or endorsed by any government agency. Found a broken link? <a href="#request">Tell McLearn Media</a>.</p>`;
  if (!p || p.out) {
    const rows = PLACES.filter(r => !PL[r[0]].terr).map(r => { const q = PL[r[0]], j = GOV_JOBS[q.code]; return `<tr><td>${esc(q.name)}</td><td>${j ? ext(j[1], j[0]) : ext(usaGov(q), q.name + ' on USA.gov')}</td></tr>`; }).join('');
    return head + (p && p.out ? `<p class="note small">U.S. government jobs generally require U.S. citizenship (some allow certain noncitizens). Check each announcement.</p>` : '')
      + fed + secG('State and local jobs', `<p class="small">Choose your state above to see your own state's site. Here is every state's official jobs page:</p><div class="tablewrap"><table><thead><tr><th scope="col">State</th><th scope="col">Official jobs site</th></tr></thead><tbody>${rows}</tbody></table></div>${local}`)
      + certs + scam + foot;
  }
  return head + secG(`${esc(p.name)} state jobs`, `<ul class="list">${govJobsState(p)}</ul><p class="small">Read each exam announcement for the subjects, the passing point, how long the eligible list lasts and any residency or veterans' credit.</p>`)
    + secG('County and city jobs', local) + fed + certs + scam + foot;
};
/* Add a short government-jobs section to the My state page. */
const _mystateCivil = V.mystate;
V.mystate = () => { const h = _mystateCivil(), p = myPlace(); if (!p || p.out) return h;
  const sec = secG('Government jobs and civil service exams', `<ul class="list">${govJobsState(p)}<li>${ext(L_GJ.usajobs, 'USAJOBS (federal jobs)')}</li></ul><p><a class="btn quiet" href="#govjobs">All government job links for ${esc(p.name)}</a></p>`);
  const k = h.lastIndexOf('<p class="tiny muted">'); return k > 0 ? h.slice(0, k) + sec + h.slice(k) : h + sec; };
