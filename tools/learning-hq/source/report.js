/* ===================== Readiness score report (report.js) =====================
   A diagnostic report for every exam course, modeled on how official score reports break results down by
   content category. It reuses the readiness estimate in exam.js and the official-outline crosswalk built by
   merge.py (course.crosswalk), and adds:
   - a breakdown by official category, with each category's share of the real test,
   - a ranking of categories by the real-test questions they are likely costing the learner
     (real-test questions in the category x the learner's miss rate there), with a study tip and lesson links,
   - the readiness range (never a single predicted score), labeled as an estimate,
   - the learner's own saved state passing score (the app stores none itself),
   - a copy and print version at #report-<course slug>.
   Nothing here invents a cut score, a scaled-score conversion or an error band: the weights come from EXAMS
   (exam.js) or, for tests split by section (ACT, SAT), from the official ranges written in the crosswalk. */

/* Real-test weight for a crosswalk row on a test whose sections are not split into categories in EXAMS.
   Uses an exact count from the section's rcs list when there is one; otherwise the midpoint of the official
   percent range in the crosswalk's weight text, times the section's real question count. */
function rpSectionWeight(E, row){
  const name = lc(row.bank[0] || ''), secs = E.sections.filter(s => s.match && s.match.some(m => name.startsWith(lc(m))));
  if (!secs.length) return null;
  const optional = secs.some(s => s.optional), total = secs.reduce((n, s) => n + s.count, 0);
  /* Sections split into modules (SAT) each carry their own rcs list, so add the count across them. */
  const rcw = secs.reduce((n, s) => n + ((s.rcs || []).find(([x]) => lc(x) === name) || [0, 0])[1], 0);
  const section = secs[0].name.replace(/, module \d/, '').replace(/ \(optional\)/, '');
  if (rcw) return {w:rcw, optional, section, secTotal:total};
  const m = /(\d+(?:\.\d+)?)(?:\s*-\s*(\d+(?:\.\d+)?))?%/.exec(row.weight || '');
  if (!m) return null;
  const mid = m[2] ? (+m[1] + +m[2]) / 2 : +m[1];
  return {w:total * mid / 100, optional, section, secTotal:total};
}

