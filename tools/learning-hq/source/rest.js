/* ===================== Take a break (rest.js) =====================
   A calm corner for a short study break, reached at #break from the "Take a break" button in the top bar, the menu
   (Home group), and a gentle offer that appears after three missed answers in a row or about 45 minutes of studying.
   The page has a built-in box-breathing timer (no religious content; motion is turned off when the device asks for
   reduced motion), quick stretch and water tips, an optional link to McLearn Media's own faith-based meditation app
   (Faith, Your Way, opens in a new tab), and a line pointing to the 988 Suicide & Crisis Lifeline.
   This is a study break, not a mental-health service. Nothing is stored except the date of the learner's last break.
   To change the faith app link, edit FAITH_APP below. */
const FAITH_APP = {name:'Faith, Your Way', url:'https://faith-your-way.netlify.app/'};
I.break = '<path d="M4 9h13v4a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6z"/><path d="M17 10h1.5a2.5 2.5 0 0 1 0 5H17M8 3c0 1.5 1 1.5 1 3M12 3c0 1.5 1 1.5 1 3"/>';
NAV.push(['break', 'Take a break']);
const BRK = {since:Date.now(), back:'', offered:{}, timer:null, phase:0, left:0, rounds:0};
const BRK_STUDY = h => /^#(lesson-|practice-|mastery|review|cards-|course-)/.test(h);
const BRK_PHASES = () => [[tx('Breathe in', 'Inhala'), 'in'], [tx('Hold', 'Sostén'), 'hold big'], [tx('Breathe out', 'Exhala'), 'out'], [tx('Hold', 'Sostén'), 'hold']];
const brkReduced = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
const brkTimed = () => P && P.exam && !P.done;

// Remember the study screen the learner came from, so "Back to studying" returns there.
addEventListener('hashchange', e => { const from = '#' + (String(e.oldURL).split('#')[1] || ''); if (from !== '#break' && location.hash === '#break') BRK.back = from === '#' ? '' : from; });

