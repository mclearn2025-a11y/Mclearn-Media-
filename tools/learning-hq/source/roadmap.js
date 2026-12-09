/* ===================== Study roadmap (roadmap.js) =====================
   A personal, step-by-step path to the learner's exam or license goal, built from their own scores.
   #roadmap lists every exam course the learner has started; #roadmap-<course slug> shows, for one course:
   - where they stand now: a level on a four-step ladder (Starting, Building, Nearly ready, Likely ready),
     with exactly what it takes to reach the next step,
   - their weakest and strongest official categories (from readyRows in report.js, which uses only the
     verified category weights in EXAMS and the crosswalk),
   - the single best next step, and
   - a week-by-week plan to the test date that is rebuilt from their latest answers every time they open it.
   "Likely ready" is an estimate against the program's cautious 70% practice target. It never means a pass
   is guaranteed, and nothing here invents a cut score or converts to a scaled score: a state passing score
   is shown only when the learner saved it themselves. Everything stays on the device. */

I.roadmap = '<path d="M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3z"/><path d="M9 3v15M15 6v15"/>';
NAV.push(['roadmap', 'My exam roadmap']);

const RM_LEVELS = [
  {n:'Not started', cls:'l0', what:'No practice answers yet.'},
  {n:'Starting', cls:'l1', what:'Learning the content. Practice accuracy is under 60%, or too few categories have been measured to say more.'},
  {n:'Building', cls:'l2', what:'Most of the content is in place. Practice accuracy is between 60% and 70%.'},
  {n:'Nearly ready', cls:'l3', what:'Practice accuracy is at 70% or better. A few checks are still open, such as a full-length timed exam or a category that hasn\'t been measured.'},
  {n:'Likely ready', cls:'l4', what:'Every category measured, a full-length exam at 70% or better, and the whole likely range at or above 70%. Still an estimate, not a promise.'}];
const rmHours = c => ((S.roadHours || {})[c.id]) || 6, rmWeeksSet = c => ((S.roadWeeks || {})[c.id]) || 8;

/* Everything the roadmap needs for one course, computed fresh from the learner's latest answers. */
function roadData(c){
  const D = readyRows(c); if (!D) return null;
  const {R, rows, ranked, unmeasured} = D, E = R.E, g = R.range;
  const score = g ? g.mid : R.est;                         // blended with the latest full exam once there is one
  const allMeasured = rows.length > 0 && rows.every(r => r.measured), lowCat = ranked.filter(r => r.acc < CLOSE);
  const fullOk = R.bestFull !== null && R.bestFull >= TARGET;
  const halfMeasured = rows.filter(r => r.measured).length * 2 >= rows.length;
  let lv = 0;
  if (R.answered) lv = score === null || score < CLOSE || !halfMeasured ? 1 : score < TARGET ? 2 : 3;
  if (lv === 3 && g && g.lo >= TARGET && allMeasured && fullOk && !lowCat.length) lv = 4;
  /* The checks that lift the learner to the next step. */
  const next = lv === 0 ? [[`Answer your first practice questions (the diagnostic is the fastest start)`, false]]
    : lv === 1 ? [[`Answer at least ${CAT_MIN} questions in at least half of the categories (${rows.filter(r => r.measured).length} of ${rows.length} so far)`, halfMeasured],
        [`Reach ${CLOSE}% overall in practice (${score === null ? 'not measured yet' : 'now ' + score + '%'})`, score !== null && score >= CLOSE]]
    : lv === 2 ? [[`Reach ${TARGET}% overall in practice (now ${score}%)`, score >= TARGET]]
    : lv === 3 ? [[`Answer at least ${CAT_MIN} questions in every category (${rows.filter(r => r.measured).length} of ${rows.length} measured)`, allMeasured],
        [`Lift every category to at least ${CLOSE}%${lowCat.length ? ` (${lowCat.length} below now)` : ''}`, !lowCat.length],
        [`Score ${TARGET}% or better on a timed full-length practice exam${R.bestFull !== null ? ` (best so far ${R.bestFull}%)` : ''}`, fullOk],
        [`Get the low end of your likely range to ${TARGET}%${g ? ` (now ${g.lo}% to ${g.hi}%)` : ' (needs a full-length exam first)'}`, !!g && g.lo >= TARGET]]
    : [];
  const weak = [...unmeasured.filter(r => r.answered > 0), ...ranked.filter(r => r.acc < TARGET)].slice(0, 3);
  const weakRanked = ranked.filter(r => r.acc < TARGET);
  const strong = ranked.filter(r => r.acc >= TARGET).sort((a, b) => b.acc - a.acc || b.answered - a.answered).slice(0, 3);
  const best = strong.length ? strong : ranked.filter(r => !weak.includes(r)).sort((a, b) => b.acc - a.acc).slice(0, 1);
  rows.forEach(r => { r.gain = r.measured && r.acc < TARGET ? r.w * (TARGET - r.acc) / 100 : 0; });
  return {D, R, E, g, score, lv, next, weak:weakRanked, weakAll:weak, strong, best, rows, ranked, unmeasured, allMeasured, fullOk};
}

