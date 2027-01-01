/* ===================== K-12 learning games (k12games.js) =====================
   Five games that adapt to the learner's grade, so kids practice without it feeling like a test:
     Math Facts Race (beat the clock, or play with no clock), Spelling Bee (hear it, spell it),
     Word Builder (letter tiles), Sort It! (tap everything that fits a rule: math, English, science,
     social studies) and Memory Match (flip cards to find pairs).
   Routes: #k12games (all games for the chosen grade) and #k12play/<game>-<grade>.
   Best scores per learner in S.k12.p[who].gm['<game>:<grade>']. One log() line per finished game.
   No chat, no ads, nothing sent anywhere: safe for under-13 learners. Content: k12spell.js, k12gamedata.js. */
const K12_GAMES = [
  {id:'race', t:'Math Facts Race', e:'🏎️', s:'math', d:'Answer math facts as fast as you can. Every right answer moves your car toward the finish line.'},
  {id:'bee', t:'Spelling Bee', e:'🐝', s:'ela', d:'Hear a word and a sentence, then spell the word. Two tries for each word.'},
  {id:'build', t:'Word Builder', e:'🔤', s:'ela', d:'Tap the letter tiles in the right order to build the missing word.'},
  {id:'sort', t:'Sort It!', e:'🧺', s:'all', d:'Tap everything that fits the rule: numbers, words, animals, planets, places and more.'},
  {id:'match', t:'Memory Match', e:'🃏', s:'all', d:'Flip two cards at a time to find the pairs. Use as few flips as you can.'}
];
let KG = null, KG_T = null;
NAV.push(['k12games', 'Learning games (Pre-K to 12)']);
const k12gStop = () => { if (KG_T) { clearInterval(KG_T); KG_T = null; } };
const k12gRec = (id, g) => k12P().gm && k12P().gm[id + ':' + g] || null;