V.break = () => {
  const back = BRK.back && BRK.back !== '#break' ? BRK.back : '', min = Math.round((Date.now() - BRK.since) / 60000);
  return `<div class="band brk">
  <h1 tabindex="-1">${tx('Take a break', 'Tómate un descanso')}</h1>
  <p class="brk-lead">${tx('Studying is real work. A few minutes away helps your brain sort what you learned, so you come back sharper. Your progress is saved.', 'Estudiar es trabajo de verdad. Unos minutos de pausa ayudan a tu cerebro a ordenar lo que aprendiste, y vuelves con más claridad. Tu progreso está guardado.')}</p>
  ${brkTimed() ? `<p class="note">${tx('Your timed practice exam is still running. Its clock keeps going while you are here, just like the real test.', 'Tu examen de práctica cronometrado sigue en marcha. El reloj sigue corriendo mientras estás aquí, igual que en el examen real.')}</p>` : min >= 45 ? `<p class="muted">${tx(`You have been studying for about ${min} minutes. Nice work. This is a good moment to pause.`, `Llevas unos ${min} minutos estudiando. Buen trabajo. Es un buen momento para hacer una pausa.`)}</p>` : ''}
  <div class="row">${back ? `<a class="btn quiet" href="${esc(back)}">${tx('Back to studying', 'Volver a estudiar')}</a>` : `<a class="btn quiet" href="#home">${tx('Back to Home', 'Volver al inicio')}</a>`}</div>
</div>
<section class="band brk-breathe" aria-labelledby="brkb">
  <h2 id="brkb">${tx('Box breathing', 'Respiración cuadrada')}</h2>
  <p class="muted">${tx('Breathe in for 4, hold for 4, breathe out for 4, hold for 4. Follow the circle, or just the words. Stop any time.', 'Inhala contando 4, sostén 4, exhala 4, sostén 4. Sigue el círculo o solo las palabras. Puedes parar cuando quieras.')}</p>
  <div class="brk-stage">
    <div class="brk-orb${brkReduced() ? ' still' : ''}" id="brkOrb" aria-hidden="true"><span id="brkCount"></span></div>
    <p class="brk-word" id="brkWord" aria-live="polite">${tx('Ready when you are', 'Cuando estés listo')}</p>
  </div>
  <div class="row brk-ctl" id="brkCtl">${brkControls()}</div>
</section>
<section class="band" aria-labelledby="brkq">
  <h2 id="brkq">${tx('Quick resets', 'Pausas rápidas')}</h2>
  <ul class="brk-tips">
    <li><b>${tx('Stand and stretch.', 'Levántate y estírate.')}</b> ${tx('Reach both arms overhead, roll your shoulders back five times, and gently tilt your head side to side.', 'Sube ambos brazos, gira los hombros hacia atrás cinco veces e inclina la cabeza suavemente de lado a lado.')}</li>
    <li><b>${tx('Drink some water.', 'Toma agua.')}</b> ${tx('Even mild thirst makes it harder to focus.', 'Hasta una sed leve hace más difícil concentrarse.')}</li>
    <li><b>${tx('Rest your eyes.', 'Descansa la vista.')}</b> ${tx('Look at something about 20 feet away for 20 seconds.', 'Mira algo a unos 6 metros de distancia durante 20 segundos.')}</li>
    <li><b>${tx('Move a little.', 'Muévete un poco.')}</b> ${tx('Walk around the room or step outside for a few minutes of fresh air.', 'Camina por el cuarto o sal unos minutos a tomar aire fresco.')}</li>
    <li><b>${tx('Set a return time.', 'Fija la hora de regreso.')}</b> ${tx('Five to ten minutes is plenty. Then pick up right where you left off.', 'De cinco a diez minutos es suficiente. Luego sigue justo donde te quedaste.')}</li>
  </ul>
</section>
<section class="band brk-faith" aria-labelledby="brkf">
  <h2 id="brkf">${tx('Faith-based meditation', 'Meditación basada en la fe')}</h2>
  <p>${tx('If faith is part of how you find calm, McLearn Media also makes a separate meditation app. It is optional, and the breathing and resets above work for everyone.', 'Si la fe es parte de cómo encuentras calma, McLearn Media también tiene una aplicación de meditación aparte. Es opcional; la respiración y las pausas de arriba sirven para todos.')}</p>
  <div class="row"><a class="btn" href="${FAITH_APP.url}" target="_blank" rel="noopener">${FAITH_APP.name}: ${tx('faith-based meditation by McLearn Media', 'meditación basada en la fe de McLearn Media')}<span class="sr"> ${tx('(opens in a new tab)', '(se abre en una pestaña nueva)')}</span></a></div>
  <p class="tiny muted">${tx('Opens in a new tab. McLearn Learning Headquarters stays open here.', 'Se abre en una pestaña nueva. McLearn Learning Headquarters sigue abierto aquí.')}</p>
</section>
<section class="band brk-care" aria-labelledby="brkc">
  <h2 id="brkc">${tx('If it is more than stress', 'Si es algo más que estrés')}</h2>
  <p>${tx('This corner is for short study breaks. It is not counseling or mental-health care. If you are struggling, talk with someone you trust, such as a parent, teacher or school counselor.', 'Este rincón es para pausas cortas de estudio. No es consejería ni atención de salud mental. Si estás pasando por un momento difícil, habla con alguien de confianza, como un familiar, un docente o un consejero escolar.')}</p>
  <p><b>${tx('In crisis or thinking about hurting yourself? Call or text 988', 'Si estás en crisis o piensas en hacerte daño, llama o envía un mensaje de texto al 988')}</b> ${tx('(988 Suicide & Crisis Lifeline, free, 24/7 in the US), or chat at', '(Línea 988 de Prevención del Suicidio y Crisis, gratis, las 24 horas en EE. UU.; en español, marca 988 y oprime 2, o envía AYUDA al 988), o chatea en')} <a href="https://988lifeline.org/" target="_blank" rel="noopener">988lifeline.org</a>. ${tx('In an emergency, call 911.', 'En una emergencia, llama al 911.')}</p>
</section>`;
};

