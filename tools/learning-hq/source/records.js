/* ===================== Mississippi pathways and the printable study activity record =====================
   #mississippi: study plans for Mississippi learners and future teachers, with official links (MDE educator
   licensure, ETS Praxis Mississippi requirements, Mississippi Foundations of Reading, ACT, SAT) and an
   eligibility notice. McLearn Media is based in Brandon, Mississippi. No cut scores are stored here.
   #record: a printable record of the learner's own study activity, kept on the device. */
I.mississippi = '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>';
I.record = '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>';
NAV.push(['mississippi', 'Mississippi pathways'], ['record', 'My study record']);
const MS_LINKS = [
  ['Mississippi Department of Education: Office of Educator Licensure', 'https://www.mdek12.org/OEL', 'Licenses, endorsements, alternate routes, applications and current rules.'],
  ['ETS: Mississippi Praxis testing requirements', 'https://praxis.ets.org/state-requirements/mississippi-overview.html', 'Which Praxis tests Mississippi requires for each license area, and how scores reach MDE.'],
  ['ETS Praxis: test information and registration', 'https://www.ets.org/praxis.html', 'Register, find test dates and centers, and get official study companions.'],
  ['Mississippi Foundations of Reading (Pearson)', 'https://ms.nesinc.com/', 'Registration and information for the Foundations of Reading test used in Mississippi.'],
  ['ACT: official test information', 'https://www.act.org/', 'Registration, test dates and official ACT preparation.'],
  ['College Board: SAT Suite', 'https://satsuite.collegeboard.org/sat', 'Registration, the Bluebook app and free official SAT practice.']
];
const MS_PLANS = [
  ['Future elementary teacher', 'Basic skills, reading instruction and pedagogy for a first license.', ['praxis5752', 'for890', 'praxis5205', 'praxis_plt']],
  ['Special education', 'Inclusive practice, individualized supports and collaboration.', ['praxis5355']],
  ['Gifted education endorsement', 'Identifying and serving advanced learners.', ['praxis5358']],
  ['ESOL endorsement', 'Language acquisition, instruction and assessment for English learners.', ['praxis5362']],
  ['School leadership', 'Educational leadership for aspiring principals and administrators.', ['praxis5412', 'leadership']],
  ['College bound', 'ACT and Digital SAT preparation for Mississippi students.', ['act', 'sat']]
];
V.mississippi = () => { const rp = S.regionalPlan, msPlan = /mississippi/i.test(rp.jurisdictionName || '');
  return `<h1 tabindex="-1">Mississippi pathways</h1><p class="muted reading">McLearn Media is based in Brandon, Mississippi. These study plans help Mississippi learners and future teachers prepare, with direct links to the official sources for every requirement.</p>
  <div class="note"><b>Eligibility notice.</b> A study pathway is a planning aid. It does not decide eligibility for a Mississippi license, alternate route, examination, admission or employment. Requirements, test codes and passing scores change: confirm them with the Mississippi Department of Education and the testing organization before you register or apply. McLearn Media is not affiliated with MDE, ETS, Pearson, ACT or College Board.</div>
  <section class="sec band"><h2>Official information</h2><ul class="list">${MS_LINKS.map(([t, u, d]) => `<li><a href="${esc(u)}" target="_blank" rel="noopener"><b>${esc(t)}</b></a><br><span class="small muted">${esc(d)}</span></li>`).join('')}</ul></section>
  <section class="sec band"><h2>Good to know</h2><ul><li>According to ETS, initial teacher licensure in Mississippi calls for a bachelor's degree, an approved teacher education program or alternate route program, and passing scores on the Praxis tests for your license area.</li>
    <li>ETS says that if you test in Mississippi and your Praxis profile has a Mississippi address, your scores go to MDE automatically. Otherwise, add MDE as a score recipient when you register.</li>
    <li>Elementary education candidates in Mississippi also take a Foundations of Reading test. Check the current test and passing score on the official pages above.</li>
    <li>Save the passing score MDE lists for your test in each Praxis course's exam page, so your practice results are measured against it.</li></ul></section>
  <section class="sec"><h2>Study plans</h2><div class="grid">${MS_PLANS.map(([t, d, ids]) => { const cs = ids.map(byId).filter(Boolean);
    return `<article class="card"><h3>${esc(t)}</h3><p>${esc(d)}</p><ul class="small">${cs.map(c => `<li><a href="#course-${c.slug}">${esc(c.title)}</a> <span class="muted">· ${cpct(c)}%</span></li>`).join('')}</ul><button class="btn sm quiet" data-act="msPlan" data-ids="${ids.join(',')}" data-t="${esc(t)}">Add to my Mississippi plan</button></article>`; }).join('')}</div></section>
  ${msPlan ? `<p class="ok">Your plan is set for Mississippi${rp.targetCredential ? ': ' + esc(rp.targetCredential) : ''}. <a href="#pathway">Open My pathway</a> to see your courses and the verification checklist.</p>` : ''}
  <section class="sec band"><h2>Contact McLearn Media</h2><p>${esc(CONTACT.org)} · ${esc(CONTACT.unit)}<br>${esc(CONTACT.city)}<br><a href="mailto:${esc(CONTACT.email)}">${esc(CONTACT.email)}</a> · <a href="tel:+1${CONTACT.phone.replace(/\D/g, '')}">${esc(CONTACT.phone)}</a></p></section>`; };
