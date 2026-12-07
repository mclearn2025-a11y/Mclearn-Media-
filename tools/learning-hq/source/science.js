/* ===================== Learning science layer (makeover round 2) =====================
   Each tool here applies a well-studied way of learning:
   - Advance organizer and pretesting: preview the main ideas, and try questions before reading.
   - Free recall ("explain it back") and elaborative questions after reading.
   - Unit quizzes from the lesson quick checks, scheduled for spaced retrieval.
   - Interleaved practice that mixes categories, which helps learners tell problem types apart.
   - Error log and confidence calibration, so learners see why they miss questions and when they are overconfident.
   - A printable study guide and a personal completion record. */
const ERR = [['know', 'I didn\'t know the content', 'Reread the lesson behind it and add the key term to your flashcards. Content gaps close with study, then spaced review.'],
  ['misread', 'I misread the question', 'Read the last line of the question first, and underline words like NOT, FIRST, MOST and EXCEPT before you look at the choices.'],
  ['two', 'I narrowed it to two and picked wrong', 'Ask which choice answers exactly what was asked, happens first, or follows the law or policy. Compare the two choices word by word.'],
  ['slip', 'Careless slip', 'Slow down on the final check: predict the answer before reading choices, then confirm your pick matches your prediction.'],
  ['rush', 'I rushed or ran out of time', 'Use the pacing checkpoints in the test-day toolkit and practice timed sets.']];

/* ---------- Lessons: preview before, recall after ---------- */
const _lesson = V.lesson;
V.lesson = (c, i) => {
  const html = _lesson(c, i), l = c.lessons[i], key = c.id + ':' + i, ideas = keyIdeas(l), r = S.recall[key];
  const pre = ideas.length > 2 ? `<section class="band reading preview noprint"><details ${done(c, i) ? '' : 'open'}><summary><b>Lesson in 60 seconds</b> <span class="muted small">· preview the main ideas before you read</span></summary>
    <ul style="margin-top:10px">${ideas.map(t => `<li>${esc(t)}</li>`).join('')}</ul>
    ${l.quiz && l.quiz.length ? `<p class="small">Try the quick check <i>before</i> you read: <a href="#qc" data-act="jump" data-id="qc">go to the quick check</a>. Guessing first, even wrongly, helps you notice and remember the answers when you meet them in the lesson.</p>` : ''}</details></section>` : '';
  const post = ideas.length > 2 ? `<section class="band reading recall noprint" id="recall"><h2>Explain it back</h2>
    <p>Close the lesson in your mind and write the main ideas from memory, in your own words. Recalling is harder than rereading, and that effort is what makes it stick.</p>
    <label class="sr" for="rc">What I remember from this lesson</label><textarea id="rc" data-recall="${esc(key)}" maxlength="4000" placeholder="Write what you remember, without looking back.">${esc(r ? r.text : '')}</textarea>
    <div class="row" style="margin-top:8px"><button class="btn sm" data-act="recallCheck" data-c="${c.id}" data-i="${i}">Check against the main ideas</button></div>
    ${r && r.checked ? `<div class="ok" style="margin-top:12px"><p class="small" style="margin-top:0"><b>Tick each idea you got.</b> Missed ideas are your study list.</p>${ideas.map((t, k) => `<label class="check"><input type="checkbox" data-act="recallTick" data-key="${esc(key)}" data-k="${k}" ${r.got && r.got.includes(k) ? 'checked' : ''}><span>${esc(t)}</span></label>`).join('')}
      <p class="small" style="margin-bottom:0">${r.got ? `You recalled ${r.got.length} of ${ideas.length}.` : ''} ${r.got && r.got.length < ideas.length ? 'Reread the parts you missed, then try again tomorrow.' : ''}</p></div>` : ''}
    <h3>Think deeper</h3><ul class="small"><li>Why is this true, and what would happen if it were ignored? Answer in one or two sentences.</li><li>How does this connect to a lesson you finished earlier?</li><li>Describe a real situation where you would use this. ${c.division === 'academic' ? 'Test questions are often written as exactly that kind of scenario.' : ''}</li></ul></section>` : '';
  return html.replace('<article class="band reading">', pre + '<article class="band reading">').replace('<section class="band reading"><h2>My notes</h2>', post + '<section class="band reading"><h2>My notes</h2>');
};
document.addEventListener('input', e => { const k = e.target.dataset.recall; if (!k) return; S.recall[k] = {...(S.recall[k] || {}), text:e.target.value, d:Date.now()}; clearTimeout(noteTimer); noteTimer = setTimeout(save, 400); });
A.recallTick = t => { const r = S.recall[t.dataset.key]; if (!r) return; const k = +t.dataset.k;
  r.got = (r.got || []).filter(x => x !== k); if (t.checked) r.got.push(k); save(); redraw(); };
