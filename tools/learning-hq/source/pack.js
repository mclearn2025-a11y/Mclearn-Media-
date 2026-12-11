/* ===================== Downloadable study packs =====================
   #packs lists every full course; #pack-<slug> builds downloads on the device, with no server and no account:
   - a complete study pack: one self-contained HTML file (opens in any browser offline; print or save as PDF)
     with the course overview, every lesson (text, example, key terms, practice with suggested answers, sources),
     the glossary, written-response tasks with scoring guides and models, and a practice set with an answer key;
   - flashcards as a CSV file (term, definition) that imports into Anki, Quizlet and spreadsheets;
   - the practice questions as a CSV spreadsheet with answers and explanations. */
I.packs = '<path d="M12 3v12M7 10l5 5 5-5"/><path d="M4 17v3h16v-3"/>';
NAV.push(['packs', 'Study packs']);
const PK = {n:50, parts:{lessons:true, glossary:true, written:true, questions:true}};
const packCourses = () => courses.filter(c => FULL[c.id]);
V.packs = () => `<h1 tabindex="-1">Study packs</h1><p class="muted reading">Take a course with you. Each pack is one file you can open in any browser without the internet, print, or save as a PDF. You can also download flashcards for Anki or Quizlet and the practice questions as a spreadsheet. Everything is free and is built on your device.</p>
  ${['academic', 'original', 'finance'].map(dv => { const cs = packCourses().filter(c => c.division === dv); return cs.length ? `<section class="sec band"><h2>${esc(DIV[dv].short)}</h2><ul class="list">${cs.map(c => `<li><a href="#pack-${c.slug}"><b>${esc(c.title)}</b></a><br><span class="muted small">${nLessons(c)} lessons · ${nQuestions(c).toLocaleString()} practice questions</span></li>`).join('')}</ul></section>` : ''; }).join('')}`;

