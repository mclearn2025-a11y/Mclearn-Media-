/* Collects every sentence the app speaks in its lessons, exactly as the app will ask for it.
   Usage: node script.js <out.json> [shard] [shards]   (serve learn/ on port 8799 first)
   Output: {"<course slug>": {"<lesson number>": {"<key>": "<sentence>"}}} */
let pw; try { pw = require('playwright'); } catch (_) { pw = require('/opt/npm-tools/node_modules/playwright'); }
const [out, shard = 0, shards = 1] = process.argv.slice(2);
(async () => {
  const b = await pw.chromium.launch({executablePath:process.env.CHROME || '/usr/bin/google-chrome', args:['--no-sandbox']}), p = await b.newPage({viewport:{width:1200, height:900}});
  await p.route(u => !u.href.startsWith('http://localhost:8799/'), r => r.abort());
  await p.addInitScript(() => localStorage.setItem('mclearn_tour_v1', '1'));
  await p.goto('http://localhost:8799/index.html#home'); await p.waitForFunction(() => window.voiceScript);
  const L = await p.evaluate(() => courses.map(c => c.slug)), res = {};
  for (const slug of (process.env.SLUGS ? process.env.SLUGS.split(",") : L.filter((_, k) => k % shards === +shard))) {
    res[slug] = {};
    for (let i = 0; ; i++) {
      await p.evaluate(h => { document.querySelector('#main').innerHTML = ''; location.hash = h; }, `lesson-${slug}-${i}`);
      const r = await p.waitForFunction(([s, i]) => { const c = courses.find(x => x.slug === s); if (!document.querySelector('#main h1')) return 0; if (c.lessons && c.lessons.length && !c.lessons[i]) return 'end';
        if (!document.querySelector('#main .teachme') || !document.querySelector('#main .vc-pane')) return 0; const v = window.voiceScript(); return v && v.i === i && v.slug === s ? v : c.lessons[i] && c.lessons[i].lang === 'es' ? 'skip' : 0; }, [slug, i], {timeout:20000}).then(h => h.jsonValue(), () => 'fail');
      if (r === 'end') break; if (r === 'fail') { console.error('FAIL', slug, i); if (i > 60) break; process.exitCode = 1; continue; } if (r !== 'skip') res[slug][i] = r.say;
    }
    const Q = await p.evaluate(s => window.questionScript && window.questionScript(s), slug); if (Q && Object.keys(Q).length) res['q-' + slug] = Q; // questions, answers and reasons, 5 questions to a pack
    console.error(slug, Object.keys(res[slug]).length, 'lessons,', Object.keys(Q || {}).length, 'question packs');
  }
  if (+shard === 0 && !process.env.SLUGS) { const K = await p.evaluate(() => k12Script()); for (const c in K) res[c] = Object.fromEntries(K[c].entries()); console.error('k12', Object.keys(K).length); }
  if (+shard === 0 && !process.env.SLUGS) { await p.goto('http://localhost:8799/kids/index.html'); await p.waitForFunction(() => window.kidsScript); res.kids = Object.fromEntries((await p.evaluate(() => kidsScript())).entries()); console.error('kids', Object.keys(res.kids).length); }
  require('fs').writeFileSync(out, JSON.stringify(res)); await b.close();
})();
