/* ===================== A full class for every K-12 skill (k12class.js) =====================
   Adds to the skill page in k12.js: a warm-up from earlier classes, the taught lesson (k12lessons.json, built from
   k12lessons/*.txt; math lessons are in mathhelp.js), guided practice with help after a miss, and homework to print.
   #k12hw/<grade>-<sub>/<skill>       homework page   #k12hw/<grade>-<sub>/<skill>/key   its answer key, for grown-ups
   The homework check mark is kept in S.k12.p[who].hw. Warm-up and guided answers are not scored or saved. */
let K12L = typeof window.K12L_DATA === 'object' ? window.K12L_DATA : null, K12L_TRY = 0, KCG = null, KHW = null;
function k12Lessons(){ if (K12L || K12L_TRY > 1) return K12L; K12L_TRY++; const at = location.hash;
  fetch('k12lessons.json').then(r => r.ok ? r.json() : Promise.reject()).then(d => { K12L = d; if (location.hash === at && /^#k12(hw)?\//.test(at) && !K12S) redraw(); }, () => { if (K12L_TRY < 2) setTimeout(k12Lessons, 1500); else { const e = $('#kgload'); if (e) e.textContent = 'This part needs the internet the first time. The rest of the class works.'; } });
  return null; }
const kgPlay = it => !it.hear && !it.spell;
function kgSets(c, sk){
  const key = c.cid + '/' + sk.id; if (KCG && KCG.key === key && KCG.who === k12Who()) return KCG;
  const L = k12Skills(c.g, c.sub), i = L.indexOf(sk), gi = K12_GRADES.indexOf(c.g), from = i > 0 ? L.slice(Math.max(0, i - 3), i) : gi > 0 ? k12Skills(K12_GRADES[gi - 1], c.sub).slice(-3) : [];
  const warm = sk.spell ? [] : from.filter(x => !x.read && !x.spell).flatMap(x => k12Set(x).filter(it => kgPlay(it) && !it.passage).slice(0, from.length < 3 ? 2 : 1)).slice(0, 3);
  let g = k12Set(sk).filter(kgPlay); if (g[0] && g[0].passage) g = g.filter(it => it.passage === g[0].passage);
  return KCG = {key, who:k12Who(), warm:warm.map(it => ({it, tries:0, pick:null, off:[], v:''})), guide:g.slice(0, 3).map(it => ({it, tries:0, pick:null, off:[], v:''}))};
}
/* One question that gives a hint after a first miss and the full answer after a second. */
function kgQ(x, set, n, all){
  const it = x.it, done = x.pick !== null, ok = x.pick === true;
  return `<li class="kg-q" id="kg-${set}-${n}">${it.passage && (!n || all[n - 1].it.passage !== it.passage) ? `<details class="passage k12-passage" open><summary><b>${esc(it.passage.title)}</b></summary><div class="k12-ptext">${it.passage.text.split('\n').map(p => `<p>${k12Html(p)}</p>`).join('')}</div></details>` : ''}${it.pic ? `<div class="k12-pic">${it.pic}</div>` : ''}<p class="kg-t"><b>${k12Html(it.q)}</b></p>
    ${it.typed ? (done ? '' : `<form class="row k12-type" data-kgform="${set}" data-n="${n}"><label for="kgi-${set}-${n}">Your answer</label><input id="kgi-${set}-${n}" name="v" autocomplete="off" spellcheck="false" maxlength="40" inputmode="${/[a-z]/i.test(it.ans) ? 'text' : 'decimal'}"><button class="btn sm">Check</button></form>`)
      : `<div class="opts" role="group" aria-label="Answer choices">${it.ch.map((y, j) => `<button class="opt ${done && j === it.a ? 'right' : x.off.includes(j) ? 'wrong' : ''}" data-act="kgPick" data-set="${set}" data-n="${n}" data-j="${j}" ${done || x.off.includes(j) ? 'disabled' : ''}><span class="k">${'ABCD'[j]}</span><span>${k12Html(y)}</span></button>`).join('')}</div>`}
    <div role="status">${done ? `<div class="fb ${ok ? 'good' : 'bad'}"><b>${ok ? 'Yes!' : 'Here is how it works.'}</b> The answer is <b>${it.typed ? esc(k12Minus(it.ans)) : k12Html(it.ch[it.a])}</b>.${it.why ? `<p>${k12Html(it.why)}</p>` : ''}</div>` : x.tries ? `<div class="fb"><b>Not yet. A hint:</b> ${k12Html(it.hint || 'Read the question again slowly. Look back at the examples above.')}</div>` : ''}</div></li>`;
}
function kgAnswer(set, n, ok, j){ const x = KCG && KCG[set][n]; if (!x || x.pick !== null) return; x.tries++; if (ok) x.pick = true; else { if (j != null) x.off.push(j); if (x.tries >= 2) x.pick = false; }
  redraw(); const e = document.querySelector(`#kg-${set}-${n} ${x.pick === null ? 'input,.opt:not([disabled])' : '.fb'}`); if (e) { if (x.pick !== null) e.tabIndex = -1; e.focus({preventScroll:true}); } }
A.kgPick = b => { const x = KCG && KCG[b.dataset.set][+b.dataset.n]; if (x) kgAnswer(b.dataset.set, +b.dataset.n, +b.dataset.j === x.it.a, +b.dataset.j); };
A.kgNew = () => { KCG = null; redraw(); const e = $('#kc-guide h2'); if (e) { e.tabIndex = -1; e.focus({preventScroll:true}); } };
A.kcGo = b => { const e = document.getElementById(b.dataset.to), h = e && e.querySelector('h2'); if (!e) return; e.scrollIntoView({block:'start'}); if (h) { h.tabIndex = -1; h.focus({preventScroll:true}); } };
document.addEventListener('submit', e => { const f = e.target; if (!f.dataset || !f.dataset.kgform) return; e.preventDefault(); const v = String(new FormData(f).get('v') || '').trim(), x = KCG && KCG[f.dataset.kgform][+f.dataset.n]; if (!v) { toast('Type an answer first.'); return; } if (x) kgAnswer(f.dataset.kgform, +f.dataset.n, k12TypedOK(x.it, v)); });

const kcHas = sk => !!(MH[sk.id] || sk.spell || (K12L && K12L[sk.id]));
function kcSteps(c, sk){ const G = kgSets(c, sk), s = [G.warm.length && ['kc-warm', 'Warm up'], ['kc-learn', 'Learn'], G.guide.length && ['kc-guide', 'Try it with help'], ['kc-prac', 'Practice'], ['kc-hw', 'Homework'], ['kc-test', 'Test']].filter(Boolean);
  return `<nav class="kc-steps noprint" aria-label="Parts of this class">${s.map(([id, t], i) => `<button class="btn sm quiet" data-act="kcGo" data-to="${id}">${i + 1}. ${t}</button>`).join('')}</nav>`; }
const kcWarm = (c, sk) => { const G = kgSets(c, sk); return !G.warm.length ? '' : `<section class="band" id="kc-warm"><h2 class="h3">Warm up</h2><p>A quick look back at what you learned before.</p><ol class="kg-list">${G.warm.map((x, n) => kgQ(x, 'warm', n, G.warm)).join('')}</ol></section>`; };
function kcTeach(sk){
  const l = k12Lessons(), e = l && l[sk.id]; if (!e) return MH[sk.id] || sk.spell || l ? '' : '<section class="band"><p id="kgload" role="status" class="muted">Opening the full lesson…</p></section>';
  const say = k12Speak([...e.T, ...e.V.map(v => v[0] + ' means ' + v[1] + '.'), ...e.X.flat(), 'Watch out. ' + e.M.join(' ')].join(' '));
  return `<section class="band k12-learn kc-teach" aria-labelledby="kct"><div class="row" style="justify-content:space-between"><h2 id="kct" class="h3">The full lesson</h2><button class="btn sm quiet" data-act="k12Read" data-t="${esc(say)}">${ico('speaker')} Read aloud</button></div>${e.T.map(t => `<p class="k12-big">${esc(t)}</p>`).join('')}
    <h3 class="h4">Words to know</h3><dl class="kc-words">${e.V.map(v => `<div><dt>${esc(v[0])}</dt><dd>${esc(v[1])}</dd></div>`).join('')}</dl>
    ${e.X.map((x, i) => `<div class="k12-ex"><b>Example ${i + 1}</b><p>${esc(x[0])}</p><ol class="mh-steps">${x.slice(1, -1).map(s => `<li>${esc(s)}</li>`).join('')}</ol><p><b>Answer:</b> ${esc(x[x.length - 1])}</p></div>`).join('')}
    <div class="mh-watch"><b>Watch out</b><p>${esc(e.M[0])}</p><p>${esc(e.M[1])}</p></div></section>`;
}
const kcGuide = (c, sk) => { const G = kgSets(c, sk); return !G.guide.length ? '' : `<section class="band" id="kc-guide"><h2 class="h3">Try it with help</h2><p>Miss one and you get a hint. Miss it again and you see how it works. Nothing here is scored.</p><ol class="kg-list">${G.guide.map((x, n) => kgQ(x, 'guide', n, G.guide)).join('')}</ol><button class="btn sm quiet" data-act="kgNew">Get new ones</button></section>`; };
const kcHwOn = (cid, sid) => ((k12P().hw || {})[cid + ':' + sid] || '');
const kcHome = (c, sk) => { const d = kcHwOn(c.cid, sk.id), e = (k12Lessons() || {})[sk.id];
  return `<section class="band" id="kc-hw"><h2 class="h3">Homework</h2><p>${esc(kcTask(sk, e))}</p><div class="row"><a class="btn quiet" href="#k12hw/${c.cid}/${sk.id}">Open the homework page</a><button class="btn quiet" data-act="kcHwDone" data-k="${esc(c.cid + ':' + sk.id)}" aria-pressed="${!!d}">${d ? '✓ Homework done' : 'Mark my homework done'}</button></div></section>`; };
const kcTask = (sk, e) => e ? e.W : sk.spell ? 'Write each spelling word three times. Then use five of the words in sentences about your day.' : 'Do the problems on the homework page. Show each step. Then teach one problem to someone at home.';
A.kcHwDone = b => { const p = k12P(), k = b.dataset.k; p.hw = p.hw || {}; if (p.hw[k]) delete p.hw[k]; else p.hw[k] = new Date().toISOString(); save(); redraw(); };
/* ---------- Homework to print ---------- */
PV.k12hw = arg => {
  const [cid, sid, key] = String(arg).split('/'), c = k12Parse(cid), sk = c && k12Skills(c.g, c.sub).find(x => x.id === sid); if (!sk || (key && key !== 'key')) return V.notFound('k12hw/' + arg);
  const pr = ktPre(cid, sid); if (pr) return ktLocked(cid, sk, pr); const back = k12Back(`#k12/${cid}/${sid}`, sk.t), e = (k12Lessons() || {})[sid];
  if (!KHW || KHW.key !== cid + sid) { let I = k12Set(sk).filter(kgPlay); if (I[0] && I[0].passage) I = I.filter(it => it.passage === I[0].passage); KHW = {key:cid + sid, items:I.slice(0, c.sub === 'math' ? 8 : 5)}; }
  const I = KHW.items, P = I[0] && I[0].passage;
  if (key) { if (!KT_OPEN) return ktGate(back); return ktWrap(`${k12Back(`#k12hw/${cid}/${sid}`, 'Homework page')}<article class="kt-paper"><h1 tabindex="-1">Homework answer key: ${esc(sk.t)}</h1>${I.length ? `<ol>${I.map(it => `<li><b>${it.typed ? esc(k12Minus(it.ans)) : 'ABCD'[it.a] + '. ' + k12Html(it.ch[it.a])}</b> ${it.why ? k12Html(it.why) : ''}</li>`).join('')}</ol>` : ''}<h2>The task</h2><p>${esc(kcTask(sk, e))}</p><p>There is more than one good answer. Look for these: the task is finished, the words from the lesson are used the right way, and the child can explain the work out loud.</p></article><div class="row noprint"><button class="btn" data-act="print">Print</button></div>`); }
  return ktWrap(`${back}<div class="row noprint"><button class="btn" data-act="print">Print</button><button class="btn quiet" data-act="kcHwNew">Make new problems</button><a class="btn quiet" href="#k12hw/${cid}/${sid}/key">Answer key, for grown-ups</a></div>
  <article class="kt-paper"><h1 tabindex="-1">Homework: ${esc(sk.t)}</h1><p>${esc(k12CName(c.g, c.sub))}</p><p>Name ______________________ Date ______________</p>${e ? `<h2>Words to know</h2><ul>${e.V.map(v => `<li><b>${esc(v[0])}</b>: ${esc(v[1])}</li>`).join('')}</ul>` : sk.spell ? `<h2>Words</h2><p>${sk.spell.map(x => esc(x.w)).join(', ')}</p>` : ''}
    <h2>Do this</h2><p>${esc(kcTask(sk, e))}</p>${sk.spell || e ? '<div class="kc-lines" aria-hidden="true"></div>' : ''}${I.length ? `<h2>${c.sub === 'math' ? 'Problems' : 'Questions'}</h2>${P ? `<div class="kt-pass"><b>${esc(P.title)}</b>${P.text.split('\n').map(p => `<p>${k12Html(p)}</p>`).join('')}</div>` : ''}${I.map((it, k) => `<div class="kt-pq"><p><b>${k + 1}.</b> ${k12Html(it.q)}</p>${it.pic ? `<div class="k12-pic">${it.pic}</div>` : ''}${it.typed ? '<p>Answer: ____________</p>' : `<ol type="A">${it.ch.map(x => `<li>${k12Html(x)}</li>`).join('')}</ol>`}</div>`).join('')}` : ''}<p><small>McLearn Media, 601-808-9559. For practice only.</small></p></article>`);
};
A.kcHwNew = () => { KHW = null; redraw(); };
