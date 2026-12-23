/* Worked steps show, open, after an adult math question is answered (server on port 8799 from learn/). */
let pw; try { pw = require('playwright'); } catch (_) { pw = require(process.env.PW || '/opt/npm-tools/node_modules/playwright'); }
(async () => { const b = await pw.chromium.launch({executablePath:process.env.CHROME || '/usr/bin/google-chrome', args:['--no-sandbox']}); let bad = 0;
  const c = await b.newContext({viewport:{width:390, height:844}, isMobile:true, hasTouch:true, serviceWorkers:'block'}); await c.addInitScript(() => localStorage.setItem('mclearn_tour_v1', '1'));
  const p = await c.newPage(); p.on('pageerror', e => { bad++; console.log('ERROR', e.message); });
  for (const slug of ['act', 'sat', 'workkeys', 'praxis5752', 'civil-service', 'electrician']) {
    await p.goto('http://127.0.0.1:8799/index.html?extest#practice-' + slug); await p.waitForTimeout(1800);
    const r = await p.evaluate(s => { const c = byId(s.replace('-', '_')); const q = c.questions.filter(q => (q.steps || []).length > 1); return {n:q.length, html:q[0] ? solveHTML(q[0], 0) : '', letters:c.questions.filter(q => /choice [A-E],/.test(q.explanation)).length}; }, slug);
    const ok = r.n > 5 && /<details class="steps-sol" open>/.test(r.html) && !r.letters; if (!ok) bad++;
    console.log(ok ? 'ok  ' : 'FAIL', slug, r.n, 'practice questions with steps'); }
  await p.goto('http://127.0.0.1:8799/index.html?extest#practice-workkeys'); await p.waitForTimeout(1500);
  await b.close(); console.log(bad ? 'FAILED ' + bad : 'PASS worked steps'); process.exit(bad ? 1 : 0); })();
