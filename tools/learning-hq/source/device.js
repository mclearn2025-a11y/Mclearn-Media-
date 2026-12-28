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
/* Voice Studio: choose a high-quality available voice, a narration preset, or a named device voice.
   Presets use the device/browser voice engine, not a paid service or a cloned voice. */
const DEVICE_VOICE='@device';
const VOICE_PRESETS=Object.freeze({
  '':{label:'McLearn Voice · recorded standard',rate:.94,pitch:1,recorded:true,rank:0},
  '@natural':{label:'Natural device voice · recommended',rate:.94,pitch:1,rank:0},
  '@calm':{label:'Calm tutor · slower device voice',rate:.86,pitch:1,rank:1},
  '@clear':{label:'Clear coach · alternate device voice',rate:1,pitch:1,rank:2},
  '@offline':{label:'Offline voice · on this device',rate:.94,pitch:1,rank:0}
});
const isVoicePreset=k=>Object.prototype.hasOwnProperty.call(VOICE_PRESETS,k);
const soundOn=()=>S.soundEnabled===true;
let soundEpoch=0;
const retainDeviceAudio=d=>({...d,voice:S.voice,speechRate:S.speechRate,soundEnabled:S.soundEnabled,langs:{...(d.langs||{}),voice:(S.langs&&S.langs.voice)||{}}});
const voiceLang=x=>String(x||'').replace(/_/g,'-').toLowerCase();
const voiceBase=x=>voiceLang(x).split('-')[0];
function voiceList(){
  if (!DEV.speech) return [];
  try{return (speechSynthesis.getVoices()||[]).filter(v=>v&&v.voiceURI&&v.lang).slice().sort((a,b)=>(Number(!!b.localService)-Number(!!a.localService))||String(a.name).localeCompare(String(b.name))||String(a.voiceURI).localeCompare(String(b.voiceURI)));}catch(_){return [];}
}
function voiceQuality(v){
  const name=String(v.name||'')+' '+String(v.voiceURI||'');
  // Avoid novelty/robot effects in automatic narration. Named choices are always honored.
  if(/\b(?:albert|bad news|bahh|bells|boing|bubbles|cellos|good news|jester|junior|kathy|organ|pipe organ|superstar|trinoids|whisper|wobble|zarvox|robot|espeak|compact)\b/i.test(name))return -80;
  if(/\b(?:personal voice)\b/i.test(name))return -20; // never select a user's personal voice without their choice
  if(/\b(?:neural|natural|premium|enhanced|studio|waveform)\b/i.test(name))return 100;
  if(/\b(?:google|microsoft.*online)\b/i.test(name))return 75;
  if(/\b(?:samantha|ava|allison|susan|serena|daniel|tom|zoe|nicky|karen|moira|tessa|fiona|alex)\b/i.test(name))return 45;
  return 0;
}
function resolveVoice(language='en-US',choice=S.voice,exclude=''){
  const lang=voiceLang(language),base=voiceBase(lang);
  const all=voiceList().filter(v=>voiceBase(v.lang)===base&&v.voiceURI!==exclude);
  const available=all.filter(v=>navigator.onLine!==false||v.localService);
  if(!available.length)return null;
  const exact=v=>voiceLang(v.lang)===lang;
  const chosen=available.find(v=>v.voiceURI===choice);if(chosen)return chosen;
  if(choice===DEVICE_VOICE){const d=available.find(v=>v.default&&exact(v))||available.find(v=>v.default);if(d)return d;}
  const candidates=choice==='@offline'?available.filter(v=>v.localService):available;
  if(!candidates.length)return null;
  const score=v=>voiceQuality(v)+(exact(v)?35:0)+(v.localService?12:0)+(v.default?4:0);
  // Never offer a personal or novelty voice as an automatic alternate. Duplicate
  // identities are removed; a preset never promises a voice the device lacks.
  const ranked=candidates.filter(v=>voiceQuality(v)>=0).sort((a,b)=>score(b)-score(a)||String(a.name).localeCompare(String(b.name))||String(a.voiceURI).localeCompare(String(b.voiceURI)));
  const good=ranked.filter(v=>voiceQuality(v)>=45), pool=good.length?good:ranked;
  if(!pool.length)return null;
  const unique=pool.filter((v,i)=>pool.findIndex(x=>voiceLang(x.lang)===voiceLang(v.lang)&&String(x.name).toLowerCase()===String(v.name).toLowerCase())===i);
  const rank=isVoicePreset(choice)?VOICE_PRESETS[choice].rank:0;
  return unique[rank]||unique[0]||null;
}
function speechConfig(u, language='en-US', rate=+S.speechRate||1, choice=S.voice){
  const lang=String(language||'en-US').replace(/_/g,'-'),v=resolveVoice(lang,choice);
  const profile=isVoicePreset(choice)?VOICE_PRESETS[choice]:{rate:1,pitch:1};
  if(v)u.voice=v;u.lang=v?v.lang:lang;
  u._rv=rvOn(choice)?Math.max(.5,Math.min(2,Number(rate)||1)):0; // only the standard uses recorded audio
  u.rate=Math.max(.5,Math.min(2,(Number(rate)||1)*profile.rate));u.pitch=profile.pitch;u.volume=soundOn()?1:0;
  // Offline-only mode must not invoke the default remote speech engine if no local voice exists.
  u._hqVoiceUnavailable=!v&&(choice==='@offline'||navigator.onLine===false||voiceList().length>0);
  return u;
}
function speechPlay(u){
  if(!soundOn())return false;
  return rvPlay(u)||speechDevice(u);
}
function speechDevice(u){
  if(!DEV.speech||!soundOn()||u._hqVoiceUnavailable)return false;
  try{u.volume=1;speechSynthesis.speak(u);return true;}catch(_){return false;}
}
function requireSound(){if(soundOn())return true;toast('Sound is off. Turn sound on using the speaker button at the top.');return false;}
function voiceOptions(selected=S.voice,lang=''){
  const vs=voiceList().filter(v=>!lang||voiceBase(v.lang)===voiceBase(lang));
  const known=isVoicePreset(selected)||selected===DEVICE_VOICE||vs.some(v=>v.voiceURI===selected);
  const label=v=>v.name+' ('+v.lang+')'+(v.localService?' · on device':' · provider voice')+(voiceQuality(v)>=75?' · high-quality candidate':'');
  const lng=lang||(typeof esUI==='function'&&esUI()?'es-US':'en-US');
  const presetLabel=(k,v)=>{if(v.recorded)return v.label;const a=resolveVoice(lng,k);return v.label+(a?' — '+a.name:' — not available yet');};
  const own=vs.filter(v=>/\bpersonal voice\b/i.test(v.name+' '+v.voiceURI)), other=vs.filter(v=>!own.includes(v));
  return '<optgroup label="McLearn and natural presets">'+Object.entries(VOICE_PRESETS).map(([k,v])=>opt(k,selected,presetLabel(k,v))).join('')+'</optgroup>'+
    '<optgroup label="Your device and browser">'+opt(DEVICE_VOICE,selected,'Device default')+(!known?opt(selected,selected,'Saved voice (not currently available)'):'')+other.map(v=>opt(v.voiceURI,selected,label(v))).join('')+'</optgroup>'+
    (own.length?'<optgroup label="Your personal voices">'+own.map(v=>opt(v.voiceURI,selected,label(v))).join('')+'</optgroup>':'');
}
function syncSoundUI(){
  const b=document.getElementById('soundBtn'),on=soundOn();
  if(b){b.setAttribute('aria-pressed',String(on));b.setAttribute('aria-label',on?'Sound on. Turn sound off':'Sound off. Turn sound on');b.title=on?'Sound on':'Sound off';b.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5 6 9H3v6h3l5 4z"/>'+ (on?'<path d="M15 9a4 4 0 0 1 0 6m3-9a8 8 0 0 1 0 12"/>':'<path d="m16 9 5 6m0-6-5 6"/>')+'</svg><span>'+(on?'Sound on':'Sound off')+'</span>';}
  document.querySelectorAll('[data-act=soundToggle]:not(#soundBtn)').forEach(el=>{el.setAttribute('aria-pressed',String(on));el.textContent=on?'Sound on · Turn off':'Sound off · Turn on';});
  const st=document.getElementById('soundStatus');if(st)st.textContent=on?'Sound is on. Playback starts only when you choose.':'Sound is off. Text, captions and silent presentations remain available.';
  const v=document.getElementById('voiceResolved');if(v){const exact=voiceList().find(x=>x.voiceURI===S.voice), lang=exact?exact.lang:(typeof esUI==='function'&&esUI()?'es-US':'en-US'), x=resolveVoice(lang); const standard=rvOn()?'McLearn recorded English narration plays where available; other speech uses your device. ':'';v.textContent=standard+(x?'Current voice for '+lang+': '+x.name+' · '+(x.localService?'on device':'browser provider; may need internet')+'. '+(exact?'Other languages use matching voices.':'Presets choose different voices when your device has enough suitable options.') : S.voice==='@offline'?'No matching offline voice. Install a local voice or choose another preset.':'No matching voice reported yet. Install a voice in device settings or refresh.');}
}
function syncNativeSound(){
  document.querySelectorAll('audio,video').forEach(el=>{if(!soundOn()){if(!el.muted){el.dataset.hqSoundMuted='1';el.muted=true;}if(el.tagName==='AUDIO'&&!el.paused)el.pause();}else if(el.dataset.hqSoundMuted){delete el.dataset.hqSoundMuted;el.muted=false;}});
  if(!soundOn())document.querySelectorAll('.yt iframe').forEach(frame=>{const w=frame.closest('.yt');if(w&&w.dataset.hqPlayerFallback){w.innerHTML=w.dataset.hqPlayerFallback;delete w.dataset.hqPlayerFallback;}else frame.remove();});
}
function cancelVoiceQuiz(){if(typeof VQ!=='undefined'&&(VQ.on||VQ.rec)){VQ.on=false;VQ.gen++;if(VQ.rec)try{VQ.rec.abort();}catch(_){}const b=document.querySelector('[data-act=vqStop]');if(b){b.dataset.act='vqGo';b.textContent='Resume voice';}}}
function startVoiceChannel(){if(typeof voiceStudio!=='undefined')voiceStudio.stopCapture();if(typeof window.stopLessonMedia==='function')window.stopLessonMedia();if(SPK.on)speakStop();if(typeof RRS!=='undefined'&&RRS.speaking)rrStop();if(typeof QV!=='undefined'&&QV.on)qvStop();cancelVoiceQuiz();hushVoice();VREC.clips=null;document.querySelectorAll('audio,video:not([data-clip])').forEach(el=>{if(!el.paused)el.pause();});}
function setSound(on){
  S.soundEnabled=on===true;if(!soundOn())soundEpoch++;save();
  if(!soundOn()){if(SPK.on)speakStop();if(typeof RRS!=='undefined'&&RRS.speaking)rrStop();if(typeof QV!=='undefined'&&QV.on)qvStop();cancelVoiceQuiz();hushVoice();}
  if(typeof window.syncLessonSound==='function')window.syncLessonSound();
  syncNativeSound();syncSoundUI();if(typeof syncIntro==='function')syncIntro();
}
document.addEventListener('play',e=>{const m=e.target;if(!m||!['AUDIO','VIDEO'].includes(m.tagName)||m.dataset.clip!=null)return;if(!soundOn()){if(!m.muted){m.dataset.hqSoundMuted='1';m.muted=true;}if(m.tagName==='AUDIO'){m.pause();requireSound();}}else{if(typeof voiceStudio!=='undefined')voiceStudio.stopCapture();if(typeof window.stopLessonMedia==='function')window.stopLessonMedia();if(SPK.on)speakStop();if(typeof RRS!=='undefined'&&RRS.speaking)rrStop();cancelVoiceQuiz();hushVoice();}},true);
document.addEventListener('volumechange',e=>{const m=e.target;if(!soundOn()&&m&&['AUDIO','VIDEO'].includes(m.tagName)&&!m.muted){m.dataset.hqSoundMuted='1';m.muted=true;}},true);
const sentences = t => (String(t).replace(/\s+/g, ' ').trim().match(/\S.*?(?:[.!?;:]+["')\]”’]*(?=\s|$)|$)\s*/g) || [])
  .reduce((out, s) => { const last = out[out.length - 1]; if (last && (last + s).length < 220) out[out.length - 1] = last + s; else out.push(s); return out; }, []);
function speakStart(collect){
  wantSound(); if (!requireSound()) return;
  startVoiceChannel(); rvUnlock(); SPK.gen++;
  SPK.collect = collect; SPK.hash = location.hash; SPK.q = [];
  collect().forEach((el, b) => sentences(rdText(el)).forEach(text => text.trim() && SPK.q.push({b, text})));
  SPK.i = 0; SPK.on = true; SPK.paused = false; syncSpeak(); syncWake();
  const g = SPK.gen, m = SPK.hash.match(/^#lesson-(.+)-(\d+)$/); (m ? rvReady(m[1], +m[2]) : (VREC.clips = null, Promise.resolve())).then(() => { if (g === SPK.gen && SPK.on && !SPK.paused) speakNext(); });
}
function speakNext(){
  const g = SPK.gen;
  document.querySelectorAll('.speaking').forEach(e => e.classList.remove('speaking'));
  if (!SPK.on || SPK.paused || !soundOn()) return;
  if (SPK.i >= SPK.q.length) { speakStop(); return; }
  const item = SPK.q[SPK.i], el = SPK.collect()[item.b];
  if (el) { el.classList.add('speaking'); const r = el.getBoundingClientRect(); if (r.top < 70 || r.bottom > innerHeight - 70) el.scrollIntoView({block:'center', behavior:mq('(prefers-reduced-motion: reduce)') ? 'auto' : 'smooth'}); }
  const u = mkSay(item.text);
  const lt=el&&el.closest('[lang]'),lg=(lt&&lt.getAttribute('lang'))||'en-US';
  speechConfig(u,lg);
  u.onend = () => { if (g !== SPK.gen) return; SPK.i++; speakNext(); };
  u.onerror = e => { if (g !== SPK.gen || /interrupted|canceled/.test(e.error)) return; speakStop(); toast('This device could not read aloud. Check its speech or text-to-speech settings.'); };
  if(!speechPlay(u))speakStop();
}
function speakPause(){ SPK.gen++; SPK.paused = true; hushVoice(); document.querySelectorAll('.speaking').forEach(e => e.classList.remove('speaking')); syncSpeak(); syncWake(); }
function speakResume(){ if(!requireSound())return; SPK.paused = false; SPK.gen++; speakNext(); syncSpeak(); syncWake(); }
function speakStop(){ SPK.gen++; hushVoice(); SPK.on = false; SPK.paused = false; document.querySelectorAll('.speaking').forEach(e => e.classList.remove('speaking')); syncSpeak(); syncWake(); }
const lessonBlocks = () => { const m = document.querySelector('#main article.reading'); if (!m) return [];
  return [...m.querySelectorAll('h1, .teach-talk p, .teachme :is(h3, p, li), .rd-aloud :is(h2, p, li), .teach-ex2 :is(h2, p, li)')].filter(e => !e.closest('.teach-kicker, .sr, table, details, .noprint') && !e.classList.contains('teach-kicker') && !e.classList.contains('sr') && rdText(e)); };
const questionBlocks = () => [document.querySelector('#main .qtext'), ...document.querySelectorAll('#main .opts .opt')].filter(Boolean);
const PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>';
function speakBar(){
  const rates = [[0.75,'Slower'],[1,'Normal speed'],[1.25,'Faster'],[1.5,'Fast'],[1.75,'Fastest']];
  const sel = `<label class="sr" for="spRate">Reading speed</label><select id="spRate" data-act="rate" style="width:auto">${rates.map(([v, t]) => `<option value="${v}" ${+S.speechRate === v ? 'selected' : ''}>${t}</option>`).join('')}</select>`;
  const pick=DEV.speech?`<label class="sr" for="spVoice">Narration voice</label><select id="spVoice" data-act="voice" style="max-width:100%;width:min(100%,18rem);min-width:0">${voiceOptions()}</select>`:'';
  if (!SPK.on) return `<button class="btn sm quiet" data-act="listen">${PLAY}Listen to this lesson</button>${sel}${pick}`;
  return `${SPK.paused ? `<button class="btn sm" data-act="spResume">${PLAY}Resume</button>` : '<button class="btn sm" data-act="spPause">Pause</button>'}<button class="btn sm quiet" data-act="spStop">Stop</button>${sel}${pick}<span class="tiny muted" role="status">${SPK.paused ? 'Paused' : 'Reading aloud'}</span>`;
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
addEventListener('online', () => { netState(); refreshVoiceChoices(); toast('You are back online.'); });
addEventListener('offline', () => { netState(); refreshVoiceChoices(); toast('You are offline. Lessons you have opened still work, and progress keeps saving on this device.'); });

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
  <div class="sound-settings"><div><b>Voice Studio · Voice and sound</b><p class="small muted" id="soundStatus" role="status">${soundOn()?'Sound is on. Playback starts only when you choose.':'Sound is off. Text, captions and silent presentations remain available.'}</p></div><button class="btn quiet" data-act="soundToggle" aria-pressed="${soundOn()}">${soundOn()?'Sound on · Turn off':'Sound off · Turn on'}</button></div>
  <div class="form"><div><label for="tsz">Text size</label><select id="tsz" data-act="textSize">${opt('device', S.textSize, 'Match my device')}${opt('large', S.textSize, 'Larger')}${opt('xlarge', S.textSize, 'Largest')}</select>
  <p class="tiny muted" style="margin-top:6px">Your device's text size and zoom always apply too.</p></div>
  ${DEV.speech ? `<div><label for="vc">Voice for lessons, questions and tutor</label><select id="vc" data-act="voice" aria-describedby="voiceResolved">${voiceOptions()}</select><p id="voiceResolved" class="small muted" role="status"></p></div>
  <div><label for="rt">Read-aloud speed</label><select id="rt" data-act="rate">${[[0.75,'Slower'],[1,'Normal'],[1.25,'Faster'],[1.5,'Fast'],[1.75,'Fastest']].map(([v, t]) => `<option value="${v}" ${+S.speechRate === v ? 'selected' : ''}>${t}</option>`).join('')}</select></div>` : ''}</div>
  ${DEV.speech ? `<p class="small" style="margin-top:12px"><b>Choose one voice, hear it everywhere.</b> The McLearn standard uses our recorded English voice when a matching recording exists. Natural, Calm and Clear use actual voices available on this device, and show the name selected. If your device only provides one suitable voice, they may sound alike. Pick any named voice—including a personal voice if your browser exposes it. <b>iPhone or iPad:</b> download an Enhanced or Premium voice in Settings → Accessibility → Read &amp; Speak (or Spoken Content) → Voices, then return here and refresh. On Android, check Text-to-speech output; on other devices, check speech/accessibility settings. Device/provider voices and recordings may need internet. Sound starts off; Preview lets you listen before choosing.</p><button class="btn sm quiet" data-act="testVoice">${PLAY}Preview selected voice</button> <button class="btn sm quiet" data-act="stopVoicePreview">Stop preview</button> <button class="btn sm quiet" data-act="voiceRefresh">Refresh voices</button>`
    : '<p class="small muted" style="margin-top:12px">This browser does not offer read-aloud. Most current browsers on phones, tablets and computers do.</p>'}
  <div><label for="lmset">How you like to learn</label><select id="lmset" data-act="learnModeSet">${opt('', S.learnMode || '', 'Ask me in the lesson')}${LMODES.map(x => opt(x[0], S.learnMode || '', x[2][0])).join('')}</select></div>
  <div class="voice-own-settings"><h3>Your own voice</h3><p class="small muted">Record or import your own narration in any course lesson. Recordings stay in this browser, not in your cloud account. A device personal voice may also appear in the voice list. Recording is not voice cloning.</p><a class="btn sm quiet" href="#explore">Choose a lesson</a></div>
  ${DEV.wake ? `<label class="check"><input type="checkbox" data-act="keepAwake" ${S.keepAwake ? 'checked' : ''}><span>Keep the screen on during timed exams and while listening</span></label>` : ''}
  ${DEV.vibrate ? `<label class="check"><input type="checkbox" data-act="vibrate" ${S.vibrate ? 'checked' : ''}><span>Vibrate for the 5-minute exam warning (follows your device's vibration settings)</span></label>` : ''}
  <h3 style="margin-top:18px">Install as an app</h3>${installHelp()}</section>`;
}

/* ---- Actions ---- */
Object.assign(A, {
  textSize(t){ S.textSize = t.value; save(); applyTextSize(); },
  soundToggle(){S.mutedByMe=soundOn();setSound(!soundOn());},
  voice(t){if(S.voice===t.value)return;startVoiceChannel();S.voice=t.value;save();document.querySelectorAll('[data-act=voice]').forEach(x=>{if(x!==t)x.value=t.value;});syncSoundUI();toast('Voice saved on this device. Preview it or press Play to continue.');},
  voiceRefresh(){voiceList();refreshVoiceChoices();toast('Voice list refreshed. If a voice is missing, check device speech settings.');},
  rate(t){ S.speechRate = +t.value; save(); document.querySelectorAll('[data-act=rate]').forEach(s => s.value = t.value); if (SPK.on && !SPK.paused) { speakPause(); speakResume(); } },
  keepAwake(t){ S.keepAwake = t.checked; save(); syncWake(); },
  vibrate(t){ S.vibrate = t.checked; save(); if (t.checked && DEV.vibrate) try { navigator.vibrate(120); } catch (e) {} },
  install(){ if (!installEvt) return; const e = installEvt; installEvt = null; e.prompt(); Promise.resolve(e.userChoice).catch(() => {}).then(() => redraw()); },
  listen(){ if (typeof VC !== 'undefined' && !S.vcAll && document.querySelector('#main .vc-step') && VC.step !== 'learn') A.vcStep({dataset:{s:'learn'}}); speakStart(lessonBlocks); },
  spPause(){ speakPause(); }, spResume(){ speakResume(); }, spStop(){ speakStop(); },
  readQ(){ if (SPK.on) speakStop(); else speakStart(questionBlocks); },
  stopVoicePreview(){startVoiceChannel();toast('Voice playback stopped.');},
  testVoice(){wantSound();if(!requireSound())return;startVoiceChannel();if(rvOn()&&!(typeof esUI==='function'&&esUI())){rvUnlock();rvSample();return;}const v=voiceList().find(x=>x.voiceURI===S.voice);const lang=v?v.lang:(typeof esUI==='function'&&esUI()?'es-US':'en-US');const t=({es:'Hola. Bienvenido a McLearn Media. Esta es la voz seleccionada.',fr:'Bonjour. Bienvenue dans votre espace de formation. Écoutez la voix sélectionnée.',de:'Guten Tag. Willkommen in Ihrem Lernbereich. Das ist Ihre ausgewählte Stimme.',it:'Ciao. Benvenuto nel tuo spazio di apprendimento.',pt:'Olá. Bem-vindo ao seu espaço de aprendizagem.',ar:'مرحبًا بك في مركز التعلم. هذا هو الصوت الذي اخترته.',zh:'欢迎来到学习中心。这是您选择的语音。',ja:'学習センターへようこそ。選択した音声です。',ko:'학습 센터에 오신 것을 환영합니다. 선택한 음성입니다.',ru:'Добро пожаловать в учебный центр. Это выбранный вами голос.',hi:'शिक्षण केंद्र में आपका स्वागत है। यह आपकी चुनी हुई आवाज़ है.'})[voiceBase(lang)]||'Welcome to McLearn Media. Let’s learn something new today, at your own pace.';const u=speechConfig(new SpeechSynthesisUtterance(t),lang);u.onerror=()=>toast('Voice unavailable. Try another voice in settings.');if(!speechPlay(u))toast('This voice is unavailable. Try Device default or a listed voice.');}
});

/* ---- After every screen is drawn ---- */
function afterRender(){
  if (SPK.on && location.hash !== SPK.hash) speakStop();
  {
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
  syncSoundUI();syncNativeSound();
  if (typeof voiceStudioAfterRender==='function')voiceStudioAfterRender();
  if (typeof i18nAfterRender === 'function') i18nAfterRender();   // last: translates the finished screen
}
function refreshVoiceChoices(){document.querySelectorAll('[data-act=voice]').forEach(x=>{if(document.activeElement!==x){x.innerHTML=voiceOptions(S.voice,x.dataset.voiceLang||'');x.value=S.voice;}});if(typeof lgRefreshVoices==='function')lgRefreshVoices();syncSoundUI();}
if (DEV.speech && speechSynthesis.addEventListener) speechSynthesis.addEventListener('voiceschanged',refreshVoiceChoices);
addEventListener('focus',refreshVoiceChoices);
addEventListener('pagehide', () => { if (SPK.on) speakStop(); hushVoice(); });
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
    if (!DEV.speech || !requireSound()) return;
    startVoiceChannel();
    const parts = b.dataset.a.split(/(?=\b(?:Teacher|Student(?: \d)?|Parent|Colleague|Counselor|Speaker):)/).map(x => x.trim()).filter(Boolean);
    const v1=resolveVoice('en-US'),v2=resolveVoice('en-US','',v1?v1.voiceURI:'')||v1,who=[];
    parts.forEach(p=>{const m=p.match(/^([A-Z][a-z]+(?: \d)?):\s*/),name=m?m[1]:'',text=(m?p.slice(m[0].length):p).replace(/\[[^\]]*\]/g,' ').replace(/\.\.\./g,', ');
      if(name&&!who.includes(name))who.push(name);
      const v=who.indexOf(name)%2===1?v2:v1;
      const u=speechConfig(new SpeechSynthesisUtterance(text),'en-US',Math.min(1,S.speechRate||1),v?v.voiceURI:S.voice);speechPlay(u);
    });
    b.textContent = '▶ Play it again';
  }
});
