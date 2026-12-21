// "Explain it simply" under every answer (source/explain.js): plain words, explain another way, type a question,
// feedback saved, AI tutor hand-off, K-12 kid mode (no AI, no email), every course's questions render cleanly.
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require(process.env.PW || '/opt/node-tools/node_modules/playwright-core');
const fs = require('fs'), path = require('path');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = 'http://127.0.0.1:8765/index.html?extest', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 400)); } else console.log('ok  ', name); };
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } }); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(e.message));
  p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
  await ctx.addInitScript(() => { if (!sessionStorage.getItem('seeded')) { localStorage.clear(); localStorage.setItem('mclearn_tour_v1', '1'); sessionStorage.setItem('seeded', '1'); } });
  const noTour = () => p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  const go = async h => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(900); await noTour(); };
  const click = async sel => { await p.click(sel); await p.waitForTimeout(250); };
  const txt = () => p.evaluate(() => document.querySelector('#main').innerText);
  await p.goto(U); await p.waitForTimeout(1200); await noTour();
  if (/welcome/.test(p.url())) { await p.goto(U + '#home'); await p.waitForTimeout(1000); await noTour(); }

  /* 1. Practice set: answer wrong on purpose, then open each level. */
  await go('#course-praxis5358'); await p.waitForTimeout(800);
  await p.evaluate(() => { const b = document.createElement('button'); b.dataset.act = 'startSet'; b.dataset.k = 'praxis5358'; b.dataset.n = '5'; b.id = 'tst'; document.querySelector('#main').appendChild(b); });
  await click('#tst'); await p.waitForTimeout(1000); await noTour();
  ok('no Explain button before answering', await p.locator('.exbtn').count() === 0);
  await click('[data-act=answer]:nth-child(1)');
  const fbTxt = await p.$eval('.fb', e => e.innerText);
  ok('standard explanation still shown', /Correct\.|Not quite\./.test(fbTxt) && (await p.$eval('.fb p', e => e.textContent.length)) > 10);
  ok('Explain it simply button under the answer', await p.locator('.fb .exbtn').count() === 1);
  await click('.fb .exbtn');
  let t = await p.$eval('.exbox', e => e.innerText);
  ok('level 1: what it asks, the answer, why in plain words', /What the question is asking/.test(t) && /The answer/.test(t) && /Why, in plain words/.test(t), t.slice(0, 300));
  const wasWrong = /Not quite/.test(fbTxt);
  ok('level 1 explains the learner\'s wrong pick when wrong', !wasWrong || /Why your answer doesn.t fit/.test(t), t.slice(0, 500));
  ok('Did this help? with Yes and Not yet', /Did this help\?/.test(t) && await p.locator('[data-act=exYes]').count() === 1 && await p.locator('[data-act=exMore]').count() === 1);
  ok('focus moves to the explanation', await p.evaluate(() => document.activeElement && document.activeElement.closest('.exbox') !== null));
  await click('[data-act=exMore]');
  t = await p.$eval('.exbox', e => e.innerText);
  ok('level 2: each choice with right/wrong and letters', /Another way/.test(t) && await p.locator('.exchoices li').count() >= 3 && /\bA\. /.test(t) && await p.locator('.exchoices .exok').count() === 1, t.slice(0, 400));
  ok('level 2 marks your answer', /\(your answer\)/.test(t));
  await click('[data-act=exMore]');
  ok('level 3: a box to type a question', await p.locator('.ex3 textarea').count() === 1 && await p.evaluate(() => document.activeElement && document.activeElement.tagName === 'TEXTAREA'));
  ok('AI tutor and feedback buttons', await p.locator('[data-act=exTutor]').count() === 1 && await p.locator('[data-act=exSave]').count() === 1);
  await p.fill('.ex3 textarea', 'Why is B wrong?'); await click('.exask button.btn:not([type=button])');
  t = await p.$eval('.exreply', e => e.innerText);
  ok('typed question answered right away from the course', /From this course|Why not|right answer/.test(t), t);
  await p.fill('.ex3 textarea', 'I think the wording of this question is confusing.'); await click('[data-act=exSave]');
  const st = await p.evaluate(() => S.reports || []);
  ok('feedback saved as a report', st.length && st[0].kind === 'Explanation feedback' && /confusing/.test(st[0].note) && /Right answer:/.test(st[0].where), st[0]);
  ok('email option offered after saving', await p.locator('.exreply [data-act=rptMail]').count() === 1);
  ok('panel survives a redraw', await p.evaluate(() => { redraw(); return true; }) && await p.locator('.exbox').count() === 1);
  await click('[data-act=exClose]');
  ok('Hide closes back to the button', await p.locator('.exbox').count() === 0 && await p.locator('.fb .exbtn').count() === 1);
  await click('.fb .exbtn');
  ok('reopens where you left off', await p.locator('.ex3').count() === 1);
  await click('[data-act=exYes]').catch(() => {});

  /* 2. Look back at an earlier question (read-only review) and the results page. */
  await click('#nextq'); await click('[data-act=answer]'); await click('[data-qb=prev]');
  ok('look-back question has the button', await p.locator('.fb .exbtn, .fb .exbox').count() === 1);
  /* 3. AI tutor hand-off opens the help chat with the question. */
  if (await p.locator('.fb .exbtn').count()) await click('.fb .exbtn'); if (!await p.locator('.ex3 textarea').count()) await click('[data-act=exType]');
  await p.fill('.ex3 textarea', 'Can you say it more simply?');
  await click('[data-act=exTutor]'); await p.waitForTimeout(600);
  ok('AI tutor opens with the question and answer sent', await p.evaluate(() => { const pn = document.getElementById('hdpanel'); return !!pn && !pn.hidden && /Please explain this answer/.test(pn.innerText); }));
  await p.evaluate(() => { const pn = document.getElementById('hdpanel'); if (pn) pn.hidden = true; document.body.classList.remove('hd-open'); });

  /* 4. Lesson quick check. */
  await go('#lesson-praxis5358-0'); await p.waitForTimeout(600);
  await p.$eval('[data-act=lessonAnswer]', e => e.click()); await p.waitForTimeout(300);
  ok('lesson quick check has the button', await p.locator('#qc .exbtn').count() >= 1);

  /* 5. Unit mastery check. */
  await go('#mastery-praxis5358'); await p.click('[data-act=mStart][data-u="0"]'); await p.waitForTimeout(600); await noTour();
  await click('[data-act=mAnswer]');
  ok('mastery check has the button', await p.locator('.fb .exbtn').count() === 1);

  /* 6. Gifted course and a math question with steps. */
  const sweep = await p.evaluate(async (ids) => {
    const bad = []; let qs = 0, steps = 0;
    for (const id of ids) {
      const d = await fetch(`courses/${id}.json`).then(r => r.json()).catch(() => null); if (!d || !Array.isArray(d.questions)) continue;
      d.questions.forEach((q, i) => { if (!q || !Array.isArray(q.choices) || q.answer == null) return; qs++; if (q.steps) steps++;
        const z = {id:'t', q, picked:(q.answer + 1) % q.choices.length, opt:{}};
        let h = ''; try { h = exLevel1(z) + exLevel2(z) + exReply(z, 'why not ' + 'ABCDE'[(q.answer + 1) % q.choices.length]); } catch (e) { bad.push([id, i, 'throw ' + e.message]); return; }
        if (/>undefined|undefined<|“undefined|undefined”|NaN|\[object/.test(h)) bad.push([id, i, h.slice(0, 200)]);
        if (!/The answer/.test(h)) bad.push([id, i, 'no answer']);
      });
    }
    return {bad:bad.slice(0, 10), nbad:bad.length, qs, steps};
  }, fs.readdirSync(path.join(__dirname, '../../../learn/courses')).filter(f => f.endsWith('.json') && !f.includes('.es.')).map(f => f.replace('.json', '')));
  ok(`every course question renders all levels (${sweep.qs} questions)`, sweep.nbad === 0 && sweep.qs > 5000, sweep);
  ok('worked steps shown simply for math questions', sweep.steps > 50, sweep.steps);
  const plain = await p.evaluate(() => exPlain('In order to demonstrate mastery, students utilize approximately three strategies; therefore teachers facilitate practice.'));
  ok('plain words replace hard words', plain === 'To show mastery, students use about three strategies; so teachers help practice.', plain);

  /* 7. Gifted course practice. */
  await go('#course-nbpts-gifted'); await p.waitForTimeout(900);
  await p.evaluate(() => { const b = document.createElement('button'); b.dataset.act = 'startSet'; b.dataset.k = 'nbpts-gifted'; b.dataset.n = '5'; b.id = 'tst2'; document.querySelector('#main').appendChild(b); });
  await click('#tst2'); await p.waitForTimeout(900); await noTour(); await click('[data-act=answer]');
  await click('.fb .exbtn');
  ok('gifted course practice explains simply', /What the question is asking/.test(await p.$eval('.exbox', e => e.innerText)));

  /* 8. K-12: kid mode, no AI, no email. */
  await go('#k12/3-math'); await p.waitForTimeout(500);
  const sk = await p.$eval('#main a[href^="#k12/3-math/"]', a => a.getAttribute('href')).catch(() => null);
  if (sk) { await go(sk); await p.click('[data-act=k12Start]').catch(() => {}); await p.waitForTimeout(500); }
  const picked = await p.locator('[data-act=k12Pick]').count();
  if (picked) await click('[data-act=k12Pick]'); else { await p.fill('#k12In', '1').catch(() => {}); await p.press('#k12In', 'Enter').catch(() => {}); await p.waitForTimeout(300); }
  ok('K-12 answer has the button', await p.locator('.fb .exbtn').count() === 1, sk);
  await click('.fb .exbtn'); await click('[data-act=exMore]'); await click('[data-act=exMore]');
  t = await p.$eval('.exbox', e => e.innerText).catch(() => '');
  ok('K-12 kid mode: rule to remember, no AI tutor, note for a grown-up', /Remember this/.test(t) && await p.locator('[data-act=exTutor]').count() === 0 && /grown-up/.test(t), t.slice(0, 500));

  /* 9. Phone layout and Spanish. */
  await p.setViewportSize({ width: 390, height: 800 }); await p.waitForTimeout(300);
  ok('phone: panel fits the screen', await p.evaluate(() => { const e = document.querySelector('.exbox'); return !e || e.scrollWidth <= e.clientWidth + 2; }));
  ok('no page errors', errs.length === 0, errs);
  console.log(`\n${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})();