/* ---------- Math Facts Race: one fact for the grade ---------- */
function k12gFact(g){
  const n = g === 'K' ? 0 : +g, R = KR;
  if (n === 0) { const a = R(0, 5), b = R(0, 5); return {q:`${a} + ${b}`, a:a + b}; }
  if (n === 1) { if (Math.random() < .55) { const a = R(0, 10), b = R(0, 10); return {q:`${a} + ${b}`, a:a + b}; } const a = R(5, 20), b = R(0, Math.min(10, a)); return {q:`${a} − ${b}`, a:a - b}; }
  if (n === 2) { if (Math.random() < .5) { const a = R(10, 60), b = R(2, 39); return {q:`${a} + ${b}`, a:a + b}; } const a = R(20, 99), b = R(2, a - 5); return {q:`${a} − ${b}`, a:a - b}; }
  if (n === 3) { const a = R(0, 10), b = R(1, 10); return Math.random() < .6 ? {q:`${a} × ${b}`, a:a * b} : {q:`${a * b} ÷ ${b}`, a:a}; }
  if (n === 4) { const a = R(2, 12), b = R(2, 12); return Math.random() < .6 ? {q:`${a} × ${b}`, a:a * b} : {q:`${a * b} ÷ ${b}`, a:a}; }
  if (n === 5) { const k = R(0, 3); if (k === 0) { const a = R(11, 25), b = R(2, 9); return {q:`${a} × ${b}`, a:a * b}; } if (k === 1) { const a = R(2, 99), t = KP([10, 100]); return {q:`${a} × ${t}`, a:a * t}; }
    const a = R(2, 12), b = R(2, 12); return {q:`${a * b} ÷ ${a}`, a:b}; }
  if (n === 6) { const k = R(0, 2); if (k === 0) { const a = R(-12, 12), b = R(-12, 12); return {q:`${kNeg(a)} + ${kPar(b)}`, a:a + b}; } if (k === 1) { const a = R(2, 12); return {q:`${a}²`, a:a * a}; }
    const a = R(-12, 12), b = R(-12, 12); return {q:`${kNeg(a)} − ${kPar(b)}`, a:a - b}; }
  if (n === 7) { const k = R(0, 2); if (k === 0) { const a = R(-10, 10), b = R(-10, 10); return {q:`${kNeg(a)} × ${kPar(b)}`, a:a * b}; } if (k === 1) { const b = R(-9, 9) || 3, c = R(-9, 9); return {q:`${kNeg(b * c)} ÷ ${kPar(b)}`, a:c}; }
    const p = KP([10, 20, 25, 50, 75]), base = KP([20, 40, 60, 80, 100, 120, 200]); return {q:`${p}% of ${base}`, a:p * base / 100}; }
  if (n === 8) { const k = R(0, 2); if (k === 0) { const a = R(1, 15); return {q:`√${a * a}`, a}; } if (k === 1) { const a = R(1, 5); return {q:`${a}³`, a:a * a * a}; }
    const x = R(-10, 15), b = R(-12, 12) || 4; return {q:`x ${b < 0 ? '−' : '+'} ${Math.abs(b)} = ${kNeg(x + b)}, x =`, a:x}; }
  if (n === 9) { const x = R(-10, 10), a = R(2, 9), b = R(-15, 15); return {q:`${a}x ${b < 0 ? '−' : '+'} ${Math.abs(b)} = ${kNeg(a * x + b)}, x =`, a:x}; }
  if (n === 10) { const k = R(0, 2); if (k === 0) { const x = R(10, 170); return {q:`Supplement of ${x}°`, a:180 - x}; } if (k === 1) { const x = R(5, 85); return {q:`Complement of ${x}°`, a:90 - x}; }
    const [a, b, c] = KP([[3, 4, 5], [6, 8, 10], [5, 12, 13], [8, 15, 17], [9, 12, 15], [7, 24, 25]]); return {q:`Legs ${a} and ${b}: hypotenuse =`, a:c}; }
  if (n === 11) { const k = R(0, 2); if (k === 0) { const e = R(0, 8); return {q:`log₂ ${2 ** e}`, a:e}; } if (k === 1) { const e = R(0, 6); return {q:`log ${kN(10 ** e)}`, a:e}; }
    const x = R(-6, 6), a = R(1, 3), c = R(-9, 9); return {q:`f(x) = ${a === 1 ? '' : a}x² ${c < 0 ? '−' : '+'} ${Math.abs(c)}. f(${kNeg(x)}) =`, a:a * x * x + c}; }
  const k = R(0, 2); if (k === 0) { const m = R(3, 7); return {q:`${m}!`, a:[1, 1, 2, 6, 24, 120, 720, 5040][m]}; }
  if (k === 1) { const nn = R(4, 8), r = R(1, 3); let c = 1; for (let i = 0; i < r; i++) c = c * (nn - i) / (i + 1); return {q:`${nn}C${r}`, a:c}; }
  const a = R(2, 9), b = R(1, 9); return {q:`Sum of the arithmetic series ${a} + ${a + b} + ${a + 2 * b} + ${a + 3 * b}`, a:4 * a + 6 * b};
}

/* ---------- Start a game ---------- */
function k12gNew(id, g, opt){
  k12gStop(); opt = opt || {};
  const G = {id, g, key:id + '-' + g, opt, score:0, step:0, log:[], fb:'', done:false, t0:Date.now()};
  if (id === 'race') { G.goal = 20; G.clock = opt.clock !== false; G.secs = 60; G.q = k12gFact(g); G.miss = 0; G.typed = ''; }
  if (id === 'bee' || id === 'build') { G.words = KSH(k12SpellList(g)).slice(0, id === 'bee' ? 10 : 8); G.i = 0; G.miss = 0; G.typed = ''; G.got = []; G.used = []; if (id === 'build') G.tiles = k12gTiles(G.words[0].w); }
  if (id === 'sort') { const band = K12_SORT[k12Band(g)], pool = band.filter(r => !opt.s || opt.s === 'all' || r.s === opt.s); G.rules = KSH(pool.length ? pool : band).slice(0, 4); G.i = 0; k12gSortRound(G); }
  if (id === 'match') { const band = K12_MATCH[k12Band(g)], pool = band.filter(r => !opt.s || opt.s === 'all' || r.s === opt.s), set = KP(pool.length ? pool : band);
    const pairs = KSH(set.gen ? set.gen() : set.p).slice(0, 6); G.set = set; G.cards = KSH(pairs.flatMap((p, k) => [{t:p[0], k, side:'a'}, {t:p[1], k, side:'b'}])); G.open = []; G.found = new Set(); G.moves = 0; }
  return G;
}
const k12gTiles = w => { const L = w.split(''); let t; let n = 0; do { t = KSH(L); } while (t.join('') === w && L.length > 1 && new Set(L).size > 1 && n++ < 20); return t; };
function k12gSortRound(G){ const r = G.rules[G.i]; let d = r.gen ? r.gen() : {yes:r.yes, no:r.no}; for (let t = 0; r.gen && !d.yes.length && t < 10; t++) d = r.gen();
  const yes = KSH([...new Set(d.yes.map(String))]).slice(0, 5), no = KSH([...new Set(d.no.map(String))].filter(x => !yes.includes(x))).slice(0, 12 - yes.length);
  G.rule = r; G.items = KSH(yes.map(t => ({t, ok:true})).concat(no.map(t => ({t, ok:false})))); G.sel = new Set(); G.checked = false; }

