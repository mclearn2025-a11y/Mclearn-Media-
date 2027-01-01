/* ===================== K-12 Practice: "Watch it" narrated picture videos (k12video.js) =====================
   Every K-12 skill gets a short narrated video made on the device from the skill itself: a title card, the lesson in
   small steps, the example, one "Let's check" question that pauses so the child can think before the answer shows,
   the hands-on activity, and a "Now you try" card. Spelling lists show each word, its letters and its sentence.
   Narration uses the device's own voice (free, works offline); with sound off it plays silently with captions.
   Nothing is downloaded or uploaded. */
let K12V = null; // {key, slides, i, playing, tm, gen}
const K12V_EMO = {math:['🔢','➕','📐','🧮','✖️'], ela:['📖','✏️','📝','💬','🔎'], spell:['🔤','✏️','🐝','📝','🔠'], sci:['🔬','🧪','🌱','🔭','⚡'], soc:['🌎','🗺️','🏛️','📜','🤝']};

function k12vSentences(t){
  const parts = k12Plain(t).match(/[^.!?]+[.!?]+["')\]]*|[^.!?]+$/g) || [t], out = [];
  parts.forEach(p => { p = p.trim(); if (!p) return;
    const last = out[out.length - 1];
    if (last && last.length + p.length < 120 && last.length < 60) out[out.length - 1] = last + ' ' + p; else out.push(p); });
  return out;
}
/* One question to think about, then its answer. It stays the same for a skill, so the recorded voice can read it. */
function k12vCheck(c, sk){
  const S = [];
  if (!sk.read && !sk.spell) {
    let it = null; try { it = mnSeeded('video ' + c.cid + sk.id, () => k12Set(sk)).find(x => !x.passage && !x.hear && !x.spell && (x.typed || (x.ch && x.ch.length > 1))); } catch (_) {}
    if (it) {
      const q = k12Plain(it.q), ans = it.typed ? it.ans : it.ch[it.a];
      S.push({kind:'check', emo:'🤔', head:"Let's check", big:q, pic:it.pic || '', ch:it.typed ? null : it.ch.map(k12Plain), a:it.typed ? null : it.a, say:`Let's check. ${k12Speak(q)}${it.typed ? '' : ' Is it ' + it.ch.map(x => k12Speak(x)).join(', or ') + '?'} Think about it.`, think:it.typed ? 6 : 10});
      const st = c.sub === 'math' && MH[sk.id] ? mhSolve(it) : null;
      if (st) S.push({kind:'answer', emo:'✅', head:'The answer', big:k12Plain(String(ans)), list:st, parts:[`The answer is ${k12Plain(String(ans))}.`].concat(st), say:`The answer is ${k12Speak(String(ans))}.`});
      else S.push({kind:'answer', emo:'✅', head:'The answer', big:k12Plain(String(ans)), small:it.why ? k12Plain(it.why) : '', say:`The answer is ${k12Speak(String(ans))}. ${it.why ? k12Speak(it.why) : ''}`});
    }
  }
  return S;
}
function k12vSlides(c, sk){
  if (c.sub === 'math') { const M = mhSlides(c, sk); if (M) return M; }
  const emo = K12V_EMO[c.sub] || ['⭐'], S = [], E = i => emo[i % emo.length];
  const course = k12CName(c.g, c.sub);
  S.push({kind:'title', emo:E(0), big:sk.t, small:course, say:`${sk.t}. Let's learn it together.`});
  k12vSentences(sk.learn).forEach((s, i) => S.push({kind:'learn', emo:E(i + 1), big:s, say:s}));
  if (sk.spell) sk.spell.forEach(x => S.push({kind:'word', emo:x.emo || '🔤', big:x.w, letters:x.w.toUpperCase().split('').join(' - '), small:x.sen,
    say:`${x.w}. ${x.sen} ${x.w} is spelled ${x.w.toUpperCase().split('').join(', ')}.`}));
  else if (sk.ex) S.push({kind:'ex', emo:'💡', head:'Example', big:k12Plain(sk.ex), say:'Here is an example. ' + k12Speak(sk.ex)});
  S.push(...k12vCheck(c, sk));
  if (sk.act) S.push({kind:'act', emo:'🧪', head:'Try it at home', big:k12Plain(sk.act), small:'Do it with an adult nearby.', say:'Try it at home, with an adult nearby. ' + k12Speak(sk.act)});
  S.push({kind:'end', emo:'🌟', big:'Now you try!', small:'Start practice when you are ready.', say:'Great watching! Now you try. Press Start practice when you are ready.'});
  S.forEach(s => { s.say = k12Speak(s.say); if (/^(learn|ex|act)$/.test(s.kind)) s.story = 1; });
  S.forEach((s, i) => { const B = s.story && boardFor(c.cid, sk, i); if (B) s.board = B; });
  return S;
}
function k12vSecs(S){ return Math.round(S.reduce((t, s) => t + (s.sayParts ? s.sayParts.join('  ') : s.say).length / 14 + 1.2 + (s.think || 0), 0)); }
function k12vSlideHTML(s, i, n){
  const ch = s.ch ? `<div class="k12v-ch" role="group" aria-label="Tap your answer">${s.ch.map((x, j) => `<button type="button" data-act="k12vPick" data-j="${j}" class="${K12V && K12V.pick && K12V.pick[i] != null ? (j === s.a ? 'right' : j === K12V.pick[i] ? 'wrong' : '') : ''}"><b>${'ABCD'[j]}</b> ${esc(x)}</button>`).join('')}</div>` : '';
  return `<div class="k12v-slide k12v-${s.kind}" data-i="${i}">
    ${s.emo && !s.story ? `<div class="k12v-emo" aria-hidden="true">${s.emo}</div>` : ''}
    ${s.head ? `<p class="k12v-head">${esc(s.head)}</p>` : ''}
    ${s.board ? boardSVG(s.say, s.board) : s.story ? storySVG([s.say], {max:4, also:s.big, icon:s.emo}) : ''}${s.viz ? vizSVG(s.viz, s.n, s.big || s.parts[0]) : ''}${s.parts && !s.list ? `<p class="k12v-line">${mhH(s.parts[0])}</p>` : ''}${s.list ? `<ol class="k12v-list">${s.list.map(x => `<li>${mhH(x)}</li>`).join('')}</ol>` : ''}
    ${s.pic ? `<div class="k12v-pic">${s.pic}</div>` : ''}
    ${s.big ? `<p class="k12v-big">${s.viz || s.kind === 'learn' ? mhH(k12vTidy(s.big)) : esc(k12vTidy(s.big))}</p>` : ''}${s.letters ? `<p class="k12v-letters">${esc(s.letters)}</p>` : ''}${ch}
    ${s.small ? `<p class="k12v-small">${esc(s.small)}</p>` : ''}
    ${s.kind === 'end' ? `<button class="btn" data-act="k12vPractice">${ico('play')} Start practice</button>` : ''}
    ${s.think ? `<div class="k12v-think" aria-hidden="true"><span></span></div>` : ''}
  </div>`;
}
/* Gives the avatar arms: one points at the board and moves while the teacher talks. */
const rmArms = svg => { const O = (/<path d="M52 262[^>]*fill="(#\w+)"/.exec(svg) || [0, '#7a1f38'])[1], K = (/<path d="M88 126[^>]*fill="(#\w+)"/.exec(svg) || [0, '#8a5230'])[1];
  return svg.replace('viewBox="30 0 140 215"', 'viewBox="18 0 176 215"').replace('</svg>', `<g class="rm-arm"><path d="M138 176Q160 176 172 142" fill="none" stroke="${O}" stroke-width="22" stroke-linecap="round"/><circle cx="174" cy="130" r="11" fill="${K}"/><path d="M174 126L184 104" stroke="${K}" stroke-width="8" stroke-linecap="round"/></g></svg>`); };
/* The teacher the learner made (kids/#team) stands beside the board and speaks every line. */
const k12vTidy = t => String(t).replace(/ +([.,?!])/g, '$1');
const k12vTeacher = say => { const [nm, svg] = typeof rmAvatar === 'function' ? rmAvatar('teacher') : ['Your teacher', '']; return `<div class="k12v-class"><div class="sv-av k12v-tch" aria-hidden="true">${rmArms(svg)}</div><div class="k12v-bub"><b>${esc(nm)}</b><p class="k12v-cap" id="k12vcap" aria-live="polite">${say}</p></div></div>`; };
A.k12vPick = b => { if (!K12V) return; const s = K12V.slides[K12V.i], j = +b.dataset.j; K12V.pick = K12V.pick || {}; if (K12V.pick[K12V.i] != null) return; K12V.pick[K12V.i] = j;
  document.querySelectorAll('#k12vstage .k12v-ch button').forEach((x, k) => x.classList.add(k === s.a ? 'right' : k === j ? 'wrong' : 'dim')); const cap = document.getElementById('k12vcap'); if (cap) cap.textContent = j === s.a ? 'Yes! You got it. Let\'s see why.' : 'Good try. Let\'s look at it together.';
  if (typeof chime === 'function') chime(j === s.a); K12V.gen++; clearTimeout(K12V.tm); hushVoice(); const g = K12V.gen, on = K12V.playing; K12V.tm = setTimeout(() => { if (!K12V || g !== K12V.gen) return; if (on) k12vNext(g); else { K12V.i++; k12vPaint(); } }, 1500); };
function k12VidBand(c, sk){
  const key = c.cid + '/' + sk.id;
  if (!K12V || K12V.key !== key) { k12vStop(); K12V = {key, slides:k12vSlides(c, sk), i:0, playing:false, tm:0, gen:0}; }
  const S = K12V.slides, secs = k12vSecs(S), m = Math.max(1, Math.round(secs / 60));
  return `<section class="band k12-vid noprint" aria-labelledby="k12vh"><div class="row" style="justify-content:space-between"><h2 id="k12vh" class="h3">▶ Video class</h2><span class="small muted">About ${m} minute${m === 1 ? '' : 's'} · ${S.length} pictures</span></div>
    <div class="k12v-stage" data-sub="${esc(c.sub)}" id="k12vstage">${k12vSlideHTML(S[K12V.i], K12V.i, S.length)}
      ${K12V.playing ? '' : `<button class="k12v-bigplay" data-act="k12vPlay" aria-label="Play the video">${ico('play')}</button>`}</div>
    ${k12vTeacher(esc(k12vTidy(S[K12V.i].say)))}
    <div class="k12v-bar"><button class="btn sm quiet" data-act="k12vStep" data-d="-1" aria-label="Previous picture">⏮</button>
      <button class="btn sm" data-act="k12vPlay" id="k12vpp">${K12V.playing ? '⏸ Pause' : '▶ Play'}</button>
      <button class="btn sm quiet" data-act="k12vStep" data-d="1" aria-label="Next picture">⏭</button>
      <button class="btn sm quiet" data-act="k12vFull" aria-label="Full screen">⛶</button>
      <div class="k12v-dots" aria-hidden="true">${S.map((_, j) => `<i class="${j === K12V.i ? 'on' : j < K12V.i ? 'done' : ''}"></i>`).join('')}</div>
      <span class="small muted" id="k12vn">${K12V.i + 1} / ${S.length}</span></div>
    <p class="tiny muted">${soundOn() ? 'Watch the pictures while the narrator talks.' : k12vMuted() ? 'Your sound is off, so this plays with captions and moving pictures.' : 'Press play to turn the sound on. Captions always show.'}</p>
  </section>`;
}
function k12vPaint(){
  const st = document.getElementById('k12vstage'); if (!st || !K12V) return false;
  const S = K12V.slides, s = S[K12V.i];
  st.innerHTML = k12vSlideHTML(s, K12V.i, S.length) + (K12V.playing ? '' : `<button class="k12v-bigplay" data-act="k12vPlay" aria-label="Play the video">${ico('play')}</button>`); st.classList.toggle('px-go', K12V.playing);
  const cap = document.getElementById('k12vcap'); if (cap) cap.textContent = k12vTidy(s.say);
  const pp = document.getElementById('k12vpp'); if (pp) pp.textContent = K12V.playing ? '⏸ Pause' : '▶ Play';
  const n = document.getElementById('k12vn'); if (n) n.textContent = `${K12V.i + 1} / ${S.length}`;
  document.querySelectorAll('.k12v-dots i').forEach((d, j) => d.className = j === K12V.i ? 'on' : j < K12V.i ? 'done' : '');
  const vz = st.querySelector('.viz'); if (vz) vizStep(vz, s.story ? (K12V.playing ? 0 : -1) : s.parts ? (K12V.playing ? (K12V.part || 0) : -1) : s.only != null ? s.only : -1); if (!K12V.playing) st.querySelectorAll('.k12v-list li').forEach(x => x.classList.add('on'));
  if (s.think && K12V.playing) { const bar = st.querySelector('.k12v-think span'); if (bar) bar.style.animationDuration = s.think + 's'; }
  return true;
}
function k12vStop(){
  if (!K12V) return; K12V.gen++; clearTimeout(K12V.tm); K12V.playing = false;
  if (typeof mhStop === 'function') mhStop();
  if (K12V.speaking) { K12V.speaking = false; hushVoice() }
}
function k12vNext(gen){
  if (!K12V || gen !== K12V.gen || !K12V.playing) return;
  if (K12V.i >= K12V.slides.length - 1) { K12V.playing = false; k12vPaint(); return; }
  K12V.i++; k12vShow();
}
function k12vShow(){
  if (!K12V) return; K12V.part = 0;
  if (!k12vPaint()) { k12vStop(); return; }
  if (!K12V.playing) return;
  const s = K12V.slides[K12V.i], gen = K12V.gen;
  if (s.sayParts) { const stage = document.getElementById('k12vstage'), vz = stage.querySelector('.viz'), li = [...stage.querySelectorAll('.k12v-list li')], line = stage.querySelector('.k12v-line'), cap = document.getElementById('k12vcap');
    const go = k => { if (!K12V || gen !== K12V.gen || !K12V.playing) return; if (k >= s.sayParts.length) { K12V.speaking = false; K12V.tm = setTimeout(() => k12vNext(gen), 900); return; }
      K12V.part = k; K12V.speaking = true; if (vz) vizStep(vz, k); if (line) line.innerHTML = mhH(s.parts[k]); if (cap) cap.textContent = k12vTidy(s.sayParts[k]); li.forEach((x, i) => x.classList.toggle('on', i < k)); const t0 = Date.now(), move = vizTime(vz, k); vSay(s.sayParts[k], () => { K12V && (K12V.tm = setTimeout(() => go(k + 1), Math.max(450, move - (Date.now() - t0)))); }); };
    go(0); return; }
  const after = 700 + (s.think || 0) * 1000;
  clearTimeout(K12V.tm);
  const canSpeak = soundOn() && (DEV.speech || !!VREC.clips);
  if (canSpeak) {
    hushVoice()
    const u = mkSay(s.say); speechConfig(u, 'en-US', .9 * Math.max(.75, Math.min(1.5, +S.speechRate || 1)));
    let done = false; const fin = () => { if (done) return; done = true; if (K12V && gen === K12V.gen) { K12V.speaking = false; clearTimeout(K12V.tm); K12V.tm = setTimeout(() => k12vNext(gen), after); } };
    u.onend = fin; u.onerror = fin;
    K12V.speaking = true;
    if (!speechPlay(u)) { K12V.speaking = false; K12V.tm = setTimeout(() => k12vNext(gen), s.say.length * 65 + 2200 + (s.think || 0) * 1000); return; }
    K12V.tm = setTimeout(fin, s.say.length * 110 + 5000); // in case the device never reports the end
  } else K12V.tm = setTimeout(() => k12vNext(gen), s.say.length * 65 + 2200 + (s.think || 0) * 1000);
}
A.k12vPlay = () => { if (!K12V) return;
  if (K12V.playing) { k12vStop(); k12vPaint(); return; }
  startVoiceChannel(); rvUnlock(); wantSound(); // stop any other sound first
  if (K12V.i >= K12V.slides.length - 1) K12V.i = 0;
  K12V.gen++; K12V.playing = true; const g = K12V.gen; k12vPaint(); rvReady(...mhPack()).then(() => { if (K12V && g === K12V.gen && K12V.playing) k12vShow(); }); };
A.k12vStep = b => { if (!K12V) return; const was = K12V.playing; k12vStop();
  K12V.i = Math.max(0, Math.min(K12V.slides.length - 1, K12V.i + +b.dataset.d));
  if (was) { K12V.gen++; K12V.playing = true; k12vShow(); } else k12vPaint(); };
A.k12vFull = b => { const e = b.closest('.k12-vid'); if (document.fullscreenElement) { document.exitFullscreen(); return; } if (e.requestFullscreen) e.requestFullscreen().catch(() => e.classList.toggle('k12v-fs')); else e.classList.toggle('k12v-fs'); };
A.k12vPractice = () => { k12vStop(); const b = document.querySelector('[data-act=k12Start]'); if (b) b.click(); };
window.addEventListener('hashchange', () => { if (K12V && K12V.playing) k12vStop(); });
/* Test hook, used by tests/run35-k12video.js only (?k12test). */
if (/[?&]k12test\b/.test(location.search)) {
  Object.assign(window, {k12vSlides, k12vSecs});
  Object.defineProperty(window, 'K12V', {get:() => K12V, configurable:true});
}
const k12vMuted = () => !!S.mutedByMe;