/* One row per official category: real-test weight, the learner's practice record and the matching lessons. */
function readyRows(c){
  const R = readiness(c); if (!R) return null;
  const E = R.E, X = c.crosswalk, xrows = X ? X.rows.filter(r => !r.group && r.bank && r.bank.length) : [];
  const key = q => lc(q.rc || q.category), stat = idx => {
    const a = idx.filter(i => S.qLast[c.id + ':' + i] !== undefined), right = a.filter(i => S.qLast[c.id + ':' + i] === 1).length;
    return {answered:a.length, right, acc:a.length ? pct(right, a.length) : null}; };
  const lessonsOf = xr => { const L = []; (xr ? xr.topics : []).forEach(t => (t.lessons || []).forEach(i => { if (c.lessons[i] && !L.includes(i)) L.push(i); })); return L; };
  let rows;
  if (E.sections.some(s => s.cats)) {
    const multi = E.sections.filter(s => s.cats && !s.optional).length > 1;
    const cats = E.sections.filter(s => s.cats && !s.optional).flatMap(s => s.cats.map(x => [...x, multi ? s.name : null]));
    rows = cats.map(([label, w, names, section]) => {
      const idx = c.questions.map((q, i) => inCat(q, names) ? i : -1).filter(i => i >= 0);
      const xr = xrows.find(r => r.bank.some(b => names.some(n => lc(n) === lc(b))));
      if (section && !lc(label).startsWith(lc(section.replace(/ \(.*$/, '')))) label = section.replace(/ \(.*$/, '') + ': ' + label;
      return {label, w, section, idx, xr, lessons:lessonsOf(xr), topics:xr ? xr.topics.map(t => t.t) : [], ...stat(idx)};
    });
  } else {
    rows = xrows.map(xr => {
      const sw = rpSectionWeight(E, xr); if (!sw || sw.optional) return null;
      const names = xr.bank.map(lc), idx = c.questions.map((q, i) => names.includes(key(q)) ? i : -1).filter(i => i >= 0);
      return {label:xr.cat, w:sw.w, section:sw.section, secTotal:sw.secTotal, idx, xr, lessons:lessonsOf(xr), topics:xr.topics.map(t => t.t), ...stat(idx)};
    }).filter(Boolean);
  }
  const total = rows.reduce((n, r) => n + r.w, 0) || 1;
  /* Tests scored by section (ACT, SAT, Core, WorkKeys) show each category's share of its own section. */
  rows.forEach(r => { const st = r.section ? (r.secTotal || rows.filter(x => x.section === r.section).reduce((n, x) => n + x.w, 0)) : total;
    r.share = Math.round(r.w / st * 100); r.shareText = r.section && r.share >= 100 ? 'all of ' + r.section.replace(/ \(.*$/, '') : r.section ? `${r.share}% of ${r.section.replace(/ \(.*$/, '')}` : `${r.share}%`; r.measured = r.answered >= CAT_MIN; r.lost = r.measured ? r.w * (100 - r.acc) / 100 : null; });
  const ranked = rows.filter(r => r.measured).sort((a, b) => b.lost - a.lost), unmeasured = rows.filter(r => !r.measured);
  return {R, E, rows, ranked, unmeasured, total};
}

const rpQ = n => n >= 10 ? String(Math.round(n)) : (Math.round(n * 10) / 10).toString(), rpW = n => String(Math.max(1, Math.round(n)));
function rpTip(r){
  if (!r.measured) return `Not measured yet: answer at least ${CAT_MIN} practice questions here (you have ${r.answered}) so this category can be ranked.`;
  if (r.acc < CLOSE) return `Top priority. Re-read the lessons below, write down the rule behind each miss, then practice this category until you reach ${TARGET}%.`;
  if (r.acc < TARGET) return `Close. Retry the questions you missed here, re-read the explanation for each, then practice 15 new ones to push past ${TARGET}%.`;
  return 'Strong. Keep it fresh with daily review so it stays strong on test day.';
}
function rpPracticeBtn(c, r, cls){
  if (!r.idx.length) return '';
  return `<button class="btn sm ${cls || 'quiet'}" data-act="practiceRp" data-c="${c.slug}" data-l="${esc(r.label)}">Practice 15 in this category</button>`;
}
const rpLessons = (c, r, max) => r.lessons.slice(0, max || 4).map(i => `<a href="#lesson-${c.slug}-${i}">${esc(c.lessons[i].title)}</a>`).join('; ');
const rpStateScore = c => (S.passScore || {})[c.id] || {};

/* Short version inside the course's readiness section. */
function readyTeaser(c){
  const D = readyRows(c); if (!D || !D.rows.length) return '';
  const top = D.ranked.filter(r => r.lost > 0).slice(0, 3), max = Math.max(1, ...top.map(r => r.lost));
  return `<h3 id="rp-where">Where your points are going</h3>
    <p class="small">Each official category is ranked by the real-test questions it is likely costing you: the number of questions it has on the real test times the share you are missing in practice. Fix the top one first.</p>
    ${top.length ? `<ol class="rp-rank">${top.map(r => `<li><div class="rp-head"><b>${esc(r.label)}</b> <span class="small muted">· ${r.acc}% correct · about ${rpQ(r.lost)} of ${rpW(r.w)} real-test questions missed</span></div>
      <div class="rp-bar" aria-hidden="true"><i style="width:${Math.max(4, Math.round(r.lost / max * 100))}%"></i></div>
      <p class="small" style="margin:6px 0">${esc(rpTip(r))}</p>${r.lessons.length ? `<p class="small" style="margin:0 0 6px"><b>Lessons:</b> ${rpLessons(c, r, 3)}</p>` : ''}${rpPracticeBtn(c, r)}</li>`).join('')}</ol>`
      : `<div class="empty">${D.ranked.length ? 'No category is losing points in your recent practice. Keep reviewing to hold it there.' : `Answer at least ${CAT_MIN} practice questions in a category to see it ranked here.`}</div>`}
    <div class="row"><a class="btn quiet" href="#report-${c.slug}">Open my full readiness report</a></div>`;
}

/* The full report, printable, at #report-<slug>. */
CV.report = c => {
  const D = readyRows(c);
  if (!D) return `<div class="band"><h1 tabindex="-1">Readiness report</h1><p>This course has no practice exam, so there is no readiness report.</p><a class="btn" href="#course-${c.slug}">Back to the course</a></div>`;
  const {R, E} = D, g = R.range, ps = rpStateScore(c), today = fmtDate(new Date().toISOString());
  const statusText = !g ? 'No estimate yet' : g.lo >= TARGET ? 'On track' : g.hi < CLOSE ? 'Not yet' : 'Close';
  const need = [R.answered < READY_MIN ? `answer ${READY_MIN - R.answered} more practice questions` : '', R.full.length ? '' : 'take one timed full-length practice exam'].filter(Boolean);
  const hasState = /^praxis|^for890$/.test(c.id);
  return `<p class="small noprint"><a href="#course-${c.slug}">${esc(c.title)}</a></p>
  <div class="sech"><div><h1 tabindex="-1">My readiness report</h1><p>${esc(c.title)} · ${esc(S.name || 'Learner')} · ${esc(today)}</p></div>
    <div class="row noprint"><button class="btn" data-act="copyReadyReport" data-c="${c.slug}">Copy my report</button><button class="btn quiet" data-act="print">Print or save PDF</button></div></div>
  <p class="note rp-est"><b>Estimate only. This is not an official score.</b> It comes from your practice in this app. Only ${esc(c.publisher || 'the test maker')} can give you an official score.</p>
  <section class="sec band"><h2>Overall</h2>
    <dl class="facts"><div><dt>Status</dt><dd>${esc(statusText)}</dd></div><div><dt>Likely percent correct</dt><dd>${g ? `${g.lo}% to ${g.hi}%` : '–'}</dd></div>
      <div><dt>Practice answers</dt><dd>${R.answered}</dd></div><div><dt>Full-length exams</dt><dd>${R.full.length}</dd></div></dl>
    ${g ? `<p class="small">A range, not a single number, because a few hundred practice answers can't pin a score down exactly. Your result on test day could fall anywhere in it, and a change of a few points between reports is normal and may not mean real progress or loss.</p>`
      : `<p class="small">An estimate needs enough evidence to mean something. To unlock it, ${esc(need.join(' and '))}.</p>`}
    ${hasState ? (ps.score ? `<p class="small"><b>Your passing score:</b> ${esc(ps.state || 'Your state')} requires ${esc(String(ps.score))} (saved by you from the official requirements page). That is a scaled score. It can't be converted exactly from a percent correct, because the conversion changes from one test form to the next, so this report does not predict a scaled score. Aim for the low end of your range to clear ${TARGET}%.</p>`
      : `<p class="small"><b>Your passing score:</b> not saved yet. Each state sets its own, so look it up on the official requirements page and save it in the <a href="#course-${c.slug}">course's exam section</a>.</p>`)
      : `<p class="small">${esc(E.pass)}</p>`}
  </section>
  <section class="sec band"><h2>By official category</h2>
    <p class="small">Ranked by the real-test questions each category is likely costing you. Categories with fewer than ${CAT_MIN} answers are listed last, because they can't be measured yet.</p>
    <table class="stack"><thead><tr><th class="num">Rank</th><th>Official category</th><th class="num">Share of the real test</th><th class="num">You've answered</th><th class="num">Your accuracy</th><th class="num">Real-test questions likely missed</th></tr></thead><tbody>
    ${[...D.ranked, ...D.unmeasured].map((r, k) => `<tr><td class="num" data-l="Rank">${r.measured ? k + 1 : '–'}</td><td>${esc(r.label)}</td><td class="num wrap" data-l="Share of the real test">${esc(r.shareText)} (about ${rpW(r.w)} questions)</td><td class="num" data-l="You've answered">${r.answered}</td><td class="num" data-l="Your accuracy">${r.acc === null ? '–' : r.acc + '%'}</td><td class="num" data-l="Real-test questions likely missed">${r.measured ? 'about ' + rpQ(r.lost) : 'not measured'}</td></tr>`).join('')}
    </tbody></table>
    <div class="rp-bars" aria-hidden="true">${[...D.ranked, ...D.unmeasured].map(r => `<div class="rp-brow"><span>${esc(r.label)}</span><div class="rp-bar"><i class="rp-share" style="width:${r.share}%"></i>${r.measured ? `<i class="rp-lost" style="width:${Math.max(1, r.share * (100 - r.acc) / 100)}%"></i>` : ''}</div></div>`).join('')}
      <p class="tiny muted">Light bar: the category's share of the real test. Dark bar: the part of that share you are likely missing now.</p></div>
  </section>
  <section class="sec band"><h2>What to study next</h2>
    <ol class="rp-rank">${[...D.ranked, ...D.unmeasured].map(r => `<li><div class="rp-head"><b>${esc(r.label)}</b>${r.measured ? ` <span class="small muted">· ${r.acc}% correct</span>` : ''}</div>
      <p class="small" style="margin:6px 0">${esc(rpTip(r))}</p>
      ${r.topics.length ? `<p class="small" style="margin:0 0 4px"><b>Topics in the official outline</b> (McLearn's wording): ${esc(r.topics.join('; '))}.</p>` : ''}
      ${r.lessons.length ? `<p class="small" style="margin:0 0 6px"><b>Lessons:</b> ${rpLessons(c, r, 6)}</p>` : ''}<span class="noprint">${rpPracticeBtn(c, r)}</span></li>`).join('')}</ol>
  </section>
  ${R.exams.length ? `<section class="sec band"><h2>My practice exams</h2><table class="stack"><thead><tr><th>Date</th><th>Length</th><th class="num">Score</th></tr></thead><tbody>${R.exams.slice(0, 6).map(h => `<tr><td>${esc(fmtDate(h.date))}</td><td data-l="Length">${h.half ? 'Half' : 'Full'}</td><td class="num" data-l="Score">${h.score}/${h.total} (${pct(h.score, h.total)}%)</td></tr>`).join('')}</tbody></table></section>` : ''}
  <section class="sec"><h2>How this report works</h2>
    <ul class="small">
      <li>Category shares come from the official test outline${c.crosswalk ? ` (${esc(c.crosswalk.source)})` : ''}. Where the test maker gives a range, the middle of the range is used, so shares are approximate.</li>
      <li>Your accuracy uses your most recent answer to each practice question in the category.</li>
      <li>"Real-test questions likely missed" is the category's number of real-test questions times the share you are missing in practice. It shows where extra study is likely to gain you the most points.</li>
      <li>The overall range blends your practice accuracy with your latest full-length exam. It is a percent correct, not a scaled score. The app does not convert it to a scaled score, because testing programs adjust that conversion for each test form and do not publish one fixed table.</li>
      <li>McLearn Media is not affiliated with ${esc(c.publisher || 'the test maker')}. No score or pass is guaranteed.</li>
    </ul></section>`;
};

/* Plain-text version for Copy my report. */
function readyReportText(c){
  const D = readyRows(c); if (!D) return '';
  const {R, E} = D, g = R.range, ps = rpStateScore(c), L = [];
  L.push(`McLearn Media readiness report: ${c.title}`, `${S.name || 'Learner'} · ${fmtDate(new Date().toISOString())}`, 'ESTIMATE ONLY. This is not an official score.', '');
  L.push(g ? `Likely percent correct: ${g.lo}% to ${g.hi}% (${g.lo >= TARGET ? 'on track' : g.hi < CLOSE ? 'not yet' : 'close'})` : 'No estimate yet: needs more practice answers and one full-length exam.');
  L.push(`Practice answers: ${R.answered}. Full-length exams: ${R.full.length}.`);
  if (/^praxis|^for890$/.test(c.id)) L.push(ps.score ? `My passing score: ${ps.state || 'my state'} requires ${ps.score} (scaled score, saved by me from the official requirements page).` : 'My passing score: not saved yet.');
  else L.push(E.pass);
  L.push('', 'By official category, ranked by real-test questions likely missed:');
  [...D.ranked, ...D.unmeasured].forEach((r, k) => {
    L.push(`${r.measured ? k + 1 + '.' : '-'} ${r.label}: ${r.shareText}${r.section ? '' : ' of the test'}; ${r.answered} answered; ${r.acc === null ? 'no accuracy yet' : r.acc + '% correct'}; ${r.measured ? 'about ' + rpQ(r.lost) + ' real-test questions likely missed' : 'not measured yet'}`);
    L.push(`   Next: ${rpTip(r)}`);
    if (r.lessons.length) L.push(`   Lessons: ${r.lessons.slice(0, 4).map(i => c.lessons[i].title).join('; ')}`);
  });
  L.push('', 'Category shares come from the official test outline; ranges use their midpoint. McLearn Media is not affiliated with the test maker. No score or pass is guaranteed.');
  return L.join('\n');
}

Object.assign(A, {
  copyReadyReport(b){ const c = bySlug(b.dataset.c); if (c) copy(readyReportText(c), 'Report copied. Paste it into an email or a note.'); },
  practiceRp(b){ const c = bySlug(b.dataset.c), D = c && readyRows(c), r = D && D.rows.find(x => x.label === b.dataset.l); if (!r || !r.idx.length) return;
    const unseen = shuffle(r.idx.filter(i => S.qLast[c.id + ':' + i] === undefined)), rest = shuffle(r.idx.filter(i => S.qLast[c.id + ':' + i] !== undefined)).sort((x, y) => (S.qLast[c.id + ':' + x] || 0) - (S.qLast[c.id + ':' + y] || 0));
    P = newSession(c.slug, [...unseen, ...rest].slice(0, 15).map(qi => ({c:c.id, qi}))); const h = '#practice-' + c.slug; if (location.hash === h) redraw(); else location.hash = h; }
});

/* Add the label and the ranked teaser to the readiness section on every exam course page. */
if (typeof readinessView === 'function') {
  const _rv = readinessView;
  readinessView = c => {
    let h = _rv(c); if (!h) return h;
    h = h.replace('<h3>Readiness estimate</h3>', '<h3>Readiness estimate</h3><p class="small rp-est"><b>Estimate only. This is not an official score.</b></p>');
    const k = h.indexOf('<h3>Readiness checklist</h3>');
    return k < 0 ? h + readyTeaser(c) : h.slice(0, k) + readyTeaser(c) + h.slice(k);
  };
}

/* Spanish interface text (see i18n.js). */
if (typeof ES !== 'undefined') Object.assign(ES, {
  'Where your points are going':'A dónde se van tus puntos', 'Open my full readiness report':'Abrir mi informe completo de preparación',
  'My readiness report':'Mi informe de preparación', 'Copy my report':'Copiar mi informe', 'Print or save PDF':'Imprimir o guardar PDF',
  'Estimate only. This is not an official score.':'Solo una estimación. No es un puntaje oficial.', 'Overall':'Resumen general', 'Status':'Estado',
  'Likely percent correct':'Porcentaje de aciertos probable', 'Practice answers':'Respuestas de práctica', 'Full-length exams':'Exámenes completos',
  'By official category':'Por categoría oficial', 'Rank':'Puesto', 'Official category':'Categoría oficial', 'Share of the real test':'Parte del examen real',
  "You've answered":'Has respondido', 'Your accuracy':'Tu precisión', 'Real-test questions likely missed':'Preguntas del examen real que probablemente fallarías',
  'What to study next':'Qué estudiar ahora', 'My practice exams':'Mis exámenes de práctica', 'How this report works':'Cómo funciona este informe',
  'Practice 15 in this category':'Practicar 15 de esta categoría', 'Lessons:':'Lecciones:', 'Your passing score:':'Tu puntaje para aprobar:',
  'On track':'Vas bien', 'Close':'Cerca', 'Not yet':'Todavía no', 'No estimate yet':'Aún no hay estimación', 'not measured':'sin medir',
  'Readiness report':'Informe de preparación', 'Back to the course':'Volver al curso',
  'Light bar: the category\'s share of the real test. Dark bar: the part of that share you are likely missing now.':'Barra clara: la parte del examen real que ocupa la categoría. Barra oscura: la parte que probablemente estás fallando ahora.',
  'Each official category is ranked by the real-test questions it is likely costing you: the number of questions it has on the real test times the share you are missing in practice. Fix the top one first.':'Cada categoría oficial se ordena según las preguntas del examen real que probablemente te está costando: el número de preguntas que tiene en el examen real por la parte que fallas en la práctica. Empieza por la primera.',
  'Top priority. Re-read the lessons below, write down the rule behind each miss, then practice this category until you reach 70%.':'Máxima prioridad. Vuelve a leer las lecciones de abajo, anota la regla detrás de cada error y practica esta categoría hasta llegar al 70%.',
  'Close. Retry the questions you missed here, re-read the explanation for each, then practice 15 new ones to push past 70%.':'Cerca. Repite las preguntas que fallaste aquí, vuelve a leer cada explicación y practica 15 nuevas para superar el 70%.',
  'Strong. Keep it fresh with daily review so it stays strong on test day.':'Fuerte. Mantenlo fresco con el repaso diario para que siga fuerte el día del examen.'
});
if (typeof ES_PATTERNS !== 'undefined') ES_PATTERNS.push(
  [/^· (\d+)% correct · about ([\d.]+) of ([\d.]+) real-test questions missed$/, (m, a, b, c) => `· ${a}% de aciertos · unas ${b} de ${c} preguntas del examen real falladas`],
  [/^· (\d+)% correct$/, (m, a) => `· ${a}% de aciertos`], [/^(\d+)% to (\d+)%$/, (m, a, b) => `${a}% a ${b}%`],
  [/^(\d+)% \(about ([\d.]+) questions\)$/, (m, a, b) => `${a}% (unas ${b} preguntas)`], [/^(\d+)% of (.+) \(about (\d+) questions\)$/, (m, a, b, c) => `${a}% de ${b} (unas ${c} preguntas)`], [/^about ([\d.]+)$/, (m, a) => `unas ${a}`]
);
