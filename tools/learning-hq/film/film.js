/* Makes downloadable teaching videos (MP4 with captions) from the K-12 video classes.
   The pictures, words and recorded voice are the ones the app already uses, so a video always matches its lesson.
   Usage:  node film.js <voice folder> <out folder> [--courses K-math,1-ela] [--only mk_count] [--shard 0 --shards 2] [--still 12]
   Needs:  learn/ served on port 8799, Chrome, ffmpeg, and extra.json/.mp3 from lines.py (the greeting and closing lines).
   Every frame is drawn at an exact moment, so sound and picture cannot drift apart. */
const fs = require('fs'), path = require('path'), {spawn, spawnSync} = require('child_process');
let pw; try { pw = require('playwright'); } catch (_) { pw = require(process.env.PW || '/opt/npm-tools/node_modules/playwright'); }
const [VO, OUT] = process.argv.slice(2), arg = (n, d) => { const i = process.argv.indexOf('--' + n); return i > 0 ? process.argv[i + 1] : d; };
const FPS = 12, RATE = 24000, W = 1280, H = 720, still = arg('still', null);
const pcm = mp3 => { const r = spawnSync('ffmpeg', ['-v', 'error', '-i', '-', '-f', 's16le', '-ac', '1', '-ar', RATE, '-'], {input:mp3, maxBuffer:1 << 28}); return new Int16Array(r.stdout.buffer.slice(r.stdout.byteOffset, r.stdout.byteOffset + r.stdout.length - r.stdout.length % 2)); };
const CSS = fs.readFileSync(path.join(__dirname, 'film.css'), 'utf8');
const PAGE = fs.readFileSync(path.join(__dirname, 'film-page.js'), 'utf8');
const stamp = t => { const h = Math.floor(t / 3600), m = Math.floor(t / 60) % 60, s = (t % 60).toFixed(3).padStart(6, '0'); return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${s}`; };
(async () => {
  const b = await pw.chromium.launch({executablePath:process.env.CHROME || '/usr/bin/google-chrome', args:['--no-sandbox', '--force-color-profile=srgb']}), p = await b.newPage({viewport:{width:W, height:H}});
  p.on('pageerror', e => { console.error('PAGE', e.message); process.exitCode = 1; });
  await p.route(u => !u.href.startsWith('http://localhost:8799/'), r => r.abort());
  /* The drawing code has to live inside the app's own code, so it is added to this copy as the page loads. The site's files are not changed. */
  await p.route(/\/app-\w+\.js/, async r => { const res = await r.fetch(), t = await res.text(); r.fulfill({response:res, body:t.replace(/\}\s*$/, () => `\n${PAGE}\nObject.assign(window, {k12CourseStat, k12Skills, k12Parse, k12vSlides, rvKey, vizTime, k12vTidy});\n}`)}); });
  await p.addInitScript(() => localStorage.setItem('mclearn_tour_v1', '1'));
  await p.goto('http://localhost:8799/index.html?k12test#k12'); await p.waitForFunction(() => window.filmSeg && document.querySelector('#main h1')); await p.addStyleTag({content:CSS}); await p.evaluate(() => document.fonts.ready);
  const extra = JSON.parse(fs.readFileSync(path.join(VO, 'extra.json'))), exbuf = fs.readFileSync(path.join(VO, 'extra.mp3'));
  const list = await p.evaluate(cs => cs.flatMap(id => { const [g, sub] = id.split('-'); const cid = k12CourseStat(g, sub).cid; return k12Skills(g, sub).map((s, n) => ({id, g, sub, cid, sk:s.id, t:s.t, n})); }), arg('courses', 'K-math,K-ela,K-spell,K-sci,K-soc,1-math,1-ela,1-spell,1-sci,1-soc').split(','));
  const only = arg('only', ''), jobs = list.filter(j => !only || only.split(',').includes(j.sk)).filter((_, i) => i % +arg('shards', 1) === +arg('shard', 0));
  fs.mkdirSync(OUT, {recursive:true});
  for (const j of jobs) {
    const slug = `k12-${j.g.toLowerCase()}-${j.sub}`, pack = JSON.parse(fs.readFileSync(path.join(VO, slug + '.json'))).lessons[j.n], buf = fs.readFileSync(path.join(VO, pack.f)), name = `${j.g === 'K' ? 'Kindergarten' : 'Grade_' + j.g}_${{math:'Math', ela:'Reading', spell:'Spelling', sci:'Science', soc:'Social_Studies'}[j.sub]}_${String(j.n + 1).padStart(2, '0')}_${j.t.replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '')}`;
    if (!still && fs.existsSync(path.join(OUT, name + '.mp4'))) continue;
    /* 1. The script: every line, with its picture. */
    const segs = await p.evaluate(j => { const c = k12Parse(j.cid), sk = k12Skills(j.g, j.sub).find(s => s.id === j.sk), S = k12vSlides(c, sk), o = [{i:0, k:-1, say:'@hello'}];
      S.forEach((s, i) => { if (s.kind === 'end') { s.big = 'Now you try!'; s.small = 'Practice this at McLearn Learning Headquarters.'; o.push({i, k:-1, say:'@bye', tail:1.6}); return; }
        if (s.sayParts) s.sayParts.forEach((x, k) => o.push({i, k, say:x, tail:k === s.sayParts.length - 1 ? .9 : .45, move:s.viz || s.list ? 1 : 0})); else o.push({i, k:-1, say:s.say, tail:.6, think:s.think ? 5 : 0}); });
      window.FILM = {c, S, sub:j.sub, g:j.g}; return o.map(x => Object.assign(x, {key:x.say[0] === '@' ? x.say : rvKey(x.say)})); }, j);
    const miss = segs.filter(s => s.key[0] === '@' ? !extra[s.key] : !pack.k[s.key]); if (miss.length) { console.error('NO VOICE', name, miss.map(m => m.say)); process.exitCode = 1; continue; }
    /* 2. The sound, joined end to end, with its loudness for the mouth. */
    let t = .5; const A = [];
    for (const s of segs) { const at = s.key[0] === '@' ? extra[s.key] : pack.k[s.key], x = pcm((s.key[0] === '@' ? exbuf : buf).subarray(at[0], at[0] + at[1])); s.t0 = t; s.dur = x.length / RATE; A.push([t, x]); if (s.move) s.need = await p.evaluate(({i, k}) => { filmSeg(FILM, i, k); const v = document.querySelector('#film .viz'); return typeof vizTime === 'function' && v ? vizTime(v, k) / 1000 : 0; }, s).catch(() => 0) || 0; s.t1 = t = t + Math.max(s.dur + (s.tail || .6), s.need || 0) + (s.think || 0); }
    const total = t + .6, mix = new Int16Array(Math.ceil(total * RATE)); for (const [at, x] of A) mix.set(x, Math.round(at * RATE));
    const loud = f => { const a = Math.floor(f / FPS * RATE), n = RATE / FPS; let s = 0; for (let i = a; i < a + n && i < mix.length; i++) s += mix[i] * mix[i]; return Math.min(1, Math.sqrt(s / n) / 5200); };
    const wav = Buffer.alloc(44 + mix.length * 2); wav.write('RIFF', 0); wav.writeUInt32LE(36 + mix.length * 2, 4); wav.write('WAVEfmt ', 8); wav.writeUInt32LE(16, 16); wav.writeUInt16LE(1, 20); wav.writeUInt16LE(1, 22); wav.writeUInt32LE(RATE, 24); wav.writeUInt32LE(RATE * 2, 28); wav.writeUInt16LE(2, 32); wav.writeUInt16LE(16, 34); wav.write('data', 36); wav.writeUInt32LE(mix.length * 2, 40); Buffer.from(mix.buffer).copy(wav, 44);
    const tmp = path.join(OUT, '.' + name); fs.writeFileSync(tmp + '.wav', wav);
    /* 3. The picture, frame by frame. */
    const N = Math.ceil(total * FPS), frames = still ? still.split(',').map(x => Math.min(N - 1, Math.round(x * FPS))) : null; let si = -1, ff = null, t00 = Date.now();
    if (!still) ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', FPS, '-i', '-', '-i', tmp + '.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-pix_fmt', 'yuv420p', '-r', FPS, '-g', FPS * 4, '-c:a', 'aac', '-b:a', '96k', '-ar', '44100', '-shortest', '-movflags', '+faststart', '-metadata', `title=${j.t}`, '-metadata', 'artist=McLearn Media', '-metadata', 'copyright=2026 McLearn Media', tmp + '.mp4'], {stdio:['pipe', 'inherit', 'inherit']});
    for (const f of frames || Array.from({length:N}, (_, i) => i)) { const at = f / FPS; let q = segs.findIndex(s => at < s.t1); if (q < 0) q = segs.length - 1; const s = segs[q];
      if (q !== si) { await p.evaluate(({s, first}) => { filmSeg(FILM, s.i, s.k, first, s.say); return filmReady(); }, {s, first:si < 0 || segs[si].i !== s.i}); si = q; }
      const len = s.t1 - s.t0; await p.evaluate(a => filmAt(...a), [Math.max(0, at - s.t0) * 1000, loud(f), at, at > s.t0 + s.dur && s.think ? Math.max(0, 1 - (at - s.t0 - s.dur) / (len - s.dur - .2)) : null, f / N]);
      const img = await p.screenshot({type:'jpeg', quality:88, animations:'allow', caret:'initial'}); if (still) fs.writeFileSync(path.join(OUT, `${name}_${Math.round(at)}s.jpg`), img); else if (!ff.stdin.write(img)) await new Promise(r => ff.stdin.once('drain', r)); }
    if (still) { fs.unlinkSync(tmp + '.wav'); console.log(name, total.toFixed(1) + 's'); continue; }
    ff.stdin.end(); const code = await new Promise(r => ff.on('close', r)); fs.unlinkSync(tmp + '.wav'); if (code) { console.error('ffmpeg failed', name); process.exitCode = 1; continue; }
    /* 4. Captions and a record of what was made. */
    const cap = await p.evaluate(L => L.map(s => k12vTidy(s === '@hello' ? FILM_HI : s === '@bye' ? FILM_BYE : s)), segs.map(s => s.say));
    fs.writeFileSync(path.join(OUT, name + '.vtt'), 'WEBVTT\n\n' + segs.map((s, i) => `${stamp(s.t0)} --> ${stamp(Math.min(s.t1 - .05, s.t0 + s.dur + .4))}\n${String(cap[i]).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')}\n`).join('\n')); fs.renameSync(tmp + '.mp4', path.join(OUT, name + '.mp4'));
    const meta = await p.evaluate(() => FILM.S.map(s => ({kind:s.kind, viz:typeof s.viz === 'string' ? s.viz : s.viz ? s.viz.k || s.viz.type || 'yes' : null, pic:!!s.pic, story:!!s.story, big:s.big || '', ch:s.ch || null, a:s.a == null ? null : s.a, think:s.think || 0})));
    const alt = []; for (const s of segs) alt.push(await p.evaluate(({i, k}) => { filmSeg(FILM, i, k); return filmAlt(FILM, i, k); }, s));
    const words = segs.map((s, i) => ({s, i})), r3 = x => +x.toFixed(3);
    fs.writeFileSync(path.join(OUT, name + '.scene.json'), JSON.stringify({format:'mclearn-scene/1', id:`${j.cid}/${j.sk}`, title:j.t, grade:j.g, subject:j.sub, language:'en-US', presenter:'Ms. Joy', size:[W, H], fps:FPS, seconds:r3(total), video:name + '.mp4', captions:name + '.vtt', voice:{engine:'Kokoro 1.0', voice:'af_heart', license:'Apache-2.0', file:pack.f},
      scenes:words.map(({s, i}) => { const S = meta[s.i]; return {n:i + 1, kind:S.kind, start:r3(s.t0), voiceEnd:r3(s.t0 + s.dur), end:r3(s.t1), step:s.k < 0 ? null : s.k, visual:{type:S.viz ? 'model' : S.pic ? 'picture' : S.story ? 'story' : 'card', model:S.viz || null, alt:alt[i]}, onScreen:S.big || null, narration:cap[i], clip:s.key, question:S.ch || S.think ? {text:S.big, choices:S.ch, answer:S.a, thinkSeconds:s.think} : null}; })}, null, 1));
    console.log(name, total.toFixed(1) + 's video,', ((Date.now() - t00) / 1000).toFixed(0) + 's to make');
  }
  await b.close();
})();