/* ---------- Screens ---------- */
const k12gCard = (gm, g) => { const r = k12gRec(gm.id, g);
  return `<a class="k12g-card" href="#k12play/${gm.id}-${g}"><span class="k12g-emo" aria-hidden="true">${gm.e}</span><b>${esc(gm.t)}</b><small class="muted">${esc(gm.d)}</small>${r ? `<small class="k12g-best">Best: ${esc(k12gBestText(gm.id, r))}</small>` : ''}</a>`; };
const k12gBestText = (id, r) => id === 'match' ? `${r.best} flips` : id === 'race' ? `${r.best} facts` : `${r.best} points`;
function k12GamesBand(g){ return `<div class="k12g-grid">${K12_GAMES.map(gm => k12gCard(gm, g)).join('')}</div>`; }
V.k12games = () => { const g = k12Grade() || '3', nm = k12WhoName(k12Who());
  return `<div class="k12" data-ct>${k12Back('#k12', 'Pre-K to 12 Practice')}
  <header class="pagehead"><h1 tabindex="-1">🎮 Learning games</h1><p class="lead muted">Games that change with each grade. Play for fun, and the practice happens along the way.${nm ? ` Playing as <b>${esc(nm)}</b>.` : ''}</p></header>
  <section class="band"><h2 class="h3">${esc(k12GName(g))}</h2><p class="small muted">Change the grade on the <a href="#k12">Pre-K to 12 Practice</a> page, or pick a grade here:</p>
    <div class="k12-grades" role="group" aria-label="Grade">${K12_GRADES.map(x => `<button class="k12-grade sm${x === g ? ' on' : ''}" data-act="k12Grade" data-g="${x}" aria-pressed="${x === g}" aria-label="${k12GName(x)}"><b>${k12Short(x)}</b></button>`).join('')}</div>
    ${k12GamesBand(g)}</section></div>`;
};
PV.k12play = arg => {
  const m = /^(race|bee|build|sort|match)-(K|[1-9]|1[0-2])$/.exec(String(arg)); if (!m) return V.notFound('k12play/' + arg);
  const gm = K12_GAMES.find(x => x.id === m[1]), g = m[2];
  if (!KG || KG.key !== arg) { k12gStop(); KG = {key:arg, id:gm.id, g, intro:true, opt:{s:'all', clock:true}}; }
  const head = `<div class="k12 k12g" data-ct>${k12Back('#k12games', 'Learning games')}`;
  if (KG.intro) return `${head}<section class="band k12g-intro"><div class="k12g-big" aria-hidden="true">${gm.e}</div><h1 tabindex="-1">${esc(gm.t)}</h1><p class="lead">${esc(gm.d)}</p><p class="muted">${esc(k12GName(g))}${k12WhoName(k12Who()) ? ` · ${esc(k12WhoName(k12Who()))}` : ''}</p>
    ${gm.id === 'race' ? `<div class="k12-who" role="radiogroup" aria-label="Clock"><span class="small muted">Clock:</span>${[[true, '60 seconds'], [false, 'No clock (20 facts)']].map(([v, t]) => `<button class="k12-pill${KG.opt.clock === v ? ' on' : ''}" role="radio" aria-checked="${KG.opt.clock === v}" data-act="k12gOpt" data-k="clock" data-v="${v}">${t}</button>`).join('')}</div>` : ''}
    ${gm.s === 'all' ? `<div class="k12-who" role="radiogroup" aria-label="Subject"><span class="small muted">Subject:</span>${[['all', 'Mix it up']].concat(Object.entries(K12_SUBJ)).map(([v, t]) => `<button class="k12-pill${KG.opt.s === v ? ' on' : ''}" role="radio" aria-checked="${KG.opt.s === v}" data-act="k12gOpt" data-k="s" data-v="${v}">${esc(t)}</button>`).join('')}</div>` : ''}
    ${gm.id === 'bee' && !(typeof soundOn === 'function' && soundOn()) ? `<p class="note small">Spelling Bee reads words aloud. Turn on sound with the speaker button at the top. Without sound you can still play using the sentence clues.</p>` : ''}
    <div class="row"><button class="btn st-big" data-act="k12gPlay">${ico('play')}<span>Play</span></button></div>
    ${k12gRec(gm.id, g) ? `<p class="small muted">Your best: ${esc(k12gBestText(gm.id, k12gRec(gm.id, g)))}</p>` : ''}</section></div>`;
  if (KG.done) return head + k12gEnd(gm) + '</div>';
  return head + `<section class="band k12g-play" aria-label="${esc(gm.t)}">` + ({race:k12gRace, bee:k12gBee, build:k12gBuild, sort:k12gSort, match:k12gMatch})[gm.id](gm) + '</section></div>';
};
A.k12gOpt = b => { if (!KG) return; KG.opt[b.dataset.k] = b.dataset.k === 'clock' ? b.dataset.v === 'true' : b.dataset.v; redraw(); };
A.k12gPlay = () => { if (!KG) return; const key = KG.key, opt = KG.opt; KG = k12gNew(KG.id, KG.g, opt); KG.key = key;
  if (KG.id === 'race' && KG.clock) { KG.end = Date.now() + KG.secs * 1000; KG_T = setInterval(k12gTick, 250); }
  redraw(); k12gFocus(); if (KG.id === 'bee') k12gSayWord(); };