A.msPlan = b => { const rp = S.regionalPlan, ids = b.dataset.ids.split(',').filter(byId);
  Object.assign(rp, {regionType:'us_state', jurisdictionName:'Mississippi', targetCredential:rp.targetCredential || b.dataset.t}); rp.bundledCourses = [...new Set([...rp.bundledCourses, ...ids])];
  log('Added to my Mississippi plan: ' + b.dataset.t); save(); redraw(); toast('Added to your Mississippi plan.'); };

/* ---------- Printable study activity record ---------- */
V.record = () => { const started = courses.filter(c => prog(c.id).started), days = typeof activeDays === 'function' ? activeDays().size : 0;
  const ex = S.examHistory.filter(h => !h.half), byC = {}; S.completedLessons.forEach(k => { const [cid, i] = k.split(':'); (byC[cid] = byC[cid] || []).push(+i); });
  return `<div class="row noprint" style="justify-content:space-between;margin-bottom:12px"><span class="small muted">Everything here comes from this device.</span><button class="btn" data-act="print">Print or save PDF</button></div>
  <div class="band"><p class="small muted">${esc(CONTACT.org)} · ${esc(CONTACT.unit)}</p><h1 tabindex="-1">Study activity record</h1>
  <p><b>${esc(S.name || 'Learner')}</b> · learning since ${esc(fmtDate(S.since))} · printed ${esc(fmtDate(new Date()))}</p>
  <div class="stats"><div class="stat"><span>Lessons completed</span><b>${S.completedLessons.length}</b></div><div class="stat"><span>Practice questions</span><b>${S.questionAttempts.toLocaleString()}</b><small>${S.questionAttempts ? accuracy() + '% correct' : ''}</small></div>
  <div class="stat"><span>Study time</span><b>${fmtMin(totalMin())}</b><small>${fmtMin(S.estimatedMinutes)} logged by hand</small></div><div class="stat"><span>Study days</span><b>${days}</b><small>best streak ${typeof bestStreak === 'function' ? bestStreak() : streak()} days</small></div></div></div>
  <section class="sec band"><h2>Courses</h2>${started.length ? `<table class="stack"><thead><tr><th>Course</th><th class="num">Lessons</th><th class="num">Best practice set</th><th class="num">Best full exam</th><th>Started</th></tr></thead><tbody>${started.map(c => { const be = ex.filter(h => h.course === c.id).map(h => pct(h.score, h.total));
    return `<tr><td>${esc(c.title)}${isDone(c) ? ' ✓' : ''}</td><td class="num" data-l="Lessons">${prog(c.id).completed.length}/${nLessons(c)}</td><td class="num" data-l="Best practice set">${bestScore(c.id) === null ? '–' : bestScore(c.id) + '%'}</td><td class="num" data-l="Best full exam">${be.length ? Math.max(...be) + '%' : '–'}</td><td data-l="Started">${prog(c.id).startedAt ? esc(fmtDate(prog(c.id).startedAt)) : ''}</td></tr>`; }).join('')}</tbody></table>` : '<p class="muted">No courses started yet.</p>'}</section>
  ${Object.keys(byC).length ? `<section class="sec band"><h2>Lessons completed</h2>${Object.entries(byC).map(([cid, is]) => { const c = byId(cid); if (!c) return ''; return `<h3>${esc(c.title)}</h3><ul class="small">${is.sort((a, b) => a - b).map(i => `<li>${c.lessons[i] ? esc(c.lessons[i].title) : 'Lesson ' + (i + 1)}${S.lessonDates[cid + ':' + i] ? ` <span class="muted">· ${esc(fmtDate(S.lessonDates[cid + ':' + i]))}</span>` : ''}</li>`).join('')}</ul>`; }).join('')}</section>` : ''}
  ${ex.length ? `<section class="sec band"><h2>Full-length practice exams</h2><ul class="small">${ex.slice(0, 20).map(h => `<li>${esc((byId(h.course) || {title:'Course'}).title)}: ${h.score}/${h.total} (${pct(h.score, h.total)}%) · ${esc(fmtDate(h.date))}</li>`).join('')}</ul></section>` : ''}
  <section class="sec band"><h2>Recent activity</h2>${S.activity.length ? `<ul class="small">${S.activity.slice(0, 40).map(a => `<li>${esc(a.message)} <span class="muted">· ${esc(new Date(a.date).toLocaleString())}</span></li>`).join('')}</ul>` : '<p class="muted">No activity recorded yet.</p>'}</section>
  <p class="tiny muted">This record summarizes study activity saved on the learner's own device. It is not an official exam score, transcript, certification, license or academic credit, and practice results do not predict official scores.</p>`; };