A.recallCheck = b => { const key = b.dataset.c + ':' + b.dataset.i, t = ($('#rc') || {}).value || '';
  if (t.trim().length < 20) { toast('Write what you remember first. A few sentences is enough.'); $('#rc').focus(); return; }
  S.recall[key] = {...(S.recall[key] || {}), text:t, checked:true, got:(S.recall[key] && S.recall[key].got) || [], d:Date.now()};
  log('Explained back: ' + byId(b.dataset.c).lessons[+b.dataset.i].title); save(); redraw(); const r = $('#recall .ok'); if (r) r.scrollIntoView({block:'nearest'}); };

/* ---------- Error log: why did you miss it? (practice only, not timed exams) ---------- */
A.errWhy = b => { const it = P && P.list[P.i]; if (!it) return; S.errs[`${it.c}|${it.qi}`] = {r:b.dataset.r, d:Date.now()}; save();
  document.querySelectorAll('.why [data-r]').forEach(x => x.setAttribute('aria-pressed', String(x.dataset.r === b.dataset.r)));
  const tip = document.querySelector('.why .tip'), e = ERR.find(x => x[0] === b.dataset.r); if (tip && e) tip.textContent = e[2]; };

/* ---------- Interleaved practice and unit quizzes ---------- */
Object.assign(A, {
  practiceMix(b){ const c = bySlug(b.dataset.c), gs = catGroups(c).filter(g => g.idx.length).map(g => shuffle(g.idx)), out = [];
    while (out.length < 20 && gs.some(g => g.length)) gs.forEach(g => { if (g.length && out.length < 20) out.push(g.shift()); });
    P = newSession(c.slug, out.map(qi => ({c:c.id, qi}))); const h = '#practice-' + c.slug; if (location.hash === h) redraw(); else location.hash = h; },
  unitQuiz(b){ const c = bySlug(b.dataset.c), u = +b.dataset.u, from = firstLessonOfUnit(c, u), keys = [];
    c.units[u].lessons.forEach((l, k) => (l.quiz || []).forEach((_, n) => keys.push(`l|${c.id}|${from + k}|${n}`)));
    const items = shuffle(keys.map(srsItem).filter(Boolean));
    RV = {cid:c.id, list:items.map(x => ({...x, order:shuffle(x.q.choices.map((_, k) => k))})), i:0, shown:false, picked:null, right:0, again:0, done:!items.length, title:`Unit ${u + 1} quiz`};
    if (location.hash === '#review') render(); else location.hash = 'review'; }
});

