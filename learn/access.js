/* McLearn accessibility center (access.js), version 1.0, 2026-12-31.
   One file for every McLearn site and app. Add <script src="/learn/access.js" defer></script> before </body>.
   People choose how they want to use the page: captions, read aloud, large text, high contrast, easy reading,
   calm screen, big buttons, keyboard help and one-switch scanning. Choices can be mixed.
   Nothing is sent anywhere: choices stay in this browser (key mclearn_access_v1) and can be cleared in the panel. */
(() => {
  'use strict';
  if (window.MLAccess) return;
  const KEY = 'mclearn_access_v1', doc = document, root = doc.documentElement;
  const es = () => /^es/i.test(root.lang || ''), t = (a, b) => es() ? b : a;
  const DEF = {size:100, font:false, space:false, contrast:'', links:false, calm:false, big:false, focus:false, ruler:false, captions:false, tap:false, scan:false, rate:1};
  let P = {...DEF}, seen = false;
  try { const v = JSON.parse(localStorage.getItem(KEY) || 'null'); if (v && typeof v === 'object') { seen = true; for (const k in DEF) if (typeof v[k] === typeof DEF[k]) P[k] = v[k]; } } catch (e) {}
  if (![100, 115, 130, 150, 175, 200].includes(P.size)) P.size = 100;
  if (!['', 'dark', 'light'].includes(P.contrast)) P.contrast = '';
  const store = () => { try { localStorage.setItem(KEY, JSON.stringify(P)); return true; } catch (e) { return false; } };

  /* ---------- Styles ---------- */
  const H = 'html.mla-', N = ':not(#mla *):not(#mla)';
  const css = `
#mla-open{position:fixed;left:max(10px,env(safe-area-inset-left));bottom:calc(var(--mla-b,14px) + env(safe-area-inset-bottom));z-index:2147483000;min-width:48px;height:48px;padding:0 12px;border-radius:24px;border:3px solid #fff;background:#7a1f38;color:#fff;font:700 15px/1 system-ui,sans-serif;display:flex;align-items:center;gap:8px;cursor:pointer;box-shadow:0 2px 10px rgba(0,0,0,.45)}
#mla-open svg{width:24px;height:24px;flex:none}#mla-open:focus-visible{outline:4px solid #ffbf00;outline-offset:3px}
.mla-sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
#mla{position:fixed;inset:0;margin:auto;width:min(720px,100%);max-width:100%;height:fit-content;max-height:100dvh;overflow:auto;border:0;border-radius:18px;padding:0;background:#fff;color:#111;font:400 18px/1.5 system-ui,Segoe UI,Roboto,sans-serif;text-align:left;z-index:2147483001}
#mla::backdrop{background:rgba(0,0,0,.65)}#mla .in{padding:20px}#mla h2{font:700 26px/1.25 system-ui,sans-serif;margin:0 0 6px;color:#111}#mla h3{font:700 20px/1.3 system-ui,sans-serif;margin:22px 0 8px;color:#111}
#mla p{margin:0 0 10px;color:#222;font-size:17px}#mla .g{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:10px}
#mla button,#mla select{font:600 17px/1.3 system-ui,sans-serif;min-height:52px;border:2px solid #7a1f38;border-radius:12px;background:#fff;color:#7a1f38;padding:10px 14px;text-align:left;cursor:pointer;width:100%;box-sizing:border-box;margin:0}
#mla button small{display:block;font-weight:400;font-size:15px;color:#333;margin-top:2px}#mla button[aria-pressed=true]{background:#7a1f38;color:#fff}#mla button[aria-pressed=true] small{color:#fff}
#mla button[aria-pressed=true]::before{content:"✓ "}#mla .bar{display:flex;gap:10px;flex-wrap:wrap}#mla .bar button{width:auto;text-align:center;flex:1 1 130px}
#mla .x{position:sticky;bottom:0;background:#fff;padding:12px 20px;border-top:1px solid #bbb}#mla .x button{background:#7a1f38;color:#fff;text-align:center}
#mla :focus-visible{outline:4px solid #b35c00;outline-offset:2px}#mla label{display:block;font-weight:600;margin:10px 0 6px;color:#111}#mla a{color:#7a1f38;text-decoration:underline}#mla ul{margin:0 0 10px;padding-left:22px}#mla li{margin:4px 0;color:#222;font-size:17px}
#mla-cap{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(76px + env(safe-area-inset-bottom));width:min(760px,calc(100% - 20px));z-index:2147482999;background:#000;color:#fff;border:2px solid #fff;border-radius:12px;padding:12px 52px 12px 16px;box-sizing:border-box;font:600 21px/1.45 system-ui,sans-serif;max-height:36vh;overflow:auto}
#mla-cap[hidden]{display:none}#mla-cap button{position:absolute;right:4px;top:4px;width:44px;height:44px;border:0;background:transparent;color:#fff;font-size:24px;cursor:pointer}
#mla-rul{position:fixed;left:0;right:0;height:64px;border-top:4px solid #b35c00;border-bottom:4px solid #b35c00;background:rgba(255,220,90,.16);pointer-events:none;z-index:2147482990}
.mla-now{outline:4px solid #b35c00!important;outline-offset:3px!important;background-color:#fff3c4!important;color:#111!important}
.mla-scan{outline:6px solid #d00000!important;outline-offset:3px!important;box-shadow:0 0 0 10px #ffe600!important}
#mla-flash{position:fixed;inset:0;border:16px solid #ffbf00;pointer-events:none;z-index:2147482998}
${H}font body *${N}{font-family:Verdana,Tahoma,"DejaVu Sans",sans-serif!important}
${H}space p,${H}space li,${H}space dd,${H}space td,${H}space label,${H}space blockquote{line-height:1.9!important;letter-spacing:.05em!important;word-spacing:.14em!important}${H}space p,${H}space li{margin-bottom:1em!important}${H}space p{max-width:68ch}
${H}lg :is(h1,h2,h3,p,a,b,small,span,button,li,td,th)${N}{overflow-wrap:anywhere}
${H}links a${N}{text-decoration:underline!important;text-decoration-thickness:2px!important;text-underline-offset:3px!important}
${H}big button${N},${H}big a.btn,${H}big input:not([type=checkbox]):not([type=radio]),${H}big select,${H}big summary,${H}big nav a,${H}big [role=button]{min-height:56px!important;min-width:56px}${H}big input[type=checkbox],${H}big input[type=radio]{width:30px!important;height:30px!important}
${H}big label{min-height:48px}
${H}calm *,${H}calm *::before,${H}calm *::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
${H}focus :focus-visible{outline:5px solid #b35c00!important;outline-offset:3px!important;box-shadow:0 0 0 9px #ffe600!important}
${H}dark body,${H}dark body *${N}:not(svg):not(svg *):not(img):not(video):not(canvas):not(#mla-cap):not(#mla-open):not(#mla-open *){background-color:#000!important;background-image:none!important;color:#fff!important;border-color:#fff!important;text-shadow:none!important;box-shadow:none!important;transition:none!important}
${H}dark a${N},${H}dark a *${N}{color:#ffe600!important}${H}dark button${N},${H}dark .btn,${H}dark input,${H}dark select,${H}dark textarea{border:2px solid #fff!important}
${H}light body,${H}light body *${N}:not(svg):not(svg *):not(img):not(video):not(canvas):not(#mla-cap):not(#mla-cap *):not(#mla-open):not(#mla-open *){background-color:#fff!important;background-image:none!important;color:#000!important;border-color:#000!important;text-shadow:none!important;box-shadow:none!important;transition:none!important}
${H}light a${N},${H}light a *${N}{color:#7a1f38!important}${H}light button${N},${H}light .btn,${H}light input,${H}light select,${H}light textarea{border:2px solid #000!important}
${H}dark [aria-pressed=true]${N},${H}dark [aria-current]${N},${H}dark [aria-selected=true]${N},${H}light [aria-pressed=true]${N},${H}light [aria-current]${N},${H}light [aria-selected=true]${N}{outline:4px solid currentColor!important}
${H}dark svg text,${H}light svg text{paint-order:stroke}
@media (forced-colors:active){#mla-open,#mla button{border:2px solid ButtonText}#mla button[aria-pressed=true]{background:Highlight;color:HighlightText;forced-color-adjust:none}}
@media print{#mla-open,#mla-cap,#mla-rul,#mla-flash{display:none!important}}
#mla :is(h2,h3,p,label,li){color:#111!important}
.mla-fit{min-width:0!important;max-width:100%!important;white-space:normal!important;overflow-wrap:anywhere!important}.mla-fitw{flex-wrap:wrap!important}.mla-fit1{grid-template-columns:minmax(0,1fr)!important}.mla-fith{height:auto!important}
#mla-open.mla-in{position:static;padding:0;width:48px;justify-content:center;border-color:#f2bda8;box-shadow:none}#mla-open.mla-in b{display:none}
#mla[open]{display:flex;flex-direction:column;overflow:hidden}#mla .in{overflow:auto;flex:1 1 auto;min-height:0}#mla .x{flex:none;position:static}
@media (max-width:640px){#mla-open b{display:none}#mla{border-radius:0;height:100dvh}#mla-cap{font-size:19px}}`;
  const st = doc.createElement('style'); st.id = 'mla-css'; st.textContent = css; doc.head.appendChild(st);

  /* ---------- Apply ---------- */
  /* Larger text must not push a page sideways. Anything that sticks out is allowed to wrap, grids become one column, and only
     if that is still not enough does the size step down, never below 120%. */
  let fitT = 0, fitting = false;
  const zoomTo = z => { root.style.setProperty('--mla-z', z / 100); for (const c of doc.body.children) if (!/^mla/.test(c.id) && !/^(SCRIPT|STYLE|DIALOG)$/.test(c.tagName)) c.style.zoom = z === 100 ? '' : String(z / 100); };
  const over = () => root.scrollWidth > innerWidth + 1;
  function fit(){
    fitting = true; try {
      doc.querySelectorAll('.mla-fit').forEach(e => e.classList.remove('mla-fit', 'mla-fitw', 'mla-fit1', 'mla-fith'));
      if (P.size === 100 && !P.space && !P.big && !P.font) return; zoomTo(P.size);
      const held = e => { for (let a = e.parentElement; a && a !== doc.body; a = a.parentElement) { const s = getComputedStyle(a); if (/auto|scroll|hidden|clip/.test(s.overflowX) || s.position === 'fixed') return true; } return false; };
      const pass = () => { for (let n = 0; n < 9 && over(); n++) for (const e of doc.body.querySelectorAll('*')) { if (/^mla/.test(e.id) || e.closest('#mla,#mla-cap,#mla-open')) continue; const r = e.getBoundingClientRect(); if (!r.width || r.right <= innerWidth + 1 || getComputedStyle(e).position === 'fixed' || held(e)) continue;
        for (let a = e; a && a !== doc.body; a = a.parentElement) { if (a.closest('svg') && a.tagName !== 'svg') continue; const s = getComputedStyle(a); a.classList.add('mla-fit'); if (/flex/.test(s.display) && /^row/.test(s.flexDirection)) a.classList.add('mla-fitw'); if (n && /grid/.test(s.display)) a.classList.add('mla-fit1'); if (n && /flex/.test(s.display)) a.classList.add('mla-fith'); } } };
      pass(); for (let z = P.size - 10; over() && z >= 120; z -= 10) { zoomTo(z); pass(); }
    } finally { setTimeout(() => { fitting = false; }, 0); }
  }
  const fitSoon = () => { clearTimeout(fitT); fitT = setTimeout(fit, 60); };
  addEventListener('resize', () => { if (P.size !== 100) fitSoon(); }); addEventListener('hashchange', () => { if (P.size !== 100 || P.space || P.big) setTimeout(fitSoon, 250); });
  let rul = null;
  function apply(){
    for (const k of ['font', 'space', 'links', 'calm', 'big', 'focus']) root.classList.toggle('mla-' + k, !!P[k]);
    root.classList.toggle('mla-lg', P.size >= 150);
    root.classList.toggle('mla-dark', P.contrast === 'dark'); root.classList.toggle('mla-light', P.contrast === 'light');
    zoomTo(P.size);
    if (P.ruler && !rul) { rul = doc.createElement('div'); rul.id = 'mla-rul'; rul.setAttribute('aria-hidden', 'true'); rul.style.top = '40vh'; doc.body.appendChild(rul); }
    if (!P.ruler && rul) { rul.remove(); rul = null; }
    if (P.calm) doc.querySelectorAll('video[autoplay]').forEach(v => { try { v.pause(); } catch (e) {} });
    P.scan ? scanStart() : scanStop();
    fitSoon();
    root.dataset.mlaCaptions = P.captions ? 'on' : 'off';
    try { window.dispatchEvent(new CustomEvent('mclearn-access', {detail:{...P}})); } catch (e) {}
  }
  addEventListener('pointermove', e => { if (rul) rul.style.top = Math.max(0, e.clientY - 32) + 'px'; }, {passive:true});
  addEventListener('touchmove', e => { if (rul && e.touches[0]) rul.style.top = Math.max(0, e.touches[0].clientY - 90) + 'px'; }, {passive:true});
  doc.addEventListener('focusin', e => { if (rul && e.target.getBoundingClientRect) { const r = e.target.getBoundingClientRect(); rul.style.top = Math.max(0, r.top + r.height / 2 - 32) + 'px'; } });

  /* ---------- Captions: everything spoken by the device voice or by a McLearn recording is written on screen ---------- */
  let cap = null, capT = 0;
  function caption(text, keep){
    text = String(text || '').replace(/\s+/g, ' ').trim(); if (!P.captions || !text) return;
    if (!cap) { cap = doc.createElement('div'); cap.id = 'mla-cap'; const s = doc.createElement('span'); s.setAttribute('aria-hidden', 'true'); const b = doc.createElement('button'); b.type = 'button'; b.textContent = '×'; b.setAttribute('aria-label', t('Hide caption', 'Ocultar subtítulo')); b.onclick = () => { cap.hidden = true; }; cap.append(s, b); doc.body.appendChild(cap); }
    cap.firstChild.textContent = text; cap.hidden = false; clearTimeout(capT); if (!keep) capT = setTimeout(() => { if (cap) cap.hidden = true; }, Math.max(6000, text.length * 110));
  }
  const SY = window.speechSynthesis;
  if (SY && typeof SY.speak === 'function') { const sp = SY.speak.bind(SY); try { SY.speak = u => { if (u && u.text) { const go = () => caption(u.text); try { u.addEventListener('start', go, {once:true}); } catch (e) { go(); } } return sp(u); }; } catch (e) {} }
  const name = m => { const k = m.getAttribute('aria-label') || m.title || (m.closest('article,li,figure,section') || doc.body).querySelector('h1,h2,h3,h4,b,figcaption')?.textContent || doc.title; return String(k).trim().slice(0, 90); };
  doc.addEventListener('play', e => {
    const m = e.target; if (!P.captions || !(m instanceof HTMLMediaElement)) return;
    const tr = [...(m.textTracks || [])].find(x => /captions|subtitles/.test(x.kind)); if (tr) { tr.mode = 'showing'; return; }
    caption(t('Sound is playing: ', 'Se reproduce sonido: ') + name(m) + t('. No written version was found for this sound.', '. No se encontró una versión escrita de este sonido.'));
  }, true);
  /* A flash on screen in place of a sound. Any page can call MLAccess.signal('Time is up'). One soft flash only. */
  function signal(text){ if (!P.captions) return; const f = doc.createElement('div'); f.id = 'mla-flash'; f.setAttribute('aria-hidden', 'true'); doc.body.appendChild(f); setTimeout(() => f.remove(), 1400); caption(text || t('Alert', 'Aviso')); }

  /* ---------- Read aloud ---------- */
  const canSpeak = !!(SY && window.SpeechSynthesisUtterance);
  let run = 0, now = null, reading = false;
  const voice = () => { const l = es() ? 'es' : 'en', vs = (SY.getVoices() || []).filter(v => String(v.lang).toLowerCase().startsWith(l)); const q = v => (/natural|neural|premium|enhanced/i.test(v.name) ? 50 : 0) + (/google|online/i.test(v.name) ? 20 : 0) + (/samantha|ava|allison|aria|jenny|paulina|monica/i.test(v.name) ? 15 : 0) + (/en[-_]us|es[-_](us|mx)/i.test(v.lang) ? 5 : 0) - (/compact|espeak|novelty|whisper|zarvox|bells|albert|fred/i.test(v.name) ? 60 : 0); return vs.sort((a, b) => q(b) - q(a))[0] || null; };
  function say(text, end){ const u = new SpeechSynthesisUtterance(text), v = voice(); if (v) u.voice = v; u.lang = v ? v.lang : es() ? 'es-US' : 'en-US'; u.rate = P.rate || 1; let did = false; const fin = () => { if (!did) { did = true; end && end(); } }; u.onend = fin; u.onerror = fin; SY.speak(u); }
  const stopMark = () => { if (now) now.classList.remove('mla-now'); now = null; };
  function stop(){ run++; reading = false; if (canSpeak) SY.cancel(); stopMark(); sync(); }
  const shown = e => e.offsetParent !== null && getComputedStyle(e).visibility !== 'hidden';
  const words = e => (e.getAttribute('aria-label') || e.innerText || e.alt || e.value || '').replace(/\s+/g, ' ').trim();
  function blocks(){ const m = doc.querySelector('main') || doc.querySelector('[role=main]') || doc.body, sel = 'h1,h2,h3,h4,h5,p,li,dt,dd,th,td,figcaption,blockquote,label,button,summary,img[alt]'; return [...m.querySelectorAll(sel)].filter(e => !e.closest('#mla,#mla-open,#mla-cap,[aria-hidden=true]') && !(e.parentElement && e.parentElement.closest(sel.replace(',img[alt]', ''))) && shown(e) && words(e)); }
  const chunks = s => s.match(/.{1,220}(?:[.!?;:,](?=\s|$)|\s|$)/g) || [s];
  function readPage(){ if (!canSpeak) return; stop(); const id = ++run, list = blocks(); reading = true; sync(); let i = 0;
    const next = () => { if (id !== run) return; stopMark(); const e = list[i++]; if (!e) { reading = false; sync(); return; } if (!e.isConnected) return next(); now = e; e.classList.add('mla-now'); e.scrollIntoView({block:'center', behavior:'auto'}); const c = chunks(words(e)); let k = 0; const part = () => { if (id !== run) return; if (k >= c.length) return next(); say(c[k++], part); }; part(); }; next(); }
  let last = 0; const hear = e => { if (!P.tap || !canSpeak || reading) return; const el = e.target.closest && e.target.closest('a,button,label,summary,h1,h2,h3,h4,p,li,td,th,input,select,textarea,img'); if (!el || Date.now() - last < 250) return; last = Date.now(); let s = words(el); if (/^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName)) { const l = el.labels && el.labels[0]; s = (l ? l.innerText : el.getAttribute('aria-label') || el.placeholder || '') + '. ' + (el.type === 'password' ? '' : el.tagName === 'SELECT' ? el.selectedOptions[0]?.text || '' : el.value || ''); } if (s) { SY.cancel(); chunks(s.slice(0, 1200)).forEach(x => say(x)); } };
  doc.addEventListener('click', hear, true); doc.addEventListener('focusin', e => { if (e.target.matches && e.target.matches('a,button,input,select,textarea,summary')) hear(e); });

  /* ---------- One-switch scanning: each control is outlined in turn; Space, Enter or a tap anywhere chooses it ---------- */
  let sT = 0, sI = -1, sE = null;
  const FOC = 'a[href],button:not([disabled]),input:not([disabled]):not([type=hidden]),select:not([disabled]),textarea:not([disabled]),summary,[tabindex="0"]';
  const scanList = () => { const d = doc.querySelector('#mla[open]') || [...doc.querySelectorAll('dialog[open]')].pop() || doc; return [...d.querySelectorAll(FOC)].filter(e => shown(e) || e.id === 'mla-open'); };
  function scanStep(){ const l = scanList(); if (sE) sE.classList.remove('mla-scan'); if (!l.length) return; sI = (l.indexOf(sE) + 1) % l.length; if (!sE) sI = 0; sE = l[sI]; sE.classList.add('mla-scan'); sE.scrollIntoView({block:'nearest'}); if (P.tap && canSpeak) { SY.cancel(); say(words(sE).slice(0, 160) || 'control'); } }
  function pick(e){ if (!P.scan || !sE || !e.isTrusted) return; if (e.type === 'keydown' && e.key !== ' ' && e.key !== 'Enter') return; if (e.type === 'keydown' && /^(TEXTAREA|INPUT)$/.test(doc.activeElement.tagName) && doc.activeElement === sE && !/^(checkbox|radio|button|submit)$/.test(sE.type || '')) return; e.preventDefault(); e.stopPropagation(); if (e.type !== 'click') { const x = sE; x.focus(); x.click(); } }
  function scanStart(){ if (sT) return; sT = setInterval(scanStep, 2200); addEventListener('keydown', pick, true); addEventListener('pointerdown', pick, true); addEventListener('click', blockTap, true); scanStep(); }
  function blockTap(e){ if (P.scan && e.isTrusted && e.detail > 0) { e.preventDefault(); e.stopPropagation(); } }
  function scanStop(){ if (!sT) return; clearInterval(sT); sT = 0; if (sE) sE.classList.remove('mla-scan'); sE = null; removeEventListener('keydown', pick, true); removeEventListener('pointerdown', pick, true); removeEventListener('click', blockTap, true); }

  /* ---------- The panel ---------- */
  const PRE = [
    ['hear', ["I can't hear, or I'm hard of hearing", 'No oigo, o me cuesta oír'], ['Written captions for speech, and a flash in place of sounds', 'Subtítulos de la voz y un destello en lugar de sonidos'], {captions:true}],
    ['blind', ["I can't see, or I use a screen reader", 'No veo, o uso un lector de pantalla'], ['Hear each thing you touch or move to. Turn this off if your own screen reader is on', 'Escucha cada cosa que tocas. Apágalo si ya usas tu lector de pantalla'], {tap:true, calm:true, focus:true}],
    ['low', ['I have low vision', 'Tengo baja visión'], ['Large text, strong contrast and clear outlines', 'Texto grande, contraste fuerte y contornos claros'], {size:150, contrast:'dark', links:true, focus:true}],
    ['hands', ['Small buttons are hard for me', 'Los botones pequeños me cuestan'], ['Bigger buttons and clear keyboard outlines', 'Botones más grandes y contornos claros para el teclado'], {big:true, focus:true}],
    ['switch', ['I use one switch or one key', 'Uso un interruptor o una tecla'], ['The page moves through the buttons for you. Press Space, or tap anywhere, to choose', 'La página recorre los botones. Presiona Espacio o toca para elegir'], {scan:true, big:true, calm:true}],
    ['read', ['Reading is hard, or I have dyslexia', 'Leer me cuesta, o tengo dislexia'], ['Plain letters, more space, a reading line and read aloud', 'Letras claras, más espacio, línea de lectura y voz'], {font:true, space:true, ruler:true, size:115}],
    ['calm', ['Busy or moving screens bother me', 'Me molestan las pantallas con movimiento'], ['Stops motion and keeps things still', 'Detiene el movimiento'], {calm:true}],
    ['talk', ["I don't speak, or not all the time", 'No hablo, o no siempre'], ['You never have to talk here. Everything can be typed or tapped. Captions are on too', 'Aquí nunca tienes que hablar. Todo se puede escribir o tocar'], {captions:true}]];
  const OPT = [['captions', ['Captions for speech', 'Subtítulos de la voz']], ['tap', ['Hear what I touch', 'Oír lo que toco']], ['font', ['Easy-to-read letters', 'Letras fáciles de leer']], ['space', ['More space between words and lines', 'Más espacio entre palabras y líneas']], ['ruler', ['Reading line', 'Línea de lectura']], ['links', ['Underline links', 'Subrayar enlaces']], ['big', ['Bigger buttons', 'Botones más grandes']], ['focus', ['Strong outline on the chosen item', 'Contorno fuerte en lo elegido']], ['calm', ['Stop motion', 'Detener el movimiento']], ['scan', ['One-switch scanning', 'Recorrido con un interruptor']]];
  let dlg = null, back = null;
  const on = pr => Object.keys(pr).every(k => k === 'size' ? P.size >= pr.size : P[k] === pr[k]);
  function build(){
    dlg = doc.createElement('dialog'); dlg.id = 'mla'; dlg.setAttribute('aria-labelledby', 'mla-h');
    const B = (k, v, a, b, p) => `<button type="button" data-k="${k}" data-v="${v}" aria-pressed="${p}">${a}${b ? `<small>${b}</small>` : ''}</button>`;
    dlg.innerHTML = `<div class="in"><h2 id="mla-h" tabindex="-1">${t('How do you want to use this?', '¿Cómo quieres usar esto?')}</h2>
      <p>${t('Choose as many as you like. You can change them at any time. Your choices stay on this device.', 'Elige todo lo que quieras. Puedes cambiarlo cuando quieras. Tus opciones se quedan en este dispositivo.')}</p>
      <div class="g" role="group" aria-label="${t('Quick choices', 'Opciones rápidas')}">${PRE.map(p => B('pre', p[0], t(...p[1]), t(...p[2]), on(p[3]))).join('')}</div>
      <h3>${t('Read this page to me', 'Léeme esta página')}</h3>${canSpeak ? `<div class="bar"><button type="button" data-k="read">${t('Start reading', 'Empezar a leer')}</button><button type="button" data-k="stop">${t('Stop', 'Detener')}</button></div>
      <label for="mla-rate">${t('Reading speed', 'Velocidad de lectura')}</label><select id="mla-rate">${[[.75, t('Slower', 'Más lenta')], [1, t('Normal', 'Normal')], [1.25, t('Faster', 'Más rápida')], [1.5, t('Fast', 'Rápida')]].map(([v, n]) => `<option value="${v}"${P.rate === v ? ' selected' : ''}>${n}</option>`).join('')}</select>` : `<p>${t('This browser has no built-in voice. Your device may have its own screen reader.', 'Este navegador no tiene voz. Tu dispositivo puede tener un lector de pantalla.')}</p>`}
      <h3>${t('Text size', 'Tamaño del texto')}</h3><div class="bar" role="group" aria-label="${t('Text size', 'Tamaño del texto')}">${[100, 115, 130, 150, 175, 200].map(n => `<button type="button" data-k="size" data-v="${n}" aria-pressed="${P.size === n}" style="flex:1 1 84px">${n}%</button>`).join('')}</div>
      <h3>${t('Colors', 'Colores')}</h3><div class="bar" role="group" aria-label="${t('Colors', 'Colores')}">${[['', t('Regular', 'Normales')], ['dark', t('White on black', 'Blanco sobre negro')], ['light', t('Black on white', 'Negro sobre blanco')]].map(([v, n]) => `<button type="button" data-k="contrast" data-v="${v}" aria-pressed="${P.contrast === v}">${n}</button>`).join('')}</div>
      <h3>${t('Mix your own', 'Elige tus opciones')}</h3><div class="g" role="group" aria-label="${t('More choices', 'Más opciones')}">${OPT.map(([k, n]) => `<button type="button" data-k="opt" data-v="${k}" aria-pressed="${!!P[k]}">${t(...n)}</button>`).join('')}</div>
      <h3>${t('Good to know', 'Bueno saber')}</h3><ul><li>${t('Keyboard: Tab moves, Enter chooses, Escape closes. Alt+A opens this box.', 'Teclado: Tab avanza, Enter elige, Escape cierra. Alt+A abre este cuadro.')}</li><li>${t('Works with VoiceOver, TalkBack, NVDA, JAWS, braille displays and voice control, which come from your device.', 'Diseñado para usarse con VoiceOver, TalkBack, NVDA, JAWS, líneas braille y control por voz de tu dispositivo.')}</li><li>${t('Need a way to talk? ', '¿Necesitas una forma de comunicarte? ')}<a href="https://communara.mclearn2025.workers.dev/" target="_blank" rel="noopener">${t('Open Communara, our talking board', 'Abre Communara, nuestro tablero que habla')}</a></li><li>${t('Something does not work for you? Email ', '¿Algo no te funciona? Escribe a ')}<a href="mailto:Mclearn2025@gmail.com?subject=Accessibility%20help">Mclearn2025@gmail.com</a>${t(' and tell us what you need.', ' y dinos qué necesitas.')}</li></ul>
      <div class="bar"><button type="button" data-k="reset">${t('Turn everything off', 'Apagar todo')}</button></div><p class="mla-sr" role="status" id="mla-say"></p></div><div class="x"><button type="button" data-k="close">${t('Done', 'Listo')}</button></div>`;
    dlg.addEventListener('click', e => { if (e.target === dlg) return close(); const b = e.target.closest('button[data-k]'); if (b) act(b.dataset.k, b.dataset.v); });
    dlg.addEventListener('change', e => { if (e.target.id === 'mla-rate') { P.rate = +e.target.value; store(); } });
    dlg.addEventListener('close', () => { if (back && back.isConnected) back.focus(); });
    doc.body.appendChild(dlg);
  }
  function sync(){ if (!dlg) return; dlg.querySelectorAll('button[data-k]').forEach(b => { const k = b.dataset.k, v = b.dataset.v; const s = k === 'pre' ? on(PRE.find(p => p[0] === v)[3]) : k === 'opt' ? !!P[v] : k === 'size' ? P.size === +v : k === 'contrast' ? P.contrast === v : null; if (s !== null) b.setAttribute('aria-pressed', s); }); }
  function act(k, v){
    if (k === 'close') return close(); if (k === 'read') { close(); return readPage(); } if (k === 'stop') return stop();
    if (k === 'pre') { const p = PRE.find(x => x[0] === v)[3], o = on(p); for (const x in p) P[x] = o ? DEF[x] : p[x]; }
    if (k === 'opt') P[v] = !P[v]; if (k === 'size') P.size = +v; if (k === 'contrast') P.contrast = v; if (k === 'reset') { stop(); P = {...DEF}; }
    const ok = store(); apply(); sync(); const s = dlg && dlg.querySelector('#mla-say'); if (s) s.textContent = ok ? t('Saved.', 'Guardado.') : t('Changed for now. This browser did not save it.', 'Cambiado por ahora. Este navegador no lo guardó.');
  }
  function open(){ back = doc.activeElement; if (dlg) dlg.remove(); build(); dlg.showModal ? dlg.showModal() : dlg.setAttribute('open', ''); dlg.querySelector('#mla-h').focus(); }
  function close(){ if (!dlg) return; dlg.close ? dlg.close() : dlg.removeAttribute('open'); }
  addEventListener('keydown', e => { if (e.altKey && !e.ctrlKey && !e.metaKey && (e.code === 'KeyA')) { e.preventDefault(); dlg && dlg.open ? close() : open(); } if (e.key === 'Escape' && reading) stop(); });

  const me = doc.currentScript;
  function start(){
    const b = doc.createElement('button'); b.id = 'mla-open'; b.type = 'button'; b.setAttribute('aria-haspopup', 'dialog'); b.setAttribute('aria-label', t('Accessibility: choose how you use this', 'Accesibilidad: elige cómo usar esto'));
    b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="4" r="1.6" fill="currentColor"/><path d="M4 8.5l8 1.5 8-1.5M12 10v4l-3.5 7M12 14l3.5 7"/></svg><b>' + t('Accessibility', 'Accesibilidad') + '</b>';
    b.onclick = open; const low = me && me.dataset.bottom; if (low) root.style.setProperty('--mla-b', low);
    /* data-above="selector": sit just above a bar that is fixed to the bottom, such as a music player. */
    const bar = me && me.dataset.above && doc.querySelector(me.dataset.above);
    if (bar) { const up = () => { const r = bar.getBoundingClientRect(); root.style.setProperty('--mla-b', (r.height && r.bottom >= innerHeight - 4 ? Math.max(0, Math.round(innerHeight - r.top)) : 0) + 14 + 'px'); }; up(); if (window.ResizeObserver) new ResizeObserver(up).observe(bar); addEventListener('resize', up); addEventListener('mclearn-access', () => setTimeout(up, 200)); }
    /* data-into="selector": sit inside the page's own top bar, where it covers nothing. */
    const into = me && me.dataset.into && doc.querySelector(me.dataset.into); if (into) { b.className = 'mla-in'; into.appendChild(b); } else doc.body.insertBefore(b, doc.body.firstChild);
    if (!into && !doc.querySelector('.app')) doc.body.style.paddingBottom = 'calc(' + (parseFloat(getComputedStyle(doc.body).paddingBottom) || 0) + 'px + 76px)'; apply();
    new MutationObserver(() => { if (!fitting && (P.size !== 100 || P.space || P.big) && over()) fitSoon(); }).observe(doc.body, {childList:true, subtree:true});
    new MutationObserver(m => { if (P.size !== 100 && m.some(x => [...x.addedNodes].some(n => n.nodeType === 1 && !/^mla/.test(n.id)))) apply(); }).observe(doc.body, {childList:true});
  }
  window.MLAccess = {open, close, caption, signal, readPage, stop, get:() => ({...P}), set:o => { for (const k in o) if (k in DEF && typeof o[k] === typeof DEF[k]) P[k] = o[k]; store(); apply(); sync(); }};
  doc.body ? start() : doc.addEventListener('DOMContentLoaded', start);
})();