A.k12gAgain = () => { if (!KG) return; KG.intro = true; KG.done = false; A.k12gPlay(); };
const k12gFocus = () => setTimeout(() => { const i = $('#k12gIn') || $('#main .k12g-play h2'); if (i) { if (i.tagName === 'H2') i.setAttribute('tabindex', '-1'); i.focus({preventScroll:true}); } }, 30);
const k12gFb = (t, cls) => `<p class="k12g-fb ${cls || ''}" role="status" aria-live="polite">${t || '&nbsp;'}</p>`;

/* Race */
function k12gTick(){
  if (!KG || KG.id !== 'race' || KG.done || !location.hash.startsWith('#k12play/')) { k12gStop(); return; }
  const left = Math.max(0, Math.ceil((KG.end - Date.now()) / 1000)), c = $('#k12gClock'); if (c) c.textContent = left + 's';
  if (left <= 0) k12gFinish();
}
function k12gRace(){
  const G = KG, pct = Math.min(100, Math.round(100 * G.score / G.goal));
  return `<div class="row k12g-top"><span class="k12g-chip">${G.score} ${G.score === 1 ? 'fact' : 'facts'}</span>${G.clock ? `<span class="k12g-chip clock" aria-label="Seconds left"><span id="k12gClock">${Math.max(0, Math.ceil((G.end - Date.now()) / 1000))}s</span></span>` : `<span class="k12g-chip">${G.score} of ${G.goal}</span>`}</div>
    <div class="k12g-track" aria-hidden="true"><span class="k12g-car" style="left:calc(${pct}% - ${pct * .36}px)">🏎️</span><span class="k12g-flag">🏁</span></div>
    <h2 class="k12g-fact">${esc(G.q.q)}${/=$/.test(G.q.q) ? '' : ' ='} <span class="k12g-q">?</span></h2>
    <form class="row k12g-ans" data-k12g="race"><label class="sr" for="k12gIn">Your answer</label><input id="k12gIn" name="v" inputmode="numeric" autocomplete="off" maxlength="8" value="${esc(G.typed)}"><button class="btn">Go</button></form>
    <div class="k12g-pad" aria-label="Number pad">${['7', '8', '9', '4', '5', '6', '1', '2', '3', '−', '0', '⌫'].map(k => `<button type="button" class="k12g-key" data-act="k12gKey" data-k="${k}" aria-label="${k === '⌫' ? 'Delete' : k === '−' ? 'Minus' : k}">${k}</button>`).join('')}</div>
    ${k12gFb(G.fb, G.fbc)}`;
}
A.k12gKey = b => { const i = $('#k12gIn'); if (!i || !KG) return; const k = b.dataset.k; i.value = k === '⌫' ? i.value.slice(0, -1) : i.value + k; KG.typed = i.value; i.focus(); };
function k12gRaceAnswer(v){
  const G = KG, ok = k12Val(v) === G.q.a;
  if (ok) { G.score++; G.log.push([G.q.q, G.q.a, true]); G.fb = KP(['Zoom!', 'Correct!', 'Nice!', 'Yes!']); G.fbc = 'good'; G.miss = 0; G.q = k12gFact(G.g); }
  else if (G.miss === 0) { G.miss = 1; G.fb = 'Not quite. Try again!'; G.fbc = 'bad'; }
  else { G.log.push([G.q.q, G.q.a, false]); G.fb = `${esc(G.q.q)} = ${kNeg(G.q.a)}. Next one!`; G.fbc = 'bad'; G.miss = 0; G.q = k12gFact(G.g); }
  G.typed = ''; if (!G.clock && G.score >= G.goal) { k12gFinish(); return; }
  redraw(); const i = $('#k12gIn'); if (i) { i.value = ''; i.focus(); }
}

