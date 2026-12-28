window.PX_NOCLIP = 1; /* real clips keep their own time, so movies use the other pictures */
/* Runs inside the app page: draws the classroom, then holds every animation at an exact time. */
window.FILM_HI = "Hi! I'm Ms. Joy. Welcome to McLearn Media."; window.FILM_BYE = 'Great work today! Now you try one on your own. See you next time!';
window.filmSeg = (F, i, k, first, say) => {
  let r = document.getElementById('film'); const s = F.S[i], line = say === '@hello' ? FILM_HI : say === '@bye' ? FILM_BYE : say || s.say;
  if (!r) { r = document.createElement('div'); r.id = 'film'; document.body.replaceChildren(r); document.documentElement.style.overflow = 'hidden'; const [nm, svg] = rmAvatar('teacher'); r.innerHTML = `<div class="f-wall"></div><div class="f-floor"></div><div class="f-top"><b>McLearn Media</b><span id="f-grade"></span></div><div class="f-board"><div class="k12v-stage" id="k12vstage"></div></div><div class="f-tch sv-av">${rmArms(svg)}</div><div class="f-name">${esc(nm)}</div><div class="f-cap"><p id="f-cap"></p></div><div class="f-prog"><i></i></div>`; }
  document.getElementById('f-grade').textContent = `${k12GName(F.g)} ${{math:'Math', ela:'Reading', spell:'Spelling', sci:'Science', soc:'Social Studies'}[F.sub]}`;
  const st = document.getElementById('k12vstage'); st.dataset.sub = F.sub; st.classList.add('px-go');
  if (first !== false || st.dataset.i !== String(i)) { st.innerHTML = k12vSlideHTML(s, i, F.S.length); pxScan(st); st.dataset.i = i; st.querySelectorAll('.btn').forEach(x => x.remove()); }
  const vz = st.querySelector('.viz'); if (vz) vizStep(vz, k < 0 ? (s.story ? 0 : s.only != null ? s.only : -1) : k);
  if (k >= 0) { const l = st.querySelector('.k12v-line'); if (l) l.innerHTML = mhH(s.parts[k]); st.querySelectorAll('.k12v-list li').forEach((x, n) => x.classList.toggle('on', n < k)); }
  /* Shrink a full board until everything fits. */
  const sl = st.querySelector('.k12v-slide'); sl.style.zoom = 1; let z = 1.45; for (; z > .5; z -= .05) { sl.style.zoom = z; if (st.scrollHeight <= st.clientHeight + 1 && st.scrollWidth <= st.clientWidth + 1) break; }
  const c = document.getElementById('f-cap'); c.textContent = k12vTidy(line); c.style.fontSize = ''; for (let f = 30; f > 17 && c.scrollHeight > 104; f--) c.style.fontSize = f + 'px';
  document.getAnimations().forEach(a => { try { a.pause(); a.currentTime = 0; a.__b = performance.now(); } catch (_) {} });
};
window.filmAt = (ms, loud, at, think, done) => {
  const st = document.getElementById('k12vstage');
  document.getAnimations().forEach(a => { const g = a.effect && a.effect.target; if (g && g.closest('.f-tch')) { a.cancel(); return; } if (g && g.closest('.px')) { a.pause(); a.currentTime = at * 1000; return; } try { a.pause(); const T = a.effect.getComputedTiming().endTime; a.currentTime = Math.min(ms, isFinite(T) ? T : ms); } catch (_) {} });
  const t = document.querySelector('.f-tch'), mo = t.querySelector('.rm-mo'), arm = t.querySelector('.rm-arm'), av = t.querySelector('.rm-av'); if (mo) { mo.style.transformBox = 'fill-box'; mo.style.transformOrigin = 'center'; mo.style.transform = `scaleY(${(.4 + loud * 1.5).toFixed(2)})`; }
  if (arm) arm.style.transform = `rotate(${(Math.sin(at * 1.9) * (4 + loud * 5)).toFixed(2)}deg)`; if (av) av.style.transform = `translateY(${(Math.sin(at * 2.3) * 2.2).toFixed(2)}px) rotate(${(Math.sin(at * 1.1) * .8).toFixed(2)}deg)`;
  const blink = at % 3.7 < .13; t.querySelectorAll('.rm-eye').forEach(e => { e.style.transform = blink ? 'scaleY(.1)' : ''; });
  const bar = st.querySelector('.k12v-think'); if (bar) { bar.style.visibility = think == null ? 'hidden' : 'visible'; const x = bar.querySelector('span'); x.style.animation = 'none'; x.style.width = `${(think || 0) * 100}%`; }
  document.querySelector('.f-prog i').style.width = `${done * 100}%`;
};
/* A text description of what is on the board, for people who cannot see it. */
window.filmAlt = (F, i, k) => { const st = document.getElementById('k12vstage'), s = F.S[i], v = st.querySelector('.viz[aria-label],.viz [aria-label],.k12v-pic [aria-label],.k12v-pic svg title,[role=img][aria-label]'), t = v ? v.getAttribute('aria-label') || v.textContent : ''; const L = [...st.querySelectorAll('.k12v-list li.on')].map(x => x.textContent.trim()); return [t, s.head, s.big && k12Plain(s.big), s.letters, s.ch && 'Choices: ' + s.ch.join(', '), L.length ? 'Steps shown: ' + L.join(' ') : '', s.small].filter(Boolean).map(x => String(x).trim().replace(/([^.?!])$/, '$1.')).join(' '); };

/* Waits until every picture on the board is loaded and ready to draw. */
window.filmReady = () => new Promise(r => setTimeout(r)).then(() => Promise.all([...document.querySelectorAll('.px-c,.px-tile img')].map(x => { const i = new Image(); i.src = x.href ? x.href.baseVal : x.src; return i.decode().catch(() => { throw new Error('Picture did not load: ' + i.src); }); })));
