/* ===================== K-12 extras (k12plus.js) =====================
   #k12place   Find my starting point: a short check that moves up or down a grade, then suggests where to begin.
   #k12warm    Daily warm-up: brings back skills learned days or weeks ago (spaced review).
   #k12report  Weekly report for parents and teachers: what was done, what needs work, what to do next. Prints.
   Also adds to each skill page: movie version (when made), a real video clip (when available) and official sources.
   Why these: the U.S. Department of Education's What Works Clearinghouse practice guide "Organizing Instruction and Study to
   Improve Student Learning" (https://ies.ed.gov/ncee/wwc/practiceguide/1) recommends spacing learning over time, using
   quizzes to find what still needs study, and pairing pictures with words.
   Everything stays in S.k12 on this device (and the learner's own synced copy). Nothing is sent anywhere. */
const KP_SPACE = [1, 3, 7, 14, 30]; // days until a skill comes back; one step further each time it is remembered
const kpDay = d => { const x = new Date(d || Date.now()); x.setHours(0, 0, 0, 0); return x.getTime(); };
const kpDays = (a, b) => Math.round((kpDay(b) - kpDay(a)) / 864e5);
const kpGi = g => K12_GRADES.indexOf(g);
let KPQ = null; // the check or warm-up in progress (memory only)

/* One question from a skill, tagged with where it came from. */
function kpItem(g, sub, sk){
  let L = []; try { L = k12Set(sk).filter(x => !x.hear && !x.spell); } catch (e) { console.error(e); }
  if (!L.length) return null; const it = L[Math.floor(Math.random() * L.length)]; return {it, g, sub, sid:sk.id, t:sk.t};
}
function kpAsk(q, act, extra){
  const it = q.it, c = it.typed ? `<form class="row k12-type" data-kpform="1"><label for="kpIn">Your answer</label><input id="kpIn" name="v" inputmode="${/[a-z]/i.test(it.ans) ? 'text' : 'decimal'}" autocomplete="off" spellcheck="false" maxlength="40"><button class="btn">Answer</button></form>`
    : `<div class="opts k12-opts" role="group" aria-label="Answer choices">${it.ch.map((x, j) => `<button class="opt" data-act="${act}" data-j="${j}"><span class="k">${'ABCD'[j]}</span><span>${k12Html(x)}</span></button>`).join('')}</div>`;
  const read = k12Speak((it.say || it.q) + (it.typed ? '' : '. ' + it.ch.map((x, j) => 'ABCD'[j] + ': ' + k12Plain(x)).join('. ')));
  return `${it.passage ? `<details class="passage k12-passage" open><summary><b>${esc(it.passage.title)}</b></summary><div class="k12-ptext">${it.passage.text.split('\n').map(p => `<p>${k12Html(p)}</p>`).join('')}</div><button class="btn sm quiet" data-act="k12Read" data-t="${esc(k12Speak(it.passage.title + '. ' + it.passage.text))}">${ico('speaker')} Read the passage aloud</button></details>` : ''}
    ${it.pic ? `<div class="k12-pic">${it.pic}</div>` : ''}<h2 class="k12-qt" tabindex="-1">${k12Html(it.q)}</h2>
    <button class="btn sm quiet k12-say" data-act="k12Read" data-t="${esc(read)}">${ico('speaker')} Read the question aloud</button>${c}${extra || ''}`;
}
const kpRight = (it, v) => it.typed ? k12TypedOK(it, v) : +v === it.a;
const kpFocus = () => setTimeout(() => { const h = $('#main .k12-qt') || $('#main h1'); if (h) h.focus(); }, 20);