/* WorkKeys and other level-scored tests: a level per test from practice answers (q.d holds each item's level). */
function rmLevels(c, E){
  if (!E.levels) return null;
  return E.sections.filter(s => !s.optional).map(s => {
    const names = s.cats ? s.cats.flatMap(x => x[2]) : null, t = {};
    c.questions.forEach((q, i) => { if (!q.d) return; if (names ? !inCat(q, names) : !inMatch(q, s.match)) return; const r = S.qLast[c.id + ':' + i]; if (r === undefined) return; t[q.d] = t[q.d] || [0, 0]; t[q.d][1]++; if (r === 1) t[q.d][0]++; });
    const n = Object.values(t).reduce((a, x) => a + x[1], 0);
    return {name:s.name, n, est:n >= CAT_MIN ? levelEstimate(t, E) : undefined};
  });
}

/* The one thing to do next. Returns [text, html for the action]. */
function rmNextStep(c, d){
  const {R, weak, unmeasured} = d, pBtn = r => rpPracticeBtn(c, r, ' ');
  if (!R.answered) return [S.diag[c.id] ? 'Practice 15 questions to start measuring each category.' : 'Take the diagnostic. It samples every official category in about 30 minutes and tells you where to begin.',
    S.diag[c.id] ? (d.rows[0] ? pBtn(d.rows[0]) : '') : `<a class="btn" href="#diagnostic-${c.slug}">Take the diagnostic</a>`];
  const um = unmeasured.slice().sort((a, b) => b.w - a.w)[0];
  if (um && R.answered < READY_MIN) return [`Measure ${um.label}. It is about ${rpW(um.w)} real-test questions and you have answered ${um.answered} here, so the app can't tell yet how you're doing.`, pBtn(um)];
  const w = weak[0];
  if (w) { const li = w.lessons.find(i => !done(c, i));
    if (li !== undefined && w.acc < CLOSE) return [`Rebuild ${w.label}, your weakest category (${w.acc}% correct). Read the lesson first, then practice.`, `<a class="btn" href="#lesson-${c.slug}-${li}">Lesson: ${esc(c.lessons[li].title)}</a>${pBtn(w).replace('btn sm  ', 'btn quiet ')}`];
    if (!R.full.length && R.answered >= READY_MIN) return ['Take your first timed full-length practice exam. It unlocks your likely range and shows how you hold up under the clock.', `<button class="btn" data-act="startExam" data-k="${c.slug}">Start the full-length exam</button>`];
    return [`Practice ${w.label}, your weakest category (${w.acc}% correct). Raising it to ${TARGET}% would win back about ${rpQ(w.gain)} real-test questions.`, pBtn(w)]; }
  if (um) return [`Measure ${um.label}: answer ${CAT_MIN - um.answered} more questions there.`, pBtn(um)];
  if (!d.fullOk) return [`Take a timed full-length practice exam and aim for ${TARGET}% or better.`, `<button class="btn" data-act="startExam" data-k="${c.slug}">Start the full-length exam</button>`];
  const n = dueCount(c.id);
  if (n) return [`Keep it fresh: ${n} review item${n === 1 ? ' is' : 's are'} due.`, `<button class="btn" data-act="startReview" data-c="${c.id}">Start review</button>`];
  return ['Hold your level: a half-length timed exam each week and daily review until test day.', `<button class="btn" data-act="startExam" data-k="${c.slug}" data-half="1">Half-length exam</button>`];
}

