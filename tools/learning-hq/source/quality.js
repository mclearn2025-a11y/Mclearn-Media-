/* ===================== Quality and accessibility (quality.js) =====================
   Added after science.js by buildpage.py. Holds:
   - Accessibility helpers (WCAG 2.2 AA): focus kept in place after an answer, arrow keys in answer groups,
     timed-exam warnings for screen readers, extended exam time, extra text spacing, underlined links.
   - Report a problem (see REPORT_KINDS below).
   - Step-by-step solutions (questions with a "steps" list) and the course glossary (#glossary-<slug>). */

/* ---------- Focus: put keyboard and screen reader users back where they were after a screen redraw ---------- */
function focusSig(el){
  if (!el || el === document.body || !el.dataset) return null;
  const d = {...el.dataset}; if (!Object.keys(d).length) return null;
  return {tag:el.tagName, d};
}
function refocus(sig){
  if (!sig) return;
  const same = [...document.querySelectorAll(`#main ${sig.tag}[data-act]`)].find(e => Object.keys(sig.d).every(k => e.dataset[k] === sig.d[k]));
  if (same && !same.disabled) { same.focus({preventScroll:true}); return; }
  const box = same && same.closest('.band, .qbox'), fb = box && box.querySelector('.fb');
  const target = fb || document.getElementById('nextq');
  if (target) { if (!target.hasAttribute('tabindex') && !/BUTTON|A/.test(target.tagName)) target.setAttribute('tabindex', '-1'); target.focus({preventScroll:true}); }
}

/* ---------- Arrow keys move between answer choices in a radio group (timed exams) ---------- */
document.addEventListener('keydown', e => {
  const g = e.target.closest && e.target.closest('[role=radiogroup]'); if (!g || e.altKey || e.ctrlKey || e.metaKey) return;
  const d = {ArrowDown:1, ArrowRight:1, ArrowUp:-1, ArrowLeft:-1}[e.key]; if (!d) return;
  const r = [...g.querySelectorAll('[role=radio]')], i = r.indexOf(e.target); if (i < 0) return;
  e.preventDefault(); e.stopImmediatePropagation(); r[(i + d + r.length) % r.length].click();
}, true);

/* ---------- Timed exams: spoken warnings, and extended time for learners who need it ---------- */
const EXT_TIME = [[1, 'Standard time'], [1.25, 'Time and a quarter (1.25×)'], [1.5, 'Time and a half (1.5×)'], [2, 'Double time (2×)']];
const extTime = () => EXT_TIME.some(x => x[0] === S.extTime) ? S.extTime : 1;
let examWarned = '';
setInterval(() => {
  if (!P || !P.exam || P.done || typeof secLeft !== 'function') return;
  const t = secLeft(), key = P.exam.sec + ':' + (t <= 60 ? 1 : t <= 300 ? 5 : 0);
  if ((t <= 300 && t > 295) || (t <= 60 && t > 55)) { if (examWarned !== key) { examWarned = key; toast(t <= 60 ? 'One minute left in this section.' : 'Five minutes left in this section.'); } }
}, 1000);

/* ---------- Reading settings: extra text spacing (WCAG 1.4.12) and underlined links ---------- */
function applyA11y(){
  const d = document.documentElement;
  d.classList.toggle('spacious', !!S.spacious);
  d.classList.toggle('ulinks', !!S.ulinks);
}
Object.assign(A, {
  extTime(t){ S.extTime = +t.value; save(); toast(S.extTime === 1 ? 'Timed exams use the standard time.' : `Timed exams now give ${S.extTime}× the standard time.`); },
  spacious(t){ S.spacious = t.checked; save(); applyA11y(); },
  ulinks(t){ S.ulinks = t.checked; save(); applyA11y(); }
});
const a11ySettings = () => `<section class="band" id="a11y"><h2>Accessibility</h2>
  <p class="muted small">These settings stay on this device. The app also follows your device's own settings for text size, dark mode, reduced motion, high contrast and screen readers.</p>
  <div class="form"><div><label for="extTime">Extra time on timed exams</label><select id="extTime" data-act="extTime">${EXT_TIME.map(([v, t]) => opt(v, extTime(), t)).join('')}</select>
  <p class="tiny muted" style="margin-top:6px">Use this if you have, or plan to request, testing accommodations. The real test gives extra time only when the testing company approves it, so practice at the time you will actually get.</p></div></div>
  <label class="check"><input type="checkbox" data-act="spacious" ${S.spacious ? 'checked' : ''}><span><b>Extra text spacing</b><br><span class="muted small">More space between lines, words and letters. Helpful for dyslexia and low vision.</span></span></label>
  <label class="check"><input type="checkbox" data-act="ulinks" ${S.ulinks ? 'checked' : ''}><span><b>Underline all links</b><br><span class="muted small">Makes links easy to spot without relying on color.</span></span></label>
  <p class="small" style="margin-top:10px">Keyboard: Tab moves between controls, Enter or Space presses a button, A to D answers a practice question, arrow keys move between answer choices and between timed-exam questions, and Escape closes menus and dialogs. Something hard to use? <a href="#request">Tell us</a> or use Report a problem.</p></section>`;

