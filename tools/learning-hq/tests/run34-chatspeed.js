// Help chat speed: the cloud answer streams into the chat, a cloud tutor that never answers shows "Answer now from my
// course" within seconds and that button answers at once from the course, a dead server falls back by itself, and the
// learner can always ask again. Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const U = 'http://127.0.0.1:8765/index.html', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 400)); } else console.log('ok  ', name); };
  const state = { name: 'Sam', aim: 'academic', tutorCloud: true, tutorMode: 'auto' };
  async function open(mode) {
    const ctx = await b.newContext({ viewport: { width: 1366, height: 900 }, serviceWorkers: 'block' });
    await ctx.addInitScript(s => { try { delete self.LanguageModel; } catch (e) {} if (!sessionStorage.getItem('init')) { sessionStorage.setItem('init', '1'); localStorage.clear(); localStorage.setItem('mclearn_learning_headquarters_v1', JSON.stringify(s)); } }, state);
    await ctx.route('**/api/status', r => r.fulfill({ contentType: 'application/json', body: '{"cloud":true,"tutor":true}' }));
    let calls = 0;
    await ctx.route('**/api/tutor', async r => { calls++;
      if (mode === 'stream') return r.fulfill({ contentType: 'text/event-stream', body: ['Phonics ', 'connects sounds ', 'to letters.'].map(t => 'data: ' + JSON.stringify({ t }) + '\n\n').join('') + 'data: {"done":true}\n\n' });
      if (mode === 'hang') return;   // never answers
      if (mode === 'down') return r.fulfill({ status: 502, contentType: 'application/json', body: '{"error":"The cloud tutor is busy right now."}' });
    });
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(e.message));
    await p.goto(U + '#course-praxis-5205'); await p.waitForTimeout(1500);
    await p.click('#hdfab'); await p.click('#hdpanel [data-r=tutor]'); await p.waitForTimeout(300);
    const sel = await p.$('#hdcourse'); if (sel) { await p.selectOption('#hdcourse', { index: 1 }); await p.waitForTimeout(300); }
    return { p, ctx, calls: () => calls };
  }
  const lastAI = p => p.evaluate(() => { const m = [...document.querySelectorAll('#hdpanel .hdm.ai')].pop(); return m ? m.innerText : ''; });
  const ask = async (p, t) => { await p.fill('#hdq', t); await p.press('#hdq', 'Enter'); };

  // 1. Streamed cloud answer
  let { p, ctx, calls } = await open('stream');
  await ask(p, 'What is phonics?'); await p.waitForTimeout(1500);
  let t = await lastAI(p);
  ok('streamed answer appears in full', /Phonics connects sounds to letters\./.test(t), t);
  ok('labeled as cloud AI', /cloud AI/i.test(t), t);
  ok('no "Thinking" left on screen', !/Thinking/.test(await p.innerText('#hdpanel')));
  await ctx.close();

  // 2. Cloud never answers: "Answer now" appears quickly and answers at once from the course
  ({ p, ctx, calls } = await open('hang'));
  const t0 = Date.now(); await ask(p, 'What is phonemic awareness?'); await p.waitForTimeout(800);
  ok('shows Thinking with a live timer', /Thinking…\s*\d+s/.test(await p.innerText('#hdlive')), await p.innerText('#hdpanel'));
  await p.waitForSelector('#hdlive [data-act=hdStop]', { timeout: 7000 });
  ok('"Answer now" offered within 6 seconds', Date.now() - t0 < 6500, Date.now() - t0);
  await p.click('#hdlive [data-act=hdStop]'); await p.waitForTimeout(500);
  t = await lastAI(p);
  ok('answer arrives at once from the course', /course/i.test(t) && !/Thinking/.test(t), t);
  ok('says why it answered from the course', /You asked for the answer now/.test(t), t);
  await ask(p, 'Give me another example'); await p.waitForTimeout(500);
  ok('can ask again right away (chat not stuck)', /Thinking/.test(await p.innerText('#hdpanel')), await p.innerText('#hdpanel'));
  await p.click('#hdlive [data-act=hdStop]').catch(() => {}); await ctx.close();

  // 3. Server down: one quick retry, then the course answer without waiting
  ({ p, ctx, calls } = await open('down'));
  const t1 = Date.now(); await ask(p, 'What is fluency?');
  await p.waitForFunction(() => !document.getElementById('hdlive'), null, { timeout: 8000 }).catch(() => {});
  t = await lastAI(p);
  ok('server error falls back to the course answer within 5 seconds', Date.now() - t1 < 5000 && /Offline helper|course/i.test(t), { ms: Date.now() - t1, t });
  ok('retried once before falling back', calls() === 2, calls());
  await ctx.close();

  // 4. Cloud never answers and the learner just waits: the course answer arrives on its own (about 30 seconds)
  ({ p, ctx, calls } = await open('hang'));
  const t2 = Date.now(); await ask(p, 'What is vocabulary?');
  await p.waitForFunction(() => !document.getElementById('hdlive'), null, { timeout: 45000 }).catch(() => {});
  t = await lastAI(p);
  ok('a silent cloud tutor gives way to the course answer by itself', Date.now() - t2 < 40000 && /course/i.test(t), { ms: Date.now() - t2, t });
  await ctx.close();

  ok('no page errors', !errs.length, errs);
  console.log(`\n${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})();
