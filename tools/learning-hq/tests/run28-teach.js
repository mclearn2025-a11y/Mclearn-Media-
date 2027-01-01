// Teaching layer (teach.js, src<tag>/teach*.py): Let's talk, jargon helper, second example, Think it through,
// What would you do?, done-when checklist and reflection, Watch it done search, and the narrated video's new slides.
// Serve learn/ on :8765 first: node tools/learning-hq/tests/serve-learn.mjs
const PW = process.env.PW || 'playwright';
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const COURSES = path.join(__dirname, '../../../learn/courses');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const fails = [], fail = m => fails.push(m);
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, serviceWorkers: 'block' });
  await ctx.addInitScript(() => { const ss = { speaking:false, pending:false, paused:false, getVoices:() => [{ name:'Mock', lang:'en-US', voiceURI:'mock', localService:true }], speak(u){ setTimeout(() => u.onend && u.onend(), 10); }, cancel(){}, pause(){}, resume(){}, addEventListener(){} };
    Object.defineProperty(window, 'speechSynthesis', { value:ss, configurable:true }); window.SpeechSynthesisUtterance = function(t){ this.text = t; }; });
  const p = await ctx.newPage();
  p.on('pageerror', e => fail('pageerror: ' + e.message)); p.on('console', m => { if (m.type() === 'error' && !/404|\/api\//.test(m.text())) fail('console: ' + m.text()); });
  // every course with a teaching layer: check one lesson
  const taught = fs.readdirSync(COURSES).filter(f => /^[a-z0-9_]+\.json$/.test(f)).map(f => JSON.parse(fs.readFileSync(path.join(COURSES, f)))).filter(c => c.units && c.units.some(u => u.lessons.some(l => l.teach && l.teach.decide)));
  console.log('courses with a teaching layer:', taught.map(c => c.id).join(', '));
  if (!taught.length) fail('no course has a teaching layer');
  for (const c of taught) {
    const L = c.units.flatMap(u => u.lessons), i = L.findIndex(l => l.teach && l.teach.decide), slug = c.id.replace(/_/g, '-'), d = L[i].teach;
    await p.goto(`http://127.0.0.1:8765/index.html#lesson-${slug}-${i}`); await p.waitForTimeout(900);
    // Virtual Classroom: show the whole lesson on one page (saved), so every teaching section is on screen
    if (await p.$('[data-act=vcAll]') && await p.$('.vc-pane[hidden]')) { await p.click('[data-act=vcAll]'); await p.waitForTimeout(400); }
    const r = await p.evaluate(() => ({ talk: !!document.querySelector('.teach-talk'), ex2: !!document.querySelector('.teach-ex2'), think: document.querySelectorAll('#think textarea').length,
      decide: document.querySelectorAll('.teach-decide .opt').length, done: document.querySelectorAll('.teach-done input[type=checkbox]').length, reflect: !!document.getElementById('trf'),
      watch: (document.querySelector('.teach-watch a') || {}).href || '', tips: document.querySelectorAll('.teachme .term-tip').length }));
    if (!r.talk || !r.ex2 || r.think < 2 || r.decide < 3 || r.done < 2 || !r.reflect) fail(`${c.id} lesson ${i}: missing teaching sections ${JSON.stringify(r)}`);
    if (!/youtube\.com\/results\?search_query=/.test(r.watch)) fail(`${c.id}: Watch it done is not a search link`);
    // pick the best answer and check the feedback
    await p.click(`.teach-decide .opt:nth-child(${d.decide.answer + 1})`); await p.waitForTimeout(200);
    if (!(await p.$('.teach-decide .fb.good'))) fail(`${c.id}: picking the best answer did not show "Good call"`);
  }
  // jargon helper, saved answers and checklist on Entrepreneurship lesson 1
  await p.goto('http://127.0.0.1:8765/index.html#lesson-entrepreneurship-0'); await p.waitForTimeout(900);
  const tip = await p.$('.teachme .term-btn'); if (!tip) fail('no jargon helper in Teach me');
  else { await tip.click(); const shown = await p.evaluate(() => !document.querySelector('.teachme .term-def').hidden && document.querySelector('.teachme .term-btn').getAttribute('aria-expanded') === 'true'); if (!shown) fail('jargon helper did not open'); }
  await p.fill('#th0', 'My answer about skills'); await p.check('#td0'); await p.fill('#trf', 'My reflection'); await p.waitForTimeout(700);
  await p.reload(); await p.waitForTimeout(1000);
  const kept = await p.evaluate(() => ({ a: document.getElementById('th0').value, c: document.getElementById('td0').checked, r: document.getElementById('trf').value }));
  if (kept.a !== 'My answer about skills' || !kept.c || kept.r !== 'My reflection') fail('think answer, checklist or reflection did not save: ' + JSON.stringify(kept));
  // narrated video includes the talk, the second example, the thinking pause and the apply slide
  await p.click('[data-act="svOpen"]'); await p.waitForTimeout(400);
  await p.click('[data-act="svToggle"]').catch(() => {});
  const kinds = [];
  for (let k = 0; k < 40; k++) { kinds.push(await p.evaluate(() => { const e = document.querySelector('#svStage .sv-kicker'); return e ? e.textContent : ''; })); await p.click('[data-act="svNext"]').catch(() => {}); await p.waitForTimeout(60); }
  for (const k of ["Let's talk", 'Another real-life example', 'Think about it: pause the video', 'Your turn: apply it']) if (!kinds.includes(k)) fail('slide video missing: ' + k);
  // phone: no sideways scroll
  const q = await (await b.newContext({ viewport: { width: 375, height: 800 }, serviceWorkers: 'block' })).newPage();
  await q.goto('http://127.0.0.1:8765/index.html#lesson-entrepreneurship-6'); await q.waitForTimeout(1000);
  const over = await q.evaluate(() => [...document.querySelectorAll('.teach-talk, #think, .teach-apply')].some(e => e.scrollWidth > e.clientWidth + 2));
  if (over) fail('teaching sections overflow on a phone');
  await b.close();
  if (fails.length) { console.log('FAIL\n' + fails.join('\n')); process.exit(1); }
  console.log('PASS teaching layer');
})();