/* ---------- Find my starting point ---------- */
const KP_SUB = {math:'Math', ela:'Reading and English'};
function kpBlock(g, sub){ const L = k12Shuf(k12Skills(g, sub)), out = []; for (const sk of L) { const q = kpItem(g, sub, sk); if (q) out.push(q); if (out.length === 4) break; } return out; }
V.k12place = () => {
  const Q = KPQ && KPQ.mode === 'place' ? KPQ : null, w = k12Who(), nm = k12WhoName(w), P = k12P(w).place || {};
  if (Q && Q.done) return kpPlaceResult(Q);
  if (Q) { const n = Q.hist.length * 4 + Q.i + 1; return `<div class="k12" data-ct>${k12Back('#k12', 'K-12 Practice')}<h1 class="h3">Find my starting point: ${KP_SUB[Q.sub]}</h1><div class="band qbox k12-q">
    <p class="muted small">Question ${n} · there is no grade, and no wrong place to start</p>
    ${kpAsk(Q.items[Q.i], 'kpPlacePick', `<div class="row"><button class="btn quiet" data-act="kpPlaceSkip">I don't know this yet</button><button class="btn ghost sm" data-act="kpQuit">Stop</button></div>`)}</div></div>`; }
  const g = k12Grade(w) || '4';
  return `<div class="k12" data-ct>${k12Back('#k12', 'K-12 Practice')}<header class="pagehead"><h1 tabindex="-1">Find my starting point</h1>
    <p class="lead muted">Answer a few questions. They get harder when you know them and easier when you don't. Then we show you where to begin.</p></header>
    <section class="band">${k12WhoBar()}</section>
    <section class="band"><ol class="k12-notes"><li><b>Pick a subject</b> and the grade to begin with. If you are not sure, leave it where it is.</li><li><b>Answer 8 to 24 questions.</b> If you don't know one, press "I don't know this yet". That helps us place you well.</li><li><b>See your starting point</b> and the first skill to practice.</li></ol>
      <div class="row"><label for="kpG">Begin with</label><select id="kpG">${K12_GRADES.map(x => `<option value="${x}"${x === g ? ' selected' : ''}>${k12GName(x)}</option>`).join('')}</select></div>
      <div class="row">${Object.keys(KP_SUB).map(s => `<button class="btn st-big" data-act="kpPlaceGo" data-s="${s}">${ico('play')}<span>${KP_SUB[s]}</span></button>`).join('')}</div>
      <p class="small muted">Good for kids, teens and adults who are coming back to school. This is a McLearn practice tool. It is not a school placement test, a diagnosis or an official grade level.</p></section>
    ${Object.keys(P).length ? `<section class="band"><h2 class="h3">${nm ? esc(nm) + "'s" : 'Your'} last results</h2><ul>${Object.entries(P).map(([s, r]) => `<li><b>${KP_SUB[s]}:</b> begin at ${k12GName(r.g)} <span class="small muted">(${esc(fmtDate(r.date))})</span> <a href="#k12/${r.g}-${s}">Open the course</a></li>`).join('')}</ul></section>` : ''}</div>`;
};
A.kpPlaceGo = b => { const s = $('#kpG'), g = s ? s.value : '4', sub = b.dataset.s; KPQ = {mode:'place', sub, g, items:kpBlock(g, sub), i:0, ok:[], hist:[], miss:[]}; redraw(); kpFocus(); };
/* Three of four right passes a grade. Move up until a grade is not passed, or down until one is. */
function kpPlaceAns(ok){
  const Q = KPQ; if (!Q || Q.mode !== 'place' || Q.done) return; Q.ok.push(ok); if (!ok) Q.miss.push({g:Q.g, sid:Q.items[Q.i].sid, t:Q.items[Q.i].t});
  if (++Q.i >= Q.items.length) {
    const pass = Q.ok.filter(Boolean).length >= Math.ceil(Q.items.length * .75); Q.hist.push({g:Q.g, pass, r:Q.ok.filter(Boolean).length, n:Q.items.length});
    const i = kpGi(Q.g) + (pass ? 1 : -1), seen = Q.hist.some(h => kpGi(h.g) === i);
    if (seen || i < 0 || i >= K12_GRADES.length || Q.hist.length >= 6) return kpPlaceEnd();
    Q.g = K12_GRADES[i]; Q.items = kpBlock(Q.g, Q.sub); Q.i = 0; Q.ok = [];
  }
  redraw(); kpFocus();
}
function kpStartOf(hist){ const p = hist.filter(h => h.pass).map(h => kpGi(h.g)), f = hist.filter(h => !h.pass).map(h => kpGi(h.g));
  return K12_GRADES[f.length ? Math.min(...f) : Math.min(K12_GRADES.length - 1, Math.max(...p) + (Math.max(...p) < K12_GRADES.length - 1 ? 1 : 0))]; }
function kpPlaceEnd(){ const Q = KPQ, g = kpStartOf(Q.hist), w = k12Who(), P = k12P(w); Q.done = true; Q.start = g;
  P.place = P.place && typeof P.place === 'object' ? P.place : {}; P.place[Q.sub] = {g, date:new Date().toISOString()};
  kpLogAdd(w, {k:'place', s:Q.sub, g}); const s = k12Store(); if (!s.grade[w]) s.grade[w] = g; save(); redraw(); kpFocus(); }
function kpPlaceResult(Q){
  const g = Q.start, cid = g + '-' + Q.sub, sk = k12Skills(g, Q.sub), miss = Q.miss.filter(m => m.g === g), first = (miss.map(m => sk.find(x => x.id === m.sid)).find(x => x && !k12Mastered(cid, x.id))) || k12Next(g, Q.sub) || sk[0];
  return `<div class="k12" data-ct>${k12Back('#k12', 'K-12 Practice')}<div class="band qbox k12-res"><p class="muted">${KP_SUB[Q.sub]}</p><h1 tabindex="-1">Begin at ${k12GName(g)}</h1>
    <p>${Q.hist.some(h => h.pass) ? `You showed you know a lot from ${Q.hist.filter(h => h.pass).map(h => k12GName(h.g)).sort((a, b) => kpGi(a.replace('Grade ', '').replace('Kindergarten', 'K')) - kpGi(b.replace('Grade ', '').replace('Kindergarten', 'K'))).join(', ')}.` : 'Beginning here gives you a strong base to build on.'} Everyone starts somewhere, and you can change grades any time.</p>
    <div class="row"><a class="btn" href="#k12/${cid}/${first.id}" data-act="kpQuit">Start: ${esc(first.t)}</a><a class="btn quiet" href="#k12/${cid}" data-act="kpQuit">See every skill</a><button class="btn ghost" data-act="kpAgain">Check another subject</button></div>
    ${miss.length ? `<h2 class="h4">Good skills to work on first</h2><ul>${miss.map(m => `<li><a href="#k12/${cid}/${m.sid}" data-act="kpQuit">${esc(m.t)}</a></li>`).join('')}</ul>` : ''}
    <h2 class="h4">How we got there</h2><ul class="small">${Q.hist.map(h => `<li>${k12GName(h.g)}: ${h.r} of ${h.n} right</li>`).join('')}</ul>
    <p class="tiny muted">A short check can be off by a grade. If the work feels too easy or too hard, move up or down. Not a school placement test, a diagnosis or an official grade level.</p></div></div>`;
}
A.kpPlacePick = b => { const Q = KPQ; if (Q && Q.mode === 'place') kpPlaceAns(kpRight(Q.items[Q.i].it, b.dataset.j)); };
A.kpPlaceSkip = () => kpPlaceAns(false);
A.kpAgain = () => { KPQ = null; redraw(); };
A.kpQuit = b => { KPQ = null; const h = b && b.getAttribute && b.getAttribute('href'); if (h) location.hash = h; else redraw(); };

/* ---------- Daily warm-up (spaced review) ---------- */
function kpDue(w){
  const now = Date.now(), out = [];
  Object.entries(k12P(w).sk).forEach(([key, r]) => { const [cid, sid] = key.split(':'), c = k12Parse(cid), sk = c && k12Skills(c.g, c.sub).find(x => x.id === sid); if (!sk || sk.spell || !r.date) return;
    const gap = KP_SPACE[Math.min(r.rv || 0, KP_SPACE.length - 1)], days = kpDays(r.rd || r.date, now); out.push({key, c, sk, r, late:days - gap}); });
  return out.sort((a, b) => b.late - a.late || a.r.best - b.r.best);
}
V.k12warm = () => {
  const w = k12Who(), Q = KPQ && KPQ.mode === 'warm' ? KPQ : null, L = kpDue(w), due = L.filter(x => x.late >= 0);
  if (Q && !Q.done) { const q = Q.items[Q.i], it = q.it, a = Q.pick[Q.i]; const body = a == null ? kpAsk(q, 'kpWarmPick') : `<div class="fb ${Q.ok[Q.i] ? 'good' : 'bad'}" role="status"><b>${Q.ok[Q.i] ? 'You remembered!' : 'Not quite.'}</b> ${Q.ok[Q.i] ? '' : `The answer is <b>${k12Html(it.typed ? k12Minus(it.ans) : it.ch[it.a])}</b>. `}${it.why ? k12Html(it.why) : ''}</div><div class="row"><button class="btn" id="kpNext" data-act="kpWarmNext">${Q.i + 1 === Q.items.length ? 'Finish' : 'Next question'}</button>${Q.ok[Q.i] ? '' : `<a class="btn quiet" href="#k12/${q.g}-${q.sub}/${q.sid}" data-act="kpQuit">Learn it again</a>`}</div>`;
    return `<div class="k12" data-ct>${k12Back('#k12', 'K-12 Practice')}<h1 class="h3">Daily warm-up</h1><div class="band qbox k12-q"><p class="muted small">${esc(q.t)} · ${Q.i + 1} of ${Q.items.length}</p>${a == null ? '' : `<h2 class="k12-qt" tabindex="-1">${k12Html(it.q)}</h2>`}${body}</div></div>`; }
  if (Q) { const r = Q.ok.filter(Boolean).length; return `<div class="k12" data-ct>${k12Back('#k12', 'K-12 Practice')}<div class="band qbox k12-res"><h1 tabindex="-1">Warm-up done: ${r} of ${Q.items.length}</h1><p>Skills you remembered will come back later. Skills you missed will come back tomorrow.</p>
    ${Q.ok.some(x => !x) ? `<h2 class="h4">Practice these again</h2><ul>${Q.items.filter((_, i) => !Q.ok[i]).map(q => `<li><a href="#k12/${q.g}-${q.sub}/${q.sid}" data-act="kpQuit">${esc(q.t)}</a></li>`).join('')}</ul>` : ''}<div class="row"><a class="btn" href="#k12" data-act="kpQuit">Back to K-12 Practice</a></div></div></div>`; }
  const next = L.length && !due.length ? -L[0].late : 0;
  return `<div class="k12" data-ct>${k12Back('#k12', 'K-12 Practice')}<header class="pagehead"><h1 tabindex="-1">Daily warm-up</h1><p class="lead muted">Up to 8 quick questions from skills you practiced before. Coming back to a skill after a few days helps it stay with you.</p></header>
    <section class="band">${k12WhoBar()}</section><section class="band">${due.length ? `<p><b>${due.length}</b> skill${due.length === 1 ? ' is' : 's are'} ready to review.</p><button class="btn st-big" data-act="kpWarmGo">${ico('play')}<span>Start the warm-up</span></button>` : L.length ? `<p><b>You are all caught up.</b> Your next review is ready in ${next} day${next === 1 ? '' : 's'}.</p><a class="btn" href="#k12">Practice something new</a>` : `<p>Finish one practice set first. Its skill will come back here the next day.</p><a class="btn" href="#k12">Choose a skill</a>`}</section></div>`;
};
A.kpWarmGo = () => { const items = kpDue(k12Who()).filter(x => x.late >= 0).slice(0, 8).map(x => { const q = kpItem(x.c.g, x.c.sub, x.sk); return q && Object.assign(q, {key:x.key}); }).filter(Boolean); if (!items.length) { toast('Nothing is ready to review right now.'); return; } KPQ = {mode:'warm', items, i:0, ok:[], pick:[]}; redraw(); kpFocus(); };
function kpWarmAns(v){ const Q = KPQ; if (!Q || Q.mode !== 'warm' || Q.pick[Q.i] != null) return; const q = Q.items[Q.i], ok = kpRight(q.it, v), r = k12P().sk[q.key]; Q.pick[Q.i] = v; Q.ok[Q.i] = ok;
  if (r) { r.rv = ok ? Math.min((r.rv || 0) + 1, KP_SPACE.length - 1) : 0; r.rd = new Date().toISOString(); } save(); redraw(); setTimeout(() => { const n = $('#kpNext'); if (n) n.focus(); }, 20); }
A.kpWarmPick = b => kpWarmAns(b.dataset.j);
A.kpWarmNext = () => { const Q = KPQ; if (!Q) return; if (++Q.i >= Q.items.length) { Q.done = true; kpLogAdd(k12Who(), {k:'warm', sc:Q.ok.filter(Boolean).length, n:Q.items.length}); save(); } redraw(); kpFocus(); };
document.addEventListener('submit', e => { const f = e.target; if (!f.dataset || !f.dataset.kpform) return; e.preventDefault(); const v = String(new FormData(f).get('v') || '').trim(), Q = KPQ; if (!v) { toast('Type an answer first.'); return; }
  if (Q && Q.mode === 'place') kpPlaceAns(kpRight(Q.items[Q.i].it, v)); else kpWarmAns(v); });

/* ---------- Weekly report ---------- */
function kpLogAdd(w, x){ const P = k12P(w); P.log = Array.isArray(P.log) ? P.log : []; P.log.push(Object.assign({d:new Date().toISOString()}, x)); if (P.log.length > 300) P.log = P.log.slice(-300); }
/* Called by k12Finish() after every practice set. */
function kpSet(T){ const miss = T.items.map((it, i) => T.ok[i] ? null : k12Plain(it.spell ? 'Spell: ' + it.spell.w : it.hear ? 'Sight word: ' + it.hear : it.q).slice(0, 120)).filter(Boolean).slice(0, 4);
  kpLogAdd(k12Who(), {k:'set', c:T.cid, s:T.sid, sc:T.result.sc, n:T.result.n, m:T.result.newMaster ? 1 : 0, miss}); }
let KPW = 0; // weeks back
const kpWeek = back => { const d = new Date(kpDay()); d.setDate(d.getDate() - d.getDay() - 7 * back); const e = new Date(d); e.setDate(e.getDate() + 6); return [d, e]; };
function kpWeekData(w, back){
  const [a, b] = kpWeek(back), lo = a.getTime(), hi = new Date(b).setHours(23, 59, 59, 999), L = (k12P(w).log || []).filter(x => { const t = Date.parse(x.d); return t >= lo && t <= hi; }), sets = L.filter(x => x.k === 'set'), by = {};
  sets.forEach(x => { const c = k12Parse(x.c), sk = c && k12Skills(c.g, c.sub).find(y => y.id === x.s); if (!sk) return; const o = by[x.c + ':' + x.s] = by[x.c + ':' + x.s] || {c, sk, tries:0, best:0, last:0, m:0, miss:[]}; const p = Math.round(100 * x.sc / x.n); o.tries++; o.best = Math.max(o.best, p); o.last = p; o.m = o.m || x.m; o.miss = p < 80 ? x.miss || [] : []; });
  const warm = L.filter(x => x.k === 'warm'), right = sets.concat(warm).reduce((t, x) => t + x.sc, 0), all = sets.concat(warm).reduce((t, x) => t + x.n, 0);
  return {L, sets, skills:Object.values(by), warm, right, all, days:new Set(L.map(x => kpDay(x.d))).size, place:Object.values(Object.fromEntries(L.filter(x => x.k === 'place').map(x => [x.s, x])))};
}
function kpNextFor(w, D){ const o = [], need = D.skills.filter(x => x.last < 80); need.slice(0, 2).forEach(x => o.push({t:`Practice again: ${x.sk.t}`, h:`#k12/${x.c.cid}/${x.sk.id}`}));
  const g = k12Grade(w); if (g) k12Subs(g).slice(0, 2).forEach(s => { const n = k12Next(g, s, w); if (n && o.length < 4 && !need.some(x => x.sk.id === n.id)) o.push({t:`${k12SubName(g, s)}: ${n.t}`, h:`#k12/${g}-${s}/${n.id}`}); }); return o; }
const kpD = d => d.toLocaleDateString('en-US', {month:'long', day:'numeric'});
function kpLearner(w, name){
  const D = kpWeekData(w, KPW), good = D.skills.filter(x => x.best >= 80), need = D.skills.filter(x => x.last < 80), nx = kpNextFor(w, D), act = D.skills.map(x => x.sk.act).find(Boolean), due = kpDue(w).filter(x => x.late >= 0).length;
  return `<article class="band kp-learner"><h2>${esc(name)}</h2>${!D.L.length ? '<p>No practice was recorded this week.</p>' : `
    <div class="kp-nums"><div><b>${D.days}</b><span>day${D.days === 1 ? '' : 's'} practiced</span></div><div><b>${D.sets.length}</b><span>practice set${D.sets.length === 1 ? '' : 's'}</span></div><div><b>${D.right} of ${D.all}</b><span>answers right</span></div><div><b>${D.skills.filter(x => x.m).length}</b><span>new skills mastered</span></div></div>
    ${good.length ? `<h3>Going well</h3><ul>${good.map(x => `<li>${esc(x.sk.t)} <span class="small muted">(${esc(k12CName(x.c.g, x.c.sub))}, best ${x.best}%)</span></li>`).join('')}</ul>` : ''}
    ${need.length ? `<h3>Needs more practice</h3><ul>${need.map(x => `<li><a href="#k12/${x.c.cid}/${x.sk.id}">${esc(x.sk.t)}</a> <span class="small muted">(last score ${x.last}%)</span>${x.miss.length ? `<details class="small"><summary>Questions to look at together</summary><ul>${x.miss.map(m => `<li>${esc(m)}</li>`).join('')}</ul></details>` : ''}</li>`).join('')}</ul>` : ''}
    ${D.place.map(x => `<p><b>Starting point check:</b> ${KP_SUB[x.s]}, begin at ${k12GName(x.g)}.</p>`).join('')}`}
    ${nx.length || due ? `<h3>What to do next</h3><ul>${due && !KPW ? `<li><a href="#k12warm">Daily warm-up</a>: ${due} skill${due === 1 ? '' : 's'} ready to review</li>` : ''}${nx.map(x => `<li><a href="${x.h}">${esc(x.t)}</a></li>`).join('')}</ul>` : ''}
    ${act ? `<h3>Try this at home</h3><p>${k12Html(act)}</p><p class="tiny muted">Do hands-on activities with an adult nearby.</p>` : ''}
    <p class="kp-note">Notes: <span></span></p></article>`;
}
V.k12report = () => {
  const [a, b] = kpWeek(KPW), who = [['me', k12WhoName('me') || 'Me']].concat(k12Kids().map(k => [k.id, k.name])), L = who.filter(([w]) => w === k12Who() || (k12P(w).log || []).length);
  return `<div class="k12 kp-report" data-ct><div class="noprint">${k12Back('#k12', 'K-12 Practice')}</div><header class="pagehead"><p class="small muted">McLearn Media · Learning Headquarters</p><h1 tabindex="-1">Weekly learning report</h1><p class="lead muted">${kpD(a)} to ${kpD(b)}, ${b.getFullYear()}</p></header>
    <div class="row noprint"><button class="btn quiet sm" data-act="kpWk" data-d="1">← Week before</button><button class="btn quiet sm" data-act="kpWk" data-d="-1" ${KPW ? '' : 'disabled'}>Week after →</button><button class="btn sm" data-act="print">Print or save as PDF</button><button class="btn quiet sm" data-act="kpCopy">Copy as a message</button></div>
    ${L.map(([w, n]) => kpLearner(w, n)).join('')}
    <p class="tiny muted">Covers K-12 Practice on this device since this report was added. It is a record of practice, not a report card, school credit or an official record.</p></div>`;
};
A.kpWk = b => { KPW = Math.max(0, KPW + +b.dataset.d); redraw(); };
A.kpCopy = () => { const [a, b] = kpWeek(KPW), t = [`Learning report, ${kpD(a)} to ${kpD(b)}`].concat([['me', k12WhoName('me') || 'Me']].concat(k12Kids().map(k => [k.id, k.name])).filter(([w]) => kpWeekData(w, KPW).L.length).map(([w, n]) => { const D = kpWeekData(w, KPW), need = D.skills.filter(x => x.last < 80).map(x => x.sk.t), good = D.skills.filter(x => x.best >= 80).map(x => x.sk.t), nx = kpNextFor(w, D)[0];
    return `${n}: practiced ${D.days} day${D.days === 1 ? '' : 's'}, ${D.right} of ${D.all} answers right.${good.length ? ' Going well: ' + good.join(', ') + '.' : ''}${need.length ? ' Needs more practice: ' + need.join(', ') + '.' : ''}${nx ? ' Next: ' + nx.t + '.' : ''}`; })).join('\n\n');
  (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(() => toast('Copied. Paste it into a text or email.'), () => toast('Copying is not available here. Use Print instead.')); };

/* ---------- On the K-12 home page ---------- */
function kpHub(){ const due = kpDue(k12Who()).filter(x => x.late >= 0).length;
  return `<section class="band kp-hub" aria-label="Quick starts"><a class="cap" href="#k12place"><b>Find my starting point</b><span>Not sure which grade? Take a short check.</span></a><a class="cap" href="#k12warm"><b>Daily warm-up</b><span>${due ? `${due} skill${due === 1 ? '' : 's'} ready to review` : 'Keep what you learned'}</span></a><a class="cap" href="#k12report"><b>Weekly report</b><span>For parents and teachers</span></a></section>`; }

/* ---------- On each skill page: movie, real video clip, official sources ---------- */
let KP_MOV = null; // {"K-math/mk_count": "Kindergarten_Math_01_Count_objects_to_20", ...}; the file is added when the site is published
function kpMovies(){ if (KP_MOV) return; KP_MOV = {}; fetch('movies/index.json').then(r => r.ok && /json/.test(r.headers.get('content-type') || '') ? r.json() : {}).then(j => { KP_MOV = j.lessons || {}; const el = document.getElementById('kpmovie'); if (el) el.innerHTML = kpMovieHTML(el.dataset.k); }).catch(() => {}); }
function kpMovieHTML(key){ const f = KP_MOV && KP_MOV[key]; if (!f || !/^[\w.-]+$/.test(f)) return '';
  return `<section class="band noprint"><h2 class="h3">Movie version</h2><p class="small muted">The same lesson as one movie, with captions. Save it to watch with no internet.</p><video class="kp-video" controls playsinline preload="none" poster="movies/${f}.jpg"><source src="movies/${f}.mp4" type="video/mp4"><track kind="captions" srclang="en" label="English" src="movies/${f}.vtt" default></video><div class="row"><a class="btn sm quiet" href="movies/${f}.mp4" download>Save the movie</a></div></section>`; }
function kpSkill(c, sk){
  kpMovies(); const key = c.cid + '/' + sk.id, clip = (typeof PX_CLIPS === 'object' && PX_CLIPS.skills[sk.id]) || null, T = (typeof KP_TRUSTED === 'object' && KP_TRUSTED[sk.id]) || [];
  return `${clip ? `<section class="band noprint"><h2 class="h3">See it for real</h2><video class="kp-video" data-clip controls muted loop playsinline preload="none" poster="clips/${clip[0]}.jpg" src="clips/${clip[0]}.mp4" aria-label="${esc(clip[1])}"></video><p class="small muted">${esc(clip[1])}. No sound. <a href="clips/CREDITS.txt">Video credits</a></p></section>` : ''}
    <div id="kpmovie" data-k="${esc(key)}">${kpMovieHTML(key)}</div>
    ${T.length ? `<section class="band noprint"><h2 class="h3">Go to the source</h2><p class="small muted">Official pages about this topic. They open outside McLearn, so children should go with a grown-up.</p><ul>${T.map(x => `<li><a href="${esc(x[2])}" target="_blank" rel="noopener noreferrer">${esc(x[0])}</a> <span class="small muted">(${esc(x[1])})</span></li>`).join('')}</ul></section>` : ''}`;
}