/* Spelling Bee */
const k12gSayWord = () => { const G = KG; if (!G || G.id !== 'bee' || G.done || !(typeof soundOn === 'function' && soundOn())) return; const w = G.words[G.i]; k12Say(`${w.w}. ${w.sen} ${w.w}.`); };
A.k12gHear = () => { const G = KG; if (!G) return; const w = G.words[G.i]; if (G.id === 'bee') k12Say(`${w.w}. ${w.sen} ${w.w}.`); else k12Say(w.sen); };
function k12gBee(){
  const G = KG, w = G.words[G.i], showAns = G.reveal;
  return `<div class="row k12g-top"><span class="k12g-chip">Word ${G.i + 1} of ${G.words.length}</span><span class="k12g-chip">${G.score} points</span></div>
    <div class="row k12g-hearrow"><button class="btn" data-act="k12gHear">${ico('speaker')} Hear the word</button></div>
    <p class="k12g-clue">${w.emo ? `<span class="k12g-emo2" aria-hidden="true">${w.emo}</span> ` : ''}${esc(k12Blank(w.sen, w.w))}</p>
    ${G.miss ? `<p class="small muted">Hint: it has ${w.w.length} letters and starts with <b>${esc(w.w[0])}</b>.</p>` : ''}
    ${showAns ? `<p class="k12g-reveal">The word is <b>${w.w.split('').map(c => `<span>${esc(c)}</span>`).join('')}</b></p><div class="row"><button class="btn" data-act="k12gNextWord" id="k12gNext">${G.i + 1 >= G.words.length ? 'See my score' : 'Next word'}</button></div>`
      : `<form class="row k12g-ans" data-k12g="bee"><label class="sr" for="k12gIn">Spell the word</label><input id="k12gIn" name="v" autocomplete="off" autocapitalize="off" spellcheck="false" maxlength="30" value="${esc(G.typed)}"><button class="btn">Check</button></form>`}
    ${k12gFb(G.fb, G.fbc)}`;
}
const k12gSame = (a, b) => String(a).trim().toLowerCase().replace(/[’‘]/g, '\'') === String(b).trim().toLowerCase();
function k12gBeeAnswer(v){
  const G = KG, w = G.words[G.i];
  if (k12gSame(v, w.w)) { G.score += G.miss ? 1 : 2; G.log.push([w.w, w.w, true]); G.fb = G.miss ? 'You got it on the second try! +1' : KP(['Perfect spelling! +2', 'Buzz-tastic! +2', 'Correct! +2']); G.fbc = 'good'; G.reveal = true; }
  else if (!G.miss) { G.miss = 1; G.fb = 'Not quite. Listen again and try once more.'; G.fbc = 'bad'; }
  else { G.log.push([w.w, v, false]); G.fb = `Good try. You wrote "${esc(v)}".`; G.fbc = 'bad'; G.reveal = true; }
  G.typed = ''; redraw(); setTimeout(() => { const n = $('#k12gNext') || $('#k12gIn'); if (n) n.focus(); }, 30);
}
A.k12gNextWord = () => { const G = KG; if (!G) return; G.i++; G.miss = 0; G.reveal = false; G.fb = ''; G.got = []; G.used = [];
  if (G.i >= G.words.length) { k12gFinish(); return; }
  if (G.id === 'build') G.tiles = k12gTiles(G.words[G.i].w);
  redraw(); k12gFocus(); if (G.id === 'bee') k12gSayWord(); };

