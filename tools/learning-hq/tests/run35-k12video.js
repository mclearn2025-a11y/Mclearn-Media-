// K-12 "Watch it" narrated picture videos (source/k12video.js): every skill builds a video, narrated playback with
// the device voice, Let's check pause and answer, captions-only playback with sound off, step buttons, Start practice
// from the last picture, stopping on navigation, phone layout.
// Serve learn/ first: node tools/learning-hq/tests/serve-learn.mjs
let pw; try { pw = require('playwright'); } catch (_) { pw = require(process.env.PW || '/opt/node-tools/node_modules/playwright-core'); }
(async () => {
  const b = await pw.chromium.launch(process.env.CHROME ? {executablePath:process.env.CHROME, args:['--no-sandbox']} : {});
  const U = 'http://127.0.0.1:8765/index.html?k12test', errs = [], fails = []; let n = 0;
  const ok = (name, cond, info) => { n++; if (!cond) { fails.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 400)); } else console.log('ok  ', name); };
  const mk = async opts => { const ctx = await b.newContext(opts); const p = await ctx.newPage();
    p.on('pageerror', e => errs.push(e.message));
    p.on('console', m => { if (m.type() === 'error' && !/api\/|404|Failed to load resource/.test(m.text())) errs.push('console ' + m.text()); });
    await ctx.addInitScript(() => {
      if (!sessionStorage.getItem('seeded')) { localStorage.clear(); localStorage.setItem('mclearn_tour_v1', '1'); sessionStorage.setItem('seeded', '1'); }
      window.__said = [];
      try { Object.defineProperty(window, 'speechSynthesis', {value:{getVoices:() => [], speak:u => { window.__said.push(u.text); setTimeout(() => u.onend && u.onend(), 30); }, cancel(){}, pause(){}, resume(){}, speaking:false, pending:false, addEventListener(){}, onvoiceschanged:null}}); } catch (_) {}
    });
    await p.goto(U); await p.waitForTimeout(1200); await noTour(p); return p; };
  const noTour = p => p.evaluate(() => document.querySelectorAll('.modal.tour').forEach(x => x.remove()));
  const go = async (p, h) => { await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(500); await noTour(p); };
  const txt = p => p.evaluate(() => document.querySelector('#main').innerText);

  let p = await mk({viewport:{width:1280, height:900}});
  if (/welcome/.test(p.url())) { await p.goto(U + '#home'); await p.waitForTimeout(1000); }

  // Every skill in every grade and subject makes a sensible video
  const sweep = await p.evaluate(() => { const bad = []; let vids = 0, checks = 0, secs = 0;
    for (const g of K12_GRADES) for (const sub of k12Subs(g)) for (const sk of k12Skills(g, sub)) {
      let S; try { S = k12vSlides({g, sub, cid:g + '-' + sub}, sk); } catch (e) { bad.push([g, sub, sk.id, e.message]); continue; }
      vids++; secs += k12vSecs(S);
      if (S.length < 4 || S[0].kind !== 'title' || S[S.length - 1].kind !== 'end') bad.push([g, sub, sk.id, 'shape', S.length]);
      if (S.some(s => !s.say || !(s.big || s.parts) || /undefined|NaN|\[object/.test(s.say + (s.big || '') + (s.parts || []).join(' ') + (s.small || '')))) bad.push([g, sub, sk.id, 'text']);
      if (S.some(s => s.kind === 'check')) checks++;
      if (sk.spell && S.filter(s => s.kind === 'word').length !== sk.spell.length) bad.push([g, sub, sk.id, 'words']);
    } return {bad, vids, checks, mins:Math.round(secs / 60)}; });
  ok('every skill makes a video', sweep.bad.length === 0, sweep.bad.slice(0, 6));
  ok('video count matches skill count (at least 338)', sweep.vids >= 338, sweep);
  ok('most videos pause for a Let\'s check question', sweep.checks > 200, sweep);
  console.log('     ', sweep.vids, 'videos,', sweep.mins, 'minutes in all');

  // Narrated playback with sound on
  await p.evaluate(() => { S.soundEnabled = true; save(); });
  await go(p, '#k12/3-math/' + (await p.evaluate(() => k12Skills('3', 'math')[0].id)));
  ok('skill page shows the Watch it video above Learn it', await p.evaluate(() => { const v = document.querySelector('.k12-vid'), l = document.querySelector('.k12-learn'); return !!v && !!l && (v.compareDocumentPosition(l) & 4) > 0; }));
  ok('video starts on its title card', await p.locator('.k12v-title').count() === 1 && /About \d+ minute/.test(await txt(p)));
  const total = await p.evaluate(() => K12V.slides.length);
  await p.click('#k12vpp');
  await p.waitForFunction(() => K12V && K12V.i >= 1, null, {timeout:5000});
  ok('playing moves to the next picture after the narrator finishes', await p.evaluate(() => K12V.i >= 1 && /Pause/.test(document.getElementById('k12vpp').textContent)));
  ok('narrator reads the title', await p.evaluate(() => window.__said.some(t => /Let's learn it together/.test(t))));
  await p.waitForSelector('.k12v-check', {timeout:120000});
  ok('Let\'s check shows the question (with choices when it has them) and a thinking bar', await p.evaluate(() => { const s = K12V.slides[K12V.i]; return s.kind === 'check' && (s.ch ? document.querySelectorAll('.k12v-check .k12v-ch li').length === s.ch.length : true); }) && await p.locator('.k12v-think').count() === 1);
  await p.waitForSelector('.k12v-answer', {timeout:30000});
  ok('then the answer appears', /The answer/i.test(await p.textContent('.k12v-stage')));
  await p.waitForSelector('.k12v-end', {timeout:90000}); await p.waitForTimeout(900);
  ok('video ends on Now you try and stops', /Now you try/.test(await p.textContent('.k12v-stage')) && await p.evaluate(() => !K12V.playing) && await p.textContent('#k12vn') === `${total} / ${total}`);
  ok('captions show the narration', (await p.textContent('#k12vcap')).length > 10);
  await p.click('.k12v-end [data-act=k12vPractice]'); await p.waitForTimeout(300);
  ok('Start practice from the video opens the practice set', await p.evaluate(() => !!K12S && K12S.items.length > 0) && await p.locator('.k12-opts, .k12-typed, input').count() > 0);

  // Step buttons while paused
  await go(p, '#k12/K-soc/ok_map');
  await p.click('.k12v-bar [data-d="1"]'); await p.click('.k12v-bar [data-d="1"]');
  ok('next button steps pictures while paused', await p.textContent('#k12vn') === `3 / ${await p.evaluate(() => K12V.slides.length)}` && await p.evaluate(() => !K12V.playing));
  await p.click('.k12v-bar [data-d="-1"]');
  ok('previous button steps back', (await p.textContent('#k12vn')).startsWith('2 /'));
  ok('hands-on activity is in the video', await p.evaluate(() => K12V.slides.some(s => s.kind === 'act')));

  // Leaving the page stops the video
  await p.click('#k12vpp'); await p.waitForTimeout(200);
  await go(p, '#k12');
  ok('navigating away stops the video', await p.evaluate(() => !K12V.playing));

  // Spelling list video: each word with its letters
  await go(p, '#k12/2-spell/sp2_1');
  const wd = await p.evaluate(() => K12V.slides.find(s => s.kind === 'word'));
  ok('spelling video spells each word', !!wd && /spelled/.test(wd.say) && wd.letters.includes(' - '), wd);

  // Sound off: plays silently with captions
  await p.evaluate(() => { S.soundEnabled = false; S.mutedByMe = true; save(); window.__said = []; });
  await go(p, '#k12/5-sci/' + (await p.evaluate(() => k12Skills('5', 'sci')[0].id)));
  ok('sound-off note explains captions', /plays with captions/.test(await txt(p)));
  await p.click('#k12vpp');
  await p.waitForFunction(() => K12V.i >= 1, null, {timeout:9000});
  ok('silent playback still advances, without speaking', await p.evaluate(() => window.__said.length === 0));
  await p.click('#k12vpp');

  // Phone layout
  const ph = await mk({viewport:{width:390, height:844}, isMobile:true, hasTouch:true});
  await go(ph, '#k12/7-soc/' + (await ph.evaluate(() => k12Skills('7', 'soc')[0].id)));
  ok('phone: video fits the screen', await ph.evaluate(() => { const s = document.querySelector('.k12v-stage').getBoundingClientRect(); return s.width > 300 && s.right <= innerWidth + 1 && document.documentElement.scrollWidth <= innerWidth + 1; }));

  ok('no page errors', errs.length === 0, errs.slice(0, 5));
  console.log(`\n${n - fails.length}/${n} passed`); await b.close(); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
