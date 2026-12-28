/* ===================== World Languages (languages.js, languages.css) =====================
   Speaking-first language courses. The learner picks the language to LEARN and, separately, the language the course
   is TAUGHT IN (instructions, meanings, grammar notes). Every pair comes from one shared curriculum, so a phrase
   written once serves "Spanish taught in English" and "English taught in Spanish" alike.
   - #languages: pick a language to learn and a language to be taught in; my languages.
   - #lang/<id>: course home (units, lessons, unit checks, final test, review my words).
   - #lang/<id>/<lesson id>: lesson in four steps: Words (hear it, slow, say it), Grammar and tips, Conversation
     (listen, then play one part), Practice (10 scored questions; 80% completes the lesson).
   - #lang/<id>/test-<unit id>, #lang/<id>/final, #lang/<id>/review: unit check, final test, review missed words.
   Sound: the device's own voices (speechSynthesis). Speaking checks: the browser's speech recognition where it exists
   (it may send the audio to the browser maker, which the learner is told and agrees to once; off for under-13), or
   else "record and compare", which never leaves the device. Free only: no paid speech or translation services.
   Levels are aligned to CEFR as a REFERENCE only; McLearn does not award CEFR levels or any language certificate.
   TO CHANGE CONTENT: edit tools/learning-hq/source/languages/*.py and run `python3 -I langs.py` (writes
   learn/languages/<id>.json). Learner records are keyed by lesson id and item position: never reorder or delete
   published items in a lesson; add new ones at the end. */
const LG_LIST = [
  {id:'es', name:['Spanish', 'Español'], native:'Español', abbr:'Es', voice:['es-US', 'es-MX', 'es-419', 'es-ES', 'es'], ready:true, keys:['á', 'é', 'í', 'ó', 'ú', 'ñ', 'ü', '¿', '¡'],
    blurb:['Spoken by about 500 million people, and the second language of the United States.', 'Lo hablan unos 500 millones de personas y es la segunda lengua de Estados Unidos.']},
  {id:'en', name:['English', 'Inglés'], native:'English', abbr:'En', voice:['en-US', 'en-GB', 'en'], ready:true,
    blurb:['The language of work, school and travel in the U.S. and much of the world.', 'El idioma del trabajo, la escuela y los viajes en EE. UU. y en gran parte del mundo.']},
  {id:'fr', name:['French', 'Francés'], native:'Français', abbr:'Fr', voice:['fr-FR', 'fr-CA', 'fr'], ready:true, keys:['é', 'è', 'ê', 'à', 'â', 'ç', 'ù', 'û', 'î', 'ï', 'ô', 'œ', 'ë', '«', '»'],
    blurb:['Spoken on five continents: France, Canada, Haiti, Belgium, Switzerland and much of Africa.', 'Se habla en cinco continentes: Francia, Canadá, Haití, Bélgica, Suiza y gran parte de África.']},
  {id:'pt', name:['Portuguese (Brazil)', 'Portugués (Brasil)'], native:'Português', abbr:'Pt', voice:['pt-BR', 'pt-PT', 'pt'], ready:true, keys:['á', 'à', 'â', 'ã', 'é', 'ê', 'í', 'ó', 'ô', 'õ', 'ú', 'ç'],
    blurb:['Brazil has over 200 million people, and Portuguese is also spoken in Portugal, Angola and Mozambique.', 'Brasil tiene más de 200 millones de habitantes, y el portugués también se habla en Portugal, Angola y Mozambique.']},
  {id:'de', name:['German', 'Alemán'], native:'Deutsch', abbr:'De', voice:['de-DE', 'de-AT', 'de-CH', 'de'], ready:true, keys:['ä', 'ö', 'ü', 'ß', 'Ä', 'Ö', 'Ü'],
    blurb:['The most widely spoken first language in the European Union: Germany, Austria, Switzerland and more.', 'La lengua materna más hablada de la Unión Europea: Alemania, Austria, Suiza y más.']},
  {id:'zh', name:['Mandarin Chinese', 'Chino mandarín'], native:'中文', abbr:'中', voice:['zh-CN', 'zh-TW', 'zh'], ready:true, romName:['pinyin', 'pinyin'], script:['Chinese characters', 'caracteres chinos'],
    blurb:['The most spoken first language in the world, with pinyin on every word to help you read and say it.', 'La lengua materna más hablada del mundo, con pinyin en cada palabra para leerla y decirla.']},
  {id:'ar', name:['Arabic', 'Árabe'], native:'العربية', abbr:'ع', voice:['ar-SA', 'ar-EG', 'ar'], ready:true, rtl:true,
    romName:['transliteration', 'transliteración'], script:['Arabic script', 'escritura árabe'],
    blurb:['Modern Standard Arabic, the shared formal language across the Arab world, with transliteration on every word.', 'El árabe estándar moderno, la lengua formal compartida en el mundo árabe, con transliteración en cada palabra.']},
  {id:'ko', name:['Korean', 'Coreano'], native:'한국어', abbr:'한', voice:['ko-KR', 'ko'], ready:true,
    romName:['romanization', 'romanización'], script:['Hangul', 'hangul'],
    blurb:['Polite everyday Korean, written in Hangul with romanization on every word, built for speaking out loud.', 'Coreano cotidiano y educado, escrito en hangul con romanización en cada palabra, pensado para hablar en voz alta.']},
  {id:'ja', name:['Japanese', 'Japonés'], native:'日本語', abbr:'日', voice:['ja-JP', 'ja'], ready:true,
    romName:['romaji', 'rōmaji'], script:['Japanese script (kana and kanji)', 'escritura japonesa (kana y kanji)'],
    blurb:['Polite everyday Japanese in kana and kanji, with romaji on every word, built for speaking out loud.', 'Japonés cotidiano y educado en kana y kanji, con rōmaji en cada palabra, pensado para hablar en voz alta.']},
  {id:'vi', name:['Vietnamese', 'Vietnamita'], native:'Tiếng Việt', abbr:'Vi', voice:['vi-VN', 'vi'], ready:false},
  {id:'ht', name:['Haitian Creole', 'Criollo haitiano'], native:'Kreyòl ayisyen', abbr:'Ht', voice:['ht', 'fr-HT'], ready:false},
  {id:'tl', name:['Tagalog (Filipino)', 'Tagalo (filipino)'], native:'Tagalog', abbr:'Tl', voice:['fil-PH', 'tl', 'fil'], ready:false},
  {id:'hi', name:['Hindi', 'Hindi'], native:'हिन्दी', abbr:'हि', voice:['hi-IN', 'hi'], ready:false}
];
const LG_INST = [['en', 'English'], ['es', 'Español']];
const LGD = {};                     // loaded course files, by language id
const LS = {};                      // screen state for the lesson or test on view
I.globe = '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/>';
I.mic = '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>';
I.speaker = '<path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/>';
I.slow = '<path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M17 12h4"/>';
NAV.push(['languages', 'World languages']);

