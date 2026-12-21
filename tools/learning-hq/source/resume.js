/* ---------- Résumé builder (#resume) and cover letter builder (#coverletter), added 2026-12-21 ----------
   Step-by-step editor with a live preview, three looks, a résumé check (contact, summary, skills, action verbs,
   numbers, length), a job posting check (paste a posting, see which of its key words your résumé is missing),
   skill ideas by career field, and one-click import of finished McLearn courses and McLearn projects.
   Output: print or save as PDF (the browser's print dialog prints only the document), a Word file (.doc),
   or plain text for online application forms. Saved in S.jobs.resume and S.jobs.letters with the rest of the
   learner's progress, so Backup and the free account carry it. Nothing is sent anywhere. */
I.resume = '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6M9 9h2"/>';
I.coverletter = '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>';
NAV.push(['resume', 'Résumé builder'], ['coverletter', 'Cover letter builder']);
if (typeof ES_NAV === 'object') Object.assign(ES_NAV, {'Résumé builder':'Creador de currículum', 'Cover letter builder':'Creador de carta de presentación'});

function rsS(){
  const J = jbS(), d = {tpl:'classic', name:'', headline:'', email:'', phone:'', city:'', link:'', summary:'', skills:'', exp:[], edu:[], certs:[], extra:[]};
  J.resume = {...d, ...(J.resume && typeof J.resume === 'object' ? J.resume : {})};
  ['exp', 'edu', 'certs', 'extra'].forEach(k => { if (!Array.isArray(J.resume[k])) J.resume[k] = []; });
  if (!Array.isArray(J.letters)) J.letters = []; if (!(J.letterAt >= 0)) J.letterAt = 0;
  return J.resume;
}
const RS_NEW = {exp:{title:'', org:'', city:'', start:'', end:'', bullets:''}, edu:{school:'', cred:'', city:'', year:'', notes:''}, certs:{name:'', org:'', year:''}, extra:{title:'', text:''}};
const RS_TPL = [['classic', 'Classic', 'Clásico'], ['modern', 'Modern', 'Moderno'], ['compact', 'Compact', 'Compacto']];
const RS_VERBS = 'achieved adapted addressed administered advised analyzed answered applied arranged assembled assessed assisted audited balanced built calculated cared cataloged changed checked cleaned coached collaborated collected completed composed conducted configured connected constructed consulted coordinated counseled created cut decreased delivered demonstrated designed developed diagnosed directed documented drafted drove earned edited educated eliminated enforced ensured established evaluated exceeded expanded explained facilitated filed fixed followed formed founded generated greeted guided handled helped hired identified implemented improved increased inspected installed instructed interviewed introduced inventoried launched led logged maintained managed measured mentored monitored motivated negotiated operated ordered organized oversaw painted performed planned prepared presented prevented processed produced programmed promoted proposed protected provided published raised recorded recruited reduced repaired replaced reported represented researched resolved responded restored reviewed revised saved scheduled secured served set shipped simplified sold solved sorted spoke staffed streamlined supervised supported taught tested tracked trained transported treated troubleshot tutored updated upgraded used verified volunteered welded won wired wrote'.split(' ');
const RS_VERBSET = new Set(RS_VERBS);
/* Skill ideas by career field (JB_JOBS field ids). Learners click to add. */
const RS_SKILLS = {
  electrical:['NEC code basics', 'Blueprint reading', 'Conduit bending', 'Circuit troubleshooting', 'Multimeter use', 'Lockout/tagout', 'OSHA safety'],
  plumbing:['Pipe cutting and joining', 'Blueprint reading', 'Drain and vent systems', 'Water heater service', 'Code compliance', 'Customer communication'],
  hvac:['EPA 608 refrigerant handling', 'Heat pump service', 'Electrical troubleshooting', 'Airflow and duct basics', 'Preventive maintenance'],
  construction:['Framing', 'Measuring and layout', 'Power tool safety', 'Blueprint reading', 'Finish carpentry', 'Teamwork on a crew'],
  welding:['MIG and stick welding', 'Blueprint and weld symbols', 'Metal cutting', 'Fit-up', 'Shop safety'],
  industrial:['Preventive maintenance', 'PLC basics', 'Hydraulics and pneumatics', 'Mechanical troubleshooting', 'Lockout/tagout', 'Quality checks'],
  automotive:['Vehicle diagnostics', 'Brake and suspension service', 'Electrical systems', 'Scan tools', 'Work orders'],
  transport:['Safe driving record', 'Pre-trip inspections', 'Hours-of-service logs', 'Route planning', 'Load securement'],
  utility:['Water quality testing', 'Pump and valve operation', 'Record keeping', 'Safety procedures', 'Shift work'],
  safety:['Hazard recognition', 'OSHA standards', 'Incident reporting', 'Safety training', 'Inspections'],
  healthcare:['Patient care', 'Vital signs', 'Infection control', 'HIPAA privacy', 'Medical terminology', 'Electronic health records', 'CPR/BLS', 'Compassionate communication'],
  technology:['Troubleshooting', 'Windows and macOS', 'Networking basics', 'Help desk ticketing', 'Cybersecurity basics', 'Microsoft 365 and Google Workspace', 'AI tools', 'Customer service'],
  office:['Customer service', 'Microsoft Word and Excel', 'Scheduling', 'Data entry', 'Phone and email etiquette', 'Cash handling', 'Problem solving'],
  business:['Project planning', 'Budgeting', 'Team leadership', 'Process improvement', 'Reporting', 'Vendor relations'],
  money:['Cash handling', 'Bookkeeping', 'Excel', 'Accuracy and attention to detail', 'Customer confidentiality', 'Budgeting'],
  education:['Lesson planning', 'Classroom management', 'Differentiated instruction', 'Progress monitoring', 'Family communication', 'Small-group instruction', 'IEP support'],
  creative:['Video editing', 'Storytelling', 'Social media content', 'Adobe or free editing tools', 'Copywriting', 'Audio recording'],
  public:['Following procedures', 'Public service', 'Record keeping', 'De-escalation', 'Report writing', 'Physical fitness'],
  community:['Case notes', 'Community outreach', 'Active listening', 'Resource referral', 'Public speaking', 'Event planning'],
  language:['Bilingual Spanish and English', 'Interpreting', 'Translation', 'Cultural awareness', 'Customer service'],
};
const RS_TOP = () => { try { return jbRanked().slice(0, 4).map(x => x.j.f).filter((f, i, a) => a.indexOf(f) === i); } catch (e) { return ['office']; } };