/* Word Builder */
function k12gBuild(){
  const G = KG, w = G.words[G.i];
  return `<div class="row k12g-top"><span class="k12g-chip">Word ${G.i + 1} of ${G.words.length}</span><span class="k12g-chip">${G.score} points</span></div>
    <h2 class="k12g-clue">${w.emo ? `<span class="k12g-emo2" aria-hidden="true">${w.emo}</span> ` : ''}${esc(k12Blank(w.sen, w.w))}</h2>
    <div class="row k12g-hearrow"><button class="btn sm quiet" data-act="k12gHear">${ico('speaker')} Hear the sentence</button></div>
    <div class="k12g-slots" aria-label="Your word">${w.w.split('').map((c, k) => G.got[k] != null ? `<button class="k12g-slot full" data-act="k12gUntile" data-k="${k}" aria-label="Remove ${esc(G.got[k])}" ${G.reveal ? 'disabled' : ''}>${esc(G.got[k])}</button>` : `<span class="k12g-slot" aria-hidden="true"></span>`).join('')}</div>
    ${G.reveal ? `<p class="k12g-reveal">The word is <b>${esc(w.w)}</b></p><div class="row"><button class="btn" data-act="k12gNextWord" id="k12gNext">${G.i + 1 >= G.words.length ? 'See my score' : 'Next word'}</button></div>`
      : `<div class="k12g-tiles" aria-label="Letter tiles">${G.tiles.map((c, k) => `<button class="k12g-tile" data-act="k12gTile" data-k="${k}" ${G.used.includes(k) ? 'disabled' : ''} aria-label="Letter ${esc(c)}">${esc(c)}</button>`).join('')}</div>
      <div class="row"><button class="btn sm quiet" data-act="k12gClear">Clear</button>${G.miss >= 2 ? `<button class="btn sm ghost" data-act="k12gShow">Show me the word</button>` : ''}</div>`}
    ${k12gFb(G.fb, G.fbc)}<p class="tiny muted kbd">Tip: you can type the letters on a keyboard, and Backspace removes the last one.</p>`;
}
A.k12gTile = b => { const G = KG; if (!G || G.reveal) return; const k = +b.dataset.k; if (G.used.includes(k)) return; G.used.push(k); G.got.push(G.tiles[k]); G.fb = '';
  const w = G.words[G.i].w; if (G.got.length === w.length) { if (G.got.join('') === w) { G.score += G.miss ? 1 : 2; G.log.push([w, w, true]); G.fb = G.miss ? 'You built it! +1' : KP(['Perfect! +2', 'Word wizard! +2', 'You built it! +2']); G.fbc = 'good'; G.reveal = true; }
    else { G.miss++; G.fb = 'Not yet. Tap a letter to take it back, or Clear and try again.'; G.fbc = 'bad'; } }
  redraw(); if (G.reveal) setTimeout(() => { const n = $('#k12gNext'); if (n) n.focus(); }, 30); };
A.k12gUntile = b => { const G = KG; if (!G || G.reveal) return; const k = +b.dataset.k; G.got.splice(k, 1); G.used.splice(k, 1); G.fb = ''; redraw(); };
A.k12gClear = () => { const G = KG; if (!G) return; G.got = []; G.used = []; G.fb = ''; redraw(); };
A.k12gShow = () => { const G = KG; if (!G) return; const w = G.words[G.i].w; G.log.push([w, G.got.join(''), false]); G.got = w.split(''); G.reveal = true; G.fb = ''; redraw(); };

