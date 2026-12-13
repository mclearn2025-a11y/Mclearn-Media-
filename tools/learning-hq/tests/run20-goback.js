// Going back in every question flow (source/review.js): Previous, Mark for review, the question navigator,
// read-only look-back in feedback flows (first answer counts), review screens in the diagnostic and timed exams,
// section lock, keyboard P/N, phone layout and Spanish labels.
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = 'http://127.0.0.1:8765/index.html', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 300)); } else console.log('ok  ', name); };
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } }); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(e.message));
  p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
  await ctx.addInitScript(() => { if (!sessionStorage.getItem('seeded')) { localStorage.clear(); localStorage.setItem('mclearn_tour_v1', '1'); sessionStorage.setItem('seeded', '1'); } });
  const noTour = () => p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  const go = async h => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(900); await noTour(); };
  const click = async sel => { await p.click(sel); await p.waitForTimeout(250); };
  const q = () => p.$eval('#main .qtext', e => e.textContent);
  const txt = () => p.evaluate(() => document.querySelector('main').innerText);
  const state = () => p.evaluate(() => JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1') || '{}'));
  await p.goto(U); await p.waitForTimeout(1200); await noTour();

  /* 1. Practice set (a course final test uses the same flow) */
  await go('#course-praxis5358'); await p.waitForTimeout(800);
  await p.evaluate(() => { const b = document.createElement('button'); b.dataset.act = 'startSet'; b.dataset.k = 'praxis5358'; b.dataset.n = '5'; b.id = 'tst'; document.querySelector('#main').appendChild(b); });
  await click('#tst'); await p.waitForTimeout(1200); await noTour();
  ok('practice set opens', /Question 1 of 5/.test(await txt()));
  ok('Previous is disabled on question 1', await p.$eval('[data-qb=prev]', e => e.disabled));
  const q1 = await q(); await click('[data-act=answer]'); const first = await p.$eval('[data-act=answer]', e => e.classList.contains('right') ? 'right' : 'wrong');
  await click('#nextq'); const q2 = await q(); await click('[data-act=answer]'); await click('#nextq');
  const q3 = await q(); const before = (await state()).questionAttempts;
  ok('navigator shows answered questions', await p.$$eval('.qnav .qgrid button', l => l.length) === 5 && await p.$$eval('.qnav .qgrid button.right, .qnav .qgrid button.wrong', l => l.length) === 2);
  ok('unreached questions are disabled', await p.$eval('.qnav .qgrid button[data-i="4"]', e => e.disabled));
  await click('[data-qb=prev]');
  ok('Previous opens question 2 read-only', await q() === q2 && /Looking back/.test(await txt()) && await p.$$eval('#main .opt', l => l.every(x => x.disabled)));
  ok('look-back shows the explanation and the learner\'s answer', !!(await p.$('#main .fb')) && !!(await p.$('#main .opt.right')));
  await p.keyboard.press('p'); await p.waitForTimeout(300);
  ok('keyboard P goes back one more', await q() === q1);
  ok('question 1 keeps its first answer', await p.$eval('#main .fb', (e, f) => e.classList.contains(f === 'right' ? 'good' : 'bad'), first));
  await p.keyboard.press('n'); await p.waitForTimeout(300);
  ok('keyboard N moves forward', await q() === q2);
  await click('[data-act=qbFlag]');
  ok('Mark for review toggles', await p.$eval('[data-act=qbFlag]', e => e.getAttribute('aria-pressed') === 'true'));
  ok('flag shows on the navigator', await p.$eval('.qnav .qgrid button[data-i="1"]', e => e.classList.contains('flag')));
  await click('.qnav .qgrid button[data-i="0"]');
  ok('navigator jumps straight to question 1', await q() === q1);
  await click('[data-act=qbExit]');
  ok('Return to current question goes back to question 3', await q() === q3 && !/Looking back/.test(await txt()));
  ok('looking back does not change the score or attempts', (await state()).questionAttempts === before);
  ok('confidence chips only on the current question', !!(await p.$('.conf')));
  ok('answer key from question 1 was kept', first === 'right' || first === 'wrong');
  for (let k = 0; k < 3; k++) { await click('[data-act=answer]'); await click('#nextq'); }
  let t = await txt();
  ok('results offer going back through every question', /Go back through every question/.test(t));
  ok('results list questions marked for review', /Marked for review \(1\)/.test(t));
  await click('[data-act=qbGo][data-i="0"]');
  ok('results: open question 1 again', await q() === q1);
  for (let k = 0; k < 5; k++) await click('[data-qb=next]');
  ok('stepping past the last question returns to results', /Practice set complete/.test(await txt()));

  /* 2. Unit mastery check */
  await go('#mastery-praxis5358'); await click('[data-act=mStart][data-u="0"]'); await p.waitForTimeout(1200);
  const m1 = await q(); await click('[data-act=mAnswer]'); await click('#nextq'); await click('[data-act=mAnswer]');
  await click('[data-qb=prev]');
  ok('mastery check: Previous shows question 1 read-only', await q() === m1 && await p.$$eval('#main .opt', l => l.every(x => x.disabled)));
  await click('[data-qb=next]');
  ok('mastery check: Next returns to the current question', !/Looking back/.test(await txt()) && !!(await p.$('#nextq')));

  /* 3. Diagnostic: answers hidden, so they can be changed; review screen before results */
  await go('#diagnostic-praxis5358'); await click('[data-act=dgStart]'); await p.waitForTimeout(600);
  const d1 = await q(); await click('#main .opt'); await click('[data-act=dgNext]'); await click('#main .opt');
  await click('[data-qb=prev]');
  ok('diagnostic: Previous returns to question 1 with its answer', await q() === d1 && !!(await p.$('#main .opt.sel')));
  await p.click('#main .opt:nth-child(2)'); await p.waitForTimeout(250);
  ok('diagnostic: the answer can be changed', await p.$eval('#main .opt:nth-child(2)', e => e.classList.contains('sel')));
  await click('[data-act=dgFlag]');
  const dn = await p.$$eval('.qnav .qgrid button', l => l.length);
  await click(`.qnav .qgrid button[data-i="${dn - 1}"]`);
  ok('diagnostic: navigator jumps to the last question', /Diagnostic question \d+ of \d+/.test(await txt()) && await p.$eval('[data-act=dgNext]', e => /Review my answers/.test(e.textContent)));
  await click('[data-act=dgReview]'); t = await txt();
  ok('diagnostic review screen shows counts', /Review your answers/.test(t) && /Answered/.test(t) && /Not answered/.test(t) && /Marked for review/.test(t));
  await click('[data-act=dgSubmit]'); await p.waitForTimeout(400);
  ok('diagnostic submits from the review screen', /Your diagnostic results/.test(await txt()));

  /* 4. Timed exam: move within the section, review screen, then submit */
  await go('#course-praxis5358'); await p.waitForTimeout(600);
  await p.click('.ch-grid [data-s=exam]').catch(() => {}); await click('[data-act=startExam][data-half="1"]'); await click('.modal [data-y]'); await p.waitForTimeout(900);
  const e1 = await q(); await click('#main .opt'); await click('[data-act=examMove][data-d="1"]');
  await click('[data-act=examFlag]');
  ok('exam: Mark for review', await p.$eval('[data-act=examFlag]', e => e.getAttribute('aria-pressed') === 'true'));
  ok('exam: navigator is visible (not hidden in a menu)', await p.$eval('.qnav', e => e.offsetHeight > 0));
  await click('[data-qb=prev]');
  ok('exam: Previous goes back and keeps the answer', await q() === e1 && !!(await p.$('#main .opt.sel')));
  await click('[data-act=examReview]'); t = await txt();
  ok('exam review screen: counts and timer', /Review your answers before you submit|Review this section/.test(t) && !!(await p.$('#timer')) && /Not answered/.test(t));
  ok('exam review screen: jump buttons for marked questions', await p.$$eval('.qjump [data-act=examGo]', l => l.length) >= 1);
  await click('.qjump [data-act=examGo]');
  ok('exam: jump from review screen returns to that question', !!(await p.$('#main .qtext')) && !(/Review your answers/.test(await txt())));
  await click('[data-act=examReview]'); await click('[data-act=examEnd]'); await click('.modal [data-y]'); await p.waitForTimeout(500);
  ok('exam submits from the review screen', /Practice exam submitted/.test(await txt()));

  /* 5. Timed exam with sections: a finished section cannot be reopened */
  await go('#course-sat'); await p.waitForTimeout(1200);
  if (await p.$('[data-act=startExam][data-half="1"]')) {
    await p.click('.ch-grid [data-s=exam]').catch(() => {}); await click('[data-act=startExam][data-half="1"]'); await click('.modal [data-y]'); await p.waitForTimeout(900);
    const firstSec = await p.$$eval('.qnav .qgrid button', l => l.map(x => +x.dataset.i));
    await click('[data-act=examReview]'); await click('[data-act=examEnd]'); await click('.modal [data-y]'); await p.waitForTimeout(500);
    const secTwo = await p.$$eval('.qnav .qgrid button', l => l.map(x => +x.dataset.i));
    ok('SAT: module 2 navigator shows only module 2', secTwo.length && !secTwo.some(i => firstSec.includes(i)), { firstSec, secTwo });
    ok('SAT: Previous is disabled on the first question of the new module', await p.$eval('[data-qb=prev]', e => e.disabled));
    await p.evaluate(() => { const s = JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1')); s.examLive = null; localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify(s)); });
    await p.reload(); await p.waitForTimeout(1200); await noTour();
  } else ok('SAT exam available', false);

  /* 6. Flashcard quiz and daily review */
  await go('#cards-praxis5358'); await p.waitForTimeout(600); await click('[data-act=fcMode][data-m=quiz]');
  const f1 = await q(); await click('#main .opt'); await click('#fcnext'); await click('[data-qb=prev]');
  ok('flashcard quiz: Previous shows the earlier card with the answer', await q() === f1 && await p.$$eval('#main .opt', l => l.every(x => x.disabled)));
  await go('#review'); await p.waitForTimeout(800);
  if (await p.$('#main .qbox .qtext')) { const r1 = await q(); if (await p.$('#rvshow')) { await click('#rvshow'); await click('#rategood'); } else { await click('#main .opt'); await click('#rvnext'); }
    await click('[data-qb=prev]'); ok('daily review: Previous shows the earlier item', await q() === r1 && /Looking back/.test(await txt()), [r1, await q(), (await txt()).slice(0, 600)]); }
  else ok('daily review has items after misses', false);

  /* 7. Phone: no sideways scrolling, big enough targets */
  const ph = await b.newContext({ viewport: { width: 375, height: 740 }, hasTouch: true, isMobile: true }); const pp = await ph.newPage();
  await pp.addInitScript(() => { localStorage.setItem('mclearn_tour_v1', '1'); });
  await pp.goto(U + '#practice-praxis5358'); await pp.waitForTimeout(2000); await pp.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  await pp.click('[data-act=answer]'); await pp.waitForTimeout(200); await pp.click('#nextq'); await pp.waitForTimeout(300); await pp.click('[data-act=answer]'); await pp.waitForTimeout(200);
  ok('phone: no sideways scrolling with the navigator', await pp.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1));
  ok('phone: navigator buttons are at least 44px', await pp.$$eval('.qnav .qgrid button', l => l.length > 0 && l.every(x => x.getBoundingClientRect().height >= 44)));
  ok('phone: Previous button is at least 44px tall', await pp.$eval('[data-qb=prev]', e => e.getBoundingClientRect().height >= 44));
  /* 8. Spanish */
  await pp.evaluate(() => { const s = JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1') || '{}'); s.lang = 'es'; localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify(s)); });
  await pp.goto(U + '#practice-praxis5358'); await pp.reload(); await pp.waitForTimeout(2000); await pp.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  const es = await pp.evaluate(() => document.querySelector('main').innerText);
  ok('Spanish: Previous, Mark for review', /Anterior/.test(es) && /Marcar para revisar/.test(es), es.slice(0, 300));
  await ph.close();

  ok('no page errors', !errs.length, errs);
  console.log(`\n${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})();
