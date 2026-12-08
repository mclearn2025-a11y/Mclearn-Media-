// Instructor Studio end to end. Needs `wrangler pages dev` serving learn/ under /learn/ and functions/ on :8788 with a local D1,
// and the owner setup code in STUDIO_CODE (its SHA-256 must match STUDIO_SETUP_HASH in wrangler.toml).
const PW = process.env.PW || '/tmp/pw/node_modules/playwright-core';
const { chromium } = require(PW);
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args:['--no-sandbox'] });
  const errs = []; const U = 'http://127.0.0.1:8788/learn/';
  const ctx = await b.newContext({viewport:{width:1280, height:900}}); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/401|403|404/.test(m.text())) errs.push('console ' + m.text()); });
  await p.addInitScript(() => { const k = 'mclearn_learning_headquarters_v1'; if (!localStorage.getItem(k)) localStorage.setItem(k, JSON.stringify({tourDone:true, name:'Ada'})); localStorage.setItem('mclearn_tour_v1', '1'); });
  const go = async h => { await p.goto(U + '#' + h); await p.waitForTimeout(1100); await p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(m => m.remove())); };
  const t = async s => (await p.$eval(s, e => e.textContent.replace(/\s+/g, ' ').trim()).catch(() => 'MISSING ' + s));
  const ok = (c, m) => { console.log((c ? 'ok   ' : 'FAIL ') + m); if (!c) process.exitCode = 1; };

  await go('instructor'); ok((await t('h1')) === 'Instructor Studio', 'studio page opens');
  await p.click('[data-act=stNew]'); await p.waitForTimeout(500);
  ok(/#instructor\/d/.test(await p.evaluate(() => location.hash)), 'new draft opens editor');
  await p.fill('#sf-title', 'Podcasting Basics'); await p.fill('#sf-tagline', 'Plan, record and publish a show.');
  await p.fill('#sf-description', 'A practical course on planning, recording, editing and publishing a podcast, from your first idea to a published episode and a growing audience.');
  await p.fill('#sf-objectives', 'Plan a show\nRecord clean audio\nPublish an episode');
  await p.fill('#sf-refs', 'Apple Podcasts for creators | https://podcasters.apple.com/');
  await p.click('a[href$="/lessons"]'); await p.waitForTimeout(400);
  ok((await t('h1')) === 'Podcasting Basics', 'title saved and shown');
  await p.click('a.btn.quiet[href*="/lesson/0/0"]'); await p.waitForTimeout(400);
  await p.fill('[data-sf="units.0.lessons.0.title"]', 'Find your show idea');
  await p.fill('[data-sf="units.0.lessons.0.content"]', 'A good show starts with a clear listener.\n\n- Who is it for\n- What will they get');
  await p.fill('[data-sf="units.0.lessons.0.example"]', 'A teacher plans a 15-minute weekly show for new teachers.');
  await p.fill('[data-sf="units.0.lessons.0.quiz"]', 'Q: What comes first?\nA) Buying a mic\n*B) Knowing your listener\nC) A logo\nWhy: The listener shapes every choice.\n\nQ: How long?\n*A) As long as it needs\nB) Always an hour\nWhy: Fit the content.');
  ok(/2 understood/.test(await t('label[for="sf-units-0-lessons-0-quiz"]')), 'quick check parsed live');
  const did = await p.evaluate(() => location.hash.split('/')[1]); await go('instructor/' + did + '/bank');
  await p.fill('#stbulk', 'Q: One?\nA) a\n*B) b\nWhy: because b.\nCategory: Basics\n\nQ: Two?\n*A) yes\nB) no\nWhy: yes.\n\nQ: Broken without answer\nA) x\nB) y');
  await p.click('[data-act=stBulk]'); await p.waitForTimeout(400);
  ok(/2 questions/.test(await t('main .muted.small')), 'bulk added 2 questions');
  ok((await p.inputValue('#stbulk')).includes('Broken'), 'unreadable text stays in the box');
  await p.click('[data-act=stOpenQ] >> nth=0'); await p.waitForTimeout(300);
  await p.fill('[data-sf="questions.0.explanation"]', 'Because b is right.');
  await p.click('a[href$="/review"]'); await p.waitForTimeout(500);
  ok(/Nothing blocks publishing/.test(await t('main section.band')), 'review: nothing blocks');
  ok(/Suggestions/.test(await t('main section.band')), 'review: standard suggestions shown');
  await p.click('[data-act=stPreview]'); await p.waitForTimeout(900);
  ok(/preview/.test(await t('h1')), 'preview course opens: ' + await t('h1'));
  await go('lesson-' + (await p.evaluate(() => courses.find(c => c.preview).slug)) + '-0');
  ok(/Find your show idea/.test(await t('h1')), 'preview lesson renders');
  ok((await p.$$('main li')).length > 0, 'bullets render as list');

  // Sign up, claim owner, publish
  await go('account');
  await p.evaluate(async () => { const r = await fetch('/api/signup', {method:'POST', headers:{'content-type':'application/json'}, body:JSON.stringify({handle:'owner' + Date.now() % 100000, name:'Owner', password:'longpassword1', agree:true})}); const j = await r.json(); localStorage.setItem('mclearn_cloud_v1', JSON.stringify({token:j.token, user:j.user})); });
  await go('instructor'); await p.reload(); await p.waitForTimeout(1800);
  ok(/Become the owner/.test(await t('main')) || /can publish/.test(await t('main')), 'owner claim offered');
  if (await p.$('#stc')) { await p.fill('#stc', process.env.STUDIO_CODE || 'WRONG'); await p.click('form[data-form=stClaim] button'); await p.waitForTimeout(1200); }
  ok(/can publish courses/.test(await t('main')), 'owner can publish');
  const id = await p.evaluate(() => Object.keys(JSON.parse(localStorage.getItem('mclearn_studio_v1')).drafts)[0]);
  await go('instructor/' + id + '/review'); await p.waitForTimeout(800);
  await p.click('[data-act=stPublish]'); await p.waitForTimeout(200); await p.click('.modal [data-y]'); await p.waitForTimeout(2000);
  const list = await p.evaluate(() => fetch('/api/studio/courses').then(r => r.json()));
  ok(list.courses.length >= 1 && list.courses.some(c => c.title === 'Podcasting Basics'), 'course published on server');
  // A fresh learner sees it
  const p2 = await (await b.newContext()).newPage(); p2.on('pageerror', e => errs.push('p2 ' + e.message));
  await p2.goto(U + '#original'); await p2.waitForTimeout(1800);
  ok((await p2.textContent('main')).includes('Podcasting Basics'), 'new learner sees published course in catalog');
  const pid = list.courses.find(c => c.title === 'Podcasting Basics').id;
  await p2.goto(U + '#lesson-' + pid + '-0'); await p2.waitForTimeout(1800);
  ok((await p2.textContent('h1')).includes('Find your show idea'), 'learner opens published lesson');
  // Update a built-in course: fix a question, publish, learner sees the change
  await go('instructor'); await p.selectOption('#stcopy', 'leadership'); await p.click('[data-act=stCopy][data-mode=update]'); await p.waitForTimeout(2500);
  const d2 = await p.evaluate(() => location.hash.split('/')[1]);
  await go('instructor/' + d2 + '/bank'); await p.click('[data-act=stOpenQ] >> nth=0'); await p.waitForTimeout(300);
  await p.fill('[data-sf="questions.0.q"]', 'Studio test: OKRs consist of');
  await go('instructor/' + d2 + '/review'); await p.waitForTimeout(800);
  ok(/changed wording/.test(await t('main')), 'warns about changed wording in a live bank');
  await p.click('[data-act=stPublish]'); await p.waitForTimeout(200); await p.click('.modal [data-y]'); await p.waitForTimeout(2500);
  await p2.goto(U + '#practice-leadership'); await p2.waitForTimeout(500); await p2.reload(); await p2.waitForTimeout(2500);
  ok(await p2.evaluate(() => { const c = courses.find(c => c.id === 'leadership'); return !!(c.full && c.questions[0].q.startsWith('Studio test')); }), 'learner gets the updated built-in course');
  ok(await p2.evaluate(() => JSON.parse(localStorage.getItem('mclearn_learning_headquarters_v1')).courseVersion.leadership === 2), 'learner progress version kept');
  // Unpublish cleans up
  await go('instructor'); await p.waitForTimeout(1200);
  while (await p.$('[data-act=stUnpublish]')) { await p.click('[data-act=stUnpublish] >> nth=0'); await p.waitForTimeout(200); await p.click('.modal [data-y]'); await p.waitForTimeout(1500); }
  ok((await p.evaluate(() => fetch('/api/studio/courses').then(r => r.json()))).courses.length === 0, 'unpublish removes courses');
  await p2.goto(U + '#course-leadership'); await p2.reload(); await p2.waitForTimeout(2500);
  ok(await p2.evaluate(() => { const c = courses.find(c => c.id === 'leadership'); return !!(c.full && !c.questions[0].q.startsWith('Studio test')); }), 'built-in course comes back after unpublish');
  ok(!(await p2.textContent('main')).includes('Podcasting') && !(await p2.evaluate(() => courses.some(c => c.title === 'Podcasting Basics'))), 'unpublished course leaves the catalog');
  await p.screenshot({path:'/tmp/studio-home.png', fullPage:true});
  console.log(errs.length ? 'ERRORS:\n' + errs.join('\n') : 'no page errors'); if (errs.length) process.exitCode = 1;
  await b.close();
})();