/* Sort It */
function k12gSort(){
  const G = KG;
  return `<div class="row k12g-top"><span class="k12g-chip">Round ${G.i + 1} of ${G.rules.length}</span><span class="k12g-chip">${G.score} points</span><span class="k12g-chip subj">${esc(K12_SUBJ[G.rule.s])}</span></div>
    <h2 class="k12g-rule">${esc(G.rule.t)}</h2>
    <div class="k12g-bubbles">${G.items.map((it, k) => { const on = G.sel.has(k), cls = G.checked ? (it.ok && on ? 'good' : it.ok ? 'missed' : on ? 'bad' : 'dim') : on ? 'on' : '';
      return `<button class="k12g-bub ${cls}" data-act="k12gBub" data-k="${k}" aria-pressed="${on}" ${G.checked ? 'disabled' : ''}>${esc(it.t)}${G.checked && it.ok && !on ? ' <small>(missed)</small>' : ''}</button>`; }).join('')}</div>
    <div class="row">${G.checked ? `<button class="btn" data-act="k12gSortNext" id="k12gNext">${G.i + 1 >= G.rules.length ? 'See my score' : 'Next round'}</button>` : `<button class="btn" data-act="k12gSortCheck">Check my picks</button>`}</div>
    ${k12gFb(G.fb, G.fbc)}`;
}
A.k12gBub = b => { const G = KG; if (!G || G.checked) return; const k = +b.dataset.k; G.sel.has(k) ? G.sel.delete(k) : G.sel.add(k); redraw(); };
A.k12gSortCheck = () => { const G = KG; if (!G || G.checked) return; let good = 0, bad = 0, miss = 0;
  G.items.forEach((it, k) => { if (G.sel.has(k)) it.ok ? good++ : bad++; else if (it.ok) miss++; });
  const pts = Math.max(0, good - bad); G.score += pts; G.checked = true; G.log.push([G.rule.t, `${good} right, ${bad} wrong, ${miss} missed`, !bad && !miss]);
  G.fb = !bad && !miss ? `Perfect round! +${pts}` : `+${pts}. ${good} right${bad ? `, ${bad} did not fit` : ''}${miss ? `, ${miss} missed` : ''}.`; G.fbc = !bad && !miss ? 'good' : 'bad';
  redraw(); setTimeout(() => { const n = $('#k12gNext'); if (n) n.focus(); }, 30); };
A.k12gSortNext = () => { const G = KG; if (!G) return; G.i++; G.fb = ''; if (G.i >= G.rules.length) { k12gFinish(); return; } k12gSortRound(G); redraw(); k12gFocus(); };

/* Memory Match */
function k12gMatch(){
  const G = KG;
  return `<div class="row k12g-top"><span class="k12g-chip">${esc(G.set.t)}</span><span class="k12g-chip">${G.found.size} of ${G.cards.length / 2} pairs</span><span class="k12g-chip">${G.moves} flips</span></div>
    <h2 class="sr">Find the pairs: ${esc(G.set.a)} and ${esc(G.set.b)}</h2>
    <div class="k12g-cards">${G.cards.map((c, k) => { const up = G.found.has(c.k) || G.open.includes(k);
      return `<button class="k12g-cardf ${up ? 'up' : ''} ${G.found.has(c.k) ? 'found' : ''} side-${c.side}" data-act="k12gFlip" data-k="${k}" ${G.found.has(c.k) ? 'disabled' : ''} aria-label="${up ? esc(c.t) + (G.found.has(c.k) ? ', matched' : '') : `Card ${k + 1}, face down`}"><span>${up ? esc(c.t) : '?'}</span>${up ? `<small>${esc(c.side === 'a' ? G.set.a : G.set.b)}</small>` : ''}</button>`; }).join('')}</div>
    ${k12gFb(G.fb, G.fbc)}`;
}
A.k12gFlip = b => { const G = KG; if (!G) return; const k = +b.dataset.k, c = G.cards[k]; if (G.found.has(c.k) || G.open.includes(k)) return;
  if (G.open.length === 2) G.open = [];
  G.open.push(k); G.fb = '';
  if (G.open.length === 2) { G.moves++; const [x, y] = G.open.map(i => G.cards[i]);
    if (x.k === y.k) { G.found.add(x.k); G.open = []; G.fb = `Match! ${esc(x.side === 'a' ? x.t : y.t)} and ${esc(x.side === 'a' ? y.t : x.t)}.`; G.fbc = 'good'; G.log.push([x.t, y.t, true]); }
    else { G.fb = 'Not a pair. Tap another card to keep going.'; G.fbc = ''; } }
  if (G.found.size === G.cards.length / 2) { k12gFinish(); return; }
  redraw(); };

