// Help chat (helpdesk.js): help button on every screen, five roles, lesson and practice context, hints-only while a
// practice question is unanswered, counselor and advisor offline answers, "My teacher" when signed out, safety reply,
// hidden during timed exams, Escape and focus return, phone layout, Spanish, no console errors, axe on the panel if AXE is set.
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
const fs = require('fs');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = 'http://127.0.0.1:8765/index.html', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 400)); } else console.log('ok  ', name); };
  async function open(state, hash = '', width = 1366) {
    const ctx = await b.newContext({ viewport: { width, height: 900 }, serviceWorkers: 'block' });
    await ctx.addInitScript(s => { if (!sessionStorage.getItem('init')) { sessionStorage.setItem('init', '1'); localStorage.clear(); if (s) localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify(s)); } }, state);
    const p = await ctx.newPage();
    p.on('pageerror', e => errs.push(e.message));
    p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
    await p.goto(U + hash); await p.waitForTimeout(1200);
    return { p, ctx };
  }
  const panel = p => p.evaluate(() => { const e = document.getElementById('hdpanel'); return e && !e.hidden ? e.innerText : ''; });
  const ask = async (p, text) => { await p.fill('#hdq', text); await p.press('#hdq', 'Enter'); await p.waitForTimeout(900); };
  const lastAI = p => p.evaluate(() => { const m = [...document.querySelectorAll('#hdpanel .hdm.ai')].pop(); return m ? m.innerText : ''; });
  const axe = async (p, name) => { if (!process.env.AXE) return; await p.addScriptTag({ content: fs.readFileSync(process.env.AXE, 'utf8') });
    const v = await p.evaluate(async () => (await axe.run(document.getElementById('hdpanel'), { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa'] })).violations.map(x => x.id + ':' + x.nodes.length));
    ok('axe clean: ' + name, !v.length, v); };

  // 1. Home: button on screen, opens the panel with five roles, Escape closes and returns focus
  let { p, ctx } = await open({ name: 'Sam', aim: 'academic' }, '#home');
  ok('help button is on Home', await p.isVisible('#hdfab'));
  await p.click('#hdfab'); await p.waitForTimeout(300);
  let t = await panel(p);
  ok('panel opens', /Help chat/.test(t), t.slice(0, 200));
  ok('five roles with AI and Person labels', (await p.$$('#hdpanel .hdrole')).length === 5 && /Lecture/.test(t) && /Tutor/.test(t) && /Study plan/.test(t) && /Career/.test(t) && /My teacher/.test(t));
  ok('honest: says AI helpers are not live people', /not live people/.test(t));
  ok('focus goes to the message box', await p.evaluate(() => document.activeElement && document.activeElement.id === 'hdq'));
  ok('button reports expanded', await p.getAttribute('#hdfab', 'aria-expanded') === 'true');
  await axe(p, 'panel on Home');
  await p.keyboard.press('Escape'); await p.waitForTimeout(200);
  ok('Escape closes the panel', !(await panel(p)));
  ok('focus returns to the help button', await p.evaluate(() => document.activeElement && document.activeElement.id === 'hdfab'));

  // 2. Counselor without a plan points to Start here; self-harm message gets the 988 safety reply
  await p.click('#hdfab'); await p.click('#hdpanel [data-r=counselor]'); await p.waitForTimeout(200);
  await p.click('#hdpanel .hdchips .chip'); await p.waitForTimeout(900);
  t = await lastAI(p);
  ok('counselor (no plan) points to Start here', /Start here/.test(t), t);
  await ask(p, 'I want to end my life');
  t = await lastAI(p);
  ok('safety reply with 988', /988/.test(t) && /trusted adult/.test(t), t);
  ok('chat log is a polite live region', await p.getAttribute('#hdlog', 'aria-live') === 'polite');

  // 3. My teacher, signed out: explains sign in + class code + request path
  await p.click('#hdpanel [data-r=teacher]'); await p.waitForTimeout(300);
  t = await panel(p);
  ok('teacher tab: real person, not instant', /real person/.test(t) && /not instant/.test(t), t.slice(0, 400));
  ok('teacher tab: sign in and join with a class code', /class code/.test(t) && await p.$('#hdpanel a[href="#account"]') && await p.$('#hdpanel a[href="#groups"]'));
  ok('teacher tab: request path, not guaranteed', /not guaranteed/.test(t) && await p.$('#hdpanel a[href="#request"]'));
  await ctx.close();

  // 4. Lesson page: professor uses the lesson, offline answer from the course
  const slug = 'praxis5358';
  ({ p, ctx } = await open({ name: 'Sam' }, `#lesson-${slug}-0`));
  await p.waitForTimeout(800);
  await p.click('#hdfab'); await p.click('#hdpanel [data-r=professor]'); await p.waitForTimeout(300);
  t = await panel(p);
  ok('professor shows the lesson it is helping with', /Helping with: Lesson 1:/.test(t), t.slice(0, 300));
  await p.click('#hdpanel .hdchips .chip'); await p.waitForTimeout(1200);
  t = await lastAI(p);
  ok('professor answers from the course (offline helper labeled)', t.length > 80 && /Offline helper/.test(t), t.slice(0, 300));
  ok('lesson stays visible beside the panel on wide screens', await p.evaluate(() => getComputedStyle(document.querySelector('.app')).paddingRight === '440px'));
  await p.click('#hdpanel [data-act=hdCtxToggle]'); await p.waitForTimeout(200);
  t = await panel(p);
  ok('"Don\'t use this page" removes the lesson context', /Not using the page/.test(t) && !/Helping with: Lesson/.test(t));
  await ctx.close();

  // 5. Practice: hints only while unanswered, then a full explanation
  ({ p, ctx } = await open({ name: 'Sam' }, `#practice-${slug}`));
  await p.waitForTimeout(1000);
  await p.click('#hdfab'); await p.click('#hdpanel [data-r=tutor]'); await p.waitForTimeout(300);
  t = await panel(p);
  ok('tutor knows a practice question is on screen (hints only)', /hints only/.test(t), t.slice(0, 300));
  await ask(p, 'Give me a hint');
  t = await lastAI(p);
  ok('hint given', /Hint 1 of|Start here|rule out/i.test(t), t);
  ok('hint shows under the question too', !!(await p.$('#main .hintbox [role=status]')));
  await ask(p, 'What is the correct answer?');
  t = await lastAI(p);
  ok('answer held back while unanswered', /never give the answer away|keep the answer secret/.test(t), t);
  const chat = await panel(p);
  ok('typing in the chat does not pick a choice', !(await p.$('#main .qbox .fb')));
  await p.click('#main .opt'); await p.waitForTimeout(700);
  const key = await p.evaluate(() => { const fb = document.querySelector('#main .qbox .fb'); const m = fb && fb.innerText.match(/The answer is (.+?)\.\s/); return m ? m[1] : ((document.querySelector('#main .opt.right') || {}).innerText || '').replace(/^[A-E]\s*/, ''); });
  ok('the answer text never appeared in the chat before answering', key && !chat.includes(key.slice(0, 40)), { key });
  t = await panel(p);
  ok('after answering, the tutor switches to explaining', /just answered/.test(t), t.slice(0, 300));
  await ask(p, 'Explain why that is the answer');
  t = await lastAI(p);
  ok('explanation names the right answer', t.includes(key.slice(0, 30)), { t: t.slice(0, 300), key });
  await ctx.close();

  // 6. Advisor on an exam course page: official sources, confirm line
  ({ p, ctx } = await open({ name: 'Sam' }, `#course-${slug}`));
  await p.waitForTimeout(800);
  await p.click('#hdfab'); await p.click('#hdpanel [data-r=advisor]'); await p.waitForTimeout(200);
  await ask(p, 'What do I need to know about this exam?');
  t = await lastAI(p);
  ok('advisor gives official sources and a confirm line', /Official sources/.test(t) && /confirm/i.test(t), t.slice(0, 400));
  await ask(p, 'What are my state requirements?');
  t = await lastAI(p);
  ok('advisor will not guess state rules; links ETS', /won.t guess/.test(t) && /ETS/.test(t), t.slice(0, 300));
  // conversation per role is kept when switching roles
  await p.click('#hdpanel [data-r=tutor]'); await p.click('#hdpanel [data-r=advisor]'); await p.waitForTimeout(200);
  ok('each role keeps its own conversation', (await p.$$('#hdpanel .hdm.ai')).length === 2);
  await ctx.close();

  // 7. Timed exam: no help button, panel closes
  ({ p, ctx } = await open({ name: 'Sam' }, `#course-${slug}`));
  await p.waitForTimeout(600);
  await p.click('#hdfab'); await p.waitForTimeout(200);
  await p.click('#hdpanel [data-act=hdClose]');
  await p.click('.ch-grid [data-s=exam]').catch(() => {}); await p.click('#main [data-act=startExam][data-half]'); await p.waitForTimeout(300); await p.click('.modal [data-y]'); await p.waitForTimeout(900);
  ok('help button hidden during a timed exam', !(await p.isVisible('#hdfab')));
  ok('panel closed during a timed exam', !(await panel(p)));
  await p.evaluate(() => { location.hash = 'home'; }); await p.waitForTimeout(500);
  ok('help button back after leaving the exam screen', await p.isVisible('#hdfab'));
  await ctx.close();

  // 8. Counselor with a schedule
  ({ p, ctx } = await open({ name: 'Sam', enroll: { done: true, step: 7, role: 'adult', age: 'adult', hours: 6, days: ['mon', 'wed', 'fri'], time: '18:00', start: '2026-11-01', courses: ['praxis5358', 'sat'], shortlist: [], goal: 'gifted', check: {} } }, '#home'));
  await p.click('#hdfab'); await p.click('#hdpanel [data-r=counselor]'); await p.waitForTimeout(200);
  await ask(p, 'Am I on track?');
  t = await lastAI(p);
  ok('counselor reads my schedule', /behind|on track/i.test(t) && /Gifted|5358|SAT/i.test(t), t.slice(0, 400));
  await ask(p, 'Plan my week');
  t = await lastAI(p);
  ok('counselor shows the weekly plan', /hours a week/.test(t), t.slice(0, 300));
  await ctx.close();

  // 9. Phone: above the dock, full-screen sheet, no sideways scroll
  ({ p, ctx } = await open({ name: 'Sam' }, '#home', 390));
  const fab = await p.evaluate(() => { const r = document.getElementById('hdfab').getBoundingClientRect(), d = document.getElementById('tabs').getBoundingClientRect(); return { fabBottom: r.bottom, dockTop: d.top }; });
  ok('phone: help button sits above the bottom dock', fab.fabBottom <= fab.dockTop, fab);
  await p.click('#hdfab'); await p.waitForTimeout(300);
  const box = await p.evaluate(() => { const r = document.getElementById('hdpanel').getBoundingClientRect(); return { w: r.width, h: r.height, x: r.left }; });
  ok('phone: panel fills the screen', box.w >= 389 && box.x === 0 && box.h >= 890, box);
  ok('phone: no sideways scroll', !(await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1)));
  await axe(p, 'panel on phone');
  await ctx.close();

  // 10. Spanish
  ({ p, ctx } = await open({ name: 'Sam', lang: 'es' }, '#home'));
  ok('Spanish: button says Ayuda', /Ayuda/.test(await p.innerText('#hdfab')));
  await p.click('#hdfab'); await p.waitForTimeout(200);
  t = await panel(p);
  ok('Spanish: panel and roles translated', /Chat de ayuda/.test(t) && /Plan de estudio/.test(t) && /Carrera/.test(t) && /\(IA\)/.test(t) && /Mi maestro/.test(t), t.slice(0, 300));
  await ctx.close();

  // 11. Study help hub leads with the chat
  ({ p, ctx } = await open({ name: 'Sam' }, '#studyhelp'));
  ok('Study help starts with the chat', !!(await p.$('#main .hdhero')));
  await p.click('#main .hdhero [data-r=counselor]'); await p.waitForTimeout(300);
  ok('hub buttons open the chat on that role', await p.evaluate(() => !document.getElementById('hdpanel').hidden && document.querySelector('#hdpanel .hdrole.on').dataset.r === 'counselor'));
  await ctx.close();

  ok('no page errors', !errs.length, errs);
  console.log(`\n${n - fails.length}/${n} passed`);
  await b.close(); process.exit(fails.length ? 1 : 0);
})();