/* A week-by-week plan to the test date (or a chosen number of weeks), rebuilt from the latest answers. */
function roadPlan(c, d){
  const E = d.E, ymd = S.examDate[c.id], days = ymd ? daysUntil(ymd) : null;
  const n = days !== null && days >= 0 ? Math.max(1, Math.min(16, Math.ceil((days + 1) / 7))) : rmWeeksSet(c);
  const budget = rmHours(c) * 60, exMin = examMin(E);
  /* Focus order: categories not measured yet (biggest first), then those below target by points lost, then strong ones to maintain. */
  const Q = [...d.unmeasured.slice().sort((a, b) => b.w - a.w), ...d.weak], keep = d.strong;
  const focusLessons = [...new Set(Q.flatMap(r => r.lessons))].filter(i => !done(c, i));
  const left = [...focusLessons, ...c.lessons.map((l, i) => i).filter(i => !done(c, i) && !focusLessons.includes(i))];
  const W = []; let li = 0;
  for (let k = 0; k < n; k++) {
    const start = new Date(today0() + k * 7 * DAY), end = new Date(Math.min(today0() + (k * 7 + 6) * DAY, ymd && days >= 0 ? today0() + days * DAY : Infinity));
    const final = n >= 2 && k === n - 1, examWk = n >= 3 && k === n - 2, midExam = n >= 6 && !d.R.full.length && k === Math.floor(n / 2) - 1;
    const t = []; let used = 0;
    const add = (text, min, href, act) => { t.push({text, min, href, act}); used += min; };
    if (final) {
      add('Light daily review of your one-page sheet of rules and terms you keep missing', 60, '#review');
      if (!days || days >= 4) add(`Half-length timed exam early in the week (${fmtMin(exMin / 2)}), then review every miss`, exMin / 2 + 30, null, `<button class="btn sm quiet" data-act="startExam" data-k="${c.slug}" data-half="1">Start</button>`);
      add(`Confirm your test date, time, location and ID with ${c.publisher || 'the test maker'}`, 15);
      add('Rest the day before. No new material.', 0);
      W.push({k, start, end, title:'Test week', focus:[], t, min:used}); continue;
    }
    if (k === 0 && !S.diag[c.id] && !d.R.answered) add('Take the diagnostic to find your starting point', 35, `#diagnostic-${c.slug}`);
    if (examWk || midExam) add(`Timed full-length practice exam (${fmtMin(exMin)}), under real conditions, then review every miss`, exMin + 45, null, `<button class="btn sm quiet" data-act="startExam" data-k="${c.slug}">Start</button>`);
    add('Daily review, about 10 minutes a day (spaced flashcards and missed questions)', 70, '#review');
    const fc = Q.length ? [Q[(2 * k) % Q.length], Q[(2 * k + 1) % Q.length]].filter((r, i, a) => a.indexOf(r) === i) : keep.slice(0, 1);
    fc.forEach(r => add(`Practice 15 in ${r.label}${r.measured ? ` (now ${r.acc}%)` : ' (not measured yet)'}, then retry every miss`, 30, null, rpPracticeBtn(c, r, 'quiet')));
    if (!fc.length) add('Practice 15 mixed questions, then retry every miss', 30, `#practice-${c.slug}`);
    /* Lessons fill what is left of the week's hours; the focus categories' lessons come first. */
    const studyWeeks = Math.max(1, n - (n >= 2 ? 1 : 0) - (n >= 3 ? 1 : 0)), share = k < studyWeeks ? Math.ceil((left.length - li) / (studyWeeks - k)) : 0;
    let taken = 0;
    while (li < left.length && taken < share) {
      const i = left[li], L = c.lessons[i], m = (L.min || 15) + 10;
      if (taken > 0 && used + m > budget) break;
      add(`Lesson ${i + 1}: ${L.title}`, m, `#lesson-${c.slug}-${i}`); li++; taken++;
    }
    if (used < budget - 40 && fc[0]) add(`Re-read the explanation for every miss in ${fc[0].label} and write the rule behind each one`, 30);
    W.push({k, start, end, title:examWk ? 'Full-length exam week' : midExam ? 'Checkpoint exam' : k === 0 ? 'This week' : `Week ${k + 1}`, focus:fc.map(r => r.label), t, min:used});
  }
  const unfit = left.length - li;
  return {W, n, days, unfit, budget, need:Math.ceil(W.reduce((a, w) => a + w.min, 0) / 60 / Math.max(1, n))};
}