/* ---------- End of a game ---------- */
function k12gFinish(){
  const G = KG; if (!G || G.done) return; k12gStop(); G.done = true;
  const score = G.id === 'match' ? G.moves : G.score, P = k12P(); P.gm = P.gm || {};
  const key = G.id + ':' + G.g, r = P.gm[key], better = !r || (G.id === 'match' ? score < r.best : score > r.best);
  P.gm[key] = {best:r ? (better ? score : r.best) : score, plays:(r ? r.plays : 0) + 1, date:new Date().toISOString()};
  G.newBest = better && !!r;
  const gm = K12_GAMES.find(x => x.id === G.id);
  log(`Played ${gm.t} (${k12GName(G.g)}): ${k12gBestText(G.id, {best:score})}`); save();
  redraw(); setTimeout(() => { const h = $('#main .k12g-end h1'); if (h) h.focus(); }, 30);
}
function k12gEnd(gm){
  const G = KG, score = G.id === 'match' ? G.moves : G.score, max = G.id === 'bee' ? G.words.length * 2 : G.id === 'build' ? G.words.length * 2 : 0;
  const stars = G.id === 'match' ? (G.moves <= 9 ? 3 : G.moves <= 13 ? 2 : 1) : G.id === 'race' ? (score >= 20 ? 3 : score >= 10 ? 2 : 1) : G.id === 'sort' ? (G.log.filter(x => x[2]).length >= 3 ? 3 : G.log.filter(x => x[2]).length >= 1 ? 2 : 1) : (score >= max * .8 ? 3 : score >= max * .5 ? 2 : 1);
  const missed = G.log.filter(x => !x[2]);
  return `<section class="band k12g-end"><div class="k12g-big" aria-hidden="true">${stars === 3 ? '🏆' : stars === 2 ? '🌟' : '👍'}</div>
    <h1 tabindex="-1">${stars === 3 ? 'Amazing!' : stars === 2 ? 'Great playing!' : 'Good effort!'}</h1>
    <p class="k12g-score">${G.id === 'match' ? `${G.found.size} pairs in ${G.moves} flips` : G.id === 'race' ? `${G.score} math facts${G.clock ? ' in 60 seconds' : ` in ${Math.round((Date.now() - G.t0) / 1000)} seconds`}` : `${G.score} points${max ? ` of ${max}` : ''}`}</p>
    ${k12Stars(stars)}${G.newBest ? `<p class="k12g-newbest">New personal best!</p>` : ''}
    ${missed.length && G.id !== 'match' ? `<details class="k12g-miss"><summary>Practice these again (${missed.length})</summary><ul>${missed.map(x => `<li>${G.id === 'race' ? `${esc(x[0])} = <b>${esc(kNeg(x[1]))}</b>` : G.id === 'sort' ? `${esc(x[0])}: ${esc(x[1])}` : `<b>${esc(x[0])}</b>${x[1] && x[1] !== x[0] ? ` (you wrote ${esc(x[1])})` : ''}`}</li>`).join('')}</ul></details>` : ''}
    <div class="row"><button class="btn" data-act="k12gAgain">Play again</button><a class="btn quiet" href="#k12games">More games</a><a class="btn ghost" href="#k12">Pre-K to 12 Practice</a></div></section>`;
}

/* ---------- Typing ---------- */
document.addEventListener('submit', e => {
  const f = e.target; if (!f.dataset || !f.dataset.k12g) return; e.preventDefault();
  if (!KG || KG.done) return; const v = String(new FormData(f).get('v') || '').trim();
  if (!v) { toast(KG.id === 'bee' ? 'Type the word first.' : 'Type an answer first.'); return; }
  if (f.dataset.k12g === 'race') k12gRaceAnswer(v); else if (f.dataset.k12g === 'bee') k12gBeeAnswer(v);
});
document.addEventListener('input', e => { if (e.target && e.target.id === 'k12gIn' && KG) KG.typed = e.target.value; });
document.addEventListener('keydown', e => {
  if (!KG || KG.id !== 'build' || KG.done || KG.intro !== undefined && KG.intro || !location.hash.startsWith('#k12play/') || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === 'Backspace') { e.preventDefault(); if (KG.got.length) A.k12gUntile({dataset:{k:KG.got.length - 1}}); return; }
  if (e.key.length !== 1) return; const k = KG.tiles.findIndex((c, i) => !KG.used.includes(i) && c.toLowerCase() === e.key.toLowerCase());
  if (k >= 0) { e.preventDefault(); A.k12gTile({dataset:{k}}); }
});
window.addEventListener('hashchange', () => { if (!location.hash.startsWith('#k12play/')) k12gStop(); });
/* Test hook, used by tests/run34-k12games.js only (?k12test). */
if (/[?&]k12test\b/.test(location.search)) {
  Object.assign(window, {k12gFact, K12_SORT, K12_MATCH, K12_SUBJ, k12SpellList, k12Blank, k12gTick});
  Object.defineProperty(window, 'KG', {get:() => KG, set:v => { KG = v; }, configurable:true});
  Object.defineProperty(window, 'KG_T', {get:() => KG_T, set:v => { KG_T = v; }, configurable:true});
}
