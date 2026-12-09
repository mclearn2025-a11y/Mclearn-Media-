/* ===================== Device adaptation =====================
   Follows each learner's own device: text size, voices, volume and mute, screen sleep,
   network state, install method, keyboard, touch and vibration. No external services. */
const DEV = (() => {
  const ua = navigator.userAgent || '', touchMac = navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1;
  return {
    ios: /iPhone|iPad|iPod/.test(ua) || touchMac, android: /Android/i.test(ua), mac: /Macintosh/.test(ua) && !touchMac,
    safari: /Safari/.test(ua) && !/Chrome|Chromium|CriOS|FxiOS|EdgiOS|Edg\/|SamsungBrowser/.test(ua), firefox: /Firefox|FxiOS/.test(ua),
    installed: () => !!((window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true),
    speech: 'speechSynthesis' in window && 'SpeechSynthesisUtterance' in window,
    wake: 'wakeLock' in navigator, vibrate: typeof navigator.vibrate === 'function',
    lang: (navigator.languages && navigator.languages[0]) || navigator.language || 'en-US'
  };
})();
const mq = q => !!(window.matchMedia && matchMedia(q).matches);
function applyTextSize(){ const d = document.documentElement; if (S.textSize === 'large' || S.textSize === 'xlarge') d.dataset.text = S.textSize; else delete d.dataset.text; }

/* ---- Read aloud: the device's own voices; volume and mute stay with the device ---- */
const SPK = {on:false, paused:false, q:[], i:0, hash:'', gen:0, collect:null};
function voiceList(){
  if (!DEV.speech) return [];
  const all = speechSynthesis.getVoices(), en = all.filter(v => /^en([-_]|$)/i.test(v.lang));
  return (en.length ? en : all).slice().sort((a, b) => (b.localService - a.localService) || a.name.localeCompare(b.name));
}
const sentences = t => (String(t).replace(/\s+/g, ' ').trim().match(/[^.!?;:]+[.!?;:]*["')\]]*\s*|.+$/g) || [])
  .reduce((out, s) => { const last = out[out.length - 1]; if (last && (last + s).length < 220) out[out.length - 1] = last + s; else out.push(s); return out; }, []);
function speakStart(collect){
  if (!DEV.speech) return;
  speechSynthesis.cancel(); SPK.gen++;
  SPK.collect = collect; SPK.hash = location.hash; SPK.q = [];
  collect().forEach((el, b) => sentences((el.innerText || el.textContent).replace(/\s*\n+\s*/g, '. ')).forEach(text => text.trim() && SPK.q.push({b, text})));
  SPK.i = 0; SPK.on = true; SPK.paused = false; speakNext(); syncSpeak(); syncWake();
}
function speakNext(){
  const g = SPK.gen;
  document.querySelectorAll('.speaking').forEach(e => e.classList.remove('speaking'));
  if (!SPK.on || SPK.paused) return;
  if (SPK.i >= SPK.q.length) { speakStop(); return; }
  const item = SPK.q[SPK.i], el = SPK.collect()[item.b];
  if (el) { el.classList.add('speaking'); const r = el.getBoundingClientRect(); if (r.top < 70 || r.bottom > innerHeight - 70) el.scrollIntoView({block:'center', behavior:mq('(prefers-reduced-motion: reduce)') ? 'auto' : 'smooth'}); }
  const u = new SpeechSynthesisUtterance(item.text);
  const v = S.voice && speechSynthesis.getVoices().find(x => x.voiceURI === S.voice), lt = el && el.closest('[lang]'), lg = ((lt && lt.getAttribute('lang')) || 'en').toLowerCase();
  if (lg.startsWith('es')) { const sv = v && /^es/i.test(v.lang) ? v : speechSynthesis.getVoices().find(x => /^es/i.test(x.lang)); if (sv) { u.voice = sv; u.lang = sv.lang; } else u.lang = 'es-US'; }   // Spanish text: a Spanish voice
  else if (v) { u.voice = v; u.lang = v.lang; } else u.lang = /^en/i.test(DEV.lang) ? DEV.lang : 'en-US';
  u.rate = S.speechRate; // volume is never set: the device's own volume and mute apply
  u.onend = () => { if (g !== SPK.gen) return; SPK.i++; speakNext(); };
  u.onerror = e => { if (g !== SPK.gen || /interrupted|canceled/.test(e.error)) return; speakStop(); toast('This device could not read aloud. Check its speech or text-to-speech settings.'); };
  speechSynthesis.speak(u);
}
function speakPause(){ SPK.gen++; SPK.paused = true; speechSynthesis.cancel(); document.querySelectorAll('.speaking').forEach(e => e.classList.remove('speaking')); syncSpeak(); syncWake(); }
function speakResume(){ SPK.paused = false; SPK.gen++; speakNext(); syncSpeak(); syncWake(); }
function speakStop(){ if (DEV.speech) { SPK.gen++; speechSynthesis.cancel(); } SPK.on = false; SPK.paused = false; document.querySelectorAll('.speaking').forEach(e => e.classList.remove('speaking')); syncSpeak(); syncWake(); }
const lessonBlocks = () => [...document.querySelectorAll('#main article.reading :is(h1, .objective, h2, p, li)')]
  .filter(e => !e.closest('#qc, .row, .objective p') && !e.classList.contains('sr') && !e.classList.contains('tiny') && !(e.closest('.objective') && e !== e.closest('.objective')));
const questionBlocks = () => [document.querySelector('#main .qtext'), ...document.querySelectorAll('#main .opts .opt')].filter(Boolean);
const PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>';
function speakBar(){
  const rates = [[0.75,'Slower'],[1,'Normal speed'],[1.25,'Faster'],[1.5,'Fast'],[1.75,'Fastest']];
  const sel = `<label class="sr" for="spRate">Reading speed</label><select id="spRate" data-act="rate" style="width:auto">${rates.map(([v, t]) => `<option value="${v}" ${+S.speechRate === v ? 'selected' : ''}>${t}</option>`).join('')}</select>`;
  if (!SPK.on) return `<button class="btn sm quiet" data-act="listen">${PLAY}Listen to this lesson</button>${sel}`;
  return `${SPK.paused ? `<button class="btn sm" data-act="spResume">${PLAY}Resume</button>` : '<button class="btn sm" data-act="spPause">Pause</button>'}<button class="btn sm quiet" data-act="spStop">Stop</button>${sel}<span class="tiny muted" role="status">${SPK.paused ? 'Paused' : 'Reading aloud'}</span>`;
}
function syncSpeak(){ const bar = document.getElementById('speak'); if (bar) bar.innerHTML = speakBar(); const q = document.querySelector('.qread'); if (q) q.textContent = SPK.on ? 'Stop reading' : 'Read question aloud'; }

/* ---- Keep the screen awake during timed exams and while listening ---- */
let WL = null, WLbusy = false;
function syncWake(){
  if (!DEV.wake) return;
  const want = S.keepAwake && document.visibilityState === 'visible' && ((P && P.exam && !P.done) || (SPK.on && !SPK.paused));
  if (want && !WL && !WLbusy) { WLbusy = true; navigator.wakeLock.request('screen').then(l => { WL = l; l.addEventListener('release', () => { WL = null; }); }).catch(() => {}).finally(() => { WLbusy = false; }); }
  if (!want && WL) { WL.release().catch(() => {}); WL = null; }
}
document.addEventListener('visibilitychange', syncWake);

/* ---- Timed exam: five-minute warning, with vibration where the device allows it ---- */
let warned = '';
setInterval(() => {
  if (!P || !P.exam || P.done) return;
  const k = P.exam.sec + ':' + P.exam.secStart, t = secLeft();
  if (t > 0 && t <= 300 && warned !== k) { warned = k; toast('5 minutes left in this section.'); if (S.vibrate && DEV.vibrate) try { navigator.vibrate([200, 100, 200]); } catch (e) {} }
}, 1000);

/* ---- Online and offline ---- */
function netState(){ document.documentElement.classList.toggle('offline', navigator.onLine === false); }
addEventListener('online', () => { netState(); toast('You are back online.'); });
addEventListener('offline', () => { netState(); toast('You are offline. Lessons you have opened still work, and progress keeps saving on this device.'); });

/* ---- Install on any platform ---- */
let installEvt = null;
addEventListener('beforeinstallprompt', e => { e.preventDefault(); installEvt = e; if (location.hash === '#preferences') redraw(); });
addEventListener('appinstalled', () => { installEvt = null; document.documentElement.classList.add('installed'); toast('Installed. Open McLearn Media from your home screen, dock or app list.'); });
function installHelp(){
  if (DEV.installed()) return '<p class="ok">You are using the installed app. It opens from your home screen, dock or app list and works offline.</p>';
  if (installEvt) return '<p>Add McLearn Media to this device as an app, with its own icon and window. It works offline.</p><button class="btn" data-act="install">Install the app</button>';
  if (DEV.ios) return '<p><b>iPhone or iPad:</b> tap the <b>Share</b> button, then <b>Add to Home Screen</b>. This works in Safari, and in Chrome and Edge on iOS 16.4 or later.</p>';
  if (DEV.mac && DEV.safari) return '<p><b>Safari on a Mac:</b> choose <b>File</b>, then <b>Add to Dock</b> (macOS Sonoma or later).</p>';
  if (DEV.firefox && DEV.android) return '<p><b>Firefox on Android:</b> open the menu (⋮), then choose <b>Install</b> or <b>Add to Home screen</b>.</p>';
  if (DEV.firefox) return '<p>Firefox on computers may not offer to install web apps. Bookmark this page, or open it in Chrome or Edge and choose <b>Install</b>. It still works offline here after your first visit.</p>';
  return '<p>Look for the <b>Install</b> icon at the right end of the address bar, or open the browser menu and choose <b>Install app</b> or <b>Add to Home screen</b>. This works in Chrome, Edge and Samsung Internet on Windows, Mac, Linux, Chromebook and Android.</p>';
}

/* ---- Settings: "This device" ---- */
function deviceSettings(){
  const vs = voiceList(), sys = [mq('(prefers-color-scheme: dark)') ? 'dark appearance' : 'light appearance'];
  if (mq('(prefers-reduced-motion: reduce)')) sys.push('reduced motion');
  if (mq('(prefers-contrast: more)')) sys.push('higher contrast');
  if (mq('(forced-colors: active)')) sys.push('high contrast colors');
  sys.push(mq('(pointer: coarse)') ? 'touch screen' : 'mouse or trackpad');
  return `<section class="band"><h2>This device</h2>
  <p class="muted small">McLearn Media follows this device's own settings. Right now it is using: ${esc(sys.join(', '))}, and ${esc(DEV.lang)} for dates and times.</p>
  <div class="form"><div><label for="tsz">Text size</label><select id="tsz" data-act="textSize">${opt('device', S.textSize, 'Match my device')}${opt('large', S.textSize, 'Larger')}${opt('xlarge', S.textSize, 'Largest')}</select>
  <p class="tiny muted" style="margin-top:6px">Your device's text size and zoom always apply too.</p></div>
  ${DEV.speech ? `<div><label for="vc">Read-aloud voice</label><select id="vc" data-act="voice">${opt('', S.voice, 'My device default')}${vs.map(v => opt(v.voiceURI, S.voice, v.name + ' (' + v.lang + ')')).join('')}</select></div>
  <div><label for="rt">Read-aloud speed</label><select id="rt" data-act="rate">${[[0.75,'Slower'],[1,'Normal'],[1.25,'Faster'],[1.5,'Fast'],[1.75,'Fastest']].map(([v, t]) => `<option value="${v}" ${+S.speechRate === v ? 'selected' : ''}>${t}</option>`).join('')}</select></div>` : ''}</div>
  ${DEV.speech ? `<p class="small" style="margin-top:12px">Read-aloud uses the voices installed on this device and follows its volume buttons, mute switch and audio output, including headphones and Bluetooth. Add more voices in your device's speech or text-to-speech settings.</p><button class="btn sm quiet" data-act="testVoice">${PLAY}Test the voice</button>`
    : '<p class="small muted" style="margin-top:12px">This browser does not offer read-aloud. Most current browsers on phones, tablets and computers do.</p>'}
  ${DEV.wake ? `<label class="check"><input type="checkbox" data-act="keepAwake" ${S.keepAwake ? 'checked' : ''}><span>Keep the screen on during timed exams and while listening</span></label>` : ''}
  ${DEV.vibrate ? `<label class="check"><input type="checkbox" data-act="vibrate" ${S.vibrate ? 'checked' : ''}><span>Vibrate for the 5-minute exam warning (follows your device's vibration settings)</span></label>` : ''}
  <h3 style="margin-top:18px">Install as an app</h3>${installHelp()}</section>`;
}

/* ---- Actions ---- */
Object.assign(A, {
  textSize(t){ S.textSize = t.value; save(); applyTextSize(); },
  voice(t){ S.voice = t.value; save(); },
  rate(t){ S.speechRate = +t.value; save(); document.querySelectorAll('[data-act=rate]').forEach(s => s.value = t.value); if (SPK.on && !SPK.paused) { speakPause(); speakResume(); } },
  keepAwake(t){ S.keepAwake = t.checked; save(); syncWake(); },
  vibrate(t){ S.vibrate = t.checked; save(); if (t.checked && DEV.vibrate) try { navigator.vibrate(120); } catch (e) {} },
  install(){ if (!installEvt) return; const e = installEvt; installEvt = null; e.prompt(); Promise.resolve(e.userChoice).catch(() => {}).then(() => redraw()); },
  listen(){ speakStart(lessonBlocks); },
  spPause(){ speakPause(); }, spResume(){ speakResume(); }, spStop(){ speakStop(); },
  readQ(){ if (SPK.on) speakStop(); else speakStart(questionBlocks); },
  testVoice(){ speakStop(); const t = document.createElement('p'); t.textContent = `Hello${S.name ? ' ' + S.name : ''}. This is how McLearn lessons sound on this device.`; speakStart(() => [t]); }
});

/* ---- After every screen is drawn ---- */
function afterRender(){
  if (SPK.on && location.hash !== SPK.hash) speakStop();
  if (DEV.speech) {
    const art = document.querySelector('#main article.reading'), h1 = art && art.querySelector('h1');
    if (h1 && /^#lesson-/.test(location.hash) && !document.getElementById('speak')) h1.insertAdjacentHTML('afterend', `<div class="speak noprint" id="speak">${speakBar()}</div>`);
    const q = document.querySelector('#main .qtext');
    if (q && !document.querySelector('.qread')) q.insertAdjacentHTML('afterend', `<button class="btn sm quiet qread noprint" data-act="readQ">${SPK.on ? 'Stop reading' : 'Read question aloud'}</button>`);
    if (SPK.on && !SPK.paused) { const it = SPK.q[SPK.i], el = it && SPK.collect()[it.b]; if (el) el.classList.add('speaking'); }
  }
  syncWake();
  helpAfterRender();
  if (typeof coachAfterRender === 'function') coachAfterRender();
  if (typeof scienceAfterRender === 'function') scienceAfterRender();
  if (typeof qualityAfterRender === 'function') qualityAfterRender();
  if (typeof extraAfterRender === 'function') extraAfterRender();
  if (typeof i18nAfterRender === 'function') i18nAfterRender();   // last: translates the finished screen
}
if (DEV.speech && speechSynthesis.addEventListener) speechSynthesis.addEventListener('voiceschanged', () => { if (location.hash === '#preferences' && !document.activeElement.closest('select')) redraw(); });
addEventListener('pagehide', () => { if (SPK.on) speakStop(); });
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') { if ($('#side').classList.contains('open')) { closeMenu(); $('#menuBtn').focus(); } else if (SPK.on) speakStop(); }
  if (/INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || e.altKey || e.ctrlKey || e.metaKey) return;
  if (P && P.exam && !P.done && location.hash.startsWith('#practice-') && (e.key === 'ArrowRight' || e.key === 'ArrowLeft')) {
    const b = document.querySelector(`[data-act=examMove][data-d="${e.key === 'ArrowRight' ? 1 : -1}"]`); if (b && !b.disabled) { e.preventDefault(); b.click(); }
  }
});
if (DEV.installed()) document.documentElement.classList.add('installed');
netState();

/* Play a listening item. Lines that start with a speaker label are read in turn; when the device has a second
   English voice, the second speaker uses it, so a conversation sounds like two people. */
Object.assign(A, {
  playAudio(b){
    if (!DEV.speech) return;
    speakStop(); speechSynthesis.cancel();
    const parts = b.dataset.a.split(/(?=\b(?:Teacher|Student(?: \d)?|Parent|Colleague|Counselor|Speaker):)/).map(x => x.trim()).filter(Boolean);
    const vs = voiceList(), mine = S.voice && vs.find(v => v.voiceURI === S.voice), v1 = mine || vs[0], v2 = vs.find(v => v !== v1 && v.lang === (v1 && v1.lang)) || vs.find(v => v !== v1) || v1, who = [];
    parts.forEach(p => { const m = p.match(/^([A-Z][a-z]+(?: \d)?):\s*/), name = m ? m[1] : '', text = (m ? p.slice(m[0].length) : p).replace(/\[[^\]]*\]/g, ' ').replace(/\.\.\./g, ', ');
      if (name && !who.includes(name)) who.push(name);
      const u = new SpeechSynthesisUtterance(text), v = who.indexOf(name) % 2 === 1 ? v2 : v1;
      if (v) { u.voice = v; u.lang = v.lang; } else u.lang = 'en-US';
      u.rate = Math.min(1, S.speechRate || 1); speechSynthesis.speak(u); });
    b.textContent = '▶ Play it again';
  }
});