/* ---------- Store and helpers ---------- */
const lgStore = () => { if (!S.langs || typeof S.langs !== 'object') S.langs = {}; const s = S.langs; s.c = s.c && typeof s.c === 'object' ? s.c : {}; return s; };
const lgC = id => { const s = lgStore(); const c = s.c[id] = s.c[id] || {}; c.done = c.done || {}; c.tests = c.tests || {}; c.miss = c.miss || {}; c.spoke = c.spoke || 0; return c; };
const lgMeta = id => LG_LIST.find(l => l.id === id);
const lgReady = () => LG_LIST.filter(l => l.ready);
/* The teaching language: chosen by the learner, never the same as the language being learned. */
function lgInst(target){
  const s = lgStore(), want = s.inst || (typeof uiLang === 'function' ? uiLang() : 'en');
  if (want !== target && LG_INST.some(x => x[0] === want)) return want;
  return (LG_INST.find(x => x[0] !== target) || ['en'])[0];
}
let LGI = 'en';                      // teaching language for the screen being drawn
const lt = (en, es) => LGI === 'es' ? es : en;
const lgN = l => l.name[LGI === 'es' ? 1 : 0];
const lgM = (o) => o ? (o[LGI] != null ? o[LGI] : o.en != null ? o.en : '') : '';   // meaning in the teaching language
const lgT = (id, s, r) => `<span lang="${id}" class="lg-t">${esc(s)}</span>${r ? ` <span class="lg-rom">(${esc(r)})</span>` : ''}`;
const lgNorm = s => String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ\u064B-\u065F\u0670\u0640]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه').replace(/[¿¡?!.,;:"“”«»()…，。？！、；：「」『』؟،]/g, '').replace(/[’`]/g, "'").replace(/\s+/g, ' ').trim();
const lgW = it => it.w || it.t.split(/\s+/), lgJ = it => it.w ? '' : ' ';
const lgRomOK = (it, v) => !!it.r && lgAlts(it.r).some(a => lgNorm(a).replace(/[\s'ʿʾ‘’-]/g, '') === lgNorm(v).replace(/[\s'ʿʾ‘’-]/g, ''));
const lgAlts = s => String(s).split(' / ').map(x => x.trim()).filter(Boolean);
const lgShuffle = a => { const b = a.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
function lgDist(a, b){ const m = a.length, n = b.length; if (!m) return n; if (!n) return m; let p = Array.from({length:n + 1}, (_, j) => j);
  for (let i = 1; i <= m; i++) { const q = [i]; for (let j = 1; j <= n; j++) q[j] = Math.min(p[j] + 1, q[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); p = q; } return p[n]; }
const lgSim = (a, b) => { a = lgNorm(a); b = lgNorm(b); const L = Math.max(a.length, b.length); return L ? 1 - lgDist(a, b) / L : 1; };
function lgLoad(id){
  if (LGD[id]) return Promise.resolve(LGD[id]);
  if (lgLoad[id]) return lgLoad[id];
  return lgLoad[id] = fetch('languages/' + id + '.json').then(r => { if (!r.ok) throw new Error('missing'); return r.json(); })
    .then(d => { d.units.forEach((u, ui) => u.lessons.forEach((l, li) => { l.unit = u; l.ui = ui; l.li = li; l.items.forEach((it, k) => it.key = l.id + '.' + k); })); return LGD[id] = d; })
    .catch(e => { delete lgLoad[id]; throw e; });
}
const lgLessons = d => d.units.flatMap(u => u.lessons);
const lgItems = d => lgLessons(d).flatMap(l => l.items.map(it => Object.assign(it, {lesson:l})));
const lgPct = (d, id) => { const all = lgLessons(d), c = lgC(id); return all.length ? Math.round(100 * all.filter(l => c.done[l.id] != null).length / all.length) : 0; };
const lgNext = (d, id) => { const c = lgC(id); return lgLessons(d).find(l => c.done[l.id] == null) || null; };

/* ---------- Sound: device voices ---------- */
let lgVoices = [];
const lgLoadVoices = () => { try { lgVoices = speechSynthesis.getVoices() || []; } catch (_) { lgVoices = []; } };
if ('speechSynthesis' in window) { lgLoadVoices(); try { speechSynthesis.addEventListener('voiceschanged', lgLoadVoices); } catch (_) {} }
function lgVoice(id){
  const m=lgMeta(id);if(!m)return null;
  const s=lgStore(),pick=s.voice&&s.voice[id];
  for(const code of m.voice){const v=resolveVoice(code,pick||S.voice);if(v)return v;}return null;
}
function lgVoiceChoices(id){
  const m=lgMeta(id), s=lgStore(), pick=(s.voice&&s.voice[id])||'';
  const vs=voiceList().filter(v=>m.voice.some(code=>voiceBase(code)===voiceBase(v.lang)));
  return opt('',pick,lt('Use app voice','Usar voz de la app'))+Object.entries(VOICE_PRESETS).filter(([k])=>k).map(([k,v])=>opt(k,pick,v.label)).join('')+opt(DEVICE_VOICE,pick,lt('Device default','Voz del dispositivo'))+(pick&&pick!==DEVICE_VOICE&&!isVoicePreset(pick)&&!vs.some(v=>v.voiceURI===pick)?opt(pick,pick,lt('Saved voice (unavailable)','Voz guardada (no disponible)')):'')+vs.map(v=>opt(v.voiceURI,pick,v.name+' ('+v.lang+')')).join('');
}
function lgRefreshVoices(){document.querySelectorAll('[data-act=lgPickVoice]').forEach(x=>{if(document.activeElement!==x)x.innerHTML=lgVoiceChoices(x.dataset.id);});}
A.lgPickVoice=b=>{const s=lgStore();s.voice=s.voice||{};s.voice[b.dataset.id]=b.value;save();};
const lgCanSpeak = () => 'speechSynthesis' in window;
function lgSay(id, text, slow, done){
  wantSound(); // the first tap on a listen button turns sound on, unless the learner muted it
  if (!soundOn()) {requireSound();return;}
  if (!lgCanSpeak()) { toast(lt('This device cannot read text aloud.', 'Este dispositivo no puede leer texto en voz alta.')); return; }
  startVoiceChannel();
  const u = new SpeechSynthesisUtterance(lgAlts(text).join('. ')), v = lgVoice(id), m = lgMeta(id);
  const pick=(lgStore().voice||{})[id]||S.voice;
  speechConfig(u, v ? v.lang : m.voice[0], (slow ? .62 : .95) * Math.max(.75, Math.min(1.5, +S.speechRate || 1)),isVoicePreset(pick)?pick:(v?v.voiceURI:pick));
  if (done) u.onend = done;
  if (!speechPlay(u)) { toast(lt('This device has no voice for this language yet. Add one in your phone or computer settings, then try again.', 'Este dispositivo aún no tiene una voz para este idioma. Agregue una en la configuración y vuelva a intentarlo.')); if (done) setTimeout(done, 1200); }
}

/* ---------- Speaking checks ---------- */
const LG_SR = window.SpeechRecognition || window.webkitSpeechRecognition || null;
const lgU13 = () => typeof isU13 === 'function' && isU13();
const lgUseSR = () => !!LG_SR && !lgU13();
let lgRec = null, lgMR = null;
/* Score what the recognizer heard against every accepted form of the phrase. */
function lgScore(target, heard){ let best = 0; lgAlts(target).forEach(t => heard.forEach(h => best = Math.max(best, lgSim(t, h)))); return Math.round(best * 100); }
function lgSpeak(id, text, out){
  if (!lgUseSR()) return lgRecord(id, text, out);
  const s = lgStore();
  if (!s.srOK) { lgAskSR(() => { s.srOK = true; save(); lgSpeak(id, text, out); }, () => lgRecord(id, text, out)); return; }
  try { if (lgRec) lgRec.abort(); } catch (_) {}
  const r = lgRec = new LG_SR(), v = lgVoice(id); r.lang = v ? v.lang : lgMeta(id).voice[0]; r.interimResults = false; r.maxAlternatives = 4;
  const box = out && document.getElementById(out); let got = false;
  if (box) box.innerHTML = `<span class="lg-live">${ico('mic')} ${lt('Listening… say it now.', 'Escuchando… dilo ahora.')}</span>`;
  r.onresult = e => { got = true; const heard = [...e.results[0]].map(a => a.transcript), sc = lgScore(text, heard); lgC(id).spoke++; save();
    if (box) box.innerHTML = `<span class="lg-heard ${sc >= 85 ? 'good' : sc >= 60 ? 'ok' : 'bad'}"><b>${sc >= 85 ? lt('Great!', '¡Muy bien!') : sc >= 60 ? lt('Close. Listen and try again.', 'Casi. Escucha e inténtalo otra vez.') : lt('Try again.', 'Inténtalo otra vez.')}</b> ${lt('I heard', 'Escuché')}: “${lgT(id, heard[0] || '')}” <span class="tiny muted">(${sc}%)</span></span>`; };
  r.onerror = e => { got = true; if (box) box.innerHTML = e.error === 'not-allowed' || e.error === 'service-not-allowed' ? `<span class="lg-heard bad">${lt('The microphone is blocked. Allow it in your browser settings, or use Record and compare.', 'El micrófono está bloqueado. Permítelo en tu navegador, o usa Grabar y comparar.')}</span>` : e.error === 'language-not-supported' ? `<span class="lg-heard bad">${lt('Speech checking is not available for this language on this device. Record yourself instead.', 'La revisión de voz no está disponible para este idioma en este dispositivo. Grábate en su lugar.')}</span>` : `<span class="lg-heard bad">${lt('I did not catch that. Tap the microphone and try again.', 'No te escuché bien. Toca el micrófono e inténtalo otra vez.')}</span>`; };
  r.onend = () => { if (!got && box) box.innerHTML = `<span class="lg-heard bad">${lt('I did not hear anything. Tap the microphone and speak clearly.', 'No escuché nada. Toca el micrófono y habla claro.')}</span>`; };
  try { r.start(); } catch (_) { lgRecord(id, text, out); }
}
function lgAskSR(yes, no){
  const m = document.createElement('div'); m.className = 'modal';
  m.innerHTML = `<div role="dialog" aria-modal="true" aria-labelledby="lgsrh"><h2 id="lgsrh">${lt('Check my speaking', 'Revisar mi pronunciación')}</h2>
    <p>${lt('To check what you say, your browser turns your voice into text. On most browsers this sends the recording to the browser maker (such as Google or Apple). McLearn does not receive or keep it.', 'Para revisar lo que dices, tu navegador convierte tu voz en texto. En la mayoría de los navegadores la grabación se envía a la empresa del navegador (como Google o Apple). McLearn no la recibe ni la guarda.')}</p>
    <p class="small muted">${lt('Prefer to keep it on this device? Choose Record and compare: you hear yourself next to the model voice.', '¿Prefieres que se quede en este dispositivo? Elige Grabar y comparar: te escuchas junto a la voz modelo.')}</p>
    <div class="row"><button class="btn" data-y>${lt('Check my speaking', 'Revisar mi pronunciación')}</button><button class="btn quiet" data-n>${lt('Record and compare', 'Grabar y comparar')}</button></div></div>`;
  const close = () => m.remove();
  m.addEventListener('click', e => { if (e.target.closest('[data-y]')) { close(); yes(); } else if (e.target.closest('[data-n]')) { close(); no(); } else if (e.target === m) close(); });
  m.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
  document.body.appendChild(m); m.querySelector('[data-y]').focus();
}
/* Record and compare: 4 seconds on this device, then the model voice and the learner's recording. Nothing is uploaded. */
function lgRecord(id, text, out){
  const box = out && document.getElementById(out);
  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia || !window.MediaRecorder) { if (box) box.innerHTML = `<span class="lg-heard ok">${lt('Say it out loud three times, then listen to the model again.', 'Dilo en voz alta tres veces y vuelve a escuchar el modelo.')}</span>`; lgC(id).spoke++; save(); return; }
  navigator.mediaDevices.getUserMedia({audio:true}).then(st => {
    const chunks = [], mr = lgMR = new MediaRecorder(st);
    mr.ondataavailable = e => chunks.push(e.data);
    mr.onstop = () => { st.getTracks().forEach(t => t.stop()); const url = URL.createObjectURL(new Blob(chunks, {type:mr.mimeType || 'audio/webm'})); lgC(id).spoke++; save();
      if (box) { box.innerHTML = `<span class="lg-heard ok">${lt('Compare: the model, then you.', 'Compara: el modelo y luego tú.')}</span> <button class="btn sm quiet" data-act="lgSay" data-t="${esc(text)}">${ico('speaker')} ${lt('Model', 'Modelo')}</button> <audio controls ${soundOn()?'':'muted data-hq-sound-muted="1"'} src="${url}"></audio>`; } };
    if (box) box.innerHTML = `<span class="lg-live">${ico('mic')} ${lt('Recording for 4 seconds… say it now.', 'Grabando 4 segundos… dilo ahora.')}</span>`;
    mr.start(); setTimeout(() => { if (mr.state !== 'inactive') mr.stop(); }, 4000);
  }, () => { if (box) box.innerHTML = `<span class="lg-heard bad">${lt('The microphone is blocked. Allow it in your browser settings, or just say it out loud.', 'El micrófono está bloqueado. Permítelo en tu navegador, o solo dilo en voz alta.')}</span>`; });
}
const lgSoundBtns = (id, text, out, noMic) => `<span class="lg-btns"><button class="btn sm" data-act="lgSay" data-t="${esc(text)}" aria-label="${esc(lt('Listen', 'Escuchar'))}: ${esc(text)}">${ico('speaker')}<span>${lt('Listen', 'Escuchar')}</span></button><button class="btn sm quiet" data-act="lgSlow" data-t="${esc(text)}" aria-label="${esc(lt('Listen slowly', 'Escuchar despacio'))}: ${esc(text)}">${ico('slow')}<span>${lt('Slow', 'Despacio')}</span></button>${noMic ? '' : `<button class="btn sm quiet" data-act="lgMic" data-t="${esc(text)}" data-out="${out}" aria-label="${esc(lt('Say it', 'Dilo tú'))}: ${esc(text)}">${ico('mic')}<span>${lt('Say it', 'Dilo tú')}</span></button>`}</span>`;

/* ---------- Text with light markup: blank-line paragraphs, "- " lists, "| a | b |" tables, *target words* ---------- */
function lgRich(id, s){
  const inl = t => esc(t).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/\*([^*]+)\*/g, (_, w) => `<i lang="${id}">${w}</i>`);
  const kind = x => x.startsWith('- ') ? 'ul' : x.startsWith('|') ? 'tab' : 'p';
  return String(s || '').split(/\n\s*\n/).map(b => { const runs = [];
    b.split('\n').map(x => x.trim()).filter(Boolean).forEach(x => { const k = kind(x), r = runs[runs.length - 1]; if (r && r.k === k) r.L.push(x); else runs.push({k, L:[x]}); });
    return runs.map(({k, L}) => {
      if (k === 'ul') return `<ul>${L.map(x => `<li>${inl(x.slice(2))}</li>`).join('')}</ul>`;
      if (k === 'tab') { const rows = L.map(x => x.replace(/^\||\|$/g, '').split('|').map(c => c.trim()));
        return `<div class="lg-tw"><table class="lg-tab"><thead><tr>${rows[0].map(c => `<th scope="col">${inl(c)}</th>`).join('')}</tr></thead><tbody>${rows.slice(1).map(r => `<tr>${r.map(c => `<td>${inl(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`; }
      return `<p>${L.map(inl).join('<br>')}</p>`; }).join(''); }).join('');
}

/* ---------- Hub: pick a language to learn and a language to be taught in ---------- */
V.languages = () => {
  const s = lgStore(); LGI = s.inst || (typeof uiLang === 'function' ? uiLang() : 'en');
  const tgt = s.target && lgMeta(s.target) && lgMeta(s.target).ready ? s.target : null, inst = tgt ? lgInst(tgt) : LGI;
  const mine = lgReady().filter(l => s.c[l.id] && Object.keys(s.c[l.id].done || {}).length);
  return `<div class="lg" data-ct>
  <header class="pagehead lg-head"><h1 tabindex="-1">${ico('globe')} ${lt('World languages', 'Idiomas del mundo')}</h1>
    <p class="lead muted">${lt('Learn to understand and speak a new language. Hear every phrase, say it back, and practice real conversations.', 'Aprende a entender y hablar un nuevo idioma. Escucha cada frase, repítela y practica conversaciones reales.')}</p></header>
  ${mine.length ? `<section class="band" aria-labelledby="lgmine"><h2 id="lgmine" class="h3">${lt('My languages', 'Mis idiomas')}</h2><div class="lg-mine">${mine.map(l => { const c = s.c[l.id], n = Object.keys(c.done).length;
    return `<a class="st-tile lg-mt" href="#lang/${l.id}"><span class="lg-abbr" aria-hidden="true">${esc(l.abbr)}</span><b>${esc(lgN(l))}</b><small>${lt(`${n} lessons done`, `${n} lecciones hechas`)}</small><span class="btn sm">${lt('Continue', 'Continuar')}</span></a>`; }).join('')}</div></section>` : ''}
  <section class="band" aria-labelledby="lgs1"><h2 id="lgs1" class="h3"><span class="lg-num" aria-hidden="true">1</span> ${lt('I want to learn', 'Quiero aprender')}</h2>
    <div class="lg-pick" role="radiogroup" aria-labelledby="lgs1">${lgReady().map(l => `<button class="lg-lang${tgt === l.id ? ' on' : ''}" role="radio" aria-checked="${tgt === l.id}" data-act="lgTarget" data-id="${l.id}"><span class="lg-abbr" aria-hidden="true">${esc(l.abbr)}</span><b>${esc(lgN(l))}</b><span lang="${l.id}" class="small">${esc(l.native)}</span><small class="muted">${esc(l.blurb[LGI === 'es' ? 1 : 0])}</small></button>`).join('')}</div>
    <p class="small muted lg-soon">${lt('Coming next, in the same format', 'Próximamente, con el mismo formato')}: ${LG_LIST.filter(l => !l.ready).map(l => `${esc(lgN(l))} (<span lang="${l.id}">${esc(l.native)}</span>)`).join(', ')}.</p></section>
  <section class="band" aria-labelledby="lgs2"><h2 id="lgs2" class="h3"><span class="lg-num" aria-hidden="true">2</span> ${lt('Teach me in', 'Enséñame en')}</h2>
    <p class="small muted">${lt('Instructions, meanings and grammar notes appear in this language.', 'Las instrucciones, los significados y las notas de gramática aparecen en este idioma.')}</p>
    <div class="lg-inst" role="radiogroup" aria-labelledby="lgs2">${LG_INST.map(([k, t]) => { const off = tgt === k; return `<button class="lg-pill${inst === k && !off ? ' on' : ''}" role="radio" aria-checked="${inst === k && !off}" data-act="lgInstPick" data-id="${k}" lang="${k}"${off ? ' disabled' : ''}>${esc(t)}${off ? ` <small>(${lt('the language you are learning', 'el idioma que aprendes')})</small>` : ''}</button>`; }).join('')}</div></section>
  <div class="row lg-go">${tgt ? `<a class="btn st-big" href="#lang/${tgt}">${ico('play')}<span>${lt(`Start ${lgN(lgMeta(tgt))}`, `Empezar ${lgN(lgMeta(tgt)).toLowerCase()}`)}</span></a>` : `<span class="muted">${lt('Choose a language to learn above.', 'Elige arriba el idioma que quieres aprender.')}</span>`}</div>
  <details class="band lg-about"><summary>${lt('How these courses work', 'Cómo funcionan estos cursos')}</summary>
    <ul><li>${lt('10 units and 40 lessons take you from your first words to everyday conversations about family, food, work, health, travel, the past and the future.', '10 unidades y 40 lecciones te llevan de tus primeras palabras a conversaciones diarias sobre familia, comida, trabajo, salud, viajes, el pasado y el futuro.')}</li>
    <li>${lt('Each lesson: Words (listen, slow, say it), Grammar and tips, a Conversation you role-play, then Practice. Score 80% to finish a lesson.', 'Cada lección: Palabras (escuchar, despacio, dilo tú), Gramática y consejos, una Conversación que actúas y Práctica. Saca 80% para terminar una lección.')}</li>
    <li>${lt('Levels follow the CEFR scale (A1 to A2) as a reference only. McLearn does not award CEFR levels, language certificates or school credit.', 'Los niveles siguen la escala MCER (A1 a A2) solo como referencia. McLearn no otorga niveles MCER, certificados de idioma ni créditos escolares.')}</li>
    <li>${lt('Voices come from your device. If you hear no voice, add one for that language in your device settings (Speech or Text-to-speech).', 'Las voces son de tu dispositivo. Si no oyes ninguna, agrega una para ese idioma en los ajustes del dispositivo (Voz o Texto a voz).')}</li>
    <li>${lt('These courses have not been reviewed by a native-speaking language teacher yet. Report anything that looks wrong with the Report a problem link.', 'Estos cursos aún no los ha revisado un profesor nativo. Reporta cualquier error con el enlace Reportar un problema.')}</li></ul></details>
  </div>`;
};
A.lgTarget = b => { const s = lgStore(); s.target = b.dataset.id; if (s.inst === s.target) s.inst = lgInst(s.target); else s.inst = lgInst(s.target); save(); redraw(); };
A.lgInstPick = b => { const s = lgStore(); s.inst = b.dataset.id; save(); redraw(); };

/* ---------- Routes under #lang/ ---------- */
PV.lang = arg => {
  const [id, sub] = String(arg).split('/'), m = lgMeta(id);
  LGI = lgInst(id);
  if (!m || !m.ready) return `<section class="band" data-ct><h1 tabindex="-1">${lt('Language not found', 'Idioma no encontrado')}</h1><div class="row"><a class="btn" href="#languages">${lt('All languages', 'Todos los idiomas')}</a></div></section>`;
  const d = LGD[id];
  if (!d) { lgLoad(id).then(() => { if (location.hash.startsWith('#lang/' + id)) render(); }, () => { const mm = $('#main'); if (mm) mm.innerHTML = `<section class="band" data-ct><h1 tabindex="-1">${esc(lgN(m))}</h1><p class="note">${lt('This course could not be loaded. Check your connection and try again.', 'No se pudo cargar este curso. Revisa tu conexión e inténtalo otra vez.')}</p><div class="row"><button class="btn" data-act="lgRetry">${lt('Try again', 'Intentar otra vez')}</button></div></section>`; });
    return `<section class="band" data-ct><h1 tabindex="-1">${esc(lgN(m))}</h1><p class="muted" role="status">${lt('Opening the course…', 'Abriendo el curso…')}</p>${meter(40)}</section>`; }
  const s = lgStore(); if (s.target !== id) { s.target = id; save(); }
  let html;
  if (!sub) html = lgHome(d, m);
  else if (sub === 'final') html = lgTest(d, m, 'final');
  else if (sub === 'review') html = lgTest(d, m, 'review');
  else if (sub.startsWith('test-')) html = lgTest(d, m, sub.slice(5));
  else { const l = lgLessons(d).find(x => x.id === sub); html = l ? lgLesson(d, m, l) : `<section class="band"><h1 tabindex="-1">${lt('Lesson not found', 'Lección no encontrada')}</h1><div class="row"><a class="btn" href="#lang/${id}">${lt('Course home', 'Inicio del curso')}</a></div></section>`; }
  return `<div class="lg" data-ct>${html}</div>`;
};
A.lgRetry = () => render();

function lgHome(d, m){
  const id = m.id, c = lgC(id), p = lgPct(d, id), nx = lgNext(d, id), misses = Object.keys(c.miss).length, voice = lgVoice(id);
  const allDone = !nx;
  return `<nav class="rr-top" aria-label="${lt('World languages', 'Idiomas del mundo')}"><a class="btn ghost sm" href="#languages">${ico('back')} ${lt('All languages', 'Todos los idiomas')}</a><span class="small muted">${lt('Taught in', 'Enseñado en')} <b>${esc((LG_INST.find(x => x[0] === LGI) || [0, ''])[1])}</b> · <a href="#languages">${lt('change', 'cambiar')}</a></span></nav>
  <header class="band lg-hero"><span class="lg-abbr big" aria-hidden="true">${esc(m.abbr)}</span><div class="lg-hero-t"><p class="eyebrow">${lt('World languages', 'Idiomas del mundo')} · ${lt('CEFR A1 to A2 (reference)', 'MCER A1 a A2 (referencia)')}</p>
    <h1 tabindex="-1">${esc(lgM(d.title))}</h1><p class="muted">${esc(lgM(d.tagline))}</p>
    <div class="row">${nx ? `<a class="btn st-big" href="#lang/${id}/${nx.id}">${ico('play')}<span>${Object.keys(c.done).length ? lt('Continue', 'Continuar') : lt('Start lesson 1', 'Empezar la lección 1')}</span></a><span class="small muted">${esc(lgM(nx.title))}</span>` : `<a class="btn st-big" href="#lang/${id}/final">${ico('trophy')}<span>${lt('Take the final test', 'Hacer el examen final')}</span></a>`}</div></div>
    ${typeof ring === 'function' ? ring(p, lt(`${p}% of lessons done`, `${p}% de las lecciones hechas`)) : meter(p)}</header>
  ${lgCanSpeak() && !voice ? `<p class="note small">${lt(`No ${lgN(m)} voice was found on this device yet, so listening may use a different accent or stay silent. Add a ${lgN(m)} voice in your device's speech settings, then reopen this page.`, `Aún no hay una voz en ${lgN(m).toLowerCase()} en este dispositivo, así que el audio puede sonar con otro acento o no sonar. Agrega una voz en ${lgN(m).toLowerCase()} en los ajustes de voz del dispositivo y vuelve a abrir esta página.`)}</p>` : ''}
  ${lgCanSpeak()?`<div class="row lg-tools"><label for="lg-voice">${lt("Practice voice","Voz de práctica")}</label><select id="lg-voice" data-act="lgPickVoice" data-id="${esc(id)}">${lgVoiceChoices(id)}</select></div>`:""}
  <div class="row lg-tools"><a class="btn quiet" href="#lang/${id}/review"${misses ? '' : ' aria-disabled="true"'}>${ico('retry')} ${lt('Review my words', 'Repasar mis palabras')}${misses ? ` <span class="lg-badge">${misses}</span>` : ''}</a><a class="btn quiet" href="#lang/${id}/final">${ico('trophy')} ${lt('Final test', 'Examen final')}${c.tests.final != null ? ` <span class="lg-badge">${c.tests.final}%</span>` : ''}</a>${c.spoke ? `<span class="small muted">${ico('mic')} ${lt(`${c.spoke} phrases spoken`, `${c.spoke} frases dichas`)}</span>` : ''}</div>
  ${d.units.map((u, ui) => { const ud = u.lessons.filter(l => c.done[l.id] != null).length, t = c.tests[u.id];
    return `<section class="band lg-unit" aria-labelledby="lgu${ui}"><div class="lg-uh"><h2 id="lgu${ui}" class="h3"><span class="lg-num" aria-hidden="true">${ui + 1}</span> ${esc(lgM(u.title))}</h2><span class="tiny muted">${esc(u.cefr)} · ${ud}/${u.lessons.length}</span></div>
    <p class="small muted">${esc(lgM(u.summary))}</p>
    <ol class="lg-ls">${u.lessons.map(l => { const sc = c.done[l.id]; return `<li><a href="#lang/${id}/${l.id}" class="lg-l${sc != null ? ' done' : ''}">${sc != null ? ico('check') : `<span class="lg-dot" aria-hidden="true"></span>`}<span><b>${esc(lgM(l.title))}</b><small>${esc(lgM(l.goal))}</small></span>${sc != null ? `<span class="tiny muted">${sc}%</span>` : ''}</a></li>`; }).join('')}</ol>
    <div class="row"><a class="btn sm quiet" href="#lang/${id}/test-${u.id}">${ico('quiz')} ${lt('Unit check', 'Prueba de la unidad')}${t != null ? ` · ${t}%` : ''}</a></div></section>`; }).join('')}
  <details class="band lg-about"><summary>${lt('About this course', 'Sobre este curso')}</summary>${lgRich(id, lgM(d.about))}
    <p class="small muted">${lt('Levels follow the CEFR scale as a reference only. McLearn does not award CEFR levels, language certificates or school credit.', 'Los niveles siguen la escala MCER solo como referencia. McLearn no otorga niveles MCER, certificados de idioma ni créditos escolares.')}</p></details>`;
}

/* ---------- Lesson: Words, Grammar and tips, Conversation, Practice ---------- */
const LG_STEPS = [['words', 'book', 'Words', 'Palabras'], ['note', 'info', 'Grammar and tips', 'Gramática y consejos'], ['talk', 'chat', 'Conversation', 'Conversación'], ['practice', 'practice', 'Practice', 'Práctica']];
function lgLesson(d, m, l){
  const id = m.id, all = lgLessons(d), i = all.indexOf(l), next = all[i + 1], prev = all[i - 1], c = lgC(id);
  if (LS.lesson !== l.id) { const who = [...new Set(l.dialog.map(x => x[0]))]; Object.assign(LS, {lesson:l.id, step:'words', q:null, test:null, me:who[1] || who[0]}); }
  const step = LS.step;
  const bar = `<nav class="rr-top" aria-label="${lt('Lesson', 'Lección')}"><a class="btn ghost sm" href="#lang/${id}">${ico('back')} ${lt('Course home', 'Inicio del curso')}</a><span class="small muted">${lt(`Lesson ${i + 1} of ${all.length}`, `Lección ${i + 1} de ${all.length}`)}</span>${next ? `<a class="btn ghost sm" href="#lang/${id}/${next.id}">${lt('Next', 'Siguiente')} ${ico('next')}</a>` : '<span></span>'}</nav>`;
  const head = `<header class="band lg-lh"><p class="eyebrow">${lt('Unit', 'Unidad')} ${l.ui + 1} · ${esc(lgM(l.unit.title))}${c.done[l.id] != null ? ` · ${ico('check')} ${lt('done', 'hecha')} ${c.done[l.id]}%` : ''}</p><h1 tabindex="-1">${esc(lgM(l.title))}</h1><p class="lg-goal">${esc(lgM(l.goal))}</p></header>`;
  const tabs = `<nav class="lg-steps" aria-label="${lt('Lesson steps', 'Pasos de la lección')}">${LG_STEPS.map(([k, ic, en, es], n) => `<button class="lg-step${step === k ? ' on' : ''}" data-act="lgStep" data-s="${k}"${step === k ? ' aria-current="step"' : ''}><span class="lg-sn">${n + 1}</span>${ico(ic)}<span>${lt(en, es)}</span></button>`).join('')}</nav>`;
  let body = '';
  if (step === 'words') body = `<section class="band" aria-labelledby="lgw"><h2 id="lgw" class="h3">${lt('Listen, then say each one', 'Escucha y luego di cada una')}</h2>
    <p class="small muted">${lt('Tap Listen, then Slow, then Say it. Saying it out loud is what makes it stick.', 'Toca Escuchar, luego Despacio y luego Dilo tú. Decirlo en voz alta es lo que hace que se te quede.')}</p>
    <ul class="lg-cards">${l.items.map((it, k) => `<li class="lg-card"><div class="lg-ct"><span class="lg-big" lang="${id}">${esc(it.t)}</span>${it.r ? `<span class="lg-rom">${esc(it.r)}</span>` : ''}<span class="lg-mean">${esc(lgM(it.m))}</span>${it.n && lgM(it.n) ? `<span class="tiny muted">${esc(lgM(it.n))}</span>` : ''}</div>${lgSoundBtns(id, it.t, 'lgo' + k)}<div class="lg-out" id="lgo${k}" aria-live="polite"></div></li>`).join('')}</ul>
    <div class="row"><button class="btn" data-act="lgStep" data-s="note">${lt('Next: Grammar and tips', 'Siguiente: Gramática y consejos')} ${ico('next')}</button></div></section>`;
  else if (step === 'note') body = `<section class="band lg-note" aria-labelledby="lgn"><h2 id="lgn" class="h3">${lt('Grammar and tips', 'Gramática y consejos')}</h2>${lgRich(id, lgM(l.note))}
    <div class="row"><button class="btn" data-act="lgStep" data-s="talk">${lt('Next: Conversation', 'Siguiente: Conversación')} ${ico('next')}</button></div></section>`;
  else if (step === 'talk') { const who = [...new Set(l.dialog.map(x => x[0]))];
    body = `<section class="band lg-talk" aria-labelledby="lgtk"><h2 id="lgtk" class="h3">${lt('Conversation', 'Conversación')}</h2>
    ${l.scene && lgM(l.scene) ? `<p class="small muted">${esc(lgM(l.scene))}</p>` : ''}
    <div class="row"><button class="btn" data-act="lgPlayAll">${ico('play')} ${lt('Listen to it all', 'Escuchar todo')}</button><span class="small">${lt('I play', 'Yo hago de')}:</span>${who.map(w => `<button class="lg-pill sm${LS.me === w ? ' on' : ''}" data-act="lgMe" data-w="${esc(w)}" aria-pressed="${LS.me === w}">${esc(w)}</button>`).join('')}</div>
    <ol class="lg-dlg">${l.dialog.map(([w, t, mm, rr], k) => `<li class="lg-line${w === LS.me ? ' me' : ''}" data-line="${k}"><span class="lg-who">${esc(w)}</span><div><span class="lg-big sm" lang="${id}">${esc(t)}</span>${rr ? `<span class="lg-rom">${esc(rr)}</span>` : ''}<span class="lg-mean">${esc(lgM(mm))}</span>${lgSoundBtns(id, t, 'lgd' + k, w !== LS.me)}<div class="lg-out" id="lgd${k}" aria-live="polite"></div></div></li>`).join('')}</ol>
    <p class="small muted">${lt('Your lines are highlighted. Say them out loud after the other person speaks. Then switch parts.', 'Tus líneas están resaltadas. Dilas en voz alta después de que hable la otra persona. Luego cambia de papel.')}</p>
    <div class="row"><button class="btn" data-act="lgStep" data-s="practice">${lt('Next: Practice', 'Siguiente: Práctica')} ${ico('next')}</button></div></section>`; }
  else body = lgQuizBox(d, m, 'lesson', l, next, prev);
  return bar + head + tabs + body;
}
A.lgStep = b => { LS.step = b.dataset.s; if (LS.step === 'practice') LS.test = null; redraw(); const h = $('.lg-steps'); if (h) h.scrollIntoView({block:'start'}); const f = $('#main h2'); if (f) { f.setAttribute('tabindex', '-1'); f.focus({preventScroll:true}); } };
A.lgMe = b => { LS.me = b.dataset.w; redraw(); };
A.lgSay = b => lgSay(lgStore().target, b.dataset.t, false);
A.lgSlow = b => lgSay(lgStore().target, b.dataset.t, true);
A.lgMic = b => lgSpeak(lgStore().target, b.dataset.t, b.dataset.out);
A.lgPlayAll = () => { wantSound(); if(!requireSound())return;const epoch=soundEpoch;const id = lgStore().target, d = LGD[id], l = d && lgLessons(d).find(x => x.id === LS.lesson); if (!l) return; let k = 0;
  const one = () => { document.querySelectorAll('.lg-line.now').forEach(x => x.classList.remove('now')); if (!soundOn()||epoch!==soundEpoch||k >= l.dialog.length || !location.hash.includes(l.id)) return; const li = document.querySelector(`[data-line="${k}"]`); if (li) li.classList.add('now'); lgSay(id, l.dialog[k][1], false, () => { k++; setTimeout(one, 350); }); };
  one(); };

/* ---------- Questions (lesson practice, unit checks, final test, review) ---------- */
function lgMake(d, m, kind, scope){
  const id = m.id, units = d.units, canHear = lgCanSpeak();
  let pool, n, distract;
  if (kind === 'lesson') { pool = scope.items; n = 10; distract = scope.unit.lessons.flatMap(l => l.items); }
  else if (kind === 'final') { pool = lgItems(d); n = 40; distract = pool; }
  else if (kind === 'review') { const c = lgC(id), keys = Object.keys(c.miss); pool = lgItems(d).filter(it => keys.includes(it.key)); n = Math.min(15, pool.length); distract = lgItems(d); }
  else { const u = units.find(x => x.id === kind); if (!u) return []; pool = u.lessons.flatMap(l => l.items); n = 15; distract = pool; }
  const pick = lgShuffle(pool); while (pick.length < n && pool.length) pick.push(...lgShuffle(pool)); const use = pick.slice(0, n);
  const types = kind === 'lesson' ? ['mt', 'mt', 'tm', 'mt', 'hear', 'build', 'tm', 'hear', 'build', 'type'] : ['mt', 'tm', 'hear', 'build', 'type'];
  return use.map((it, k) => {
    let ty = types[k % types.length];
    const words = lgW(it);
    if (ty === 'build' && (it.t.includes(' / ') || words.length < 3 || words.length > 8)) ty = 'mt';
    if (ty === 'hear' && !canHear) ty = 'tm';
    if (ty === 'type' && it.t.length > 40) ty = 'mt';
    const others = lgShuffle(distract.filter(x => x !== it && x.t !== it.t && lgM(x.m) !== lgM(it.m)));
    const opts = [];
    for (const x of others) { if (opts.length >= 3) break; if (!opts.some(o => o.t === x.t || lgM(o.m) === lgM(x.m))) opts.push(x); }
    const choices = lgShuffle([it, ...opts]);
    if (ty === 'build') { const wr = it.wr || [], rom = {}; words.forEach((w, j) => { if (wr[j]) rom[w] = wr[j]; }); others.forEach(x => (x.w || []).forEach((w, j) => { if (x.wr && x.wr[j] && !rom[w]) rom[w] = x.wr[j]; }));
      const extra = [...new Set(lgShuffle(others.flatMap(lgW)).filter(w => !words.map(lgNorm).includes(lgNorm(w))))].slice(0, 2); return {ty, it, tiles:lgShuffle([...words, ...extra]), rom, got:[]}; }
    if (ty === 'type') return {ty, it};
    return {ty, it, choices, ans:choices.indexOf(it)};
  });
}
function lgQuizBox(d, m, kind, scope, next){
  const id = m.id, key = kind === 'lesson' ? 'L:' + scope.id : 'T:' + kind;
  const title = kind === 'lesson' ? lt('Practice', 'Práctica') : kind === 'final' ? lt('Final test', 'Examen final') : kind === 'review' ? lt('Review my words', 'Repasar mis palabras') : lt('Unit check', 'Prueba de la unidad');
  if (!LS.test || LS.test.key !== key) {
    return `<section class="band rr-check lg-q" aria-labelledby="lgqh"><h2 id="lgqh" class="h3" tabindex="-1">${title}</h2>
      <p>${kind === 'lesson' ? lt('10 questions: meanings, listening, building sentences and typing. Score 80% or more to finish the lesson.', '10 preguntas: significados, escuchar, armar oraciones y escribir. Saca 80% o más para terminar la lección.') : kind === 'final' ? lt('40 questions from the whole course. 80% or more passes.', '40 preguntas de todo el curso. Con 80% o más apruebas.') : kind === 'review' ? lt('Words and phrases you missed before. Get one right and it leaves your list.', 'Palabras y frases que fallaste antes. Si aciertas una, sale de tu lista.') : lt('15 questions from this unit. 80% or more passes.', '15 preguntas de esta unidad. Con 80% o más apruebas.')}</p>
      <div class="row"><button class="btn st-big" data-act="lgStart" data-k="${esc(key)}">${ico('play')}<span>${lt('Start', 'Empezar')}</span></button></div></section>`;
  }
  const T = LS.test;
  if (T.i >= T.qs.length) {
    const pct = Math.round(100 * T.right / T.qs.length), pass = pct >= 80;
    return `<section class="band qbox rr-check lg-q" aria-labelledby="lgqh"><h2 id="lgqh" class="h3" tabindex="-1">${title}: ${lt('done', 'listo')}</h2><div class="score">${T.right}/${T.qs.length} · ${pct}%</div>
      <p>${pass ? (kind === 'lesson' ? lt('Lesson complete. Well done!', '¡Lección completa. Bien hecho!') : lt('Passed. Well done!', '¡Aprobado. Bien hecho!')) : lt('Not yet. Review the words and try again; your best score is kept.', 'Todavía no. Repasa las palabras e inténtalo otra vez; se guarda tu mejor puntaje.')}</p>
      <div class="row"><button class="btn quiet" data-act="lgStart" data-k="${esc(key)}">${ico('retry')} ${lt('Try again', 'Intentar otra vez')}</button>${kind === 'lesson' && pass && next ? `<a class="btn" href="#lang/${id}/${next.id}">${lt('Next lesson', 'Siguiente lección')} ${ico('next')}</a>` : ''}${kind === 'lesson' && pass && !next ? `<a class="btn" href="#lang/${id}/final">${ico('trophy')} ${lt('Take the final test', 'Hacer el examen final')}</a>` : ''}${kind !== 'lesson' ? `<a class="btn" href="#lang/${id}">${lt('Course home', 'Inicio del curso')}</a>` : ''}</div></section>`;
  }
  const q = T.qs[T.i], done = T.ans != null;
  let ask = '', body = '';
  if (q.ty === 'mt') ask = LGI === 'es' ? `¿Cómo se dice <b>${esc(lgM(q.it.m))}</b>?` : `How do you say <b>${esc(lgM(q.it.m))}</b>?`;
  else if (q.ty === 'tm') ask = `${lt('What does this mean?', '¿Qué significa?')} <span class="lg-big sm" lang="${id}">${esc(q.it.t)}</span>${q.it.r ? ` <span class="lg-rom">${esc(q.it.r)}</span>` : ''}`;
  else if (q.ty === 'hear') ask = `${lt('Listen. What did you hear?', 'Escucha. ¿Qué oíste?')} <button class="btn sm" data-act="lgSay" data-t="${esc(q.it.t)}">${ico('speaker')} ${lt('Play', 'Reproducir')}</button> <button class="btn sm quiet" data-act="lgSlow" data-t="${esc(q.it.t)}">${ico('slow')} ${lt('Slow', 'Despacio')}</button>`;
  else if (q.ty === 'build') ask = `${lt('Build it', 'Arma la frase')}: <b>${esc(lgM(q.it.m))}</b>`;
  else ask = `${lt('Type it', 'Escríbelo')}: <b>${esc(lgM(q.it.m))}</b>`;
  if (q.choices) body = `<div class="opts" role="group" aria-label="${lt('Answer choices', 'Opciones de respuesta')}">${q.choices.map((ch, k) => `<button class="opt ${done ? (k === q.ans ? 'right' : k === T.ans ? 'wrong' : '') : ''}" data-act="lgPick" data-k="${k}"${done ? ' disabled' : ''}><span class="k">${'ABCD'[k]}</span><span${q.ty === 'tm' ? '' : ` lang="${id}"`}>${esc(q.ty === 'tm' ? lgM(ch.m) : ch.t)}</span>${q.ty !== 'tm' && ch.r ? `<span class="lg-rom lg-orom">${esc(ch.r)}</span>` : ''}</button>`).join('')}</div>`;
  else if (q.ty === 'build') body = `<div class="lg-built"${m.rtl ? ' dir="rtl"' : ''} aria-live="polite" aria-label="${lt('Your sentence', 'Tu frase')}">${q.got.length ? q.got.map((w, k) => `<button class="lg-tile in" data-act="lgUntile" data-k="${k}"${done ? ' disabled' : ''} lang="${id}">${esc(w)}${q.rom && q.rom[w] ? `<small class="lg-trom">${esc(q.rom[w])}</small>` : ''}</button>`).join('') : `<span class="muted small">${lt('Tap the words in order.', 'Toca las palabras en orden.')}</span>`}</div>
    <div class="lg-tiles"${m.rtl ? ' dir="rtl"' : ''}>${q.tiles.map((w, k) => q.used && q.used.includes(k) ? `<span class="lg-tile ghost" aria-hidden="true">${esc(w)}</span>` : `<button class="lg-tile" data-act="lgTile" data-k="${k}"${done ? ' disabled' : ''} lang="${id}">${esc(w)}${q.rom && q.rom[w] ? `<small class="lg-trom">${esc(q.rom[w])}</small>` : ''}</button>`).join('')}</div>
    ${done ? '' : `<div class="row"><button class="btn" data-act="lgCheck"${q.got.length ? '' : ' disabled'}>${lt('Check', 'Comprobar')}</button><button class="btn quiet" data-act="lgClear">${lt('Clear', 'Borrar')}</button></div>`}`;
  else body = `<label class="sr" for="lgType">${lt('Your answer', 'Tu respuesta')}</label><input id="lgType" class="lg-in" lang="${id}" autocomplete="off" autocapitalize="off" spellcheck="false" value="${esc(T.typed || '')}"${done ? ' disabled' : ''}>${q.it.r && !done ? `<p class="small muted lg-rhint">${m.romName ? lt(`Type it in ${esc(m.script[0])} or in ${esc(m.romName[0])}. Tone marks are optional.`, `Escríbelo en ${esc(m.script[1])} o en ${esc(m.romName[1])}. Las marcas de tono son opcionales.`) : ''}</p>` : ''}
    ${(m.keys || []).length && !done ? `<div class="lg-keys" aria-label="${lt('Special letters', 'Letras especiales')}">${m.keys.map(ch => `<button class="lg-key" data-act="lgKey" data-c="${ch}" lang="${id}">${ch}</button>`).join('')}</div>` : ''}
    ${done ? '' : `<div class="row"><button class="btn" data-act="lgCheck">${lt('Check', 'Comprobar')}</button></div>`}`;
  const fb = done ? `<div class="fb ${T.ok ? 'good' : 'bad'}" role="status"><b>${T.ok ? lt('Right.', 'Correcto.') : lt('Not quite.', 'Casi.')}</b> ${T.ok && T.accent ? lt('Watch the accents', 'Cuidado con los acentos') + ': ' : T.ok ? '' : lt('Answer', 'Respuesta') + ': '}${lgT(id, q.it.t, q.it.r)} = ${esc(lgM(q.it.m))} ${lgSoundBtns(id, q.it.t, 'lgfb', false)}<div class="lg-out" id="lgfb" aria-live="polite"></div>
    <div class="row" style="margin-top:10px"><button class="btn" data-act="lgNextQ" id="lgNextQ">${T.i + 1 < T.qs.length ? lt('Next question', 'Siguiente pregunta') : lt('See my score', 'Ver mi resultado')}</button></div></div>` : '';
  return `<section class="band qbox rr-check lg-q" aria-labelledby="lgqh"><p class="small muted">${title} · ${lt(`Question ${T.i + 1} of ${T.qs.length}`, `Pregunta ${T.i + 1} de ${T.qs.length}`)}</p>${meter(Math.round(100 * T.i / T.qs.length))}
    <h2 class="lg-ask" id="lgqh" tabindex="-1">${ask}</h2>${body}${fb}</section>`;
}
function lgTest(d, m, kind){
  const id = m.id, u = d.units.find(x => x.id === kind), c = lgC(id);
  if (LS.lesson !== 'T:' + kind) Object.assign(LS, {lesson:'T:' + kind, test:null});
  if (kind === 'review' && !Object.keys(c.miss).length && !(LS.test && LS.test.key === 'T:review'))
    return `<nav class="rr-top"><a class="btn ghost sm" href="#lang/${id}">${ico('back')} ${lt('Course home', 'Inicio del curso')}</a></nav><section class="band"><h1 tabindex="-1">${lt('Review my words', 'Repasar mis palabras')}</h1><p>${lt('Nothing to review yet. Words you miss in practice will collect here.', 'Aún no hay nada que repasar. Aquí se juntan las palabras que fallas en la práctica.')}</p><div class="row"><a class="btn" href="#lang/${id}">${lt('Course home', 'Inicio del curso')}</a></div></section>`;
  if (kind !== 'final' && kind !== 'review' && !u) return `<section class="band"><h1 tabindex="-1">${lt('Not found', 'No encontrado')}</h1></section>`;
  const h1 = kind === 'final' ? lt('Final test', 'Examen final') : kind === 'review' ? lt('Review my words', 'Repasar mis palabras') : `${lt('Unit check', 'Prueba de la unidad')}: ${esc(lgM(u.title))}`;
  return `<nav class="rr-top" aria-label="${lt('Test', 'Prueba')}"><a class="btn ghost sm" href="#lang/${id}">${ico('back')} ${lt('Course home', 'Inicio del curso')}</a></nav>
    <header class="band lg-lh"><p class="eyebrow">${esc(lgM(d.title))}</p><h1 tabindex="-1">${h1}</h1></header>${lgQuizBox(d, m, kind === 'final' || kind === 'review' ? kind : u.id, u)}`;
}
const lgCur = () => { const id = lgStore().target, d = LGD[id], m = lgMeta(id); return {id, d, m}; };
A.lgStart = b => { const {d, m} = lgCur(); if (!d) return; const k = b.dataset.k, kind = k.startsWith('L:') ? 'lesson' : k.slice(2);
  const scope = kind === 'lesson' ? lgLessons(d).find(l => l.id === k.slice(2)) : null;
  LS.test = {key:k, kind, scope:scope && scope.id, qs:lgMake(d, m, kind, scope), i:0, right:0, ans:null}; redraw(); lgFocusQ(); };
const lgFocusQ = () => setTimeout(() => { const e = $('#lgqh'); if (e) { e.focus({preventScroll:true}); e.scrollIntoView({block:'nearest'}); } const t = $('#lgType'); if (t && !t.disabled) t.focus(); }, 30);
function lgMark(ok, accent){ const T = LS.test, q = T.qs[T.i], {id} = lgCur(), c = lgC(id);
  T.ok = ok; T.accent = !!accent; if (ok) { T.right++; if (c.miss[q.it.key]) delete c.miss[q.it.key]; } else c.miss[q.it.key] = (c.miss[q.it.key] || 0) + 1;
  S.questionAttempts = (+S.questionAttempts || 0) + 1; if (ok) S.correctAnswers = (+S.correctAnswers || 0) + 1; save(); }
A.lgPick = b => { const T = LS.test; if (!T || T.ans != null) return; T.ans = +b.dataset.k; lgMark(T.ans === T.qs[T.i].ans); redraw(); setTimeout(() => { const n = $('#lgNextQ'); if (n) n.focus(); }, 30); };
A.lgTile = b => { const T = LS.test, q = T && T.qs[T.i]; if (!q || T.ans != null) return; const k = +b.dataset.k; q.used = q.used || []; q.used.push(k); q.got.push(q.tiles[k]); redraw(); };
A.lgUntile = b => { const T = LS.test, q = T && T.qs[T.i]; if (!q || T.ans != null) return; const k = +b.dataset.k; q.got.splice(k, 1); q.used.splice(k, 1); redraw(); };
A.lgClear = () => { const T = LS.test, q = T && T.qs[T.i]; if (!q) return; q.got = []; q.used = []; redraw(); };
A.lgKey = b => { const t = $('#lgType'); if (!t) return; const s = t.selectionStart ?? t.value.length; t.value = t.value.slice(0, s) + b.dataset.c + t.value.slice(t.selectionEnd ?? s); t.focus(); t.selectionStart = t.selectionEnd = s + 1; LS.test.typed = t.value; };
A.lgCheck = () => { const T = LS.test, q = T && T.qs[T.i]; if (!q || T.ans != null) return;
  if (q.ty === 'build') { const said = q.got.join(lgJ(q.it)); T.ans = said; lgMark(lgAlts(q.it.t).some(a => lgNorm(a) === lgNorm(said))); }
  else { const t = $('#lgType'), v = t ? t.value : ''; T.typed = v; T.ans = v; const exact = lgAlts(q.it.t).some(a => a.toLowerCase().replace(/[¿¡?!.,]/g, '').trim() === v.toLowerCase().replace(/[¿¡?!.,]/g, '').trim()), ok = lgAlts(q.it.t).some(a => lgNorm(a) === lgNorm(v)) || lgRomOK(q.it, v); lgMark(ok, ok && !exact && !lgRomOK(q.it, v)); }
  redraw(); setTimeout(() => { const n = $('#lgNextQ'); if (n) n.focus(); }, 30); };
A.lgNextQ = () => { const T = LS.test; if (!T) return; T.i++; T.ans = null; T.typed = ''; T.ok = false;
  if (T.i >= T.qs.length) { const {id, d} = lgCur(), c = lgC(id), pct = Math.round(100 * T.right / T.qs.length), nm = lgM(d.title);
    if (T.kind === 'lesson') { if (pct >= 80 && (c.done[T.scope] == null || pct > c.done[T.scope])) c.done[T.scope] = pct; c.last = T.scope; const l = lgLessons(d).find(x => x.id === T.scope); log(`${nm}: practiced "${l ? lgM(l.title) : T.scope}" (${pct}%)`); }
    else if (T.kind !== 'review') { c.tests[T.kind] = Math.max(c.tests[T.kind] || 0, pct); log(`${nm}: ${T.kind === 'final' ? 'final test' : 'unit check'} ${pct}%`); }
    save(); }
  redraw(); lgFocusQ(); };
document.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target && e.target.id === 'lgType') { e.preventDefault(); A.lgCheck(); } });
document.addEventListener('input', e => { if (e.target && e.target.id === 'lgType' && LS.test) LS.test.typed = e.target.value; });
addEventListener('hashchange', () => { if (!/^#lang\//.test(location.hash)) { try { if (lgRec) lgRec.abort(); if (lgMR && lgMR.state !== 'inactive') lgMR.stop(); if (lgCanSpeak()) hushVoice(); } catch (_) {} } });

/* ---------- Where World languages shows up: Home "Where to?", Humanities school, Study help ---------- */
if (typeof stGo === 'function') { const _stGo = stGo; stGo = function(h){ const r = _stGo(h); r.splice(Math.min(3, r.length), 0, ['#languages', 'globe', tx('World languages', 'Idiomas del mundo'), tx(`${lgReady().length} languages to learn`, `${lgReady().length} idiomas para aprender`)]); return r; }; }
if (typeof SCHOOLS !== 'undefined') { const hum = SCHOOLS.find(s => s.id === 'humanities'); if (hum) { hum.tools.unshift(['languages', 'World languages']); hum.blurb = ['History, culture, world languages and understanding people.', 'Historia, cultura, idiomas del mundo y comprender a las personas.']; } }
if (/[?&]gametest\b/.test(location.search)) window.__lg = {LGD, LS, lgStore, lgC, lgMake, lgScore, lgNorm, lgLoad};  // used by tests/run32-languages.js only
