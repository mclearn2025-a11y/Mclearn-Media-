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
function k12vSlides(c, sk){
  const emo = K12V_EMO[c.sub] || ['⭐'], S = [], E = i => emo[i % emo.length];
  const course = k12CName(c.g, c.sub);
  S.push({kind:'title', emo:E(0), big:sk.t, small:course, say:`${sk.t}. Let's learn it together.`});
  k12vSentences(sk.learn).forEach((s, i) => S.push({kind:'learn', emo:E(i + 1), big:s, say:s}));
  if (sk.spell) sk.spell.forEach(x => S.push({kind:'word', emo:x.emo || '🔤', big:x.w, letters:x.w.toUpperCase().split('').join(' - '), small:x.sen,
    say:`${x.w}. ${x.sen} ${x.w} is spelled ${x.w.toUpperCase().split('').join(', ')}.`}));
  else if (sk.ex) S.push({kind:'ex', emo:'💡', head:'Example', big:k12Plain(sk.ex), say:'Here is an example. ' + k12Speak(sk.ex)});
  if (!sk.read && !sk.spell) {
    let it = null; try { it = k12Set(sk).find(x => !x.passage && !x.hear && !x.spell && (x.typed || (x.ch && x.ch.length > 1))); } catch (_) {}
    if (it) {
      const q = k12Plain(it.q), ans = it.typed ? it.ans : it.ch[it.a];
      S.push({kind:'check', emo:'🤔', head:"Let's check", big:q, pic:it.pic || '', ch:it.typed ? null : it.ch.map(k12Plain), say:`Let's check. ${k12Speak(q)}${it.typed ? '' : ' Is it ' + it.ch.map(x => k12Speak(x)).join(', or ') + '?'} Think about it.`, think:5});
      S.push({kind:'answer', emo:'✅', head:'The answer', big:k12Plain(String(ans)), small:it.why ? k12Plain(it.why) : '', say:`The answer is ${k12Speak(String(ans))}. ${it.why ? k12Speak(it.why) : ''}`});
    }
  }
  if (sk.act) S.push({kind:'act', emo:'🧪', head:'Try it at home', big:k12Plain(sk.act), small:'Do it with an adult nearby.', say:'Try it at home, with an adult nearby. ' + k12Speak(sk.act)});
  S.push({kind:'end', emo:'🌟', big:'Now you try!', small:'Start practice when you are ready.', say:'Great watching! Now you try. Press Start practice when you are ready.'});
  S.forEach(s => { s.say = k12Speak(s.say); });
  return S;
}
function k12vSecs(S){ return Math.round(S.reduce((t, s) => t + s.say.length / 14 + 1.2 + (s.think || 0), 0)); }
function k12vSlideHTML(s, i, n){
  const ch = s.ch ? `<ol class="k12v-ch">${s.ch.map((x, j) => `<li><b>${'ABCD'[j]}</b> ${esc(x)}</li>`).join('')}</ol>` : '';
  return `<div class="k12v-slide k12v-${s.kind}" data-i="${i}">
    <div class="k12v-emo" aria-hidden="true">${s.emo}</div>
    ${s.head ? `<p class="k12v-head">${esc(s.head)}</p>` : ''}
    ${s.pic ? `<div class="k12v-pic">${s.pic}</div>` : ''}
    <p class="k12v-big">${esc(s.big)}</p>${s.letters ? `<p class="k12v-letters">${esc(s.letters)}</p>` : ''}${ch}
    ${s.small ? `<p class="k12v-small">${esc(s.small)}</p>` : ''}
    ${s.kind === 'end' ? `<button class="btn" data-act="k12vPractice">${ico('play')} Start practice</button>` : ''}
    ${s.think ? `<div class="k12v-think" aria-hidden="true"><span></span></div>` : ''}
  </div>`;
}
function k12VidBand(c, sk){
  const key = c.cid + '/' + sk.id;
  if (!K12V || K12V.key !== key) { k12vStop(); K12V = {key, slides:k12vSlides(c, sk), i:0, playing:false, tm:0, gen:0}; }
  const S = K12V.slides, secs = k12vSecs(S), m = Math.max(1, Math.round(secs / 60));
  return `<section class="band k12-vid noprint" aria-labelledby="k12vh"><div class="row" style="justify-content:space-between"><h2 id="k12vh" class="h3">▶ Watch it</h2><span class="small muted">About ${m} minute${m === 1 ? '' : 's'} · ${S.length} pictures</span></div>
    <div class="k12v-stage" data-sub="${esc(c.sub)}" id="k12vstage">${k12vSlideHTML(S[K12V.i], K12V.i, S.length)}
      ${K12V.playing ? '' : `<button class="k12v-bigplay" data-act="k12vPlay" aria-label="Play the video">${ico('play')}</button>`}</div>
    <p class="k12v-cap" id="k12vcap" aria-live="polite">${esc(S[K12V.i].say)}</p>
    <div class="k12v-bar"><button class="btn sm quiet" data-act="k12vStep" data-d="-1" aria-label="Previous picture">⏮</button>
      <button class="btn sm" data-act="k12vPlay" id="k12vpp">${K12V.playing ? '⏸ Pause' : '▶ Play'}</button>
      <button class="btn sm quiet" data-act="k12vStep" data-d="1" aria-label="Next picture">⏭</button>
      <div class="k12v-dots" aria-hidden="true">${S.map((_, j) => `<i class="${j === K12V.i ? 'on' : j < K12V.i ? 'done' : ''}"></i>`).join('')}</div>
      <span class="small muted" id="k12vn">${K12V.i + 1} / ${S.length}</span></div>
    <p class="tiny muted">${soundOn() ? 'The narrator uses your device\'s own voice.' : 'Sound is off, so the video plays with captions. Turn sound on with the speaker button at the top to hear the narrator.'}</p>
  </section>`;
}
function k12vPaint(){
  const st = document.getElementById('k12vstage'); if (!st || !K12V) return false;
  const S = K12V.slides, s = S[K12V.i];
  st.innerHTML = k12vSlideHTML(s, K12V.i, S.length) + (K12V.playing ? '' : `<button class="k12v-bigplay" data-act="k12vPlay" aria-label="Play the video">${ico('play')}</button>`);
  const cap = document.getElementById('k12vcap'); if (cap) cap.textContent = s.say;
  const pp = document.getElementById('k12vpp'); if (pp) pp.textContent = K12V.playing ? '⏸ Pause' : '▶ Play';
  const n = document.getElementById('k12vn'); if (n) n.textContent = `${K12V.i + 1} / ${S.length}`;
  document.querySelectorAll('.k12v-dots i').forEach((d, j) => d.className = j === K12V.i ? 'on' : j < K12V.i ? 'done' : '');
  if (s.think && K12V.playing) { const bar = st.querySelector('.k12v-think span'); if (bar) bar.style.animationDuration = s.think + 's'; }
  return true;
}
function k12vStop(){
  if (!K12V) return; K12V.gen++; clearTimeout(K12V.tm); K12V.playing = false;
  if (K12V.speaking) { K12V.speaking = false; try { speechSynthesis.cancel(); } catch (_) {} }
}
function k12vNext(gen){
  if (!K12V || gen !== K12V.gen || !K12V.playing) return;
  if (K12V.i >= K12V.slides.length - 1) { K12V.playing = false; k12vPaint(); return; }
  K12V.i++; k12vShow();
}
function k12vShow(){
  if (!K12V || !k12vPaint()) { k12vStop(); return; }
  if (!K12V.playing) return;
  const s = K12V.slides[K12V.i], gen = K12V.gen, after = 700 + (s.think || 0) * 1000;
  clearTimeout(K12V.tm);
  const canSpeak = soundOn() && DEV.speech && 'speechSynthesis' in window && typeof SpeechSynthesisUtterance !== 'undefined';
  if (canSpeak) {
    try { speechSynthesis.cancel(); } catch (_) {}
    const u = new SpeechSynthesisUtterance(s.say); speechConfig(u, 'en-US', .9 * Math.max(.75, Math.min(1.5, +S.speechRate || 1)));
    let done = false; const fin = () => { if (done) return; done = true; if (K12V && gen === K12V.gen) { K12V.speaking = false; clearTimeout(K12V.tm); K12V.tm = setTimeout(() => k12vNext(gen), after); } };
    u.onend = fin; u.onerror = fin;
    K12V.speaking = true;
    if (!speechPlay(u)) { K12V.speaking = false; K12V.tm = setTimeout(() => k12vNext(gen), s.say.length * 65 + 2200 + (s.think || 0) * 1000); return; }
    K12V.tm = setTimeout(fin, s.say.length * 110 + 5000); // in case the device never reports the end
  } else K12V.tm = setTimeout(() => k12vNext(gen), s.say.length * 65 + 2200 + (s.think || 0) * 1000);
}
A.k12vPlay = () => { if (!K12V) return;
  if (K12V.playing) { k12vStop(); k12vPaint(); return; }
  startVoiceChannel(); // stop any other sound first
  if (K12V.i >= K12V.slides.length - 1) K12V.i = 0;
  K12V.gen++; K12V.playing = true; k12vShow(); };
A.k12vStep = b => { if (!K12V) return; const was = K12V.playing; k12vStop();
  K12V.i = Math.max(0, Math.min(K12V.slides.length - 1, K12V.i + +b.dataset.d));
  if (was) { K12V.gen++; K12V.playing = true; k12vShow(); } else k12vPaint(); };
A.k12vPractice = () => { k12vStop(); const b = document.querySelector('[data-act=k12Start]'); if (b) b.click(); };
window.addEventListener('hashchange', () => { if (K12V && K12V.playing) k12vStop(); });
/* Test hook, used by tests/run35-k12video.js only (?k12test). */
if (/[?&]k12test\b/.test(location.search)) {
  Object.assign(window, {k12vSlides, k12vSecs});
  Object.defineProperty(window, 'K12V', {get:() => K12V, configurable:true});
}