function brkControls(){
  return BRK.timer
    ? `<button class="btn quiet" data-act="brkStop">${tx('Stop', 'Detener')}</button>`
    : `<button class="btn" data-act="brkStart" data-r="4">${tx('Start: about 1 minute', 'Empezar: 1 minuto aprox.')}</button><button class="btn quiet" data-act="brkStart" data-r="11">${tx('About 3 minutes', 'Unos 3 minutos')}</button>`;
}
function brkStop(done){
  clearInterval(BRK.timer); BRK.timer = null;
  const w = $('#brkWord'), o = $('#brkOrb'), c = $('#brkCount'), k = $('#brkCtl');
  if (o) o.className = 'brk-orb' + (brkReduced() ? ' still' : ''); if (c) c.textContent = '';
  if (w) w.textContent = done ? tx('Well done. Notice how you feel.', 'Bien hecho. Nota cómo te sientes.') : tx('Ready when you are', 'Cuando estés listo');
  if (k) k.innerHTML = brkControls();
}
function brkTick(){
  const w = $('#brkWord'), o = $('#brkOrb'), c = $('#brkCount');
  if (!w || location.hash !== '#break') { clearInterval(BRK.timer); BRK.timer = null; return; }
  if (BRK.left <= 0) {
    if (BRK.phase === 3) { BRK.rounds--; if (BRK.rounds <= 0) { brkStop(true); return; } }
    BRK.phase = BRK.left === -1 ? 0 : (BRK.phase + 1) % 4; BRK.left = 4;
    const [word, cls] = BRK_PHASES()[BRK.phase]; w.textContent = word;
    if (o) o.className = 'brk-orb ' + cls + (brkReduced() ? ' still' : '');
  }
  if (c) c.textContent = BRK.left; BRK.left--;
}
Object.assign(A, {
  brkStart(b){ clearInterval(BRK.timer); BRK.rounds = +b.dataset.r || 4; BRK.phase = 0; BRK.left = -1; S.lastBreak = localDay(); save();
    BRK.timer = setInterval(brkTick, 1000); brkTick(); const k = $('#brkCtl'); if (k) { k.innerHTML = brkControls(); const s = k.querySelector('button'); if (s) s.focus(); } },
  brkStop(){ brkStop(false); const s = $('#brkCtl button'); if (s) s.focus(); },
  brkLater(b){ BRK.offered[b.dataset.k] = true; const n = b.closest('.brk-offer'); if (n) n.remove(); }
});

/* The gentle offer on study screens. */
function brkMissStreak(){
  if (typeof QB !== 'object' || typeof qbState !== 'function') return 0;
  for (const f of ['practice', 'mastery', 'review']) {
    const r = QB[f] && QB[f](); if (!r || r.done) continue;
    let n = 0; for (let k = r.front - 1; k >= 0 && qbState(f, r.F, k) === 'wrong'; k--) n++;
    if (r.front > 0 && qbState(f, r.F, r.front) === 'wrong') n++;   // the question just answered, still on screen
    return n;
  }
  return 0;
}
AFTER.push(() => {
  const h = location.hash;
  if (h === '#break') { BRK.since = Date.now(); return; }
  if (BRK.timer) { clearInterval(BRK.timer); BRK.timer = null; }
  if (!BRK_STUDY(h) || brkTimed() || document.querySelector('#main .brk-offer')) return;
  const miss = brkMissStreak(), long = Date.now() - BRK.since >= 45 * 60000;
  let k = '', msg = '';
  if (miss >= 3) { k = 'miss:' + h + ':' + Math.floor(miss / 3); msg = tx('Three tough ones in a row. That happens to everyone. A two-minute break often helps the next answers click.', 'Tres difíciles seguidas. Le pasa a todos. Una pausa de dos minutos suele ayudar a que las siguientes salgan mejor.'); }
  else if (long) { k = 'time' + Math.floor((Date.now() - BRK.since) / (45 * 60000)); msg = tx('You have been studying for a while. A short break now helps you remember more.', 'Llevas un buen rato estudiando. Una pausa corta ahora te ayuda a recordar más.'); }
  if (!k || BRK.offered[k]) return;
  const main = $('#main'), at = main && (main.querySelector('h1') || main.firstElementChild); if (!at) return;
  at.insertAdjacentHTML(at.tagName === 'H1' ? 'afterend' : 'beforebegin', `<div class="brk-offer noprint" role="status">${ico('break')}<p>${msg}</p><div class="row"><a class="btn sm" href="#break">${tx('Take a break', 'Tómate un descanso')}</a><button type="button" class="btn sm quiet" data-act="brkLater" data-k="${esc(k)}">${tx('Keep going', 'Seguir')}</button></div></div>`);
});

/* The "Take a break" button in the top bar, on every screen. */
(function(){
  const t = $('#themeBtn'); if (!t || $('#breakBtn')) return;
  t.insertAdjacentHTML('beforebegin', `<a class="ibtn brk-top" id="breakBtn" href="#break" aria-label="${tx('Take a break', 'Tómate un descanso')}" title="${tx('Take a break', 'Tómate un descanso')}">${ico('break')}<span>${tx('Break', 'Pausa')}</span></a>`);
})();
AFTER.push(() => { const b = $('#breakBtn'); if (!b) return; const l = tx('Take a break', 'Tómate un descanso'); b.setAttribute('aria-label', l); b.title = l; b.querySelector('span').textContent = tx('Break', 'Pausa');
  location.hash === '#break' ? b.setAttribute('aria-current', 'page') : b.removeAttribute('aria-current'); });