function qualityAfterRender(){
  applyA11y();
  const h = location.hash.slice(1) || 'home';
  if (h === 'preferences' && !document.getElementById('a11y')) { const dv = [...document.querySelectorAll('#main h2')].find(x => x.textContent === 'This device'), sec = dv && dv.closest('section'); if (sec) sec.insertAdjacentHTML('afterend', a11ySettings()); else $('#main').insertAdjacentHTML('beforeend', a11ySettings()); }
  if (typeof reportAfterRender === 'function') reportAfterRender();
}

/* ===================== Report a problem =====================
   Free and simple: the report is saved on the learner's device and opens in their own email app,
   addressed to REQUEST_EMAIL (info.js) and filled in. Nothing is sent until the learner presses send. */
const REPORT_KINDS = ['The marked answer is wrong', 'Two answers could be right', 'The explanation does not match the answer', 'Typo, unclear wording or a missing word', 'A link does not work', 'Hard to use with my device, screen reader or keyboard', 'Something else'];
const reportList = () => Array.isArray(S.reports) ? S.reports : (S.reports = []);
function reportBtn(where, data){
  const attrs = Object.entries(data).map(([k, v]) => `data-${k}="${esc(v)}"`).join(' ');
  return `<button class="rpt noprint" data-act="report" data-where="${where}" ${attrs}>Report a problem${where === 'lesson' ? ' with this lesson' : ' with this question'}</button>`;
}
function reportTarget(b){
  const c = byId(b.dataset.c); if (!c) return null;
  const d = b.dataset, L = ['Course: ' + c.title];
  const qText = q => { L.push('Question: ' + q.q); q.choices.forEach((ch, n) => L.push(`  ${'ABCD'[n]}. ${ch}${n === q.answer ? '   <- marked correct' : ''}`)); };
  if (d.where === 'lesson') { const l = c.lessons[+d.i]; L.push(`Lesson ${+d.i + 1}: ${l ? l.title : ''}`); }
  if (d.where === 'bank') { const q = c.questions[+d.qi]; if (!q) return null; L.push(`Practice question #${+d.qi + 1}${q.category ? ' (' + q.category + ')' : ''}`); qText(q); }
  if (d.where === 'quiz') { const l = c.lessons[+d.i], q = l && l.quiz && l.quiz[+d.k]; if (!q) return null; L.push(`Lesson ${+d.i + 1} quick check, question ${+d.k + 1}: ${l.title}`); qText(q); }
  return {c, text:L.join('\n'), label:d.where === 'lesson' ? 'lesson' : 'question'};
}
const reportMail = r => { if (REQUEST_EMAIL) location.href = `mailto:${REQUEST_EMAIL}?subject=${encodeURIComponent('Problem report: ' + r.course + ' (' + r.kind + ')')}&body=${encodeURIComponent(reportText(r))}`; };
const reportText = r => `Problem: ${r.kind}\n\n${r.where}\n\nWhat I noticed:\n${r.note || '(no details given)'}\n\nPage: ${r.page}\nReported: ${new Date(r.date).toLocaleString()}\nSent from McLearn Media Learning HQ.`;
function reportDialog(b){
  const t = reportTarget(b); if (!t) return;
  const m = document.createElement('div'); m.className = 'modal';
  m.innerHTML = `<div role="dialog" aria-modal="true" aria-labelledby="rpth"><h2 id="rpth">Report a problem with this ${t.label}</h2>
    <p class="small muted">Thank you. Reports help us fix mistakes quickly. ${REQUEST_EMAIL ? 'Your report is saved on this device and opens in your email app, ready to send to McLearn Media. Nothing is sent until you press send.' : 'Your report is saved on this device.'}</p>
    <form class="form" data-rpt><div style="grid-column:1/-1"><label for="rptk">What is wrong?</label><select id="rptk" name="kind">${REPORT_KINDS.map(k => `<option>${esc(k)}</option>`).join('')}</select></div>
    <div style="grid-column:1/-1"><label for="rptn">Details (optional)</label><textarea id="rptn" name="note" maxlength="2000" placeholder="For example: I think C is also correct because…"></textarea></div>
    <div class="row" style="grid-column:1/-1"><button class="btn">${REQUEST_EMAIL ? 'Save and email report' : 'Save report'}</button><button class="btn quiet" type="button" data-n>Cancel</button></div></form>
    <p class="tiny muted">Please don't include private information. See the <a href="#privacy">privacy notice</a>.</p></div>`;
  const close = () => { m.remove(); document.removeEventListener('keydown', key, true); if (document.body.contains(b)) b.focus(); };
  const key = e => { if (e.key === 'Escape') { e.stopPropagation(); close(); }
    if (e.key === 'Tab') { const f = [...m.querySelectorAll('select,textarea,button,a[href]')], first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); } else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); } } };
  m.addEventListener('click', e => { if (e.target === m || e.target.closest('[data-n]')) close(); });
  m.querySelector('form').addEventListener('submit', e => { e.preventDefault(); e.stopPropagation(); const fd = new FormData(e.target);
    const r = {id:uid(), course:t.c.title, kind:String(fd.get('kind')), note:String(fd.get('note') || '').trim(), where:t.text, page:location.hash || '#home', date:new Date().toISOString()};
    reportList().unshift(r); S.reports = S.reports.slice(0, 100); log('Reported a problem: ' + r.kind); save(); close(); toast('Report saved. Thank you.'); reportMail(r); });
  document.addEventListener('keydown', key, true); document.body.appendChild(m); m.querySelector('select').focus();
}
Object.assign(A, {
  report(b){ reportDialog(b); },
  rptMail(b){ const r = reportList().find(x => x.id === b.dataset.id); if (r) reportMail(r); },
  rptCopy(b){ const r = reportList().find(x => x.id === b.dataset.id); if (r) copy(reportText(r), 'Report copied.'); },
  rptDel(b){ ask('Delete this report from this device?', () => { S.reports = reportList().filter(x => x.id !== b.dataset.id); save(); redraw(); }, 'Delete report'); }
});
function reportAfterRender(){
  const h = location.hash.slice(1), main = $('#main'); let m;
  if ((m = h.match(/^lesson-(.+)-(\d+)$/)) && bySlug(m[1]) && bySlug(m[1]).full) {
    const c = bySlug(m[1]), i = +m[2], art = main.querySelector('article.reading');
    if (art && !art.querySelector('.rpt[data-where=lesson]')) art.insertAdjacentHTML('beforeend', `<p style="margin:6px 0 0">${reportBtn('lesson', {c:c.id, i})}</p>`);
    main.querySelectorAll('#qc > .band').forEach((box, k) => { if (!box.querySelector('.rpt')) box.insertAdjacentHTML('beforeend', reportBtn('quiz', {c:c.id, i, k})); });
  }
  if (/^practice-/.test(h) && P && !P.exam && !P.done && P.list && P.list[P.i]) {
    const it = P.list[P.i], opts = main.querySelector('.qbox .opts');
    if (opts && !main.querySelector('.qbox .rpt')) (main.querySelector('.qbox .fb') || opts).insertAdjacentHTML('afterend', reportBtn('bank', {c:it.c, qi:it.qi}));
  }
  if (h === 'request' && reportList().length && !document.getElementById('myreports')) main.insertAdjacentHTML('beforeend', `<section class="sec band" id="myreports"><h2>My problem reports</h2><p class="muted small">Saved on this device. Email or copy one again if it didn't send.</p><ul class="list">${reportList().map(r => `<li><b>${esc(r.kind)}</b> <span class="muted tiny">· ${esc(r.course)} · ${esc(fmtDate(r.date))}</span>${r.note ? `<p class="small" style="margin:4px 0">${esc(r.note)}</p>` : ''}
    <div class="row" style="margin-top:6px">${REQUEST_EMAIL ? `<button class="btn sm quiet" data-act="rptMail" data-id="${esc(r.id)}">Email</button>` : ''}<button class="btn sm quiet" data-act="rptCopy" data-id="${esc(r.id)}">Copy</button><button class="btn sm ghost" data-act="rptDel" data-id="${esc(r.id)}">Delete</button></div></li>`).join('')}</ul></section>`);
}

/* ===================== Step-by-step solutions =====================
   Questions with a "steps" list (from src<test>/steps*.py) show a worked solution under the explanation. */
function solveHTML(q){
  if (!q || !Array.isArray(q.steps) || !q.steps.length) return '';
  return `<details class="steps-sol"><summary>Show the step-by-step solution</summary><ol>${q.steps.map(s => `<li>${esc(s)}</li>`).join('')}</ol></details>`;
}