/* Keep one snapshot a day so learners can see their level move. */
function rmRecord(c, d){
  S.roadHist = S.roadHist || {}; const H = S.roadHist[c.id] = S.roadHist[c.id] || [], today = localDay();
  const snap = {d:today, lv:d.lv, s:d.score}, last = H[H.length - 1];
  if (last && last.d === today) { if (last.lv !== snap.lv || last.s !== snap.s) { H[H.length - 1] = snap; save(); } }
  else if (d.R.answered && (!last || last.lv !== snap.lv || last.s !== snap.s)) { H.push(snap); S.roadHist[c.id] = H.slice(-60); save(); }
  return S.roadHist[c.id];
}

const rmBadge = lv => `<span class="lvl rm-${RM_LEVELS[lv].cls}">${RM_LEVELS[lv].n}</span>`;
const rmLadder = lv => `<ol class="rm-ladder" aria-label="Your level: ${RM_LEVELS[lv].n}">${RM_LEVELS.slice(1).map((L, k) => `<li class="${k + 1 < lv ? 'done' : k + 1 === lv ? 'cur' : ''}"${k + 1 === lv ? ' aria-current="step"' : ''}><span class="dot" aria-hidden="true">${k + 1 < lv ? '✓' : k + 1}</span><b>${L.n}</b></li>`).join('')}</ol>`;
const rmCatLine = (c, r, kind) => `<li><div class="rp-head"><b>${esc(r.label)}</b> <span class="small muted">· ${r.measured ? r.acc + '% correct' : 'not measured yet'} · ${esc(r.shareText)} of the real test</span></div>
  ${r.measured ? `<div class="rp-bar" aria-hidden="true"><i class="${kind === 'strong' ? 'rm-good' : ''}" style="width:${Math.max(3, r.acc)}%"></i></div>` : ''}
  <p class="small" style="margin:6px 0">${kind === 'strong' ? (r.acc >= TARGET ? 'A strength. Keep it in daily review so it stays strong on test day.' : 'Your best category so far, though still under the ' + TARGET + '% target.')
    : r.measured ? `${esc(rpTip(r))} Raising it to ${TARGET}% would win back about ${rpQ(r.gain)} real-test questions.` : esc(rpTip(r))}</p>
  ${kind !== 'strong' && r.lessons.length ? `<p class="small" style="margin:0 0 6px"><b>Lessons:</b> ${rpLessons(c, r, 3)}</p>` : ''}${kind !== 'strong' ? rpPracticeBtn(c, r) : ''}</li>`;

