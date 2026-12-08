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
