/* ===================== First-time walkthrough and "what to do next" =====================
   A short tour opens once for new learners (and any time from Help or Settings). Every main screen shows one
   clear next step at the top, so a learner always knows what to do. Edit the TOUR text freely. */
const TOUR = [
  ['Welcome to McLearn Media Learning Headquarters', 'Free courses for exam prep and real-world skills. Everything works on this device, even offline. No account is needed.', 'home'],
  ['1. Choose your goal', 'On Home, pick what you want to accomplish, and we match courses from every school. Or open Learn to browse every course. Each course is a clear path of short lessons.', 'home'],
  ['2. Learn one lesson at a time', 'Read or listen to the lesson, look at the worked example, then answer the quick check. Stuck? Ask the AI tutor right under the lesson. When you finish, press Mark lesson complete.', null],
  ['3. Practice and review', 'The Study coach (under Home) plans your study each day: new lessons, practice questions and quick reviews of what you are about to forget. Wrong answers come with an explanation, and the tutor can explain your mistake.', 'coach'],
  ['4. Watch your progress grow', 'Keep a daily streak, earn badges, and collect completion records and projects in your portfolio. Sign in (free, optional) to sync across devices or join a class.', 'achievements'],
  ['You are ready', 'Look for the "Next step" bar at the top of each screen. It always tells you the best thing to do next.', null]
];
const TR = {i:0};
function tourOpen(i){
  TR.i = i || 0; document.querySelectorAll('.modal.tour').forEach(m => m.remove());
  const [h, t, go] = TOUR[TR.i], last = TR.i === TOUR.length - 1, m = document.createElement('div'); m.className = 'modal tour';
  m.innerHTML = `<div role="dialog" aria-modal="true" aria-labelledby="tourh"><p class="tiny muted" style="margin:0">Quick tour · ${TR.i + 1} of ${TOUR.length}</p><h2 id="tourh">${esc(h)}</h2><p>${esc(t)}</p>
    <div class="tourdots" aria-hidden="true">${TOUR.map((_, k) => `<i class="${k === TR.i ? 'on' : ''}"></i>`).join('')}</div>
    <div class="row"><button class="btn" data-t="next">${last ? 'Start learning' : 'Next'}</button>${TR.i ? '<button class="btn quiet" data-t="back">Back</button>' : ''}${last ? '' : '<button class="btn ghost" data-t="skip">Skip the tour</button>'}${go && !last ? `<a class="link small" href="#${go}" data-t="skip">Show me this screen</a>` : ''}</div></div>`;
  const close = () => { m.remove(); document.removeEventListener('keydown', key); S.tourDone = true; save(); };
  const key = e => { if (e.key === 'Escape') close(); };
  m.addEventListener('click', e => { const b = e.target.closest('[data-t]'); if (!b) return; const t = b.dataset.t;
    if (t === 'next') { if (last) { close(); if (!prog(courses[0].id).started && !S.activity.length) location.hash = 'explore'; } else { document.removeEventListener('keydown', key); tourOpen(TR.i + 1); } }
    if (t === 'back') { document.removeEventListener('keydown', key); tourOpen(TR.i - 1); } if (t === 'skip') close(); });
  document.addEventListener('keydown', key); document.body.appendChild(m); m.querySelector('[data-t=next]').focus();
}
A.tour = () => tourOpen(0);
setTimeout(() => { if (!S.tourDone && !S.activity.length && /^(#home|#explore)?$/.test(location.hash) && !document.querySelector('.modal')) tourOpen(0); }, 700);

/* ---------- Next step: one clear action for the current screen ---------- */
function nextStep(){
  const h = decodeURIComponent(location.hash.slice(1)) || 'home'; let m;
  const r = recommend(), due = typeof dueCount === 'function' ? dueCount() : 0, last = byId(S.lastCourse);
  const general = () => {
    if (!S.aim && !S.interests.length && !courses.some(c => prog(c.id).started)) return ['Start by choosing what you want to accomplish. We will match courses from every school.', h === 'home' ? '#aimh' : '#home', 'Choose my goal'];
    if (!S.activity.length && !courses.some(c => prog(c.id).started)) return ['Choose your first course. Most learners start with the course closest to their next test or goal.', '#explore', 'Explore courses'];
    if (due >= 10) return [`You have ${due} review items due. A quick review keeps what you learned.`, '#review', 'Start review'];
    if (r && !r.practice) return [`${prog(r.c.id).started ? 'Continue' : 'Start'} ${r.c.title}: Lesson ${r.i + 1}, ${r.c.lessons[r.i] ? r.c.lessons[r.i].title : ''}.`, `#lesson-${r.c.slug}-${r.i}`, prog(r.c.id).started ? 'Continue' : 'Start'];
    if (r && r.practice) return [`Practice ${r.c.title} to lock in what you learned.`, `#practice-${r.c.slug}`, 'Practice'];
    if (due) return [`You have ${due} review item${due === 1 ? '' : 's'} due.`, '#review', 'Review now'];
    return ['Pick a new course or take a practice exam to stay sharp.', '#explore', 'Explore courses'];
  };
  if ((m = h.match(/^lesson-(.+)-(\d+)$/)) && bySlug(m[1])) { const c = bySlug(m[1]), i = +m[2], l = c.lessons[i];
    if (!l) return null;
    if (!done(c, i)) return [`Read this lesson${l.quiz && l.quiz.length ? ', answer the quick check' : ''}, then press Mark lesson complete at the bottom.`, '#qc', l.quiz && l.quiz.length ? 'Go to the quick check' : null];
    return i + 1 < c.lessons.length ? [`Lesson complete. Next: Lesson ${i + 2}, ${c.lessons[i + 1].title}.`, `#lesson-${c.slug}-${i + 1}`, 'Next lesson'] : ['You finished the last lesson. Now test yourself with practice.', `#practice-${c.slug}`, 'Practice this course']; }
  if ((m = h.match(/^course-(.+)$/)) && bySlug(m[1])) { const c = bySlug(m[1]), n = nextLesson(c);
    if (n === null) return isDone(c) ? [`You finished every lesson. ${EXAMS[c.id] ? 'Take a full timed practice exam' : 'Take the final practice test'}, then claim your completion record.`, `#certificate-${c.slug}`, 'My completion record'] : null;
    return [prog(c.id).started ? `Pick up where you left off: Lesson ${n + 1}${c.lessons[n] ? ', ' + c.lessons[n].title : ''}.` : 'Start with Lesson 1. Each lesson takes about 15 to 25 minutes.', `#lesson-${c.slug}-${n}`, prog(c.id).started ? 'Continue' : 'Start lesson 1']; }
  if ((m = h.match(/^practice-(.+)$/))) { if (P && P.exam && !P.done) return null; if (P && P.done && P.missed.length) return ['Review the questions you missed below, then retry them. Missed questions also come back in your daily review.', null, null]; if (P && P.done) return general(); return ['Answer, then read the explanation, even when you are right.', null, null]; }
  if (/^(tutor|voicequiz|professor|cards|diagnostic|guide|completion record)-/.test(h)) return null;
  if (h === 'coach') return due ? [`Start with your ${due} review item${due === 1 ? '' : 's'}, then do today's lesson.`, '#review', 'Start review'] : general();
  if (h === 'portfolio') return S.projects.length ? general() : ['Save your work from any lesson\'s "Apply it" task to build your portfolio.', last ? `#course-${last.slug}` : '#explore', last ? 'Open my course' : 'Explore courses'];
  if (h === 'account' && !signedIn()) return ['An account is optional. Create one only if you want to sync devices or join a group or class.', null, null];
  if (/^(cert|p|join|group)\//.test(h) || ['terms', 'privacy', 'studio', 'preferences', 'help', 'request'].includes(h)) return null;
  return general();
}
AFTER.push(() => {
  const main = $('#main'); if (!main || main.querySelector('.nextstep')) return; const n = nextStep(); if (!n) return;
  const [t, href, label] = n;
  main.insertAdjacentHTML('afterbegin', `<div class="nextstep noprint" role="note"><span><b>Next step:</b> ${esc(t)}</span>${href && label ? (href.startsWith('#') && href.length > 1 && !href.startsWith('#qc') && href !== '#aimh' ? `<a class="btn sm" href="${esc(href)}">${esc(label)}</a>` : `<a class="btn sm quiet" href="${esc(href)}" data-act="jump" data-id="${esc(href.slice(1))}">${esc(label)}</a>`) : ''}</div>`);
});
/* Help and Settings: replay the tour */
AFTER.push(() => { if (!/^#(help|preferences)$/.test(location.hash) || document.getElementById('tourbtn')) return; const h1 = $('#main h1');
  if (h1) h1.insertAdjacentHTML('afterend', '<p id="tourbtn" class="noprint"><button class="btn sm quiet" data-act="tour">Take the quick tour</button></p>'); });