CV.roadmap = c => {
  const d = roadData(c);
  if (!d) return `<div class="band"><h1 tabindex="-1">Study roadmap</h1><p>This course has no practice exam, so there is no exam roadmap. Use the <a href="#pathway">pathway planner</a> instead.</p><a class="btn" href="#course-${c.slug}">Back to the course</a></div>`;
  const {E, g, score, lv} = d, P = roadPlan(c, d), H = rmRecord(c, d), [nsText, nsAct] = rmNextStep(c, d), ps = rpStateScore(c), lvls = rmLevels(c, E);
  const hasState = /^praxis|^for890$/.test(c.id), goal = E.noPass ? 'your score goal' : 'the exam';
  return `<p class="small noprint"><a href="#course-${c.slug}">${esc(c.title)}</a> · <a href="#roadmap">All my roadmaps</a></p>
  <div class="sech"><div><h1 tabindex="-1">My study roadmap</h1><p>${esc(c.title)} · ${esc(S.name || 'Learner')} · updated ${esc(fmtDate(new Date().toISOString()))}</p></div>
    <div class="row noprint"><a class="btn quiet" href="#report-${c.slug}">Readiness report</a><button class="btn quiet" data-act="print">Print or save PDF</button></div></div>
  <p class="note rp-est"><b>Estimate only. This is not an official score.</b> Your roadmap comes from your practice in this app and rebuilds itself every time you practice. Only ${esc(c.publisher || 'the test maker')} can give you an official score, and no level here guarantees a pass.</p>

  <section class="sec band" aria-labelledby="rm-now"><h2 id="rm-now">Where you are now</h2>
    <div class="rm-now"><div><p class="rm-level">${rmBadge(lv)}</p><p class="small">${esc(RM_LEVELS[lv].what)}</p></div>
      <dl class="facts"><div><dt>Practice accuracy</dt><dd>${score === null ? '–' : score + '%'}</dd></div><div><dt>Likely range</dt><dd>${g ? `${g.lo}% to ${g.hi}%` : '–'}</dd></div><div><dt>Practice answers</dt><dd>${d.R.answered}</dd></div><div><dt>Test date</dt><dd>${S.examDate[c.id] ? esc(fmtDate(S.examDate[c.id] + 'T12:00')) + (P.days >= 0 ? ` (${P.days} days)` : '') : 'Not set'}</dd></div></dl></div>
    ${rmLadder(lv)}
    ${lv < 4 && d.next.length ? `<h3>To reach ${RM_LEVELS[Math.min(4, Math.max(1, lv + 1))].n}</h3><ul class="checks">${d.next.map(([t, ok]) => `<li class="${ok ? 'ok' : ''}"><span aria-hidden="true">${ok ? '✓' : '○'}</span> ${esc(t)}<span class="sr">${ok ? ' (done)' : ' (not yet)'}</span></li>`).join('')}</ul>`
      : lv === 4 ? `<p class="small"><b>You're at the top step.</b> Hold it with daily review and a half-length timed exam each week until test day.</p>` : ''}
    ${lvls ? `<h3>Your level on each test (from practice)</h3><table class="stack"><thead><tr><th>Test</th><th class="num">Practice answers</th><th class="num">Level estimate</th></tr></thead><tbody>${lvls.map(x => `<tr><td>${esc(x.name)}</td><td class="num" data-l="Practice answers">${x.n}</td><td class="num" data-l="Level estimate">${x.est === undefined ? 'not measured yet' : x.est === null ? 'Below ' + E.levels.range[0] : 'Level ' + x.est}</td></tr>`).join('')}</tbody></table>
      ${lvls.every(x => x.est !== undefined) ? (() => { const low = lvls.every(x => x.est !== null) ? Math.min(...lvls.map(x => x.est)) : null, tier = E.levels.tiers.find(([, L]) => low !== null && low >= L); return `<p class="small"><b>Certificate estimate: ${tier ? esc(tier[0]) : 'not yet at Bronze'}.</b> The lowest of the three levels sets the certificate, so raise your lowest test first.</p>`; })() : ''}
      <p class="tiny muted">McLearn's estimate from the level of each practice question you answered, not ACT scoring. A timed practice test gives a firmer estimate.</p>` : ''}
    ${hasState ? (ps.score ? `<p class="small"><b>Your goal:</b> ${esc(ps.state || 'your state')} requires a scaled score of ${esc(String(ps.score))} (saved by you). The app can't convert a percent into a scaled score, so it uses ${TARGET}% in practice as a cautious target.</p>`
      : `<p class="small"><b>Your goal:</b> each state sets its own passing score. Look yours up on the official requirements page and save it in the <a href="#course-${c.slug}">course's exam section</a>. Until then the roadmap aims for ${TARGET}% in practice.</p>`)
      : `<p class="small"><b>Your goal:</b> ${esc(E.pass)} The roadmap aims for ${TARGET}% in practice, a cautious target.</p>`}
    ${H.length > 1 ? `<h3>Your progress</h3>${spark(H.filter(x => x.s !== null).map(x => x.s))}<p class="small muted">${H.slice(-5).map(x => `${fmtDate(x.d + 'T12:00')}: ${RM_LEVELS[x.lv].n}${x.s !== null ? ' (' + x.s + '%)' : ''}`).join(' · ')}</p>` : ''}
  </section>

  <section class="sec band rm-next" aria-labelledby="rm-ns"><h2 id="rm-ns">Your next step</h2><p>${esc(nsText)}</p><div class="row noprint">${nsAct}</div></section>

  <section class="sec two">
    <div class="band"><h2>Needs the most work</h2><p class="small muted">Ranked by the real-test questions each category is likely costing you.</p>
      ${d.weakAll.length ? `<ol class="rp-rank">${d.weakAll.map(r => rmCatLine(c, r, 'weak')).join('')}</ol>` : `<div class="empty">${d.ranked.length ? `Every measured category is at ${TARGET}% or better. Keep reviewing.` : `Answer at least ${CAT_MIN} questions in a category to see where you need work.`}</div>`}
      ${d.unmeasured.filter(r => !r.answered).length ? `<p class="small"><b>Not started yet:</b> ${esc(d.unmeasured.filter(r => !r.answered).map(r => r.label).join('; '))}.</p>` : ''}</div>
    <div class="band"><h2>Your strongest areas</h2><p class="small muted">Your highest accuracy, in categories with at least ${CAT_MIN} answers.</p>
      ${d.best.length ? `<ol class="rp-rank">${d.best.map(r => rmCatLine(c, r, 'strong')).join('')}</ol>` : `<div class="empty">${d.ranked.length ? `No category has reached ${TARGET}% yet. Your strengths will show here as your scores rise.` : `Not measured yet. Strengths show up once you have ${CAT_MIN} answers in a category.`}</div>`}</div>
  </section>

  <section class="sec band" aria-labelledby="rm-plan"><div class="sech"><div><h2 id="rm-plan">Week-by-week plan</h2><p>${P.n} week${P.n === 1 ? '' : 's'}${S.examDate[c.id] && P.days >= 0 ? ' to your test date' : ''} · about ${rmHours(c)} hours a week</p></div></div>
    <div class="row noprint rm-set"><label for="rm-date" style="margin:0">Test date</label><input id="rm-date" type="date" data-act="setExamDate" data-c="${c.id}" value="${esc(S.examDate[c.id] || '')}" min="${localDay()}" style="max-width:190px">
      ${S.examDate[c.id] ? '' : `<label for="rm-w" style="margin:0">or plan for</label><select id="rm-w" data-act="roadWeeks" data-c="${c.id}" style="max-width:140px">${[2, 4, 6, 8, 10, 12, 16].map(w => `<option value="${w}" ${w === rmWeeksSet(c) ? 'selected' : ''}>${w} weeks</option>`).join('')}</select>`}
      <label for="rm-h" style="margin:0">Hours a week</label><select id="rm-h" data-act="roadHours" data-c="${c.id}" style="max-width:110px">${[3, 4, 6, 8, 10, 12, 15].map(h => `<option value="${h}" ${h === rmHours(c) ? 'selected' : ''}>${h}</option>`).join('')}</select></div>
    ${P.unfit > 0 ? `<p class="note small">${P.unfit} lesson${P.unfit === 1 ? '' : 's'} don't fit in ${rmHours(c)} hours a week. Add hours, choose more weeks, or skim the lessons for categories you already know.</p>` : ''}
    ${S.examDate[c.id] && P.days < 0 ? '<p class="note small">Your saved test date has passed. Set your next one above.</p>' : ''}
    <p class="small muted">The plan puts your weakest and unmeasured categories first and moves as your scores change. Practice something today and the next weeks reshuffle.</p>
    <ol class="plan rm-weeks">${P.W.map(w => `<li class="${w.k === 0 ? 'cur' : ''}"><b>${esc(w.title)}</b> <span class="muted small">· ${esc(w.start.toLocaleDateString(undefined, {month:'short', day:'numeric'}))} to ${esc(w.end.toLocaleDateString(undefined, {month:'short', day:'numeric'}))} · about ${fmtMin(Math.round(w.min / 15) * 15)}</span>
      ${w.focus.length ? `<p class="small" style="margin:4px 0"><b>Focus:</b> ${esc(w.focus.join('; '))}</p>` : ''}
      <ul>${w.t.map(x => `<li>${x.href ? `<a href="${x.href}">${esc(x.text)}</a>` : esc(x.text)}${x.act ? ' <span class="noprint">' + x.act.replace('btn sm quiet', 'btn sm quiet rm-mini') + '</span>' : ''}</li>`).join('')}</ul></li>`).join('')}</ol>
  </section>

  <section class="sec"><h2>How your roadmap works</h2><ul class="small">
    <li>Levels use your most recent answer to each practice question, weighted by how many questions each official category has on the real test${c.crosswalk ? ` (${esc(c.crosswalk.source)})` : ''}. Once you take a full-length exam, your latest exam is blended in.</li>
    <li>${RM_LEVELS.slice(1).map(L => `${L.n}: ${L.what}`).join(' ')}</li>
    <li>${TARGET}% is McLearn's cautious practice target, not ${goal}'s cut score. Real tests convert raw points to scaled scores that change by test form${E.noPass ? '' : ' and state'}.</li>
    <li>McLearn Media is not affiliated with ${esc(c.publisher || 'the test maker')}. No score or pass is guaranteed.</li></ul></section>`;
};

/* #roadmap: every exam course the learner is working on, with level and next step. */
V.roadmap = () => {
  const ex = courses.filter(c => EXAMS[c.id]), mine = ex.filter(c => prog(c.id).started || S.diag[c.id] || S.examDate[c.id] || S.regionalPlan.bundledCourses.includes(c.id) || Object.keys(S.qLast).some(k => k.startsWith(c.id + ':')));
  if (needCourses(mine.map(c => c.id))) return `<div class="band"><h1 tabindex="-1">My exam roadmap</h1><p class="muted" role="status">Reading your scores…</p>${meter(40)}</div>`;
  const rest = ex.filter(c => !mine.includes(c));
  return `<h1 tabindex="-1">My exam roadmap</h1><p class="muted reading">Where you stand on the way to your license or test goal, what to study next, and a week-by-week plan built from your own scores. Estimates only, never a guarantee.</p>
  ${mine.length ? `<div class="grid rm-grid">${mine.map(c => { const d = c.full ? roadData(c) : null; if (!d) return ''; const [t] = rmNextStep(c, d), w = d.weakAll[0], s = d.best[0];
    return `<article class="card"><h3><a href="#roadmap-${c.slug}">${esc(c.title)}</a></h3><p>${rmBadge(d.lv)}${d.score !== null ? ` <span class="small muted">${d.score}% in practice</span>` : ''}</p>
      ${w ? `<p class="small"><b>Needs work:</b> ${esc(w.label)}</p>` : ''}${s ? `<p class="small"><b>Strongest:</b> ${esc(s.label)}</p>` : ''}<p class="small"><b>Next:</b> ${esc(t)}</p>
      <a class="btn sm" href="#roadmap-${c.slug}">Open my roadmap</a></article>`; }).join('')}</div>`
    : '<div class="empty">You haven\'t started an exam course yet. Pick one below and take its diagnostic to get your first roadmap.</div>'}
  ${rest.length ? `<section class="sec band"><h2>${mine.length ? 'Other exam courses' : 'Choose your exam'}</h2><ul class="rm-list">${rest.map(c => `<li><a href="#roadmap-${c.slug}">${esc(c.title)}</a></li>`).join('')}</ul></section>` : ''}`;
};

Object.assign(A, {
  roadWeeks(t){ S.roadWeeks = S.roadWeeks || {}; S.roadWeeks[t.dataset.c] = +t.value; save(); redraw(); },
  roadHours(t){ S.roadHours = S.roadHours || {}; S.roadHours[t.dataset.c] = +t.value; save(); redraw(); }
});
document.addEventListener('change', e => { const a = e.target.dataset && e.target.dataset.act; if (a === 'roadWeeks' || a === 'roadHours') A[a](e.target); });

/* Links from the screens learners already use. */
{
  const _c = V.course;
  V.course = c => { const h = _c(c); if (!EXAMS[c.id] || !c.full) return h;
    return h.replace('<div class="capgrid">', `<div class="capgrid"><a class="cap" href="#roadmap-${c.slug}"><b>My study roadmap</b><span>Your level, weakest areas and a week-by-week plan</span></a>`); };
  const _rv = readinessView;
  readinessView = c => { const h = _rv(c); return h ? h.replace('<a class="btn quiet" href="#report-' + c.slug + '">Open my full readiness report</a>', `<a class="btn" href="#roadmap-${c.slug}">Open my study roadmap</a><a class="btn quiet" href="#report-${c.slug}">Open my full readiness report</a>`) : h; };
  const _pw = V.pathway;
  V.pathway = () => _pw().replace('</p>', '</p><div class="note small"><b>Studying for a licensing or admissions test?</b> Your <a href="#roadmap">exam roadmap</a> shows your level, weakest and strongest areas, and a week-by-week plan from your scores.</div>');
}

/* Spanish interface text (see i18n.js). */
if (typeof ES !== 'undefined') Object.assign(ES, {
  'My exam roadmap':'Mi ruta al examen', 'My study roadmap':'Mi ruta de estudio', 'Study roadmap':'Ruta de estudio', 'All my roadmaps':'Todas mis rutas',
  'Where you are now':'Dónde estás ahora', 'Your next step':'Tu próximo paso', 'Needs the most work':'Lo que más necesita trabajo', 'Your strongest areas':'Tus áreas más fuertes',
  'Week-by-week plan':'Plan semana por semana', 'How your roadmap works':'Cómo funciona tu ruta', 'Your progress':'Tu progreso', 'Readiness report':'Informe de preparación',
  'Not started':'Sin empezar', 'Starting':'Comenzando', 'Building':'Avanzando', 'Nearly ready':'Casi listo', 'Likely ready':'Probablemente listo',
  'Practice accuracy':'Precisión en la práctica', 'Likely range':'Rango probable', 'Test date':'Fecha del examen', 'Not set':'Sin fijar', 'Hours a week':'Horas por semana', 'or plan for':'o planear para',
  'Open my roadmap':'Abrir mi ruta', 'Open my study roadmap':'Abrir mi ruta de estudio', 'Other exam courses':'Otros cursos de examen', 'Choose your exam':'Elige tu examen',
  'Test week':'Semana del examen', 'This week':'Esta semana', 'Full-length exam week':'Semana del examen completo', 'Checkpoint exam':'Examen de control', 'Focus:':'Enfoque:',
  'Needs work:':'Necesita trabajo:', 'Strongest:':'Lo más fuerte:', 'Next:':'Siguiente:', 'Your goal:':'Tu meta:', 'Not started yet:':'Aún sin empezar:', 'Start':'Empezar',
  'Take the diagnostic':'Hacer el diagnóstico', 'Start the full-length exam':'Empezar el examen completo', 'Half-length exam':'Examen de media duración', 'Start review':'Empezar el repaso',
  'Your level on each test (from practice)':'Tu nivel en cada prueba (según la práctica)', 'Level estimate':'Nivel estimado', 'Test':'Prueba',
  'Ranked by the real-test questions each category is likely costing you.':'Ordenadas según las preguntas del examen real que probablemente te cuesta cada categoría.',
  'The plan puts your weakest and unmeasured categories first and moves as your scores change. Practice something today and the next weeks reshuffle.':'El plan pone primero tus categorías más débiles y las que aún no se han medido, y cambia cuando cambian tus resultados. Practica algo hoy y las próximas semanas se reorganizan.',
  'Where you stand on the way to your license or test goal, what to study next, and a week-by-week plan built from your own scores. Estimates only, never a guarantee.':'Dónde estás en el camino hacia tu licencia o tu meta de examen, qué estudiar ahora y un plan semana por semana creado con tus propios resultados. Solo estimaciones, nunca una garantía.',
  'Daily review, about 10 minutes a day (spaced flashcards and missed questions)':'Repaso diario, unos 10 minutos al día (tarjetas espaciadas y preguntas falladas)',
  'Rest the day before. No new material.':'Descansa el día anterior. Nada de material nuevo.',
  'A strength. Keep it in daily review so it stays strong on test day.':'Un punto fuerte. Mantenlo en el repaso diario para que siga fuerte el día del examen.'
});
if (typeof ES_PATTERNS !== 'undefined') ES_PATTERNS.push(
  [/^· (\d+)% correct · (.+) of the real test$/, (m, a, b) => `· ${a}% de aciertos · ${b.replace(/ of /, ' de ')} del examen real`],
  [/^· not measured yet · (.+) of the real test$/, (m, b) => `· sin medir · ${b.replace(/ of /, ' de ')} del examen real`],
  [/^To reach (.+)$/, (m, a) => `Para llegar a ${({Starting:'Comenzando', Building:'Avanzando', 'Nearly ready':'Casi listo', 'Likely ready':'Probablemente listo'})[a] || a}`],
  [/^(\d+) weeks?( to your test date)? · about (\d+) hours a week$/, (m, a, b, c) => `${a} semana${a === '1' ? '' : 's'}${b ? ' hasta tu examen' : ''} · unas ${c} horas por semana`],
  [/^Week (\d+)$/, (m, a) => `Semana ${a}`], [/^(\d+) weeks$/, (m, a) => `${a} semanas`], [/^(\d+)% in practice$/, (m, a) => `${a}% en la práctica`],
  [/^Practice 15 in (.+?)( \(now (\d+)%\)| \(not measured yet\)), then retry every miss$/, (m, a, b, n) => `Practica 15 de ${a}${n ? ` (ahora ${n}%)` : ' (sin medir)'} y repite cada error`],
  [/^Lesson (\d+): (.+)$/, (m, a, b) => `Lección ${a}: ${b}`]
);