/* ---------- Printable study guide ---------- */
CV.guide = c => `<p class="small noprint"><a href="#course-${c.slug}">${esc(c.title)}</a></p><div class="sech"><div><h1 tabindex="-1">${esc(c.title)}: study guide</h1><p>Every lesson's objective, main ideas and key terms in one place.</p></div>
  <div class="row noprint"><button class="btn quiet" data-act="print">Print or save PDF</button></div></div>
  <p class="note small">Use it actively: cover the main ideas and try to recall them from each objective, then check. Rereading alone feels productive but builds less memory than recalling.</p>
  ${(c.units || [{title:'Lessons', lessons:c.lessons}]).map((u, ui) => { const base = c.units ? firstLessonOfUnit(c, ui) : 0; return `<section class="band guide"><h2>${c.units ? 'Unit ' + (ui + 1) + ': ' : ''}${esc(u.title)}</h2>${u.summary ? `<p class="muted">${esc(u.summary)}</p>` : ''}
    ${u.lessons.map((l, k) => { const ideas = keyIdeas(l, 8); return `<h3>${base + k + 1}. ${esc(l.title)}</h3><p class="small"><b>Objective:</b> ${esc(l.objective)}</p>${ideas.length ? `<ul>${ideas.map(t => `<li>${esc(t)}</li>`).join('')}</ul>` : paras(l.content)}
      ${l.terms && l.terms.length ? `<dl class="gloss">${l.terms.map(t => `<dt>${esc(t.t)}</dt><dd>${esc(t.d)}</dd>`).join('')}</dl>` : ''}`; }).join('')}</section>`; }).join('')}
  <p class="tiny muted">McLearn Media study guide. Independent study material, not affiliated with or endorsed by ${esc(c.publisher || 'any testing organization')}.</p>`;

/* ---------- Personal completion record (printable) ---------- */
CV.certificate = c => { if (!isDone(c)) return `<div class="band"><h1 tabindex="-1">Completion record</h1><p>Finish all ${c.lessons.length} lessons in ${esc(c.title)} to print your personal completion record.</p><a class="btn" href="#course-${c.slug}">Back to the course</a></div>`;
  const ds = c.lessons.map((_, i) => S.lessonDates[c.id + ':' + i]).filter(Boolean).sort(), best = S.examHistory.filter(h => h.course === c.id && !h.half).map(h => pct(h.score, h.total));
  return `<div class="row noprint" style="justify-content:flex-end;margin-bottom:12px"><button class="btn" data-act="print">Print or save PDF</button></div>
  <div class="cert"><p class="small">McLearn Media Learning Headquarters</p><h1 tabindex="-1">Record of course completion</h1><p>This records that</p><p class="cname">${esc(S.name || 'Learner')}</p>
  <p>completed all ${c.lessons.length} lessons of</p><p class="ctitle">${esc(c.title)}</p>
  <p class="small">${ds.length ? `Studied ${esc(fmtDate(ds[0]))} to ${esc(fmtDate(ds[ds.length - 1]))}. ` : ''}${best.length ? `Best full-length practice exam: ${Math.max(...best)}%. ` : ''}About ${fmtMin(c.readMin)} of lessons.</p>
  <p class="tiny muted">A personal learning record kept on the learner's own device. It is not a license, certification, endorsement, transcript or academic credit, and it is not issued or endorsed by ${esc(c.publisher || 'any testing or licensing organization')}.</p></div>`; };

/* ---------- Course page: add the round-2 tools to the study tools band ---------- */
const _course2 = V.course;
V.course = c => { const html = _course2(c), ex = !!EXAMS[c.id] && c.full && catGroups(c).filter(g => g.idx.length).length > 1;
  const extra = `<h3>Learn it deeper</h3><div class="row">
    ${ex ? `<button class="btn sm" data-act="practiceMix" data-c="${c.slug}">Interleaved set: 20 questions mixing every category</button>` : ''}
    <a class="btn sm quiet" href="#guide-${c.slug}">Printable study guide</a>${isDone(c) ? `<a class="btn sm quiet" href="#certificate-${c.slug}">My completion record</a>` : ''}</div>
    ${c.units && c.units.some(u => u.lessons.some(l => l.quiz && l.quiz.length)) ? `<h3>Unit quizzes</h3><p class="muted small">Quick checks from a whole unit, mixed up. Take one a few days after finishing a unit: spaced retrieval beats rereading.</p><div class="row">${c.units.map((u, k) => `<button class="btn sm quiet" data-act="unitQuiz" data-c="${c.slug}" data-u="${k}" title="${esc(u.title)}">Unit ${k + 1}</button>`).join('')}</div>` : ''}</section>`;
  return html.replace(/(<section class="band tools">[\s\S]*?)<\/section>/, (m, a) => a + extra); };