/* ---------- Text helpers ---------- */
const rsLines = t => String(t || '').split('\n').map(x => x.replace(/^\s*[-•*]\s*/, '').trim()).filter(Boolean);
const rsSkills = R => String(R.skills || '').split(/[,;\n]+/).map(x => x.trim()).filter(Boolean);
function rsCourses(){ return courses.filter(c => isDone(c)).map(c => { const ds = Object.entries(S.lessonDates || {}).filter(([k]) => k.split(':')[0] === c.id).map(([, v]) => v).sort(); return {c, date:ds.length ? ds[ds.length - 1].slice(0, 7) : ''}; }); }
function rsPlain(R){
  const L = [], sk = rsSkills(R), contact = [R.city, R.phone, R.email, R.link].filter(Boolean).join(' | ');
  L.push((R.name || 'Your Name').toUpperCase()); if (R.headline) L.push(R.headline); if (contact) L.push(contact); L.push('');
  if (R.summary) L.push('SUMMARY', R.summary, '');
  if (sk.length) L.push('SKILLS', sk.join(' | '), '');
  if (R.exp.length) { L.push('EXPERIENCE'); R.exp.forEach(e => { L.push([e.title, e.org, e.city].filter(Boolean).join(', ') + (e.start || e.end ? ` (${[e.start, e.end].filter(Boolean).join(' - ')})` : '')); rsLines(e.bullets).forEach(b => L.push('- ' + b)); L.push(''); }); }
  if (R.edu.length) { L.push('EDUCATION'); R.edu.forEach(e => { L.push([e.cred, e.school, e.city].filter(Boolean).join(', ') + (e.year ? ` (${e.year})` : '')); if (e.notes) L.push('- ' + e.notes); }); L.push(''); }
  if (R.certs.length) { L.push('CERTIFICATIONS AND TRAINING'); R.certs.forEach(c => L.push('- ' + [c.name, c.org, c.year].filter(Boolean).join(', '))); L.push(''); }
  R.extra.forEach(x => { if (x.title || x.text) { L.push(String(x.title || 'Activities').toUpperCase()); rsLines(x.text).forEach(b => L.push('- ' + b)); L.push(''); } });
  return L.join('\n').trim();
}
function rsDocHTML(R){
  const sk = rsSkills(R), contact = [R.city, R.phone, R.email, R.link].filter(Boolean).map(esc).join('<span class="rs-sep"> | </span>');
  const sec = (h, body) => body ? `<section class="rs-sec"><h2>${esc(h)}</h2>${body}</section>` : '';
  const ul = t => { const b = rsLines(t); return b.length ? `<ul>${b.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''; };
  const exp = R.exp.map(e => `<div class="rs-item"><div class="rs-row"><b>${esc(e.title || 'Job title')}</b>${e.start || e.end ? `<span>${esc([e.start, e.end].filter(Boolean).join(' – '))}</span>` : ''}</div>${e.org || e.city ? `<div class="rs-sub">${esc([e.org, e.city].filter(Boolean).join(', '))}</div>` : ''}${ul(e.bullets)}</div>`).join('');
  const edu = R.edu.map(e => `<div class="rs-item"><div class="rs-row"><b>${esc(e.cred || e.school || 'School')}</b>${e.year ? `<span>${esc(e.year)}</span>` : ''}</div>${e.cred && e.school || e.city ? `<div class="rs-sub">${esc([e.cred ? e.school : '', e.city].filter(Boolean).join(', '))}</div>` : ''}${e.notes ? `<p>${esc(e.notes)}</p>` : ''}</div>`).join('');
  const certs = R.certs.length ? `<ul>${R.certs.map(c => `<li><b>${esc(c.name)}</b>${c.org ? ', ' + esc(c.org) : ''}${c.year ? ` (${esc(c.year)})` : ''}</li>`).join('')}</ul>` : '';
  return `<div class="rs-doc rs-${esc(R.tpl)}" id="jbDoc"><header class="rs-head"><h1>${esc(R.name || tx('Your Name', 'Tu nombre'))}</h1>${R.headline ? `<p class="rs-hl">${esc(R.headline)}</p>` : ''}${contact ? `<p class="rs-contact">${contact}</p>` : ''}</header>
    ${sec(tx('Summary', 'Resumen'), R.summary ? `<p>${esc(R.summary)}</p>` : '')}${sec(tx('Skills', 'Habilidades'), sk.length ? `<p class="rs-skills">${sk.map(esc).join('<span class="rs-sep"> · </span>')}</p>` : '')}
    ${sec(tx('Experience', 'Experiencia'), exp)}${sec(tx('Education', 'Educación'), edu)}${sec(tx('Certifications and training', 'Certificaciones y formación'), certs)}
    ${R.extra.map(x => sec(x.title || tx('Activities', 'Actividades'), ul(x.text))).join('')}</div>`;
}

/* ---------- Résumé check ---------- */
function rsCheck(R){
  const out = [], add = (ok, en, es) => out.push([ok, tx(en, es)]);
  const bullets = R.exp.flatMap(e => rsLines(e.bullets)).concat(R.extra.flatMap(x => rsLines(x.text)));
  const words = rsPlain(R).split(/\s+/).filter(Boolean).length, sw = String(R.summary || '').split(/\s+/).filter(Boolean).length;
  add(!!R.name.trim(), 'Your name is at the top.', 'Tu nombre está arriba.');
  add(!!(R.email.trim() || R.phone.trim()), 'An email or phone number is included.', 'Incluye correo o teléfono.');
  add(!R.email || /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(R.email.trim()), 'The email address looks complete.', 'El correo parece completo.');
  add(!!R.city.trim(), 'Your city and state are listed (employers search by location).', 'Incluye tu ciudad y estado.');
  add(sw >= 15 && sw <= 80, 'The summary is 2 to 4 sentences (15 to 80 words).', 'El resumen tiene 2 a 4 oraciones (15 a 80 palabras).');
  add(rsSkills(R).length >= 5, 'At least five skills are listed.', 'Hay al menos cinco habilidades.');
  add(R.exp.length + R.extra.length > 0, 'There is at least one job, volunteer role or project.', 'Hay al menos un empleo, voluntariado o proyecto.');
  if (bullets.length) {
    const verb = bullets.filter(b => RS_VERBSET.has(b.split(/\s+/)[0].toLowerCase().replace(/[^a-z]/g, ''))).length;
    add(verb / bullets.length >= .7, `Most bullets start with an action verb (${verb} of ${bullets.length}).`, `La mayoría de viñetas empiezan con un verbo de acción (${verb} de ${bullets.length}).`);
    const num = bullets.filter(b => /\d/.test(b)).length;
    add(num >= Math.min(3, Math.ceil(bullets.length / 3)), `Some bullets show numbers: how many, how much, how often (${num} do).`, `Algunas viñetas muestran números (${num} lo hacen).`);
    const weak = bullets.filter(b => /^(responsible for|duties included|helped with|worked on|in charge of)/i.test(b)).length;
    add(!weak, weak ? `${weak} bullet(s) start with weak phrases like "responsible for". Start with what you did.` : 'No weak openers like "responsible for".', weak ? `${weak} viñeta(s) empiezan con frases débiles como "responsable de".` : 'Sin frases débiles.');
    const first = bullets.filter(b => /\b(I|me|my)\b/.test(b)).length;
    add(!first, first ? `${first} bullet(s) use "I" or "my". Résumés usually leave those out.` : 'No "I" or "my" in bullets.', first ? `${first} viñeta(s) usan "yo" o "mi".` : 'Sin "yo" ni "mi".');
    const long = bullets.filter(b => b.split(/\s+/).length > 30).length;
    add(!long, long ? `${long} bullet(s) run past 30 words. Split or trim them.` : 'Bullets are short enough to skim.', long ? `${long} viñeta(s) pasan de 30 palabras.` : 'Viñetas fáciles de leer.');
  }
  add(R.exp.every(e => e.start || e.end), 'Every job has dates.', 'Cada empleo tiene fechas.');
  add(words <= 700, `Length: about ${words} words (one page is about 450 to 650).`, `Extensión: unas ${words} palabras (una página son 450 a 650).`);
  return out;
}
function rsCheckHTML(R){ const c = rsCheck(R), n = c.filter(x => x[0]).length, p = Math.round(n / c.length * 100);
  return `<div class="rs-score"><b>${p}%</b><span>${esc(tx(`${n} of ${c.length} checks passed`, `${n} de ${c.length} revisiones aprobadas`))}</span></div><ul class="rs-checks">${c.map(([ok, t]) => `<li class="${ok ? 'ok' : 'no'}"><span aria-hidden="true">${ok ? '✓' : '•'}</span><span><span class="sr">${ok ? tx('Done:', 'Listo:') : tx('To do:', 'Por hacer:')} </span>${esc(t)}</span></li>`).join('')}</ul>`; }

/* ---------- Job posting check ---------- */
const RS_STOP = new Set('a about above across after again against all also am an and any are as at be because been before being below between both but by can could did do does doing down during each either etc few for from further had has have having he her here hers him his how i if in into is it its just may me might more most must my no nor not now of off on once only or other our out over own per please plus same she should so some such than that the their them then there these they this those through to too under until up upon us very via was we were what when where which while who whom why will with within without would you your yours able ability including include includes including job jobs position role work working candidate candidates applicant applicants company team year years experience required requirements preferred qualifications responsibilities duties must strong excellent good great new well using use other others time full part apply equal opportunity employer benefits pay salary hour hours day days week weekly per looking seeking ideal'.split(' '));
function rsKeywords(text){
  const words = String(text || '').toLowerCase().replace(/[^a-z0-9+#.\s/-]/g, ' ').split(/\s+/).map(w => w.replace(/^[^a-z0-9]+|[^a-z0-9+#]+$/g, '')).filter(w => w.length > 2 && !RS_STOP.has(w) && !/^\d+$/.test(w));
  const f = {}; words.forEach(w => f[w] = (f[w] || 0) + 1);
  for (let i = 0; i < words.length - 1; i++) { const b = words[i] + ' ' + words[i + 1]; f[b] = (f[b] || 0) + 1; }
  return Object.entries(f).filter(([k, n]) => k.includes(' ') ? n >= 2 : true).sort((a, b) => b[1] - a[1] || b[0].length - a[0].length).slice(0, 30).map(x => x[0]);
}
const RS_POST = {text:''};
function rsPostHTML(R){
  if (!RS_POST.text.trim()) return `<p class="small muted">${esc(tx('Paste a job posting to see which of its key words your résumé already uses and which are missing. Add the missing ones only where they are true for you.', 'Pega una vacante para ver qué palabras clave ya usa tu currículum y cuáles faltan. Agrega solo las que sean ciertas para ti.'))}</p>`;
  const kw = rsKeywords(RS_POST.text), mine = rsPlain(R).toLowerCase(), hit = kw.filter(k => mine.includes(k)), miss = kw.filter(k => !mine.includes(k)), p = kw.length ? Math.round(hit.length / kw.length * 100) : 0;
  return `<div class="rs-score"><b>${p}%</b><span>${esc(tx(`of the posting's ${kw.length} key words are in your résumé`, `de las ${kw.length} palabras clave están en tu currículum`))}</span></div>
    <p class="small"><b>${esc(tx('Missing', 'Faltan'))}:</b> ${miss.map(k => `<button class="jb-chip rs-addkw" data-act="rsAddSkill" data-s="${esc(k)}" title="${esc(tx('Add to skills', 'Agregar a habilidades'))}">+ ${esc(k)}</button>`).join(' ') || esc(tx('none', 'ninguna'))}</p>
    <p class="small"><b>${esc(tx('Already there', 'Ya están'))}:</b> ${hit.map(k => `<span class="jb-chip on">${esc(k)}</span>`).join(' ') || '—'}</p>
    <p class="tiny muted">${esc(tx('Many employers use software that scans for these words. Aim for 60% or more, and never add a skill you do not have.', 'Muchos empleadores usan programas que buscan estas palabras. Busca 60% o más, sin agregar habilidades que no tienes.'))}</p>`;
}

/* ---------- Editor ---------- */
const rsIn = (path, label, val, o) => { o = o || {}; const id = 'rs_' + path.replace(/\./g, '_');
  return `<div${o.wide ? ' class="rs-wide"' : ''}><label for="${id}">${esc(label)}</label>${o.area ? `<textarea id="${id}" data-rs="${path}" rows="${o.rows || 4}" maxlength="${o.max || 2000}" placeholder="${esc(o.ph || '')}">${esc(val)}</textarea>` : `<input id="${id}" data-rs="${path}" maxlength="${o.max || 120}" value="${esc(val)}" placeholder="${esc(o.ph || '')}"${o.type ? ` type="${o.type}"` : ''}${o.ac ? ` autocomplete="${o.ac}"` : ''}>`}</div>`; };
const rsEntryBar = (k, i, n) => `<div class="row rs-ebar">${i > 0 ? `<button class="btn sm quiet" data-act="rsMove" data-k="${k}" data-i="${i}">${esc(tx('Move up', 'Subir'))}</button>` : ''}<button class="btn sm quiet" data-act="rsDel" data-k="${k}" data-i="${i}">${esc(tx('Remove', 'Quitar'))}</button></div>`;
function rsEditor(R){
  const fs = (id, h, body, open) => `<details class="rs-step" id="${id}"${open ? ' open' : ''}><summary>${esc(h)}</summary><div class="rs-body">${body}</div></details>`;
  const P = jbS().profile, top = RS_TOP(), ideas = [...new Set(top.flatMap(f => RS_SKILLS[f] || []))].filter(s => !rsSkills(R).map(x => x.toLowerCase()).includes(s.toLowerCase())).slice(0, 14);
  const done = rsCourses(), haveC = R.certs.map(c => c.name);
  const contact = `<div class="form rs-grid">${rsIn('name', tx('Full name', 'Nombre completo'), R.name, {ac:'name'})}${rsIn('headline', tx('Headline (the job you want, or who you are)', 'Título (el empleo que buscas)'), R.headline, {ph:tx('Certified Nursing Assistant', 'Asistente de enfermería certificado')})}
    ${rsIn('email', tx('Email', 'Correo'), R.email, {type:'email', ac:'email'})}${rsIn('phone', tx('Phone', 'Teléfono'), R.phone, {type:'tel', ac:'tel'})}${rsIn('city', tx('City, state', 'Ciudad, estado'), R.city, {ph:'Jackson, MS'})}${rsIn('link', tx('LinkedIn or portfolio link (optional)', 'LinkedIn o portafolio (opcional)'), R.link, {max:200})}</div>
    <p class="tiny muted">${esc(tx('Leave off your street address, birth date, photo and Social Security number.', 'No pongas tu dirección, fecha de nacimiento, foto ni número de Seguro Social.'))}</p>`;
  const summary = `<div class="form">${rsIn('summary', tx('Summary: 2 to 4 sentences on who you are, what you bring and the job you want', 'Resumen: 2 a 4 oraciones sobre quién eres, qué aportas y qué empleo buscas'), R.summary, {area:true, rows:4, max:700, wide:true})}</div><button class="btn sm quiet" data-act="rsStarter">${esc(tx('Write a starter summary for me', 'Escríbeme un resumen inicial'))}</button>`;
  const skills = `<div class="form">${rsIn('skills', tx('Skills, separated by commas', 'Habilidades, separadas por comas'), R.skills, {area:true, rows:3, max:800, wide:true})}</div>${ideas.length ? `<p class="small">${esc(tx('Ideas for the jobs that fit you (tap to add, only if true):', 'Ideas para los empleos que te quedan (toca para agregar, si es cierto):'))}</p><p>${ideas.map(s => `<button class="jb-chip" data-act="rsAddSkill" data-s="${esc(s)}">+ ${esc(s)}</button>`).join(' ')}</p>` : ''}`;
  const exp = R.exp.map((e, i) => `<fieldset class="rs-entry"><legend>${esc(tx('Job', 'Empleo'))} ${i + 1}</legend><div class="form rs-grid">${rsIn(`exp.${i}.title`, tx('Job title', 'Puesto'), e.title)}${rsIn(`exp.${i}.org`, tx('Employer', 'Empleador'), e.org)}${rsIn(`exp.${i}.city`, tx('City, state', 'Ciudad, estado'), e.city)}
    ${rsIn(`exp.${i}.start`, tx('Start (month year)', 'Inicio (mes año)'), e.start, {ph:'Jun 2024'})}${rsIn(`exp.${i}.end`, tx('End (or Present)', 'Fin (o Actual)'), e.end, {ph:tx('Present', 'Actual')})}
    ${rsIn(`exp.${i}.bullets`, tx('What you did, one per line. Start with an action verb and add a number when you can.', 'Lo que hiciste, uno por línea. Empieza con un verbo y agrega un número si puedes.'), e.bullets, {area:true, rows:4, wide:true, ph:tx('Trained 6 new employees on register and safety procedures', 'Capacité a 6 empleados nuevos en caja y seguridad')})}</div>${rsEntryBar('exp', i)}</fieldset>`).join('')
    + `<button class="btn sm" data-act="rsAdd" data-k="exp">${esc(tx('Add a job', 'Agregar un empleo'))}</button>
    <details class="small rs-verbs"><summary>${esc(tx('Action verbs to start bullets', 'Verbos de acción para empezar'))}</summary><p>${RS_VERBS.filter((v, k) => k % 3 === 0).map(v => v[0].toUpperCase() + v.slice(1)).join(', ')}</p></details>
    <p class="tiny muted">${esc(tx('No paid jobs yet? Babysitting, lawn care, church or community volunteering, school clubs and family business count. Add them here or under Volunteer and projects.', '¿Sin empleos pagados? Cuidar niños, cortar césped, voluntariado, clubes y negocio familiar cuentan.'))}</p>`;
  const edu = R.edu.map((e, i) => `<fieldset class="rs-entry"><legend>${esc(tx('School', 'Escuela'))} ${i + 1}</legend><div class="form rs-grid">${rsIn(`edu.${i}.cred`, tx('Diploma, degree or program', 'Diploma, título o programa'), e.cred, {ph:tx('High School Diploma', 'Diploma de preparatoria')})}${rsIn(`edu.${i}.school`, tx('School', 'Escuela'), e.school)}${rsIn(`edu.${i}.city`, tx('City, state', 'Ciudad, estado'), e.city)}${rsIn(`edu.${i}.year`, tx('Year finished or expected', 'Año de término o esperado'), e.year)}${rsIn(`edu.${i}.notes`, tx('Honors, GPA 3.5+ or key classes (optional)', 'Honores o clases clave (opcional)'), e.notes, {max:200, wide:true})}</div>${rsEntryBar('edu', i)}</fieldset>`).join('')
    + `<button class="btn sm" data-act="rsAdd" data-k="edu">${esc(tx('Add a school', 'Agregar una escuela'))}</button>`;
  const certs = R.certs.map((c, i) => `<fieldset class="rs-entry"><legend>${esc(tx('Item', 'Elemento'))} ${i + 1}</legend><div class="form rs-grid">${rsIn(`certs.${i}.name`, tx('Certification, license or course', 'Certificación, licencia o curso'), c.name, {max:160})}${rsIn(`certs.${i}.org`, tx('Issued by', 'Emitido por'), c.org)}${rsIn(`certs.${i}.year`, tx('Year or date', 'Año o fecha'), c.year)}</div>${rsEntryBar('certs', i)}</fieldset>`).join('')
    + `<div class="row"><button class="btn sm" data-act="rsAdd" data-k="certs">${esc(tx('Add an item', 'Agregar'))}</button>${done.length ? `<button class="btn sm quiet" data-act="rsImport">${esc(tx(`Add my finished McLearn courses (${done.filter(d => !haveC.includes(d.c.title)).length} new)`, `Agregar mis cursos terminados de McLearn (${done.filter(d => !haveC.includes(d.c.title)).length} nuevos)`))}</button>` : ''}</div>
    <p class="tiny muted">${esc(tx('List a McLearn course as training ("course completion"), never as a license, certification or college credit. Real certifications come from the group that issues them.', 'Pon un curso de McLearn como formación ("curso completado"), nunca como licencia, certificación o crédito.'))}</p>`;
  const extra = R.extra.map((x, i) => `<fieldset class="rs-entry"><legend>${esc(tx('Section', 'Sección'))} ${i + 1}</legend><div class="form rs-grid">${rsIn(`extra.${i}.title`, tx('Section title', 'Título de la sección'), x.title, {ph:tx('Volunteer experience', 'Voluntariado')})}${rsIn(`extra.${i}.text`, tx('One item per line', 'Un elemento por línea'), x.text, {area:true, rows:3, wide:true})}</div>${rsEntryBar('extra', i)}</fieldset>`).join('')
    + `<div class="row"><button class="btn sm" data-act="rsAdd" data-k="extra">${esc(tx('Add a section', 'Agregar una sección'))}</button>${(S.projects || []).length ? `<button class="btn sm quiet" data-act="rsProjects">${esc(tx('Add my McLearn projects', 'Agregar mis proyectos de McLearn'))}</button>` : ''}</div>`;
  const look = `<div class="row rs-tpl" role="radiogroup" aria-label="${esc(tx('Résumé look', 'Diseño'))}">${RS_TPL.map(([k, en, es]) => `<button class="btn sm ${R.tpl === k ? '' : 'quiet'}" role="radio" aria-checked="${R.tpl === k}" data-act="rsTpl" data-k="${k}">${esc(tx(en, es))}</button>`).join('')}</div>`;
  return fs('rs1', tx('1. Contact', '1. Contacto'), contact, !R.name) + fs('rs2', tx('2. Summary', '2. Resumen'), summary) + fs('rs3', tx('3. Skills', '3. Habilidades'), skills) + fs('rs4', tx('4. Experience', '4. Experiencia'), exp)
    + fs('rs5', tx('5. Education', '5. Educación'), edu) + fs('rs6', tx('6. Certifications and training', '6. Certificaciones y formación'), certs) + fs('rs7', tx('7. Volunteer, projects and activities', '7. Voluntariado, proyectos y actividades'), extra) + fs('rs8', tx('8. Look', '8. Diseño'), look, true);
}
const rsOut = kind => `<div class="row rs-out noprint"><button class="btn" data-act="rsPrint" data-k="${kind}">${ico('print')}<span>${esc(tx('Print or save as PDF', 'Imprimir o guardar como PDF'))}</span></button><button class="btn quiet" data-act="rsWord" data-k="${kind}">${esc(tx('Download Word file', 'Descargar archivo Word'))}</button><button class="btn quiet" data-act="rsCopy" data-k="${kind}">${esc(tx('Copy as plain text', 'Copiar como texto'))}</button></div>`;
V.resume = () => {
  const head = jbHead(tx('Jobs and careers', 'Empleos y carreras'), tx('Résumé builder', 'Creador de currículum'), tx('Fill in each step and watch your résumé take shape. The check on the right tells you what to fix, and the job posting check matches it to any job.', 'Completa cada paso y mira tu currículum tomar forma. La revisión te dice qué mejorar y la revisión de vacante lo ajusta a cada empleo.'));
  if (jbKid()) return head + jbKidNote();
  const R = rsS();
  return head + jbTabs('resume') + `<div class="rs-wrap"><div class="rs-edit noprint">${rsEditor(R)}</div>
    <div class="rs-side"><div class="rs-paper">${rsDocHTML(R)}</div>${rsOut('resume')}
      <section class="sec band noprint" aria-labelledby="rsch"><h2 id="rsch">${esc(tx('Résumé check', 'Revisión del currículum'))}</h2><div id="rsCheck">${rsCheckHTML(R)}</div></section>
      <section class="sec band noprint" aria-labelledby="rsjp"><h2 id="rsjp">${esc(tx('Job posting check', 'Revisión con la vacante'))}</h2><label for="rsPost" class="small">${esc(tx('Paste the job posting here', 'Pega aquí la vacante'))}</label><textarea id="rsPost" data-rspost="1" rows="5" maxlength="12000">${esc(RS_POST.text)}</textarea><div id="rsPostRes">${rsPostHTML(R)}</div></section></div></div>
    <p class="tiny muted noprint">${esc(tx('Your résumé is saved with your McLearn progress on this device (and in your free account if you sign in). Backup in Settings includes it.', 'Tu currículum se guarda con tu progreso en este dispositivo (y en tu cuenta gratis si inicias sesión). La copia de seguridad lo incluye.'))}</p>`;
};
let rsTimer;
function rsSet(path, v){ const R = rsS(), p = path.split('.'); let o = R; for (let i = 0; i < p.length - 1; i++) { o = o[p[i]]; if (o == null) return; } o[p[p.length - 1]] = v; }
function rsRefresh(){ const R = rsS(), d = $('#jbDoc'); if (d) d.outerHTML = rsDocHTML(R); const c = $('#rsCheck'); if (c) c.innerHTML = rsCheckHTML(R); const pr = $('#rsPostRes'); if (pr) pr.innerHTML = rsPostHTML(R); }
document.addEventListener('input', e => {
  const t = e.target;
  if (t.dataset.rs) { rsSet(t.dataset.rs, t.value); rsRefresh(); clearTimeout(rsTimer); rsTimer = setTimeout(save, 400); }
  if (t.dataset.rspost) { RS_POST.text = t.value; const pr = $('#rsPostRes'); if (pr) pr.innerHTML = rsPostHTML(rsS()); }
  if (t.dataset.cl) { clSet(t.dataset.cl, t.value); clRefresh(); clearTimeout(rsTimer); rsTimer = setTimeout(save, 400); }
});
const rsOpen = id => { const d = $('#' + id); if (d) d.open = true; };
A.rsAdd = b => { const R = rsS(), k = b.dataset.k; R[k].push({...RS_NEW[k]}); save(); redraw(); rsOpen({exp:'rs4', edu:'rs5', certs:'rs6', extra:'rs7'}[k]); const f = document.getElementById(`rs_${k}_${R[k].length - 1}_${Object.keys(RS_NEW[k])[0]}`); if (f) f.focus(); };
A.rsDel = b => { const R = rsS(), k = b.dataset.k, i = +b.dataset.i; ask(tx('Remove this entry from your résumé?', '¿Quitar esta entrada?'), () => { R[k].splice(i, 1); save(); redraw(); rsOpen({exp:'rs4', edu:'rs5', certs:'rs6', extra:'rs7'}[k]); }, tx('Remove', 'Quitar')); };
A.rsMove = b => { const R = rsS(), k = b.dataset.k, i = +b.dataset.i; if (i < 1) return; [R[k][i - 1], R[k][i]] = [R[k][i], R[k][i - 1]]; save(); redraw(); rsOpen({exp:'rs4', edu:'rs5', certs:'rs6', extra:'rs7'}[k]); };
A.rsTpl = b => { rsS().tpl = b.dataset.k; save(); redraw(); };
A.rsAddSkill = b => { const R = rsS(), s = b.dataset.s, have = rsSkills(R); if (!have.some(x => x.toLowerCase() === s.toLowerCase())) R.skills = have.concat(s).join(', '); save(); redraw(); rsOpen('rs3'); };
A.rsImport = () => { const R = rsS(), have = R.certs.map(c => c.name); let n = 0;
  rsCourses().forEach(({c, date}) => { if (have.includes(c.title)) return; R.certs.push({name:c.title, org:'McLearn Media (online course completion)', year:date}); n++; });
  save(); redraw(); rsOpen('rs6'); toast(n ? tx(`Added ${n} course(s).`, `Se agregaron ${n} curso(s).`) : tx('Those courses are already listed.', 'Esos cursos ya están.')); };
A.rsProjects = () => { const R = rsS(), lines = (S.projects || []).slice(0, 6).map(p => { const c = p.course && byId(p.course); return p.title + (c ? ` (${c.title})` : ''); });
  let x = R.extra.find(e => /project/i.test(e.title)); if (!x) { x = {title:tx('Projects', 'Proyectos'), text:''}; R.extra.push(x); }
  const have = rsLines(x.text); x.text = have.concat(lines.filter(l => !have.includes(l))).join('\n'); save(); redraw(); rsOpen('rs7'); toast(tx('Projects added. Add a result or number to each one.', 'Proyectos agregados. Agrega un resultado a cada uno.')); };
A.rsStarter = () => { const R = rsS(), P = jbS().profile, top = jbRanked().slice(0, 1)[0], sk = rsSkills(R).slice(0, 3), done = rsCourses().slice(0, 2).map(d => d.c.title);
  const want = P.titles.split(',')[0].trim() || (top ? jbQ(top.j).toLowerCase() : tx('new', 'nuevo'));
  const who = R.headline || (R.exp[0] && R.exp[0].title) || tx('Motivated and dependable learner', 'Aprendiz motivado y confiable');
  const s = [`${who}${done.length ? ` with training in ${done.join(' and ')}` : ''}.`, sk.length ? `Skilled in ${sk.slice(0, -1).join(', ')}${sk.length > 1 ? ' and ' : ''}${sk[sk.length - 1]}.` : 'Known for showing up on time, learning fast and working well with others.', `Seeking a ${want} position where I can contribute from day one and keep growing.`].join(' ');
  const go = () => { R.summary = s; save(); redraw(); rsOpen('rs2'); toast(tx('Starter summary added. Make it yours: change any word.', 'Resumen inicial agregado. Hazlo tuyo.')); };
  if (R.summary.trim()) ask(tx('Replace your current summary with a starter?', '¿Reemplazar tu resumen actual?'), go, tx('Replace', 'Reemplazar')); else go(); };

/* ---------- Output: print, Word, plain text ---------- */
function rsPrint(){ document.documentElement.classList.add('jb-print'); const off = () => { document.documentElement.classList.remove('jb-print'); window.removeEventListener('afterprint', off); }; window.addEventListener('afterprint', off); window.print(); setTimeout(off, 60000); }
const RS_WORDCSS = 'body{font-family:Calibri,Arial,sans-serif;font-size:11pt;color:#111}h1{font-size:20pt;margin:0}h2{font-size:12pt;text-transform:uppercase;border-bottom:1px solid #999;margin:12pt 0 4pt}p{margin:2pt 0}ul{margin:2pt 0 6pt 18pt}.rs-row{display:block}.rs-row span{float:right}.rs-sub{font-style:italic}.rs-hl,.rs-contact{margin:2pt 0}';
function rsDownloadWord(html, name){ const doc = `<html xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:w="urn:schemas-microsoft-com:office:word"><head><meta charset="utf-8"><title>${esc(name)}</title><style>${RS_WORDCSS}</style></head><body>${html}</body></html>`;
  dl(name.replace(/[^\w\- ]+/g, '').trim().replace(/\s+/g, '-') + '.doc', doc, 'application/msword'); }
const rsFile = (R, what) => `${R.name || 'My'} ${what}`;
A.rsPrint = () => rsPrint();
A.rsWord = b => { if (b.dataset.k === 'letter') { const L = clCur(); rsDownloadWord(clDocHTML(L), rsFile(rsS(), 'Cover Letter')); } else rsDownloadWord(rsDocHTML(rsS()), rsFile(rsS(), 'Resume')); toast(tx('Word file created. Open it in Word or Google Docs.', 'Archivo Word creado.')); };
A.rsCopy = b => copy(b.dataset.k === 'letter' ? clPlain(clCur()) : rsPlain(rsS()), tx('Copied. Paste it into the application form.', 'Copiado. Pégalo en la solicitud.'));

/* ---------- Cover letter builder ---------- */
const CL_NEW = () => ({id:uid(), company:'', manager:'', title:'', source:'', why:'', strengths:'', body:'', date:localDay()});
function clCur(){ const J = jbS(); rsS(); if (!J.letters.length) J.letters.push(CL_NEW()); if (J.letterAt >= J.letters.length) J.letterAt = 0; return J.letters[J.letterAt]; }
function clSet(k, v){ clCur()[k] = v; }
function clBuild(L){
  const R = rsS(), e = R.exp[0], b = e ? rsLines(e.bullets) : [], sk = rsSkills(R).slice(0, 3), done = rsCourses().slice(0, 2).map(d => d.c.title);
  const lc = s => s ? s[0].toLowerCase() + s.slice(1).replace(/\.$/, '') : '';
  const p1 = `I am writing to apply for the ${L.title || '[job title]'} position at ${L.company || '[company]'}${L.source ? `, which I found on ${L.source}` : ''}. ${L.why || 'Your work in this community matters to me, and this role is a strong fit for my skills and goals.'}`;
  const p2 = e ? `In my role as ${e.title || 'a team member'}${e.org ? ` at ${e.org}` : ''}, I ${lc(b[0] || 'learned to work carefully and dependably')}${b[1] ? `, and I ${lc(b[1])}` : ''}. That experience taught me to stay calm, follow through and put the customer first.`
    : `Through my training${done.length ? `, including ${done.join(' and ')},` : ''} I have built skills in ${sk.length ? sk.join(', ') : 'communication, problem solving and teamwork'}, and I am ready to put them to work.`;
  const p3 = `I would bring ${L.strengths || (sk.length ? sk.join(', ') : 'reliability, a strong work ethic and a willingness to learn')} to your team.${e && done.length ? ` I have also completed McLearn Media courses in ${done.join(' and ')}.` : ''}`;
  const p4 = `Thank you for your time and consideration. I would welcome the chance to talk about how I can help ${L.company || 'your team'}.${R.phone || R.email ? ` I can be reached at ${[R.phone, R.email].filter(Boolean).join(' or ')}.` : ''}`;
  return [p1, p2, p3, p4].join('\n\n');
}
function clPlain(L){ const R = rsS(); return [R.name, [R.city, R.phone, R.email].filter(Boolean).join(' | '), '', fmtDate(L.date + 'T12:00:00'), '', L.manager || 'Hiring Manager', L.company, '', `Dear ${L.manager || 'Hiring Manager'},`, '', L.body || clBuild(L), '', 'Sincerely,', R.name || ''].filter((x, i, a) => x !== undefined).join('\n'); }
function clDocHTML(L){ const R = rsS(), body = (L.body || clBuild(L)).split(/\n\s*\n/).map(p => `<p>${esc(p.trim())}</p>`).join('');
  return `<div class="rs-doc cl-doc rs-${esc(R.tpl)}" id="jbDoc"><header class="rs-head"><h1>${esc(R.name || tx('Your Name', 'Tu nombre'))}</h1><p class="rs-contact">${[R.city, R.phone, R.email, R.link].filter(Boolean).map(esc).join('<span class="rs-sep"> | </span>')}</p></header>
    <p>${esc(fmtDate(L.date + 'T12:00:00'))}</p><p>${esc(L.manager || 'Hiring Manager')}${L.company ? '<br>' + esc(L.company) : ''}</p><p>Dear ${esc(L.manager || 'Hiring Manager')},</p>${body}<p>Sincerely,<br>${esc(R.name || '')}</p></div>`; }
function clRefresh(){ const d = $('#jbDoc'); if (d) d.outerHTML = clDocHTML(clCur()); }
V.coverletter = () => {
  const head = jbHead(tx('Jobs and careers', 'Empleos y carreras'), tx('Cover letter builder', 'Creador de carta de presentación'), tx('Answer a few questions about the job. McLearn drafts a one-page letter from your résumé, and you make it yours.', 'Responde unas preguntas sobre el empleo. McLearn redacta una carta de una página con tu currículum y tú la ajustas.'));
  if (jbKid()) return head + jbKidNote();
  const J = jbS(), L = clCur(), R = rsS();
  const pick = J.letters.length > 1 ? `<div class="row"><label for="clPick" class="small">${esc(tx('Letter', 'Carta'))}</label><select id="clPick" data-act="clPick">${J.letters.map((x, k) => `<option value="${k}"${k === J.letterAt ? ' selected' : ''}>${esc(x.company || x.title || tx(`Letter ${k + 1}`, `Carta ${k + 1}`))}</option>`).join('')}</select></div>` : '';
  const f = (k, label, o) => { o = o || {}; const id = 'cl_' + k; return `<div${o.wide ? ' class="rs-wide"' : ''}><label for="${id}">${esc(label)}</label>${o.area ? `<textarea id="${id}" data-cl="${k}" rows="${o.rows || 3}" maxlength="${o.max || 600}" placeholder="${esc(o.ph || '')}">${esc(L[k])}</textarea>` : `<input id="${id}" data-cl="${k}" maxlength="120" value="${esc(L[k])}" placeholder="${esc(o.ph || '')}">`}</div>`; };
  return head + jbTabs('coverletter') + (R.name ? '' : `<p class="note small">${esc(tx('Start your résumé first: the letter uses your name, contact details and experience from it.', 'Empieza tu currículum primero: la carta usa tu nombre, contacto y experiencia.'))} <a href="#resume">${esc(tx('Open the résumé builder', 'Abrir el creador de currículum'))}</a></p>`)
    + `<div class="rs-wrap"><div class="rs-edit noprint"><section class="band">${pick}<div class="form rs-grid">${f('title', tx('Job title', 'Puesto'), {ph:tx('Pharmacy Technician', 'Técnico de farmacia')})}${f('company', tx('Company or agency', 'Empresa o agencia'))}${f('manager', tx('Hiring manager\'s name (if you know it)', 'Nombre de quien contrata (si lo sabes)'))}${f('source', tx('Where you found the job', 'Dónde viste la vacante'), {ph:'USAJOBS'})}
      ${f('why', tx('Why this employer? One or two sentences.', '¿Por qué este empleador? Una o dos oraciones.'), {area:true, wide:true, ph:tx('I have been a patient at your pharmacy for years and admire how your staff treats people.', 'He sido cliente por años y admiro cómo tratan a la gente.')})}
      ${f('strengths', tx('Your top strengths for this job (match the posting)', 'Tus mayores fortalezas para este empleo'), {wide:true})}</div>
      <div class="row"><button class="btn" data-act="clBuild">${esc(tx('Write my letter', 'Escribir mi carta'))}</button><button class="btn quiet" data-act="clNew">${esc(tx('Start a new letter', 'Nueva carta'))}</button>${J.letters.length > 1 ? `<button class="btn quiet" data-act="clDel">${esc(tx('Delete this letter', 'Borrar esta carta'))}</button>` : ''}</div></section>
      <section class="band"><div class="form">${f('body', tx('Your letter (edit freely; blank lines start new paragraphs)', 'Tu carta (edítala; una línea en blanco empieza un párrafo)'), {area:true, rows:14, max:4000, wide:true})}</div>
      <ul class="list small"><li>${esc(tx('Keep it to one page: three or four short paragraphs.', 'Una página: tres o cuatro párrafos cortos.'))}</li><li>${esc(tx('Use the exact job title and two or three words from the posting.', 'Usa el nombre exacto del puesto y dos o tres palabras de la vacante.'))}</li><li>${esc(tx('Give one real example with a result or number.', 'Da un ejemplo real con un resultado o número.'))}</li></ul></section></div>
      <div class="rs-side"><div class="rs-paper">${clDocHTML(L)}</div>${rsOut('letter')}</div></div>`;
};
A.clBuild = () => { const L = clCur(), go = () => { L.body = clBuild(L); save(); redraw(); const t = $('#cl_body'); if (t) t.focus(); toast(tx('Draft ready. Read it out loud and make it sound like you.', 'Borrador listo. Léelo en voz alta y hazlo tuyo.')); };
  if (L.body.trim()) ask(tx('Replace your letter with a new draft?', '¿Reemplazar tu carta con un nuevo borrador?'), go, tx('Replace', 'Reemplazar')); else go(); };
A.clNew = () => { const J = jbS(); J.letters.unshift(CL_NEW()); J.letterAt = 0; save(); redraw(); const t = $('#cl_title'); if (t) t.focus(); };
A.clDel = () => { const J = jbS(); ask(tx('Delete this cover letter?', '¿Borrar esta carta?'), () => { J.letters.splice(J.letterAt, 1); J.letterAt = 0; save(); redraw(); }, tx('Delete', 'Borrar')); };
A.clPick = t => { jbS().letterAt = +t.value; save(); redraw(); };
A.jbLetterFor = b => { const J = jbS(), a = J.apps.find(x => x.id === b.dataset.id); if (!a) return; rsS(); const L = CL_NEW(); L.title = a.title; L.company = a.org; J.letters.unshift(L); J.letterAt = 0; save(); location.hash = 'coverletter'; };
if (/[?&]jobtest\b/.test(location.search)) window.__jb = {S:() => S, JB_JOBS, jbRanked, jbForCourse, rsSkills, rsPlain, byId, courses:() => courses, localDay};  // used by tests/run35-jobs.js only
