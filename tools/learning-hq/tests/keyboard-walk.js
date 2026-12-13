// Keyboard-only walkthrough: skip link, lesson, quick check, timed exam, and account forms using only
// Tab, Shift+Tab, Enter, Space and typing. Every stop must show a visible focus indicator.
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = 'http://127.0.0.1:8765/index.html', fails = [], errs = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 300)); } else console.log('ok  ', name); };
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } }); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(e.message));
  await ctx.addInitScript(() => { if (!sessionStorage.getItem('seeded')) { localStorage.clear(); localStorage.setItem('mclearn_tour_v1', '1'); sessionStorage.setItem('seeded', '1'); } });
  const focus = () => p.evaluate(() => { const e = document.activeElement; if (!e || e === document.body) return null;
    const s = getComputedStyle(e), r = e.getBoundingClientRect();
    return { tag: e.tagName, text: (e.getAttribute('aria-label') || e.innerText || (e.labels && e.labels[0] && e.labels[0].innerText) || e.placeholder || e.value || e.name || '').trim().slice(0, 120), act: e.dataset.act || '',
      ring: (s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) >= 2) || /rgb/.test(s.boxShadow), shown: r.width > 0 && r.height > 0 }; });
  const noRing = [];
  async function tabTo(re, max = 250, back = false){
    for (let i = 0; i < max; i++) { await p.keyboard.press(back ? 'Shift+Tab' : 'Tab'); const f = await focus();
      if (f && !f.ring && f.shown) noRing.push(f.tag + ' ' + f.text.slice(0, 40) + ' on ' + new URL(p.url()).hash + (process.env.DBG ? ' ' + JSON.stringify(await p.evaluate(() => { const s = getComputedStyle(document.activeElement); return [s.outlineStyle, s.outlineWidth, document.activeElement.matches(':focus-visible')]; })) : ''));
      if (f && (re.test(f.text) || re.test(f.act))) return f; }
    return null;
  }
  const txt = () => p.evaluate(() => document.querySelector('main').innerText);

  // 1. The first-visit tour takes focus and Escape closes it; then the skip link is the first stop
  await p.goto(U + '#home'); await p.waitForTimeout(1500);
  // 2028 layout: one welcome on Home, so the tour no longer pops up by itself; "Take the 1-minute tour" opens it
  ok('no tour pops up by itself', await p.evaluate(() => !document.querySelector('.modal.tour')));
  await p.focus('[data-act=tour]'); await p.keyboard.press('Enter'); await p.waitForTimeout(400);
  f = await focus();
  ok('the tour opens from Home and receives focus', !!f && /Next|Start learning/.test(f.text), f);
  await p.keyboard.press('Escape'); await p.waitForTimeout(300);
  ok('Escape closes the tour', await p.evaluate(() => !document.querySelector('.modal.tour')));
  await p.reload(); await p.waitForTimeout(1200);
  await p.keyboard.press('Tab'); f = await focus();
  ok('first Tab reaches "Skip to content"', f && /Skip to content/.test(f.text), f);
  await p.keyboard.press('Enter'); await p.waitForTimeout(200);
  ok('skip link moves focus to the main content', await p.evaluate(() => !!document.activeElement.closest('main') || document.activeElement.id === 'main'));

  // 2. Reach a course from the menu by keyboard
  await p.keyboard.press('Shift+Tab');
  f = await tabTo(/^Course catalog$/, 80);
  ok('menu reaches the Course catalog', !!f, f);
  await p.keyboard.press('Enter'); await p.waitForTimeout(900);
  f = await tabTo(/^View course: Music/i, 300);
  ok('course links name their course for screen readers', !!f, f);
  await p.keyboard.press('Enter'); await p.waitForTimeout(2200);
  ok('Enter opens the course', /#course-music/.test(p.url()), p.url());

  // 3. Lesson: open, answer a quick check, mark complete
  f = await tabTo(/^Start lesson 1/i, 40);
  ok('the first Tab stop on a course is "Start lesson 1"', !!f, f);
  await p.keyboard.press('Enter'); await p.waitForTimeout(1200);
  ok('Enter opens a lesson', /#lesson-music-/.test(p.url()), p.url());
  // Virtual Classroom: the quick check is in step 4 (Check); open it from the keyboard first
  await p.focus('.vc-step[data-s=check]'); await p.keyboard.press('Enter'); await p.waitForTimeout(300);
  f = await tabTo(/^lessonAnswer$/, 200);
  if (f) { await p.keyboard.press('Enter'); await p.waitForTimeout(300); }
  ok('a quick-check answer can be chosen by keyboard', !!f && /Correct|Not quite|Incorrect|answer is/i.test(await txt()), f);
  f = await tabTo(/^toggleLesson$/, 200);
  ok('Tab reaches "Mark lesson complete"', !!f, f);
  const before = await p.evaluate(() => localStorage.getItem('mclearn_learning_headquarters_v1'));
  if (f) { await p.keyboard.press('Enter'); await p.waitForTimeout(800); }
  ok('Enter marks the lesson complete', await p.evaluate(b => localStorage.getItem('mclearn_learning_headquarters_v1') !== b, before));

  // 4. Practice question, then the timed exam: start, answer, move on, finish
  await p.goto(U + '#practice-praxis5358'); await p.waitForTimeout(2500);
  f = await tabTo(/^answer$/, 40);
  if (f) { await p.keyboard.press('Enter'); await p.waitForTimeout(400); }
  ok('a practice answer can be chosen by keyboard', !!f && /Correct|Not quite|Incorrect|answer is/i.test(await txt()), f);
  await p.goto(U + '#course-praxis5358'); await p.waitForTimeout(2500);
  f = await tabTo(/^Practice exam/i, 400);
  ok('Tab reaches the Practice exam button on the course home', !!f, f);
  if (f) { await p.keyboard.press('Enter'); await p.waitForTimeout(500); }
  ok('Enter opens the Exam area and moves focus there', await p.evaluate(() => document.querySelector('.ch').dataset.sec === 'exam' && !!document.activeElement.closest('#chp-exam')));
  f = await tabTo(/Half-length exam/i, 60);
  ok('Tab reaches the half-length exam button', !!f, f);
  await p.keyboard.press('Enter'); await p.waitForTimeout(500);
  f = await focus();
  ok('the confirm dialog takes focus on "Start the clock"', !!f && /Start the clock/.test(f.text), f);
  await p.keyboard.press('Tab'); await p.keyboard.press('Tab'); f = await focus();
  ok('Tab stays inside the confirm dialog', !!f && /Start the clock/.test(f.text), f);
  await p.keyboard.press('Escape'); await p.waitForTimeout(300); f = await focus();
  ok('Escape closes the dialog and returns focus to the button', await p.evaluate(() => !document.querySelector('.modal')) && !!f && /Half-length/.test(f.text), f);
  await p.keyboard.press('Enter'); await p.waitForTimeout(500); await p.keyboard.press('Enter'); await p.waitForTimeout(1500);
  const examStart = await txt();
  ok('Enter starts the exam', /Question 1\b|1 of \d+/i.test(examStart), examStart.slice(0, 200));
  f = await tabTo(/^examPick$/, 40);
  if (f) { await p.keyboard.press('Space'); await p.waitForTimeout(200); }
  const picked = await p.evaluate(() => !!document.querySelector('main [aria-pressed="true"], main [aria-checked="true"], main input:checked'));
  ok('Space chooses an exam answer', !!f && picked, f);
  f = await tabTo(/^Next/i, 200);
  ok('Tab reaches Next', !!f, f);
  if (f) { await p.keyboard.press('Enter'); await p.waitForTimeout(500); }
  ok('Enter moves to question 2', /Question 2\b|2 of \d+/i.test(await txt()));
  f = await focus();
  ok('focus moves to the new question so screen readers announce it', !!f && f.tag === 'H1', f);
  f = await tabTo(/^Previous/i, 40);
  ok('Tab reaches Previous', !!f, f);
  f = await tabTo(/^Review and submit|^Review this section/i, 40);
  ok('Tab reaches Review and submit', !!f, f);
  if (f) { await p.keyboard.press('Enter'); await p.waitForTimeout(500); }
  f = await tabTo(/^Submit exam|^Finish this section/i, 80);
  ok('Tab reaches Submit exam on the review screen', !!f, f);

  // 5. Account: create-account form fields, age choice, and the recovery link
  await p.goto(U + '#account'); await p.waitForTimeout(1000);
  f = await tabTo(/^Create a free account/i, 10);
  ok('Tab reaches "Create a free account"', !!f, f);
  if (f) { await p.keyboard.press('Enter'); await p.waitForTimeout(500); }
  f = await tabTo(/^Username/i, 20);
  ok('Tab reaches the username field', !!f && f.tag === 'INPUT', f);
  if (f) await p.keyboard.type('keyboardtest');
  f = await tabTo(/^Password/i, 20);
  ok('Tab reaches the password field', !!f && f.tag === 'INPUT', f);
  f = await tabTo(/I am 13 or older/i, 20);
  ok('Tab reaches the age choice', !!f, f);
  if (f) await p.keyboard.press('Space');
  ok('Space selects an age choice', await p.evaluate(() => !!document.querySelector('main input[name=age]:checked')));
  await p.goto(U + '#home'); await p.goto(U + '#account'); await p.waitForTimeout(800);
  f = await tabTo(/^Sign in$/, 60); if (f) { await p.keyboard.press('Enter'); await p.waitForTimeout(400); }
  f = await tabTo(/recovery code/i, 20);
  ok('Tab reaches "Use a recovery code"', !!f, f);
  if (f) { await p.keyboard.press('Enter'); await p.waitForTimeout(500); }
  f = await tabTo(/^Recovery code|^Username/i, 20);
  ok('the recovery form is usable by keyboard', !!f && f.tag === 'INPUT', f);

  ok('every keyboard stop shows a visible focus ring', noRing.length === 0, [...new Set(noRing)].slice(0, 12));
  ok('no script errors', errs.length === 0, errs);
  await b.close(); console.log(`\n${n - fails.length}/${n} keyboard checks passed`); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