/* ---------- Insights: calibration and error patterns ---------- */
const _insights = V.insights;
V.insights = () => { const html = _insights(); if (html.includes('role="status"')) return html;
  const sure = S.conf.filter(x => x.sure), guess = S.conf.filter(x => !x.sure), acc = a => a.length ? pct(a.filter(x => x.ok).length, a.length) : null;
  const errs = Object.values(S.errs), counts = ERR.map(([k, t, tip]) => ({k, t, tip, n:errs.filter(e => e.r === k).length})).filter(x => x.n).sort((a, b) => b.n - a.n);
  const cal = S.conf.length >= 10 ? `<p>When you said <b>"I know this"</b>, you were right <b>${acc(sure) ?? '–'}%</b> of the time (${sure.length} answers). When you said <b>"I'd be guessing"</b>, you were right <b>${acc(guess) ?? '–'}%</b> (${guess.length} answers).</p>
    <p class="small">${acc(sure) !== null && acc(sure) < 80 ? '<b>Watch for overconfidence.</b> Some things you feel sure about are wrong. Those are the most dangerous misses on test day, so review them first and read explanations even when you get a question right.' : acc(sure) !== null ? 'Your confidence is well calibrated: when you feel sure, you are usually right.' : ''}
    ${acc(guess) !== null && acc(guess) >= 60 ? ' You know more than you think when guessing; trust your first reasoned pick.' : ''}</p>` : `<p class="muted">Tap "I know this" or "I'd be guessing" before answering practice questions. After 10 answers, you'll see how well your confidence matches your accuracy.</p>`;
  return html + `<section class="sec two"><div class="band"><h2>Confidence check</h2>${cal}</div>
    <div class="band"><h2>Why I miss questions</h2>${counts.length ? `<ul class="list">${counts.map(x => `<li><b>${esc(x.t)}</b>: ${x.n}<br><span class="small muted">${esc(x.tip)}</span></li>`).join('')}</ul>` : '<p class="muted">After a wrong practice answer, tap the reason you missed it. Your pattern and what to do about it appear here.</p>'}</div></section>
    <section class="sec band"><h2>How McLearn helps you remember</h2><ul class="small">
    <li><b>Retrieval practice:</b> quick checks, flashcards, unit quizzes and "explain it back" make you pull ideas from memory, which strengthens them far more than rereading.</li>
    <li><b>Spacing:</b> daily review brings each item back just as you are about to forget it, at longer and longer gaps.</li>
    <li><b>Interleaving:</b> mixed sets make you decide what kind of question each one is, as the real test does.</li>
    <li><b>Feedback and reflection:</b> every answer is explained, and the error log and confidence check show your patterns.</li>
    <li><b>Preview and elaboration:</b> "Lesson in 60 seconds" and "Think deeper" connect new ideas to what you already know.</li></ul></section>`; };

function scienceAfterRender(){
  const fb = document.querySelector('#main .qbox .fb.bad'), next = document.getElementById('nextq');
  if (fb && next && P && !P.exam && /^#practice-/.test(location.hash) && !fb.querySelector('.why')) {
    const it = P.list[P.i], cur = S.errs[`${it.c}|${it.qi}`], e = cur && ERR.find(x => x[0] === cur.r);
    next.insertAdjacentHTML('beforebegin', `<div class="why noprint" role="group" aria-label="Why did you miss it?"><p class="small" style="margin:0 0 6px"><b>Why did you miss it?</b> <span class="muted">Optional. It builds your error log.</span></p><div class="row">${ERR.map(([k, t]) => `<button class="chip" data-act="errWhy" data-r="${k}" aria-pressed="${!!cur && cur.r === k}">${esc(t)}</button>`).join('')}</div><p class="small tip" style="margin:8px 0 12px">${e ? esc(e[2]) : ''}</p></div>`);
  }
  if (location.hash === '#review' && RV && RV.title && !RV.done) { const h = document.querySelector('#main h1'); if (h && !h.dataset.t) { h.dataset.t = 1; h.textContent = RV.title; } }
}
