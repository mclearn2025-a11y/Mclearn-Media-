// Lesson goals, practice hints, unit mastery checks and "Was this lesson clear?" (source/mastery.js).
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = 'http://127.0.0.1:8765/index.html', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 300)); } else console.log('ok  ', name); };
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } }); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(e.message));
  p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
  await ctx.addInitScript(() => { if (!sessionStorage.getItem('seeded')) { localStorage.clear(); localStorage.setItem('mclearn_tour_v1', '1'); sessionStorage.setItem('seeded', '1'); } });
  const noTour = () => p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  const txt = () => p.evaluate(() => document.querySelector('main').innerText);
  const go = async h => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(900); await noTour(); };
  const state = () => p.evaluate(() => JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1') || '{}'));

  // The app runs inside a block, so its functions are not reachable from here. Answers are looked up in the course files.
  const fs = require('fs'), path = require('path'), CDIR = path.join(__dirname, '..', '..', '..', 'learn', 'courses');
  const course = id => JSON.parse(fs.readFileSync(path.join(CDIR, id + '.json'), 'utf8'));
  const index = c => { const m = new Map(); c.units.forEach((u, ui) => u.lessons.forEach(l => (l.quiz || []).forEach(q => m.set(q.q, {q, t:'quiz', u:ui})))); c.questions.forEach(q => { if (!m.has(q.q)) m.set(q.q, {q, t:'bank'}); }); return m; };
  const shownQ = () => p.$eval('h1.qtext', e => e.textContent);
  const clickChoice = async (want, right) => { if (await p.$('form[data-form=spr]')) { await p.fill('form[data-form=spr] input', right ? String(want).replace(/\u2212/g, '-') : '999999'); await p.click('form[data-form=spr] button'); return; } const btns = await p.$$('[data-act=mAnswer], [data-act=answer]'); for (const bt of btns) { const t = await bt.$eval('span:last-child', e => e.textContent); if ((t === want) === right) { await bt.click(); return; } } throw new Error('choice not found: ' + want); };
  await p.goto(U); await p.waitForTimeout(1200); await noTour();

  // 1. Lesson goals
  await go('#lesson-praxis5358-0'); await p.waitForTimeout(800);
  // Virtual Classroom: whole lesson on one page (saved), so every section is visible to these checks
  if (await p.$('.vc-pane[hidden]')) { await p.click('[data-act=vcAll]'); await p.waitForTimeout(400); }
  let t = await txt();
  ok('lesson shows "By the end of this lesson"', /By the end of this lesson, you will be able to:/.test(t));
  ok('goals list the objective, key terms and the apply task', await p.$$eval('.goals li', l => l.length) >= 3);
  ok('goals say how you will know', /How you will know:.*quick-check questions/.test(t));
  ok('first lesson has no mastery recommendation', !(await p.$('.mrec')));

  // 2. Was this clear?
  ok('lesson asks "Was this lesson clear?"', /Was this lesson clear\?/.test(t));
  await p.click('[data-act=clear][data-v=no]'); await p.waitForTimeout(300);
  ok('"No" opens a note box', !!(await p.$('#clnote')));
  await p.fill('#clnote', 'The second example skipped a step.');
  await p.click('[data-act=clearSave]'); await p.waitForTimeout(300);
  let s = await state(); const ck = Object.keys(s.clarity || {})[0];
  ok('clarity answer and note saved on the device', ck && s.clarity[ck].r === 'no' && /skipped/.test(s.clarity[ck].note), s.clarity);
  await p.click('[data-act=clearSend]').catch(() => {}); await p.waitForTimeout(400);
  s = await state();
  ok('sending adds it to the problem reports', (s.reports || []).some(r => r.kind === 'This lesson was unclear' && /skipped/.test(r.note)), s.reports);
  await p.goto(U + '#lesson-praxis5358-0'); await p.waitForTimeout(1500); await noTour(); await p.click('[data-act=clear][data-v=yes]'); await p.waitForTimeout(300);
  ok('"Yes" thanks the learner and hides the note box', /Thanks!/.test(await txt()) && !(await p.$('#clnote')));

  // 3. Mastery: recommendation in a later unit, with a working override
  const G = course('praxis5358'), GI = index(G), u2 = G.units[0].lessons.length;
  await go('#lesson-praxis5358-' + u2); t = await txt();
  ok('unit 2 lesson recommends the unit 1 check first', /Recommended first:.*Unit 1 mastery check/.test(t));
  ok('lesson content is still shown (never locked)', /By the end of this lesson/.test(t) && /Quick check/.test(t));
  await p.click('[data-act=mSkip]'); await p.waitForTimeout(300);
  ok('"Continue anyway" hides the recommendation', !(await p.$('.mrec')));
  await go('#lesson-praxis5358-' + (u2 + 1));
  ok('override lasts for the whole unit', !(await p.$('.mrec')));

  // Course outline shows the check, and a full check run
  await go('#course-praxis5358'); t = await txt();
  ok('course page links to unit mastery checks', !!(await p.$('a[href="#mastery-praxis5358"]')));
  ok('outline shows a unit mastery check', /Unit mastery check:/.test(await p.evaluate(() => document.querySelector('#lessons').textContent)));
  await go('#mastery-praxis5358'); t = await txt();
  ok('mastery page lists every unit', await p.$$eval('[data-act=mStart]', l => l.length) === 7, t.slice(0, 200));
  await p.click('[data-act=mStart][data-u="0"]'); await p.waitForTimeout(600);
  ok('check starts at question 1 of 10', /Question 1 of 10/.test(await txt()));
  ok('no hint button inside a mastery check', !(await p.$('[data-act=hint]')));
  // answer every question correctly
  const seenT = [];
  for (let k = 0; k < 10; k++) {
    const hit = GI.get(await shownQ()); seenT.push(hit ? hit.t : 'unknown'); await clickChoice(hit.q.choices[hit.q.answer], true);
    await p.waitForTimeout(80); await p.click('#nextq'); await p.waitForTimeout(80);
  }
  t = await txt();
  ok('10/10 masters the unit', /Unit mastered/.test(t) && /10\/10/.test(t), t.slice(0, 300));
  s = await state();
  ok('mastery saved with best score', s.mastery && s.mastery['praxis5358:0'] && s.mastery['praxis5358:0'].best === 100, s.mastery);
    ok('a check mixes new practice questions with quick checks', seenT.length === 10 && seenT.filter(x => x === 'bank').length >= 3 && !seenT.includes('unknown'), seenT);
  await go('#lesson-praxis5358-' + u2);
  ok('after mastering unit 1 no recommendation in unit 2', !(await p.$('.mrec')));
  await go('#course-praxis5358');
  ok('outline marks the unit as Mastered', /Mastered/.test(await p.evaluate(() => document.querySelector('#lessons summary').textContent)));
  // a failing run
  await go('#mastery-praxis5358'); await p.click('[data-act=mHome]').catch(() => {}); await p.waitForTimeout(300);
  await p.click('[data-act=mStart][data-u="1"]'); await p.waitForTimeout(500);
  for (let k = 0; k < 10; k++) {
    const hit = GI.get(await shownQ()); await clickChoice(hit.q.choices[hit.q.answer], false);
    await p.waitForTimeout(60); await p.click('#nextq'); await p.waitForTimeout(60);
  }
  t = await txt();
  ok('0/10 is not mastered and points back to lessons', /Not mastered yet/.test(t) && /Review what you missed/.test(t));

  // Original course check uses its own unit's bank topic
  const M = course('music'), MI = index(M); await go('#mastery-music'); await p.waitForTimeout(800);
  await p.click('[data-act=mStart][data-u="0"]'); await p.waitForTimeout(600);
  const mt = [];
  for (let k = 0; k < 10; k++) { const h = MI.get(await shownQ()); mt.push(h ? (h.t === 'quiz' ? 'unit' + h.u : h.q.category) : 'unknown'); await clickChoice(h.q.choices[h.q.answer], true); await p.waitForTimeout(60); await p.click('#nextq'); await p.waitForTimeout(60); }
  ok('original-course unit 1 check only uses unit 1 material', mt.every(x => x === 'unit0' || x === 'Music foundations') && mt.includes('Music foundations'), mt);

  // 4. Hints in untimed practice
  const T = course('sat'), TI = new Map(T.questions.map(q => [q.q, q]));
  await go('#practice-sat'); await p.waitForTimeout(1500);
  let hinted = 0, leaks = 0;
  for (let k = 0; k < 6; k++) {
    if (!(await p.$('[data-act=hint]'))) { const q0 = TI.get(await shownQ()); await clickChoice(q0.choices[q0.answer], true); await p.click('#nextq'); await p.waitForTimeout(150); continue; }
    hinted++; await p.click('[data-act=hint]'); await p.waitForTimeout(120); if (await p.$('[data-act=hint]')) { await p.click('[data-act=hint]'); await p.waitForTimeout(120); }
    const q = TI.get(await shownQ()), items = await p.$$eval('.hintbox li', l => l.map(e => e.textContent));
    if (items.some(t => t.startsWith('Rule out: ' + q.choices[q.answer] + ' ') || t === 'Rule out: ' + q.choices[q.answer])) leaks++;
    ok('hint ' + (k + 1) + ' leaves at least two choices', items.filter(t => t.startsWith('Rule out:')).length <= q.choices.length - 2, items);
    await clickChoice(q.choices[q.answer], true); await p.waitForTimeout(150);
    ok('feedback notes the hints used ' + (k + 1), /with \d hints?\)/.test(await txt()));
    await p.click('#nextq'); await p.waitForTimeout(150);
  }
  ok('practice questions offer hints', hinted >= 5, hinted);
  ok('hints never rule out the right answer', leaks === 0, leaks);
  // Hints never in a timed exam
  const examJs = fs.readFileSync(path.join(__dirname, '..', 'source', 'exam.js'), 'utf8');
  ok('timed exam code has no hint button', !/data-act="hint"/.test(examJs));

  // 5. Spanish original course: goals and clarity prompt in Spanish
  await p.evaluate(() => { const k = 'mclearn_learning_headquarters_v1', s = JSON.parse(localStorage.getItem(k)); s.lang = 'es'; localStorage.setItem(k, JSON.stringify(s)); }); await p.reload(); await p.waitForTimeout(1200); await noTour();
  await go('#lesson-music-0'); await p.waitForTimeout(1200); t = await txt();
  ok('Spanish lesson shows "Al final de esta lección podrás"', /Al final de esta lección podrás:/.test(t), t.slice(0, 400));
  ok('Spanish lesson asks "¿Te quedó clara esta lección?"', /¿Te quedó clara esta lección\?/.test(t));

  ok('no page errors', errs.length === 0, errs);
  console.log(`\n${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})();
