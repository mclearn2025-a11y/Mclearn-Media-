/* Recorded McLearn Voice and the "Animated teacher or Text" choice. Serve learn/ on port 8799 first.
   Uses a stand-in recording made in the test, so it does not need the real audio. */
const {chromium} = require('/opt/npm-tools/node_modules/playwright'), assert = require('assert'), fs = require('fs'), path = require('path');
const mp3 = fs.readFileSync(path.join(__dirname, '../../../learn/brand/voice-sample.mp3'));
(async () => {
  const b = await chromium.launch({executablePath:'/usr/bin/google-chrome', args:['--no-sandbox', '--autoplay-policy=user-gesture-required']});
  const ctx = await b.newContext({viewport:{width:390, height:844}}), p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
  let keys = {}, on = true;
  await p.route('**/voice/index.json', r => on ? r.fulfill({json:{v:'t', courses:['hipaa']}}) : r.fulfill({status:404, body:''}));
  await p.route('**/voice/hipaa.json*', r => r.fulfill({json:{lessons:{1:{f:'hipaa-1.x.mp3', k:keys}}}})); await p.route('**/voice/hipaa-1.x.mp3', r => r.fulfill({body:mp3, contentType:'audio/mpeg'}));
  await ctx.addInitScript(() => { localStorage.setItem('mclearn_tour_v1', '1'); window.__play = []; window.__dev = [];
    const o = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function(){ const m = this; m.muted = false; const r = o.call(m); r.then(() => { window.__play.push([m.playbackRate, m.duration]); if (m.duration > 1) setTimeout(() => { m.currentTime = Math.max(0, m.duration - .15); }, 120); }, e => window.__play.push('ERR ' + e.name)); return r; };
    window.speechSynthesis.speak = u => { window.__dev.push(u.text); setTimeout(() => u.onend && u.onend({}), 60); }; });
  const go = async h => { await p.goto('http://localhost:8799/index.html#' + h); await p.waitForSelector('.lm'); await p.waitForTimeout(500); };
  await go('lesson-hipaa-1'); keys = await p.evaluate(() => Object.fromEntries(Object.keys(voiceScript().say).map(k => [k, [0, 0]]))); for (const k in keys) keys[k] = [0, mp3.length];
  assert(Object.keys(keys).length > 12); const say = await p.evaluate(() => Object.values(voiceScript().say).join(' '));
  assert(!/Virtual Classroom|Voice Studio|My notes|Slower|Mark lesson/i.test(say), 'the reading voice must not read menus or buttons');
  assert(await p.$('.lm-pick'), 'first visit asks how to learn');
  await p.click('.lm [data-k=anim]'); await p.waitForFunction(() => window.__play.filter(x => x[1] > 1).length >= 4, null, {timeout:20000});
  let r = await p.evaluate(() => ({dev:window.__dev.length, talk:!!document.querySelector('.sv-av'), cap:document.getElementById('svCap').textContent, bad:window.__play.filter(x => typeof x === 'string' && !/Abort/.test(x))}));
  assert.equal(r.dev, 0, 'the device voice must stay quiet when there is a recording'); assert(r.talk && r.cap && !r.bad.length, JSON.stringify(r));
  await p.click('#svPlay'); await p.waitForTimeout(400); const n = await p.evaluate(() => window.__play.length); await p.waitForTimeout(700); assert.equal(await p.evaluate(() => window.__play.length), n, 'pause stops the recording');
  await p.click('.lm [data-k=text]'); await p.waitForTimeout(500);
  assert.equal(await p.evaluate(() => document.querySelector('.vc-step.on').dataset.s), 'learn'); assert(!(await p.$('.lm-pick')));
  await p.click('#speak [data-act=listen]'); await p.waitForFunction(n => window.__play.length > n + 3, n, {timeout:20000}); assert.equal(await p.evaluate(() => window.__dev.length), 0);
  await p.evaluate(() => document.querySelector('#speak [data-act=spStop]').click()); await p.waitForTimeout(300);
  await p.evaluate(() => { location.hash = 'lesson-hipaa-2'; }); await p.waitForTimeout(800); assert.equal(await p.evaluate(() => document.querySelector('.vc-step.on').dataset.s), 'learn', 'the choice is remembered');
  await p.click('#speak [data-act=listen]'); await p.waitForFunction(() => window.__dev.length > 3, null, {timeout:15000}); // no recording for this lesson: the device voice reads
  await p.evaluate(() => document.querySelector('#speak [data-act=spStop]').click()); on = false; await go('lesson-hipaa-1'); await p.reload(); await p.waitForSelector('.lm'); await p.waitForTimeout(500);
  await p.click('#speak [data-act=listen]'); await p.waitForFunction(() => window.__dev.length > 3, null, {timeout:15000}); // recordings missing from the site
  /* Elementary lessons */
  on = true; const q = await ctx.newPage(); q.on('pageerror', e => errs.push(e.message)); let kk = {};
  await q.route('**/voice/index.json', r => r.fulfill({json:{v:'t', courses:['kids']}})); await q.route('**/voice/kids.json*', r => r.fulfill({json:{lessons:{0:{f:'kids-0.x.mp3', k:kk}}}})); await q.route('**/voice/kids-0.x.mp3', r => r.fulfill({body:mp3, contentType:'audio/mpeg'}));
  await q.goto('http://localhost:8799/kids/index.html'); const ks = await q.evaluate(() => kidsScript().map(o => Object.values(o))); assert.equal(ks.length, 18); assert(ks.every(x => x.length > 30));
  kk = await q.evaluate(() => Object.fromEntries(Object.keys(kidsScript()[0]).map(k => [k, 0]))); for (const k in kk) kk[k] = [0, mp3.length];
  await q.evaluate(() => { location.hash = LESSONS[0].id; }); await q.waitForTimeout(700); await q.click('#play'); await q.waitForFunction(() => window.__play.filter(x => x[1] > 1).length >= 3, null, {timeout:20000}); assert.equal(await q.evaluate(() => window.__dev.length), 0, 'kids lessons use the recording');
  assert.deepEqual(errs, []); console.log('PASS recorded voice plays from a tap, pauses, stops and falls back; menus are never read; animated or text is asked once, remembered and switchable'); await b.close();
})().catch(e => { console.error(e); process.exit(1); });
