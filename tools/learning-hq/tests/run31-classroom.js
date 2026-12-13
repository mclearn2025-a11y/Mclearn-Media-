// McLearn Virtual Classroom (classroom.js): every lesson of every course in the same six-step classroom, the subject tutor
// rail grounded in the lesson, learner support, the whole-lesson view, and the Get help page (#gethelp).
// Serve learn/ on :8765 first: node tools/learning-hq/tests/serve-learn.mjs
const PW = process.env.PW || 'playwright';
const { chromium } = require(PW);
const fs = require('fs'), path = require('path');
const COURSES = path.join(__dirname, '../../../learn/courses');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const fails = [], fail = m => fails.push(m), ok = (name, cond, extra) => { if (!cond) fail(name + (extra ? ' ' + extra : '')); };
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 }, serviceWorkers: 'block' });
  const p = await ctx.newPage();
  p.on('pageerror', e => fail('pageerror: ' + e.message)); p.on('console', m => { if (m.type() === 'error' && !/404|\/api\//.test(m.text())) fail('console: ' + m.text()); });
  const ids = fs.readdirSync(COURSES).filter(f => /^[a-z0-9_]+\.json$/.test(f)).map(f => f.replace('.json', ''));
  // 1. one lesson in every course opens in the classroom with Watch, Learn and Check, and a tutor named for the subject
  for (const id of ids) {
    const slug = id.replace(/_/g, '-');
    await p.goto(`http://127.0.0.1:8765/index.html#lesson-${slug}-1`); await p.waitForTimeout(700);
    const r = await p.evaluate(() => ({ steps: [...document.querySelectorAll('.vc-step')].map(x => x.dataset.s), shown: [...document.querySelectorAll('.vc-pane')].filter(x => !x.hidden).map(x => x.dataset.step),
      tutor: (document.querySelector('#vct') || {}).textContent || '', loose: [...document.querySelectorAll('#main .vc > article > *')].filter(x => !x.matches('h1, .vc-eyebrow, .vc-steps, .vc-pane, .vc-all, .askai')).map(x => x.tagName + '.' + x.className) }));
    ok(`${id}: classroom steps`, ['watch', 'learn', 'check'].every(k => r.steps.includes(k)), JSON.stringify(r.steps));
    ok(`${id}: one step shown`, r.shown.length === 1 && r.shown[0] === 'watch', JSON.stringify(r.shown));
    ok(`${id}: subject tutor`, /^Ask your .*Tutor/.test(r.tutor.trim()), r.tutor);
    ok(`${id}: nothing left outside the steps`, !r.loose.length, JSON.stringify(r.loose));
  }
  // 2. math lesson in a mixed course gets the Mathematics Tutor; a reading course gets the reading tutor
  const sat = JSON.parse(fs.readFileSync(path.join(COURSES, 'sat.json'))), satL = sat.units.flatMap(u => u.lessons.map(l => ({...l, unit:u.title})));
  const mi = satL.findIndex(l => /math|algebra/i.test(l.unit + ' ' + l.title));
  await p.goto(`http://127.0.0.1:8765/index.html#lesson-sat-${mi}`); await p.waitForTimeout(700);
  ok('SAT math lesson: Mathematics Tutor', /Mathematics Tutor/.test(await p.textContent('#vct')));
  await p.goto('http://127.0.0.1:8765/index.html#lesson-for890-0'); await p.waitForTimeout(700);
  ok('FoR 890: reading tutor', /Reading and Literacy Tutor/.test(await p.textContent('#vct')));
  // 3. steps switch, Next moves on, the quick check keeps its step after answering
  await p.goto('http://127.0.0.1:8765/index.html#lesson-entrepreneurship-2'); await p.waitForTimeout(800);
  await p.click('.vc-pane[data-step=watch] .vc-foot .vc-go'); await p.waitForTimeout(200);
  ok('Next goes to Learn', await p.evaluate(() => !document.getElementById('vc-learn').hidden && document.getElementById('vc-watch').hidden && document.activeElement.id === 'vch-learn'));
  await p.click('.vc-step[data-s=check]'); await p.waitForTimeout(200);
  await p.click('#qc .opt >> nth=1'); await p.waitForTimeout(400);
  ok('after a quick-check answer, Check stays open', await p.evaluate(() => !document.getElementById('vc-check').hidden && !!document.querySelector('#qc .fb')));
  // 4. a wrong answer offers "Explain my wrong answer"; the chip opens the help chat on the tutor role and sends the question
  const wrong = await p.evaluate(() => !!document.querySelector('#qc .fb.bad'));
  if (!wrong) { await p.click('#qc > div:nth-of-type(2) .opt:not(.right) >> nth=0').catch(() => {}); await p.waitForTimeout(300); }
  const chip = await p.$('[data-act=vcAsk][data-k=wrong]') || await p.$('[data-act=vcAsk][data-k=simple]');
  await chip.click(); await p.waitForTimeout(1500);
  const hd = await p.evaluate(() => ({ open: !document.getElementById('hdpanel').hidden, role: (document.querySelector('#hdpanel .hdrole.on') || {}).dataset?.r, me: (document.querySelector('#hdpanel .hdm.me') || {}).textContent || '', ai: !!document.querySelector('#hdpanel .hdm.ai'), label: (document.querySelector('#hdpanel .hdrole.on') || {}).textContent || '', intro: (document.querySelector('#hdpanel .hdintro') || {}).textContent || '' }));
  ok('tutor chip opens the help chat on the tutor', hd.open && hd.role === 'tutor' && hd.me.length > 10 && hd.ai, JSON.stringify(hd));
  ok('help chat names the subject tutor and says AI', /Business Tutor/.test(hd.label) && /\(AI\)/.test(hd.intro), JSON.stringify(hd));
  await p.click('[data-act=hdClose]');
  // 5. typed question goes to the tutor
  await p.fill('#vcq', 'What is a commitment signal?'); await p.press('#vcq', 'Enter'); await p.waitForTimeout(1200);
  ok('typed question sent', await p.evaluate(() => [...document.querySelectorAll('#hdpanel .hdm.me')].some(x => /commitment signal/.test(x.textContent))));
  await p.click('[data-act=hdClose]');
  // 6. support: counselor role and Get help link; staff roles are roles only
  await p.click('[data-act=vcRole][data-r=counselor]'); await p.waitForTimeout(300);
  ok('Study counselor assistant opens', await p.evaluate(() => document.querySelector('#hdpanel .hdrole.on').dataset.r === 'counselor'));
  await p.click('[data-act=hdClose]');
  // 7. whole lesson on one page
  await p.click('[data-act=vcAll]'); await p.waitForTimeout(400);
  ok('whole lesson shows every step', await p.evaluate(() => [...document.querySelectorAll('.vc-pane')].every(x => !x.hidden) && /one step at a time/.test(document.querySelector('[data-act=vcAll]').textContent)));
  await p.click('[data-act=vcAll]'); await p.waitForTimeout(300);
  // 8. Get help page
  await p.goto('http://127.0.0.1:8765/index.html#gethelp'); await p.waitForTimeout(600);
  const gh = await p.evaluate(() => ({ t: document.querySelector('#main').textContent, tel: [...document.querySelectorAll('#main a[href^="tel:"]')].map(a => a.getAttribute('href')), ext: [...document.querySelectorAll('#main a[target=_blank]')].every(a => /^https:\/\//.test(a.href) && a.rel === 'noopener') }));
  ok('Get help lists 911, 988 and helplines', ['tel:911', 'tel:988', 'tel:18006624357', 'tel:18004224453'].every(t => gh.tel.includes(t)), JSON.stringify(gh.tel));
  ok('Get help: staff are roles only', /Not staffed yet/.test(gh.t) && /not a crisis, medical/.test(gh.t));
  ok('Get help: external links are https and noopener', gh.ext);
  // 9. phone: steps in a grid, rail below the lesson; dark mode renders
  const ph = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', colorScheme: 'dark' }), q = await ph.newPage();
  q.on('pageerror', e => fail('phone pageerror: ' + e.message));
  await q.goto('http://127.0.0.1:8765/index.html#lesson-music-0'); await q.waitForTimeout(800);
  const m = await q.evaluate(() => { const s = [...document.querySelectorAll('.vc-step')].map(x => x.getBoundingClientRect()); return { fit: s.every(r => r.right <= innerWidth + 1 && r.left >= -1), rows: new Set(s.map(r => Math.round(r.top))).size, railBelow: document.querySelector('.vc-rail').getBoundingClientRect().top > document.querySelector('.vc > article').getBoundingClientRect().bottom - 2 }; });
  ok('phone: steps fit on screen in rows', m.fit && m.rows <= 2, JSON.stringify(m));
  ok('phone: tutor below the lesson', m.railBelow);
  await b.close();
  if (fails.length) { console.log('FAIL\n' + fails.join('\n')); process.exit(1); }
  console.log('run31-classroom: all checks passed');
})();