CV.pack = c => {
  const terms = glossaryTerms(c), total = c.questions.filter(q => !q.p).length, P = PK.parts;
  const box = (k, label, note) => `<label class="check"><input type="checkbox" data-act="packPart" data-k="${k}" ${P[k] ? 'checked' : ''}><span>${label}<br><span class="muted small">${note}</span></span></label>`;
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a> · <a href="#packs">All study packs</a></p><h1 tabindex="-1">${esc(c.title)}: study pack</h1>
  <p class="muted reading">Download the course to study offline or on paper. Files are made on your device; nothing is sent anywhere.</p>
  <section class="sec band"><h2>Complete study pack</h2><p>One file with everything you choose below. Open it in any browser, even offline. To print or make a PDF, open it and use your browser's Print command.</p>
    <fieldset style="border:0;padding:0;margin:0"><legend class="small"><b>Include</b></legend>
    ${box('lessons', 'All lessons', `${nLessons(c)} lessons with examples, key terms, practice and sources`)}
    ${box('glossary', 'Glossary A to Z', `${terms.length} terms`)}
    ${(c.written || []).length ? box('written', 'Written-response practice', `${c.written.length} tasks with scoring guides and model answers`) : ''}
    ${box('questions', 'Practice questions with an answer key', 'mixed across every topic')}</fieldset>
    ${P.questions ? `<p><label for="pkn">How many questions</label> <select id="pkn" data-act="packN" style="width:auto">${[25, 50, 100].filter(v => v < total).map(v => opt(v, PK.n, v + ' questions')).join('')}${opt('all', PK.n, 'All ' + total.toLocaleString() + ' questions')}</select></p>` : ''}
    <div class="row"><button class="btn" data-act="packDl" data-c="${c.id}">Download study pack (HTML)</button></div>
    ${c.questions.some(q => q.p) ? '<p class="tiny muted">Reading-passage question sets stay in the app, where the passage sits beside each question.</p>' : ''}</section>
  <section class="sec two"><div class="band"><h2>Flashcards</h2><p class="small">${terms.length} key terms as a CSV file: term, definition and lesson. Import it into Anki, Quizlet or a spreadsheet.</p><button class="btn quiet" data-act="packCards" data-c="${c.id}" ${terms.length ? '' : 'disabled'}>Download flashcards (CSV)</button></div>
  <div class="band"><h2>Question spreadsheet</h2><p class="small">All ${total.toLocaleString()} practice questions with choices, answers, explanations and topics, for study groups or your own quizzes.</p><button class="btn quiet" data-act="packQs" data-c="${c.id}">Download questions (CSV)</button></div></section>
  <p class="tiny muted">For personal study. McLearn Media study material${c.publisher ? `, independent and not affiliated with or endorsed by ${esc(c.publisher)}` : ''}. Practice results are not official scores.</p>`;
};

const PACK_CSS = `body{font:16px/1.6 Georgia,'Times New Roman',serif;color:#1d1a17;max-width:760px;margin:0 auto;padding:28px 20px 60px;background:#fff}
h1{font-size:2em;line-height:1.2;margin:.2em 0}h2{font-size:1.5em;margin:2em 0 .4em;border-bottom:2px solid #8a3b1f;padding-bottom:4px}h3{font-size:1.2em;margin:1.6em 0 .3em}h4{margin:1.2em 0 .3em}
a{color:#8a3b1f}.muted{color:#5f574f}.small{font-size:.9em}.box{border:1px solid #d9d0c5;border-radius:10px;padding:12px 16px;margin:12px 0;background:#faf7f2}
table{border-collapse:collapse;width:100%;font-size:.92em}td,th{border:1px solid #d9d0c5;padding:6px 8px;text-align:left;vertical-align:top}
dt{font-weight:bold;margin-top:8px}dd{margin:0 0 6px 0}ol.q>li{margin:0 0 14px}ol.q ol{margin:4px 0}.toc li{margin:2px 0}
.lesson{break-before:page}.key li{margin-bottom:8px}@media print{body{padding:0;font-size:12pt}a{color:inherit;text-decoration:none}.noprint{display:none}h2{break-after:avoid}}`;
function packHTML(c){
  const P = PK.parts, terms = glossaryTerms(c), qs = P.questions ? printSet(c, PK.n === 'all' ? Infinity : PK.n).map(x => x.q) : [], W = P.written ? c.written || [] : [];
  const L = 'ABCDEFGH', date = new Date().toLocaleDateString(undefined, {year:'numeric', month:'long', day:'numeric'});
  const toc = [P.lessons && ['lessons', `Lessons (${nLessons(c)})`], P.glossary && terms.length && ['glossary', 'Glossary'], W.length && ['written', 'Written-response practice'], qs.length && ['practice', `Practice questions (${qs.length})`], qs.length && ['key', 'Answer key']].filter(Boolean);
  let last = null;
  const lessons = c.lessons.map((l, i) => { const u = l.unit && l.unit !== last ? `<h2 id="u${i}">${esc(l.unit)}</h2>` : ''; last = l.unit;
    return `${u}<section class="lesson" id="l${i}"><h3>Lesson ${i + 1}. ${esc(l.title)}</h3>${l.objective ? `<p class="muted"><b>Goal:</b> ${esc(l.objective)}</p>` : ''}${paras(l.content)}
      ${l.example ? `<div class="box"><b>Example</b>${paras(l.example)}</div>` : ''}${l.deeper ? `<h4>Go deeper</h4>${paras(l.deeper)}` : ''}
      ${(l.terms || []).length ? `<h4>Key terms</h4><dl>${l.terms.map(t => `<dt>${esc(t.t)}</dt><dd>${esc(t.d)}</dd>`).join('')}</dl>` : ''}
      ${l.apply ? `<h4>Apply it</h4>${paras(l.apply)}` : ''}
      ${(l.quiz || []).length ? `<h4>Quick check</h4><ol class="q">${l.quiz.map(q => `<li>${esc(q.q)}<ol type="A">${q.choices.map(ch => `<li>${esc(ch)}</li>`).join('')}</ol></li>`).join('')}</ol><p class="small muted">Answers: ${l.quiz.map((q, k) => `${k + 1}. ${L[q.answer]}`).join(' · ')}</p>` : ''}
      ${(l.practice || []).length ? `<h4>Practice exercises</h4><ol>${l.practice.map(p => `<li>${esc(p.task)}</li>`).join('')}</ol><h4>Suggested answers</h4><ol class="key">${l.practice.map(p => `<li>${esc(p.answer)}</li>`).join('')}</ol>` : ''}
      ${(l.sources || []).length ? `<h4>Sources and further reading</h4><ul class="small">${l.sources.map(s => `<li>${esc(s[0])}: <a href="${esc(s[1])}">${esc(s[1])}</a></li>`).join('')}</ul>` : ''}</section>`; }).join('');
  const lettersOf = {}; terms.forEach(t => (lettersOf[glossLetter(t)] = lettersOf[glossLetter(t)] || []).push(t));
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(c.title)}: McLearn study pack</title><style>${PACK_CSS}</style></head><body>
<p class="muted small">McLearn Media Learning Headquarters · study pack made ${esc(date)}</p><h1>${esc(c.title)}</h1>${c.tagline ? `<p><i>${esc(c.tagline)}</i></p>` : ''}${paras(c.description)}
${(c.objectives || []).length ? `<h3>What you will be able to do</h3><ul>${c.objectives.map(o => `<li>${esc(o)}</li>`).join('')}</ul>` : ''}
<div class="box small"><b>How to use this pack.</b> Read one lesson at a time, cover the key terms and say each definition from memory, then try the practice before you read the suggested answers. Space your study over several days and come back to the questions you miss. Online, the app adds timed exams, spaced review and progress tracking: <a href="https://mclearn-media.pages.dev/learn/#course-${c.slug}">mclearn-media.pages.dev/learn</a>.</div>
<h3>Contents</h3><ol class="toc">${toc.map(([id, t]) => `<li><a href="#${id}">${esc(t)}</a></li>`).join('')}</ol>
${P.lessons ? `<div id="lessons">${lessons}</div>` : ''}
${P.glossary && terms.length ? `<section class="lesson" id="glossary"><h2>Glossary</h2>${Object.keys(lettersOf).sort().map(k => `<h3>${k}</h3><dl>${lettersOf[k].map(t => `<dt>${esc(t.t)}</dt><dd>${esc(t.d)} <span class="muted small">(Lesson ${t.i + 1})</span></dd>`).join('')}</dl>`).join('')}</section>` : ''}
${W.length ? `<section class="lesson" id="written"><h2>Written-response practice</h2><p>Write each response before you read the scoring guide and the model. Give yourself about the time shown.</p>${W.map((T, k) => `<h3>${k + 1}. ${esc(T.title)} <span class="muted small">(about ${T.minutes} minutes, ${T.points} points)</span></h3>${paras(T.prompt)}<h4>Scoring guide</h4>${guideTable(T)}<h4>Model response</h4>${paras(T.model)}${T.notes ? `<p class="small"><b>What scorers look for:</b> ${esc(T.notes)}</p>` : ''}`).join('')}</section>` : ''}
${qs.length ? `<section class="lesson" id="practice"><h2>Practice questions</h2><p class="small">Name: ____________________ Date: ____________ Score: ______ / ${qs.length}</p><ol class="q">${qs.map(q => `<li>${esc(q.q)}<ol type="A">${q.choices.map(ch => `<li>${esc(ch)}</li>`).join('')}</ol></li>`).join('')}</ol></section>
<section class="lesson" id="key"><h2>Answer key</h2><ol class="key">${qs.map(q => `<li><b>${L[q.answer]}. ${esc(q.choices[q.answer])}</b> ${esc(q.explanation || '')}${q.category ? ` <span class="muted small">(${esc(q.category)})</span>` : ''}${q.steps ? `<ol class="small">${q.steps.map(s => `<li>${esc(s)}</li>`).join('')}</ol>` : ''}</li>`).join('')}</ol></section>` : ''}
<hr><p class="small muted">© ${new Date().getFullYear()} McLearn Media. For personal study. ${c.publisher ? `Independent study material, not affiliated with or endorsed by ${esc(c.publisher)}. ` : ''}Requirements and standards change; confirm them with the official organization. Practice results are not official scores, and no score or pass is guaranteed.</p>
</body></html>`;
}
const csvRow = a => a.map(v => `"${String(v ?? '').replace(/"/g, '""')}"`).join(',');
Object.assign(A, {
  packPart(t){ PK.parts[t.dataset.k] = t.checked; redraw(); },
  packN(t){ PK.n = t.value === 'all' ? 'all' : +t.value; },
  packDl(b){ const c = byId(b.dataset.c), P = PK.parts; if (!P.lessons && !P.glossary && !P.written && !P.questions) { toast('Choose at least one part to include.'); return; }
    dl(`mclearn-${c.slug}-study-pack.html`, packHTML(c), 'text/html'); log('Downloaded the study pack: ' + c.title); save(); toast('Study pack downloaded. Open the file in any browser.'); },
  packCards(b){ const c = byId(b.dataset.c), rows = [csvRow(['Front', 'Back', 'Lesson'])].concat(glossaryTerms(c).map(t => csvRow([t.t, t.d, `Lesson ${t.i + 1}: ${t.lesson}`])));
    dl(`mclearn-${c.slug}-flashcards.csv`, '﻿' + rows.join('\r\n'), 'text/csv'); toast('Flashcards downloaded.'); },
  packQs(b){ const c = byId(b.dataset.c), L = 'ABCDEFGH', qs = c.questions.filter(q => !q.p), w = Math.max(...qs.map(q => q.choices.length));
    const rows = [csvRow(['Number', 'Topic', 'Question', ...[...Array(w)].map((_, k) => 'Choice ' + L[k]), 'Answer', 'Explanation'])].concat(qs.map((q, k) => csvRow([k + 1, q.category || '', q.q, ...[...Array(w)].map((_, j) => q.choices[j] ?? ''), L[q.answer], q.explanation || ''])));
    dl(`mclearn-${c.slug}-questions.csv`, '﻿' + rows.join('\r\n'), 'text/csv'); toast('Question spreadsheet downloaded.'); }
});
