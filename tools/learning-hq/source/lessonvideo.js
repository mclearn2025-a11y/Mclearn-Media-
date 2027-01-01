/* ===================== Slide videos for every lesson (lessonvideo.js) =====================
   Every lesson has a generated narrated and animated teaching sequence built from the lesson itself: title, goal, key ideas, the lesson's pictures,
   a worked example, key terms, a pause-and-answer check and a wrap-up. The recorded McLearn Voice narrates it (clearvoice.js; the device's voice fills any gap), captions are on by default, and the full transcript is one tap away.
   It never plays by itself. Keyboard: Space or K play/pause, Left/Right arrows previous/next slide, C captions, F full screen.
   If a lesson has its own recorded video in media.json, that video shows first and the slide video stays available.
   Devices without a voice still get the slides and captions, advancing at a reading pace. */
(() => {
const e = s => String(s == null ? '' : s).replace(/[&<>"']/g, ch => ({'&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'})[ch]);
const LOGO = '<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="15" fill="#9a4320"/><path d="M16 41V19.5l16 17 16-17V41" fill="none" stroke="#fff8ee" stroke-width="5.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M11 48.5c7-3.6 14-3.6 21 .8 7-4.4 14-4.4 21-.8" fill="none" stroke="#fff8ee" stroke-width="3.4" stroke-linecap="round" opacity=".92"/><path d="M32 7.5l1.7 4.3 4.3 1.7-4.3 1.7L32 19.5l-1.7-4.3-4.3-1.7 4.3-1.7z" fill="#f5c451"/></svg>';
const clip = (s, n) => { s = String(s || '').replace(/\s+/g, ' ').trim(); if (s.length <= n) return s; const c = s.slice(0, n), k = Math.max(c.lastIndexOf('. '), c.lastIndexOf('; ')); return (k > n * 0.5 ? c.slice(0, k + 1) : c.replace(/\s+\S*$/, '') + '…'); };
const plain = s => String(s || '').replace(/\*\*|__|`/g, '').replace(/^[-*•]\s+/gm, '').replace(/^\|.*$/gm, '').replace(/^#\s*/gm, '');
const lowerFirst = s => String(s || '').replace(/^[A-Z](?![A-Z])/, x => x.toLowerCase());

/* Build the slides for one lesson: [{kind, html, say, light}] */
function buildSlides(c, i){
  const l = c.lessons[i], es = l.lang === 'es', S2 = [], nx = c.lessons[i + 1], terms = l.terms || [];
  const T = (en, sp) => es ? sp : en;
  S2.push({kind:'title', html:`<p class="sv-kicker">${e(c.title)}</p><h3>${e(l.title)}</h3><p>${T('Lesson', 'Lección')} ${i + 1} ${T('of', 'de')} ${c.lessons.length}${l.min ? ' · ' + T('about', 'unos') + ' ' + l.min + ' min' : ''}</p>`,
    say:T(`Welcome to McLearn Media. ${c.title}. Lesson ${i + 1}: ${l.title}.`, `Bienvenido a McLearn Media. ${c.title}. Lección ${i + 1}: ${l.title}.`)});
  if (l.objective) S2.push({kind:'goal', html:`<p class="sv-kicker">${T('Your goal', 'Tu meta')}</p><h3>${e(T('By the end, you will be able to ', 'Al final podrás ') + lowerFirst(l.objective))}</h3>`, say:T('By the end of this lesson, you will be able to ', 'Al final de esta lección podrás ') + lowerFirst(l.objective)});
  const TT = l.teach && !es ? l.teach : null;
  if (TT && TT.talk) { const t = clip(plain(TT.talk), 600); S2.push({kind:'talk', html:`<p class="sv-kicker">Let's talk</p><p style="font-size:clamp(.82rem,2.2cqi,1.3rem)">${e(t)}</p>`, say:t}); }
  const ideas = (typeof keyIdeas === 'function' ? keyIdeas(l, 6) : []).map(plain).filter(Boolean);
  const usedT = new Set();
  ideas.forEach((t, k) => { const term = terms.find(x => x.t && !usedT.has(x.t) && String(t).toLowerCase().includes(String(x.t).toLowerCase().replace(/\s*\(.*\)$/, ''))); if (term) usedT.add(term.t);
    S2.push({kind:'idea', html:`<p class="sv-kicker">${T('Key idea', 'Idea clave')} ${k + 1} ${T('of', 'de')} ${ideas.length}</p><h3>${e(clip(t, l.plain ? 300 : 230))}</h3>${term ? `<span class="sv-term"><b>${e(term.t)}:</b> ${e(clip(term.d, 150))}</span>` : ''}`, say:t + (term ? T(' Key term: ', ' Término clave: ') + term.t + '. ' + term.d : '')}); });
  // pictures: insert after the second idea so they sit with the teaching
  const pics = typeof lessonPictures === 'function' ? lessonPictures(c, i) : [], picSlides = pics.map(p => { const svg = p.w, alt = (svg.match(/aria-label="([^"]*)"/) || [])[1] || p.t;
    return {kind:'picture', light:true, html:`<p class="sv-kicker" style="color:var(--muted)">${e(p.map ? T('Key ideas map', 'Mapa de ideas clave') : T('Picture this', 'Imagínalo'))}</p><h3 style="color:var(--ink);font-size:clamp(.95rem,2.6cqi,1.6rem)">${e(p.t)}</h3><div class="sv-pic">${svg}</div>`,
      say:(p.map ? T('Here is a map of the key ideas. ', 'Aquí tienes un mapa de las ideas clave. ') : T('Look at this picture. ', 'Mira esta imagen. ')) + alt.replace(/&quot;/g, '"').replace(/&amp;/g, '&').replace(/&#39;/g, "'")}; });
  const topic = picSlides.filter(s => !/Key ideas map|Mapa de ideas/.test(s.html)), map = picSlides.filter(s => /Key ideas map|Mapa de ideas/.test(s.html));
  S2.splice(Math.min(S2.length, 4), 0, ...topic);
  const ex = String(l.example || '').split(/\n\s*\n/).map(p => plain(p).trim()).filter(p => p && !/^%chart/.test(p));
  if (ex.length) { const txt = clip(ex.slice(0, 2).join(' '), 520); S2.push({kind:'example', html:`<p class="sv-kicker">${T('Show me: an example', 'Muéstrame: un ejemplo')}</p><p style="font-size:clamp(.8rem,2.15cqi,1.25rem)">${e(txt)}</p>`, say:T('Here is an example. ', 'Aquí hay un ejemplo. ') + txt}); }
  if (TT && TT.example2) { const t = clip(plain(TT.example2), 520); S2.push({kind:'example', html:`<p class="sv-kicker">Another real-life example</p><p style="font-size:clamp(.8rem,2.15cqi,1.25rem)">${e(t)}</p>`, say:'Here is another example from everyday life. ' + t}); }
  if (terms.length) { const tt = terms.slice(0, 5); S2.push({kind:'terms', html:`<p class="sv-kicker">${T('Key terms', 'Términos clave')}</p><ul>${tt.map(x => `<li><b>${e(x.t)}</b>: ${e(clip(x.d, 110))}</li>`).join('')}</ul>`, say:T('Key terms to know. ', 'Términos clave. ') + tt.map(x => x.t + ': ' + clip(x.d, 160).replace(/\.$/, '') + '.').join(' ')}); }
  S2.push(...map);
  // Ungraded retrieval prompt: assessment questions, choices and answer keys are never copied into media.
  const prompt = TT && TT.think && TT.think[0] && TT.think[0][0] ? TT.think[0][0] : T('Explain one key idea in your own words. Where would you apply it, and how would you check your reasoning?', 'Explica una idea clave con tus palabras. ¿Dónde la aplicarías y cómo comprobarías tu razonamiento?');
  S2.push({kind:'check', pause:true, html:`<p class="sv-kicker">${T('Pause and reflect', 'Pausa y reflexiona')}</p><h3>${e(prompt)}</h3><p>${T('Think or write your response before continuing. This is not graded.', 'Piensa o escribe tu respuesta antes de continuar. No se califica.')}</p>`, say:prompt});
  if (l.apply) { const a=clip(plain(l.apply),600); S2.push({kind:'apply',html:`<p class="sv-kicker">${T('Put it into practice', 'Ponlo en práctica')}</p><p>${e(a)}</p>`,say:a}); }
  S2.push({kind:'end', html:`<p class="sv-kicker">${T('Nice work', 'Buen trabajo')}</p><h3>${e(T('That was ', 'Eso fue ') + l.title)}</h3><p>${e(nx ? T('Next: ' + nx.title, 'Siguiente: ' + nx.title) : T('You have reached the last lesson. Try the course practice next.', 'Llegaste a la última lección. Prueba la práctica del curso.'))}</p>`,
    say:T(`That's ${l.title}. Next, read the full lesson, then try the quick check.${nx ? ' Next up: ' + nx.title + '.' : ''}`, `Eso fue ${l.title}. Ahora lee la lección completa y haz la comprobación rápida.${nx ? ' Siguiente: ' + nx.title + '.' : ''}`)});
  S2.forEach(s => { s.say = String(s.say).replace(/([^.])([.?!])\.(?=\s|$)/g, '$1$2'); });
  return S2;
}
const words = t => String(t || '').split(/\s+/).filter(Boolean).length;
const minutes = sl => Math.max(1, Math.round(sl.reduce((a, s) => a + words(s.say), 0) / 150 + sl.length * 0.03));
window.lessonVideoSlides = buildSlides;

/* ---------- The animated scene: one idea at a time ----------
   While the teacher speaks, the board shows a large picture or number for the sentence being said and a short line of words.
   Everything said is in the captions and the transcript. When the video is paused, the board shows the full slide to read. */
const shortLine = t => { const abbr = /\b(?:U\.S|[ap]\.m|e\.g|etc)\.$/.test(t.trim()); t = plain(t).replace(/^By the end of this lesson, you will be able to (\w)/, (_, x) => x.toUpperCase()).replace(/^(?:Here is an example|Here is another example from everyday life|Key term)[.:]\s*/, '').replace(/\s+/g, ' ').trim().replace(/[.;:,]+$/, '') + (abbr ? '.' : ''); const W = t.split(' '); if (W.length <= 13) return t;
  const m = t.match(/^((?:\S+ ){3,11}\S+?)(?:[,;:]| (?:because|which|while|although) )/); if (m && !/\b(?:unless|except|only|but|until|if|not)\b/i.test(t.slice(m[1].length)) && !/\b(?:a|an|the|of|to|and|or|for|with|in|on|at|by|is|are|if|that|not|only|never)$/i.test(m[1]) && !/^(?:if|when|because|although|while|after|before|in|for|as|since|once)\b/i.test(m[1])) return m[1]; return ''; };
const bigPic = x => { if (x.e === 'pie') { const v = Math.min(100, parseFloat(x.w)); return `<svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="46" fill="none" stroke="#f2dccd" stroke-width="18"/><circle class="ring" cx="60" cy="60" r="46" fill="none" stroke="#7a1f38" stroke-width="18" pathLength="100" stroke-dasharray="${v} 100" transform="rotate(-90 60 60)"/><text x="60" y="70" text-anchor="middle" font-size="27" font-weight="800" fill="#3c0d19">${e(x.w)}</text></svg>`; }
  if (x.num) return `<span class="bt-num">${e(x.w)}</span>`; return `<svg viewBox="0 0 120 120">${vE(60, 98, x.e, 100)}</svg>`; };
function beats(s, c, i){ const parts = sentences(s.say).map(x => x.trim()).filter(Boolean); let head = ''; const used = new Set();
  return parts.map((t, k) => { const isHead = /:$/.test(t) && words(t) <= 7, L = storyPick([t], 3).filter(x => x.num || x.s > 1).filter(x => !(/^(substance_recovery|mental_wellness|mental_health)$/.test(c.id) && /💊|💉|🩸|⛓/.test(x.e))), show = L.slice(0, 3); if (isHead) head = t.replace(/:$/, '');
    const full = isHead ? head : shortLine(t), line = show.length && words(full) > 8 ? '' : full, cap = x => x.num ? '' : `<figcaption>${e(x.w)}</figcaption>`;
    const pics = show.length ? `<div class="bt-pics n${show.length}">${show.map((x, j) => `<figure style="--dl:${(j ? Math.min(3.2, Math.max(j * .5, x.d - show[0].d + .1)) : .08).toFixed(2)}s;--tilt:${[-2, 1.5, -1][j]}deg">${bigPic(x)}${cap(x)}</figure>`).join('')}</div>` : '';
    return `<div class="bt${pics ? '' : ' wordsonly'}" data-k="${k}">${!isHead && head && line !== head ? `<p class="bt-head">${e(head)}</p>` : ''}${pics}${line ? `<p class="bt-line">${e(line)}</p>` : pics ? '' : `<p class="bt-line">${e(clip(t, 90))}</p>`}</div>`; }).join(''); }
const setOf = c => { try { return schoolOf(c).id || 'intro'; } catch (_) { return 'intro'; } };
window.stopLessonMedia = () => { if(P.playing && root()) pause(); };

/* ---------- Player ---------- */
const P = {c:null, i:0, slides:[], k:0, playing:false, gen:0, cc:true, rate:1, timer:0, sent:[], si:0, lang:'en'};
const root = () => document.getElementById('sv');
const reduce = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
const hasVoice = () => typeof DEV !== 'undefined' && (DEV.speech || !!VREC.clips);
function stopVoice(){ P.gen++; clearTimeout(P.timer); hushVoice(); }
function playerHTML(){ const n = P.slides.length;
  return `<div class="sv" id="sv" role="region" aria-roledescription="video player" aria-label="${e(P.lang === 'es' ? 'Video de diapositivas narrado' : 'Narrated slide video')}: ${e(P.c.lessons[P.i].title)}" tabindex="-1">
  <div class="sv-set" style="--view:url(brand/sets/${setOf(P.c)}.svg)"><div class="sv-room" aria-hidden="true"><i class="sv-window"></i><i class="sv-shelf"></i></div>
  <div class="sv-stage" id="svStage" aria-live="off"></div>
  <div class="sv-talk"><div class="sv-av" aria-hidden="true">${typeof rmAvatar === 'function' ? rmArms(rmAvatar('teacher')[1]) : ''}</div><div class="sv-cap" id="svCap" tabindex="0" role="group" aria-label="Captions" aria-live="polite"${P.cc ? '' : ' hidden'}></div></div></div>
  <div class="sv-bar"><button class="btn sm" data-act="svToggle" id="svPlay" aria-keyshortcuts="Space">${P.lang === 'es' ? 'Reproducir' : 'Play'}</button>
  <button class="btn sm quiet" data-act="svPrev" aria-label="${P.lang === 'es' ? 'Diapositiva anterior' : 'Previous slide'}" aria-keyshortcuts="ArrowLeft">‹</button><button class="btn sm quiet" data-act="svNext" aria-label="${P.lang === 'es' ? 'Siguiente diapositiva' : 'Next slide'}" aria-keyshortcuts="ArrowRight">›</button>
  <div class="sv-prog" role="progressbar" aria-label="${P.lang === 'es' ? 'Progreso' : 'Video progress'}" aria-valuemin="1" aria-valuemax="${n}" aria-valuenow="1" id="svProg"><i></i></div><span class="tiny muted" id="svCount">1 / ${n}</span>
  <button class="btn sm ghost" data-act="svCC" aria-pressed="${P.cc}" aria-keyshortcuts="C">CC</button>
  <button class="btn sm ghost" data-act="svFull" aria-keyshortcuts="F">${P.lang === 'es' ? 'Pantalla completa' : 'Full screen'}</button>
  <button class="btn sm ghost" data-act="svClose">${P.lang === 'es' ? 'Cerrar' : 'Close'}</button></div>
  <div class="sv-settings"><label>Chapter <select data-act="svSeek" aria-label="Choose a chapter">${P.slides.map((s,i)=>`<option value="${i}">${i+1}. ${e(({title:'Introduction',goal:'Learning goal',idea:'Key idea',picture:'Visual guide',example:'Worked example',terms:'Vocabulary',check:'Reflection',apply:'Application',end:'Next steps',talk:'Explanation'})[s.kind] || s.kind)}</option>`).join('')}</select></label><label>Speed <select data-act="svRate" aria-label="Narration speed">${[.75,1,1.25,1.5,1.75].map(r=>`<option value="${r}" ${r===P.rate?'selected':''}>${r}×</option>`).join('')}</select></label><label>Voice <select data-act="voice" aria-label="Narration voice">${typeof DEV!=='undefined'&&DEV.speech?voiceOptions():'<option value="">Voice unavailable</option>'}</select></label><button class="btn sm quiet" data-act="soundToggle" aria-pressed="${soundOn()}">${soundOn()?'Sound on · Turn off':'Sound off · Turn on'}</button></div>
  <details style="padding:0 12px 10px"><summary>${P.lang === 'es' ? 'Transcripción' : 'Transcript'}</summary><ol class="small">${P.slides.map(s => `<li>${e(s.say)}</li>`).join('')}</ol></details>
  ${hasVoice() ? '' : `<p class="tiny muted" style="padding:0 12px 10px">${P.lang === 'es' ? 'Este dispositivo no tiene voz; las diapositivas avanzan a ritmo de lectura con subtítulos.' : 'This device has no reading voice, so the slides advance at a reading pace with captions.'}</p>`}</div>`; }
function show(k){ const st = document.getElementById('svStage'); if (!st) return; P.reflected=false; P.k = Math.max(0, Math.min(P.slides.length - 1, k)); const s = P.slides[P.k];
  const moving = P.lang !== 'es' && !/^(picture|check|title|end)$/.test(s.kind);
  st.className = 'sv-stage k-' + s.kind + (s.light ? ' light' : '') + (moving ? ' moving' : '');
  const kick = (s.html.match(/<p class="sv-kicker"[^>]*>([\s\S]*?)<\/p>/) || [])[1] || '';
  st.innerHTML = (moving ? `<div class="sv-beats" aria-hidden="true"><p class="sv-kicker">${kick}</p>${beats(s, P.c, P.i)}</div>` : '') + `<div class="sv-slide${reduce() ? '' : ' sv-fade'}">${s.kind === 'title' || s.kind === 'end' ? `<img class="sv-open" src="brand/sets/${setOf(P.c)}.svg" alt="">` : ''}${s.html}</div><span class="sv-num" aria-hidden="true">${P.k + 1} / ${P.slides.length}</span><span class="sv-logo" aria-hidden="true">${LOGO}</span>`;
  const pr = document.getElementById('svProg'); if (pr) { pr.setAttribute('aria-valuenow', P.k + 1); pr.querySelector('i').style.width = ((P.k + 1) / P.slides.length * 100) + '%'; }
  const ct = document.getElementById('svCount'); if (ct) ct.textContent = (P.k + 1) + ' / ' + P.slides.length;
  const sel=root() && root().querySelector('[data-act="svSeek"]'); if(sel) sel.value=String(P.k); st.scrollTop=0; cap(s.say); storyAt(0); }
/* Which sentence is being spoken: bring in its pictures. */
const storyAt = k => { document.querySelectorAll('#svStage .bt').forEach(b => b.classList.toggle('on', +b.dataset.k === k)); };
function cap(t){ const c = document.getElementById('svCap'); if (c) c.textContent = t; }
function setBtn(){ const live = root(); if (live) live.classList.toggle('live', P.playing); const b = document.getElementById('svPlay'); if (b) b.textContent = P.playing ? (P.lang === 'es' ? 'Pausa' : 'Pause') : (P.lang === 'es' ? 'Reproducir' : 'Play'); }
function speakSlide(){
  stopVoice(); const g = P.gen, s = P.slides[P.k]; if (!s) return;
  const next = () => { if (g !== P.gen || !P.playing) return; if (s.pause && !P.reflected) { P.reflected=true; P.playing=false; setBtn(); cap(s.say); return; } P.reflected=false; if (P.k >= P.slides.length - 1) { P.playing = false; setBtn(); return; } P.timer = setTimeout(() => { if (g !== P.gen || !P.playing) return; show(P.k + 1); speakSlide(); }, 700); };
  if (!hasVoice() || !soundOn()) { const N = sentences(s.say).filter(x => x.trim()); let at = 0; N.forEach((t, k) => { setTimeout(() => { if (g === P.gen && P.playing) { storyAt(k); cap(t.trim()); } }, at); at += words(t) / 2.6 * 1000; }); P.timer = setTimeout(next, Math.max(3500, words(s.say) / 2.6 * 1000)); return; }
  const parts = sentences(s.say).filter(x => x.trim()); let n = 0;
  const one = () => { if (g !== P.gen || !P.playing) return; if (n >= parts.length) { next(); return; } const t = parts[n].trim(); if (!t) { n++; one(); return; }
    cap(t); storyAt(n); const u = mkSay(t);
    speechConfig(u, P.lang === 'es' ? 'es-US' : 'en-US', P.rate); u.onend = () => { if (g !== P.gen) return; n++; one(); };
    u.onerror = ev => { if (g !== P.gen || /interrupted|canceled/.test(ev.error)) return; P.timer = setTimeout(() => { n++; one(); }, Math.max(1500, words(t) / 2.6 * 1000)); };
    if(!speechPlay(u))P.timer=setTimeout(next,Math.max(1500,words(t)/2.6*1000)); };
  one();
}
window.syncLessonSound=()=>{if(root()&&P.playing)speakSlide();};
window.refreshLessonVoice=()=>{if(root()&&P.playing&&soundOn())speakSlide();};
function play(){ if(P.reflected){P.reflected=false;show(P.k+1);} startVoiceChannel(); rvUnlock(); P.playing = true; setBtn(); const g = P.gen, slug = P.lang === 'es' || !soundOn() ? '' : P.c.slug; if (slug && rvOn() && !VREC.packs.has(slug + '-' + P.i)) cap('Getting your teacher…'); rvReady(slug, P.i).then(() => { if (P.playing && g === P.gen) speakSlide(); }); if (typeof syncWake === 'function') try { syncWake(); } catch (_) {} }
function pause(){ P.playing = false; stopVoice(); setBtn(); cap(P.slides[P.k].say); }
function closePlayer(){ pause(); const r = root(); if (!r) return; if (document.fullscreenElement) document.exitFullscreen().catch(() => {}); r.outerHTML = startCard(P.c, P.i); const b = document.querySelector('[data-act="svOpen"]'); if (b) b.focus(); }
function startCard(c, i){ const sl = buildSlides(c, i), es = c.lessons[i].lang === 'es';
  return `<div class="sv-start" id="svStart"><button class="sv-thumb" data-act="svOpen" data-c="${c.slug}" data-i="${i}" aria-label="${e((es ? 'Ver el video de diapositivas: ' : 'Watch the slide video: ') + c.lessons[i].title)}">${typeof ico === 'function' ? '' : ''}<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><circle cx="12" cy="12" r="11" fill="rgba(255,255,255,.18)"/><path d="M9.5 7.5v9l7.5-4.5z"/></svg></button>
  <div class="t"><b>${es ? 'Mira esta lección' : 'Watch this lesson'}</b> <span class="tiny muted">· ${sl.length} ${es ? 'diapositivas' : 'slides'} · ${es ? 'unos' : 'about'} ${minutes(sl)} min</span><p class="small muted" style="margin:4px 0 0">${es ? 'Presentación animada con explicaciones visuales y reflexión. Voz, subtítulos y transcripción.' : 'Animated lesson presentation with visual explanations and a reflection. A clear recorded voice, captions and a transcript.'}</p></div></div>`; }

/* ---------- Free videos from official sources (links only; checked 2026-12-11) ----------
   Add or change entries here: course id -> [[label, https link, short note]]. Keep to official or nonprofit sources,
   and never imply they endorse McLearn. */
const KHAN_FIN = ['Khan Academy: Financial Literacy (free videos and practice)', 'https://www.khanacademy.org/college-careers-more/financial-literacy', 'nonprofit'];
const KHAN_MATH = ['Khan Academy: free math lessons and videos', 'https://www.khanacademy.org/math', 'nonprofit'];
const OFFICIAL_VIDEOS = {
  sat:[['Official Digital SAT Prep on Khan Academy', 'https://www.khanacademy.org/digital-sat', 'College Board\'s official free partner'], ['College Board: how to study with Khan Academy', 'https://satsuite.collegeboard.org/practice/khan-academy', 'College Board']],
  act:[['ACT: free test prep, calculator help videos and free sample classes', 'https://www.act.org/content/act/en/products-and-services/the-act/test-preparation/free-act-test-prep.html', 'ACT'], ['ACT: calculator how-to videos', 'https://www.act.org/content/act/en/products-and-services/the-act/test-preparation/free-act-test-prep/math-calculator-how-to-videos.html', 'ACT']],
  money_basics:[KHAN_FIN], financial_literacy:[KHAN_FIN], credit_debt:[KHAN_FIN], investing_basics:[KHAN_FIN], taxes101:[KHAN_FIN], small_biz_money:[KHAN_FIN],
  college_pay:[['Federal Student Aid on YouTube (FAFSA and loan videos)', 'https://www.youtube.com/user/FederalStudentAid', 'U.S. Department of Education'], KHAN_FIN],
  autism:[['CDC Learn the Signs. Act Early.: program videos', 'https://www.cdc.gov/act-early/resources/videos.html', 'CDC']],
  praxis5752:[KHAN_MATH], workkeys:[KHAN_MATH]
};
function officialVideos(c){ const v = OFFICIAL_VIDEOS[c.id]; if (!v || !v.length) return '';
  return `<details class="vlinks-box" style="margin:0 0 12px"><summary><b>More free videos from official sources</b></summary><ul class="vlinks small">${v.map(([t, u, who]) => `<li><a href="${e(u)}" target="_blank" rel="noopener">${e(t)}<span class="sr"> (opens in a new tab)</span></a> <span class="tiny muted">· ${e(who)}</span></li>`).join('')}</ul><p class="tiny muted">Free outside resources. McLearn is independent and not affiliated with or endorsed by these organizations.</p></details>`; }
window.OFFICIAL_VIDEOS = OFFICIAL_VIDEOS;
window.addEventListener('hashchange', () => { if (P.playing || root()) stopVoice(); P.playing = false; });
document.addEventListener('visibilitychange', () => { if (document.hidden && P.playing) pause(); });
document.addEventListener('keydown', ev => { const r = root(); if (!r || !r.contains(document.activeElement) || /^(INPUT|SELECT|TEXTAREA)$/.test(ev.target.tagName) || ev.altKey || ev.ctrlKey || ev.metaKey) return;
  const k = ev.key; if (k === ' ' || k === 'k' || k === 'K') { if (ev.target.tagName === 'BUTTON' && k === ' ') return; ev.preventDefault(); P.playing ? pause() : play(); }
  else if (k === 'ArrowRight') { ev.preventDefault(); A.svNext(); } else if (k === 'ArrowLeft') { ev.preventDefault(); A.svPrev(); } else if (k === 'c' || k === 'C') A.svCC(r.querySelector('[data-act=svCC]')); else if (k === 'f' || k === 'F') A.svFull(); });
Object.assign(A, {
  svOpen(b){ const c = bySlug(b.dataset.c), i = +b.dataset.i; P.c = c; P.i = i; P.lang = c.lessons[i].lang === 'es' ? 'es' : 'en'; P.slides = buildSlides(c, i); P.k = 0; P.rate=+S.speechRate||1; P.reflected=false; P.playing = false;
    const s = document.getElementById('svStart'); s.outerHTML = playerHTML(); show(0); wantSound(); play(); const r = root(); if (r) r.focus(); },
  svToggle(){ P.playing ? pause() : play(); },
  svSeek(b){const was=P.playing; stopVoice(); show(+b.value);if(was)speakSlide();},
  svRate(b){P.rate=+b.value; if(P.playing)speakSlide();},
  svMute(){setSound(!soundOn());},

  svNext(){ const was = P.playing; stopVoice(); show(P.k + 1); if (was) speakSlide(); },
  svPrev(){ const was = P.playing; stopVoice(); show(P.k - 1); if (was) speakSlide(); },
  svCC(b){ P.cc = !P.cc; const c = document.getElementById('svCap'); if (c) c.hidden = !P.cc; if (b) b.setAttribute('aria-pressed', String(P.cc)); },
  svFull(){ const r = root(); if (!r) return; if (document.fullscreenElement) document.exitFullscreen().catch(() => {}); else if(r.classList.contains('sv-expanded'))r.classList.remove('sv-expanded');else if (r.requestFullscreen) r.requestFullscreen().catch(() => r.classList.add('sv-expanded'));else r.classList.add('sv-expanded'); },
  svClose(){ closePlayer(); }
});
AFTER.push(() => {
  const m = location.hash.match(/^#lesson-(.+)-(\d+)$/); if (!m || document.getElementById('svStart') || root()) return;
  const c = bySlug(m[1]), i = +m[2]; if (!c || !c.lessons || !c.lessons[i]) return;
  const w = document.getElementById('watch'), art = document.querySelector('#main article.reading'); if (!art) return;
  const ov = c.lessons[i].lang === 'es' ? '' : (typeof teachWatch === 'function' ? teachWatch(c, i) : '') + officialVideos(c);
  if (w) w.insertAdjacentHTML('afterbegin', startCard(c, i) + ov); else { const a = art.querySelector('.objective') || art.querySelector('h1'); a.insertAdjacentHTML('afterend', `<section class="watch noprint" id="watch" aria-label="Watch or listen">${startCard(c, i)}${ov}</section>`); }
});
})();
