/* ===================== McLearn Voice and the way to learn (clearvoice.js) =====================
   1. McLearn Voice: lessons are recorded ahead of time in one clear, natural voice, so every phone and computer hears the
      same thing. The recordings are made by tools/learning-hq/voice/ (Kokoro, voice "af_heart", Apache 2.0) and added to
      learn/voice/ when the site is published. voice/index.json lists the courses that have them. Each lesson is one file of
      short clips; voice/<course>.json says where each sentence sits, by rvKey(text). If a sentence changed, or a file cannot
      load, the device's own voice reads it, so nothing goes silent.
   2. The way to learn: "Animated teacher" opens a lesson on the talking slides, "Text" opens it on the words (S.learnMode).
   3. "Listen to this lesson" reads only the lesson: no menus, buttons or settings (lessonBlocks in device.js uses rdText). */
const VREC = {idx:null, course:{}, packs:new Map(), clips:null, au:null, url:'', u:null, gen:0, loadGen:0};
const rvNorm = t => String(t == null ? '' : t).replace(/[“”]/g, '"').replace(/[‘’]/g, "'").replace(/\s+/g, ' ').trim();
function rvKey(t){ t = rvNorm(t); let a = 0x811c9dc5, b = 0x2545f491; for (let i = 0; i < t.length; i++) { const c = t.charCodeAt(i); a = Math.imul(a ^ c, 0x01000193); b = Math.imul(b ^ (c + i), 0x5bd1e995); b ^= b >>> 13; } return (a >>> 0).toString(36) + (b >>> 0).toString(36); }
const rvOn = (choice=S.voice) => choice === '' || choice == null;
const rvJSON = u => fetch(u).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });
function rvIndex(){ if (!VREC.idx) VREC.idx = rvJSON('voice/index.json').catch(() => { VREC.idx = null; return {courses:[]}; }); return VREC.idx; }
/* Load one lesson's recording. Always resolves; false means the device voice will read. */
async function rvLoad(slug, i, g=++VREC.loadGen){
  VREC.clips=null;
  if (!rvOn() || !slug || !soundOn()) return false;
  const active=()=>g===VREC.loadGen&&soundOn()&&rvOn(), id=slug+'-'+i;
  if(VREC.packs.has(id)){if(!active())return false;VREC.clips=VREC.packs.get(id);return true;}
  try {
    const x=await rvIndex();if(!active()||!Array.isArray(x.courses)||!x.courses.includes(slug))return false;
    const c=VREC.course[slug]=VREC.course[slug]||await rvJSON(`voice/${slug}.json?v=${encodeURIComponent(x.v||'')}`), L=c.lessons[i];
    if(!active()||!L)return false;
    const r=await fetch('voice/'+L.f);if(!r.ok||!active())return false;
    const p={buf:await r.arrayBuffer(),k:L.k};if(!active())return false;
    VREC.packs.set(id,p);while(VREC.packs.size>3)VREC.packs.delete(VREC.packs.keys().next().value);
    VREC.clips=p;return true;
  }catch(_){return false;}
}
async function rvReady(slug,i){
  const g=++VREC.loadGen;let timer;
  try {return await Promise.race([rvLoad(slug,i,g),new Promise(r=>{timer=setTimeout(()=>{if(g===VREC.loadGen){VREC.loadGen++;VREC.clips=null;}r(false);},12000);})]);}
  finally {clearTimeout(timer);}
}
/* Phones only allow sound that starts from a tap, so the tap wakes the player with a silent clip and the lesson then uses it. */
function rvUnlock(){
  if (!soundOn() || typeof Audio === 'undefined') return; if (!VREC.au) { VREC.au = new Audio(); VREC.au.preload = 'auto'; }
  if (VREC.awake) return; const n = 400, v = new DataView(new ArrayBuffer(44 + n)), w = (o, s) => [...s].forEach((c, k) => v.setUint8(o + k, c.charCodeAt(0)));
  w(0, 'RIFF'); v.setUint32(4, 36 + n, true); w(8, 'WAVEfmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, 8000, true); v.setUint32(28, 8000, true); v.setUint16(32, 1, true); v.setUint16(34, 8, true); w(36, 'data'); v.setUint32(40, n, true); for (let k = 0; k < n; k++) v.setUint8(44 + k, 128);
  const u = URL.createObjectURL(new Blob([v.buffer], {type:'audio/wav'})); VREC.au.src = u; const p = VREC.au.play(); if (p) p.then(() => { VREC.awake = true; }, () => {}).finally(() => { if (VREC.url !== u) URL.revokeObjectURL(u); });
}
/* Play an utterance from the recording. Returns false when there is no clip for it. */
function rvPlay(u){
  if(!soundOn())return false;
  const p=VREC.clips, at=p&&u._rv&&/^en(?:-|$)/i.test(u.lang||'en')&&p.k&&p.k[rvKey(u.text)];
  if(!at||!Number.isInteger(at[0])||!Number.isInteger(at[1])||at[0]<0||at[1]<=0||at[0]+at[1]>p.buf.byteLength||typeof Audio==='undefined')return false;
  if (!VREC.au) VREC.au = new Audio();
  const au = VREC.au, g = ++VREC.gen, old = VREC.url; VREC.url = URL.createObjectURL(new Blob([p.buf.slice(at[0], at[0] + at[1])], {type:'audio/mpeg'})); VREC.u = u;
  const done=f=>{if(g!==VREC.gen||VREC.u!==u)return;VREC.u=null;f();};
  au.onended = () => done(() => u.onend && u.onend({}));
  const fail = () => done(() => { if (!speechDevice(u) && u.onerror) u.onerror({error:'audio'}); });
  au.onerror=fail;au.src=VREC.url;au.preservesPitch=true;au.defaultPlaybackRate=au.playbackRate=u._rv;au.muted=false;au.volume=1;
  try{const pr=au.play();if(pr&&pr.catch)pr.catch(fail);}catch(_){fail();}
  if(old)setTimeout(()=>URL.revokeObjectURL(old),500);
  if(window.MLAccess)MLAccess.caption(u.text);
  return true;
}
function rvStop(){const u=VREC.u;VREC.gen++;VREC.loadGen++;VREC.u=null;if(VREC.au){VREC.au.onended=null;VREC.au.onerror=null;VREC.au.pause();}if(u&&u.onerror)u.onerror({error:'canceled'});}
/* "Preview voice" plays a real sample of the recording. */
async function rvSample(){
  const g=++VREC.loadGen, token=soundEpoch, active=()=>g===VREC.loadGen&&token===soundEpoch&&soundOn()&&rvOn();
  try{
    const r=await fetch('brand/voice-sample.mp3');if(!r.ok)throw Error('sample unavailable');
    const buf=await r.arrayBuffer();if(!active())return;
    const u=speechConfig(mkSay('Welcome to McLearn Media. Let’s learn something new today, at your own pace.'),'en-US');
    VREC.clips={buf,k:{[rvKey(u.text)]:[0,buf.byteLength]}};
    if(!rvPlay(u))throw Error('sample unavailable');
  }catch(_){if(!active())return;VREC.clips=null;toast(tx('Recorded sample unavailable. Playing the device voice instead.','Muestra grabada no disponible. Se usará la voz del dispositivo.'));const u=speechConfig(mkSay('Welcome to McLearn Media. Let’s learn something new today.'),'en-US',+S.speechRate||1,'@natural');if(!speechDevice(u))toast('Voice unavailable. Choose a device voice.');}
}
const rvSpeaking = () => !!VREC.u;
/* Stop every reading voice: the recording and the device's. */
function hushVoice(){ rvStop(); if ('speechSynthesis' in window) try { speechSynthesis.cancel(); } catch (_) {} }
const mkSay = t => DEV.speech ? new SpeechSynthesisUtterance(t) : {text:t};
/* A tap on Play or Listen means "I want to hear it", unless the learner turned sound off themselves. */
function wantSound(){ if (!soundOn() && !S.mutedByMe) { setSound(true); toast(tx('Sound is on.', 'El sonido está activado.')); } }
/* The words of one block, without tap-to-see definitions and screen-reader extras. */
function rdText(el){ const c = el.cloneNode(true); c.querySelectorAll('.term-def,.sr,svg,button:not(.term-btn)').forEach(x => x.remove()); return c.textContent.replace(/\s+/g, ' ').replace(/ — /g, ': ').trim(); }
/* Everything this lesson can say in a recording, for tools/learning-hq/voice/script.js. */
/* Once: move everyone to the McLearn Voice. A device voice can still be picked again afterwards. */
function voiceMove(){if(!S.rvSet){S.rvSet=1;save();}} // Keep the learner's existing choice, including named or personal voices.
window.voiceScript = () => { const m = location.hash.match(/^#lesson-(.+)-(\d+)$/), c = m && bySlug(m[1]), i = m && +m[2]; if (!c || !c.lessons[i] || c.lessons[i].lang === 'es') return null; const out = {};
  [...lessonVideoSlides(c, i).map(s => s.say), ...lessonBlocks().map(rdText)].forEach(t => sentences(t).forEach(s => { s = rvNorm(s); if (s) out[rvKey(s)] = s; })); return {slug:c.slug, i, say:out}; };

/* ---------- Animated teacher or text ---------- */
const LMODES = [['anim', 'video', ['Animated teacher', 'Maestro animado'], ['Your teacher talks you through moving slides.', 'Tu maestro te explica con diapositivas animadas.']], ['text', 'book', ['Text', 'Texto'], ['Read at your own pace. Tap Listen to hear it.', 'Lee a tu ritmo. Toca Escuchar para oírlo.']]];
function lmBar(){
  const pick = !S.learnMode;
  return `<section class="lm${pick ? ' lm-pick' : ''} noprint" aria-labelledby="lmh"><h2 id="lmh"${pick ? '' : ' class="sr"'}>${esc(tx('How do you want to learn?', '¿Cómo quieres aprender?'))}</h2><div class="lm-row" role="group" aria-labelledby="lmh">${LMODES.map(([k, ic, t, d]) => `<button type="button" data-act="learnMode" data-k="${k}" aria-pressed="${S.learnMode === k}">${ico(ic)}<span><b>${esc(tx(t[0], t[1]))}</b>${pick ? `<small>${esc(tx(d[0], d[1]))}</small>` : ''}</span></button>`).join('')}</div>${pick ? `<p class="small muted">${esc(tx('You can switch any time.', 'Puedes cambiar cuando quieras.'))}</p>` : ''}</section>`;
}
Object.assign(A, {
  learnMode(b){ const k = b.dataset.k === 'text' ? 'text' : 'anim'; S.learnMode = k; save(); if (typeof window.stopLessonMedia === 'function') window.stopLessonMedia(); if (SPK.on) speakStop(); VC.step = k === 'text' ? 'learn' : 'watch'; redraw();
    const f = document.querySelector(`.lm [data-k="${k}"]`); if (f) f.focus({preventScroll:true});
    if (k === 'anim') { const o = document.querySelector('#main [data-act="svOpen"]'); if (o) { A.svOpen(o); const v = document.getElementById('sv'); if (v) v.scrollIntoView({block:'start'}); } } },
  learnModeSet(t){ S.learnMode = ['anim', 'text'].includes(t.value) ? t.value : ''; save(); }
});
