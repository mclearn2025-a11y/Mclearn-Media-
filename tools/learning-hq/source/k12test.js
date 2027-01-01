/* ===================== K-12 tests for every grade (k12test.js) =====================
   Built on the Pre-K to 12 Practice engine (k12.js). Data: K12T in k12tests-data.js (k12tests.py), one hands-on activity and,
   where the practice set is fixed, 5 questions that are not in practice.
   #k12t/<grade>                 tests for a grade: class tests, subject tests, quarter tests, final
   #k12t/<grade>-<sub>/<skill>   Test your knowledge: activity, then 5 questions
   #k12t/<grade>/<id>            id = math | ela | sci | soc | q1..q4 | final | grownups | print-<id>
   80 Passed, 90 Mastered, 100 Excellence. Unlimited tries, best score kept. Each class opens after the one before it is
   passed; a parent or instructor can open one early and it is kept in the history (gate.js).
   Saved per learner in S.k12.p[who].ct (classes) and .gt (tests). An unfinished test is kept on this device only.
   Grade 5 also has its own fuller page, grade5.html, so its tests page sends learners there. */
const KT_PASS = 80, KT_MASTER = 90, KT_DRAFT = 'mclearn_k12test_v1';
let KT = null, KT_OPEN = false;
const ktP = w => { const p = k12P(w); p.ct = p.ct || {}; p.gt = p.gt || {}; return p; };
/* A class passed on a grade's own page (grade-3.html and so on) counts here for the first learner. Read only. */
let KT_PG = {at:0, m:{}};
const ktPage = (cid, sid) => { const n = Date.now(), g = cid.split('-')[0].toLowerCase(); if (n - KT_PG.at > 1500) KT_PG = {at:n, m:{}}; if (!(g in KT_PG.m)) { let c = null; if (g !== '5') try { c = ((JSON.parse(localStorage.getItem('mclearn_grade' + g + '_v1') || 'null') || {}).k || {})['Learner 1'].c; } catch (e) {} KT_PG.m[g] = c || null; } const r = KT_PG.m[g] && KT_PG.m[g][cid + '/' + sid]; return r && r.b >= 80 ? {best:Math.min(100, r.b), n:r.n || 1, page:1} : null; };
const ktRec = (cid, sid, w) => { const r = ktP(w).ct[cid + ':' + sid] || null; if ((r && r.best >= 80) || (w || k12Who()) !== 'me') return r; return ktPage(cid, sid) || r; }, ktOK = r => !!r && r.best >= KT_PASS, ktActDone = K => !!K && (!K.act || (!!K.as && K.as.got.length === (K.act.k === 's' ? K.as.I.length : K.act.g.length)));
const ktBadge = r => !r || !r.n ? '' : r.best >= KT_PASS ? MLGate.badge(r.best) : `Not yet: ${r.best}%`;
const ktAll = g => k12Subs(g).flatMap(sub => k12Skills(g, sub).map((sk, i, a) => ({sk, sub, cid:`${g}-${sub}`, q:1 + Math.floor(i * 4 / a.length)})));
const ktTests = g => [...k12Subs(g).map(sub => ({id:sub, t:`${k12CName(g, sub)} test`, per:2, list:ktAll(g).filter(x => x.sub === sub)})),
  ...[1, 2, 3, 4].map(n => ({id:'q' + n, t:`Quarter ${n} test`, per:2, list:ktAll(g).filter(x => x.q === n)})), {id:'final', t:`Grade ${g === 'K' ? 'K' : g} final`, per:1, list:ktAll(g)}];
/* Questions for one skill, n of them, ones not in "seen" first. New test questions lead on a first class test. */
const ktKey = it => k12Plain((it.passage ? it.passage.title + '|' : '') + it.q + '|' + (it.typed ? it.ans : it.ch[it.a]) + (it.hear || '') + (it.pic ? it.pic.length : ''));
function ktItems(sk, n, seen, newFirst){
  const D = K12T[sk.id], own = D && D.q.length ? D.q.map(q => k12Prep(kQ(q[0], q[1], q[2], q[3]), D.r ? {passage:{title:D.r[0], text:D.r[1]}} : {})) : [];
  let rest = k12Set(sk); if (!own.length && !sk.read && rest.length < n * 2) rest = rest.concat(k12Set(sk));
  if (sk.read) { const f = rest.filter(it => it.passage === rest[0].passage); if (f.length >= n || n <= 2) rest = f; }
  const pool = newFirst ? [...k12Shuf(own), ...k12Shuf(rest)] : k12Shuf([...own, ...rest]), have = new Set(), uniq = pool.filter(it => { const k = ktKey(it); if (have.has(k)) return false; have.add(k); return true; });
  const s = new Set(seen || []), out = [...uniq.filter(it => !s.has(ktKey(it))), ...uniq.filter(it => s.has(ktKey(it)))].slice(0, n);
  return sk.read ? out.sort((a, b) => (a.passage ? a.passage.title : '') < (b.passage ? b.passage.title : '') ? -1 : 1) : out;
}
/* An activity made from the skill's own number problems, for skills with no written one. */
function ktActivity(sk){
  const D = K12T[sk.id]; if (D && D.a) return {k:D.a[0], p:D.a[1], g:D.a[2]};
  if (sk.spell) { const w = [...new Set(sk.spell.map(x => x.w))].slice(0, 5).sort(); return {k:'o', p:'These are your spelling words. Put them in ABC order.', g:w}; }
  const g = [], V = new Set(), Q = new Set();
  for (let t = 0; t < 12 && g.length < 4; t++) k12Set(sk).forEach(it => { if (g.length >= 4 || it.pic || it.hear || it.spell || it.passage) return;
    const q = k12Plain(it.q), a = it.typed ? k12Minus(it.ans) : k12Plain(it.ch[it.a]), v = k12Val(a), k = isNaN(v) ? k12Norm(a) : v;
    if (isNaN(v) || q.length > 90 || !/\d/.test(q) || V.has(k) || Q.has(q)) return; V.add(k); Q.add(q); g.push([q, a]); });
  return g.length === 4 ? {k:'m', p:'Match each problem to its answer.', g} : null;
}

/* ---------- Pages ---------- */
PV.k12t = arg => {
  const [a, b] = String(arg).split('/'), c = k12Parse(a);
  if (c) { const sk = k12Skills(c.g, c.sub).find(x => x.id === b); if (!sk) return V.notFound('k12t/' + arg); const pr = ktPre(c.cid, sk.id); return pr ? ktLocked(c.cid, sk, pr) : ktClass(c, sk); } gtOld();
  if (!K12_GRADES.includes(a)) return V.notFound('k12t/' + arg);
  if (b === 'grownups') return ktGrown(a);
  const pr = String(b || '').startsWith('print-'), T = b && ktTests(a).find(t => t.id === (pr ? b.slice(6) : b));
  if (b && !T) return V.notFound('k12t/' + arg);
  return pr ? ktPrint(a, T) : T ? ktTest(a, T) : ktHome(a);
};
const ktWrap = h => `<div class="k12 kt" data-ct>${h}</div>`;
const ktRow = (href, t, st) => `<li><a href="${href}">${esc(t)}</a><span class="small muted">${esc(st)}</span></li>`;
function ktHome(g){
  const P = ktP(), A2 = ktAll(g), n = A2.filter(x => ktMet(x.cid, x.sk.id)).length, nm = k12WhoName(k12Who()), T = ktTests(g), st = t => { const r = P.gt[g + ':' + t.id]; return ktDraft(g + '/' + t.id) ? 'Started' : r ? `${r.best}% best${r.best >= KT_PASS ? ' ✓' : ''}` : 'Not taken'; };
  return ktWrap(`${k12Back('#k12', 'Pre-K to 12 Practice')}<header class="pagehead"><h1 tabindex="-1">Tests for ${esc(g === 'K' ? 'Kindergarten' : 'Grade ' + g)}</h1><p class="lead muted">${nm ? `For <b>${esc(nm)}</b>. ` : ''}Pick a class. Do the activity, then answer 5 questions. ${KT_PASS}% passes and opens the next class. Try as many times as you like. <a href="#overrides">How passing works</a></p></header>
  ${typeof grBand === 'function' ? grBand(g) : ''}
  <section class="band"><p><b>${n} of ${A2.length}</b> classes passed</p>${meter(Math.round(100 * n / A2.length))}</section>
  ${k12Subs(g).map(sub => `<section class="band"><h2 class="h3">${esc(k12CName(g, sub))}</h2><ul class="kt-list">${A2.filter(x => x.sub === sub).map(x => ktRow(`#k12t/${x.cid}/${x.sk.id}`, x.sk.t, ktBadge(ktRec(x.cid, x.sk.id)) || (ktWas(x.cid, x.sk.id) ? '✓ Finished earlier' : ktPre(x.cid, x.sk.id) ? 'Locked' : ktOpenBy(x.cid, x.sk.id) ? 'Opened by a grown-up' : 'Not taken'))).join('')}</ul><a class="btn sm" href="#k12t/${g}/${sub}">Take the whole subject test</a> <span class="small muted">${st(T.find(t => t.id === sub))}</span></section>`).join('')}
  <section class="band"><h2 class="h3">Bigger tests</h2><ul class="kt-list">${T.filter(t => /^q|final/.test(t.id)).map(t => ktRow(`#k12t/${g}/${t.id}`, t.t, st(t))).join('')}</ul></section>
  <p><a class="btn quiet" href="#k12t/${g}/grownups">For grown-ups: print tests, open classes</a></p><p class="tiny muted">For practice only. Not a state test, a school grade or school credit.</p>`);
}
function ktClass(c, sk){
  const key = c.cid + '/' + sk.id, list = k12Skills(c.g, c.sub), nx = list[list.indexOf(sk) + 1], r = ktRec(c.cid, sk.id);
  const top = `${k12Back('#k12t/' + c.g, 'All tests')}<header class="pagehead"><h1 tabindex="-1">Test your knowledge</h1><p class="lead muted">${esc(sk.t)} · ${esc(k12CName(c.g, c.sub))}${ktBadge(r) ? ` · <b>${esc(ktBadge(r))}</b>` : ''}</p></header>`;
  if (!KT || KT.key !== key || KT.who !== k12Who()) KT = {key, who:k12Who(), cls:true, g:c.g, cid:c.cid, sid:sk.id, act:ktActivity(sk), mode:'start'};
  if (KT.mode === 'ask') return ktWrap(top + ktAsk());
  if (KT.mode === 'done') { const p = KT.p, ok = p >= KT_PASS;
    return ktWrap(top + `<div class="band qbox kt-end"><h2 tabindex="-1">${KT.score} of ${KT.items.length} right</h2>${KT.cert ? `<p><b>You finished the whole course!</b> <a class="btn sm" href="#k12/${c.cid}/cert">Get your certificate of completion</a></p>` : ''}<p>${p === 100 ? '<b>★★ Excellence!</b> You got every one.' : ok ? '<b>✓ You passed!</b> Read about the one you missed.' : '<b>Review and retry.</b> That is okay. Go over the lesson, read why below, then try new questions.'}</p>
      <div class="row">${ok ? nx ? `<a class="btn" href="#k12/${c.cid}/${nx.id}">Next class: ${esc(nx.t)}</a>` : `<a class="btn" href="#k12t/${c.g}/${c.sub}">Take the whole subject test</a>` : `<a class="btn" href="#k12/${key}">Go over the lesson</a>`}<button class="btn quiet" data-act="ktGo">Try again</button></div>${ktReview()}</div>`); }
  const a = KT.act;
  return ktWrap(top + `${a ? `<section class="band kt-act" id="ktact">${ktActHTML()}</section>` : ''}<section class="band"><h2 class="h3">5 questions</h2><p>4 right passes this class. All 5 right earns ★★ Excellence. No hints this time.</p>${ktActDone(KT) ? '' : '<p id="ktneed"><b>Finish the hands-on part first.</b></p>'}<div class="row"><button class="btn st-big" data-act="ktGo" id="ktgo" ${ktActDone(KT) ? '' : 'disabled aria-describedby="ktneed"'}>${ico('play')}<span>${r && r.n ? 'Take it again' : 'Start'}</span></button><a class="btn quiet" href="#k12/${key}">Learn it first</a></div></section>`);
}
function ktTest(g, T){
  const key = g + '/' + T.id, r = ktP().gt[g + ':' + T.id], top = `${k12Back('#k12t/' + g, 'All tests')}<header class="pagehead"><h1 tabindex="-1">${esc(T.t)}</h1></header>`;
  const need = ktTestPre(g, T); if (need.length) return ktWrap(top + `<section class="band gt-lock"><h2>Pass the classes first</h2><p>This test covers ${T.list.length} classes. ${need.length} still to pass.</p><a class="btn" href="#k12/${need[0].cid}/${need[0].sk.id}">Next: ${esc(need[0].sk.t)}</a>${MLGate.form(`k12~${g}:${T.id}`)}</section>`);
  if (!KT || KT.key !== key || KT.who !== k12Who()) { KT = ktDraft(key) || {key, g, tid:T.id, mode:'start'}; KT.who = k12Who(); }
  if (KT.mode === 'ask') return ktWrap(top + ktAsk());
  if (KT.mode === 'done') { const miss = T.list.filter(x => KT.by[x.sk.id] && KT.by[x.sk.id][0] < KT.by[x.sk.id][1]);
    return ktWrap(top + `<div class="band qbox kt-end"><h2 tabindex="-1">${KT.p}%</h2><p>${KT.score} of ${KT.items.length} right. <b>${esc(MLGate.badge(KT.p))}.</b> ${miss.length ? 'Study these next:' : 'Every class looks strong.'}</p>${miss.length ? `<ul class="kt-list">${miss.map(x => ktRow(`#k12/${x.cid}/${x.sk.id}`, x.sk.t, `${KT.by[x.sk.id][0]} of ${KT.by[x.sk.id][1]}`)).join('')}</ul>` : ''}<div class="row"><button class="btn" data-act="ktGo">Take it again</button><a class="btn quiet" href="#k12t/${g}">All tests</a><button class="btn quiet" data-act="print">Print results</button></div>${ktReview()}</div>`); }
  return ktWrap(top + `<section class="band"><p><b>${T.list.length * T.per} questions</b> from ${T.list.length} classes. No hints. You can go back and change an answer until you turn it in. If you stop, your work is saved on this device.</p>${r ? `<p>Best so far: <b>${r.best}%</b> in ${r.n} ${r.n === 1 ? 'try' : 'tries'}.</p>` : ''}<p class="small muted">Some questions may look like ones you have practiced.</p><button class="btn st-big" data-act="ktGo">${ico('play')}<span>Start the test</span></button></section>`);
}

/* ---------- One question at a time; answers can change until the test is turned in ---------- */
function ktAsk(){
  const n = KT.items.length, k = KT.i, it = KT.items[k], v = KT.picks[k], left = KT.picks.filter(x => x != null && x !== '').length;
  const say = it.hear || it.spell ? '' : k12Speak((it.say || it.q) + (it.typed ? '' : '. ' + it.ch.map((x, j) => 'ABCD'[j] + ': ' + k12Plain(x)).join('. ')));
  return `<div class="band qbox k12-q kt-q"><div class="row" style="justify-content:space-between"><span class="muted small">Question ${k + 1} of ${n}</span><span class="muted small">${left} answered</span></div>${meter(Math.round(100 * left / n))}
    ${it.passage ? `<details class="passage k12-passage" open><summary><b>${esc(it.passage.title)}</b> <span class="small muted">(passage)</span></summary><div class="k12-ptext">${it.passage.text.split('\n').map(p => `<p>${k12Html(p)}</p>`).join('')}</div>${/^[K1-3]$/.test(KT.g) ? `<button class="btn sm quiet" data-act="k12Read" data-t="${esc(k12Speak(it.passage.title + '. ' + it.passage.text))}">${ico('speaker')} Read the passage aloud</button>` : ''}</details>` : ''}
    ${it.pic ? `<div class="k12-pic">${it.pic}</div>` : ''}
    ${it.spell ? `<div class="k12-hear"><button class="btn" data-act="k12Read" data-t="${esc(it.spell.w + '. ' + it.spell.sen + ' ' + it.spell.w + '.')}">${ico('speaker')} Hear the word</button></div><p class="k12-sen big">${esc(k12Blank(it.spell.sen, it.spell.w))}</p>` : ''}
    ${it.hear ? `<div class="k12-hear"><button class="btn" data-act="k12Read" data-t="${esc(it.hear)}">${ico('speaker')} Hear the word</button>${KT.show === k ? ` <span class="k12-shown">The word is <b>${esc(it.hear)}</b></span>` : ` <button class="btn sm quiet" data-act="ktShow">I can't hear it: show the word</button>`}</div>` : ''}
    <h2 class="k12-qt" tabindex="-1">${k12Html(it.q)}</h2>${say ? `<button class="btn sm quiet k12-say" data-act="k12Read" data-t="${esc(say)}">${ico('speaker')} Read the question aloud</button>` : ''}
    ${it.typed ? `<form class="row k12-type" data-ktform="1"><label for="ktIn">Your answer</label><input id="ktIn" name="v" inputmode="${/[a-z]/i.test(it.ans) ? 'text' : 'decimal'}" autocomplete="off" spellcheck="false" maxlength="40" value="${esc(v || '')}"></form><p class="tiny muted">${it.spell || /[a-z]/i.test(it.ans) ? 'Type the word.' : 'Type a number. Use - for negative numbers and / for fractions, like 3/4.'}</p>`
      : `<div class="opts k12-opts" role="group" aria-label="Answer choices">${it.ch.map((x, j) => `<button class="opt${v === j ? ' picked' : ''}" data-act="ktPick" data-j="${j}" aria-pressed="${v === j}"><span class="k">${'ABCD'[j]}</span><span>${k12Html(x)}</span></button>`).join('')}</div>`}
    <p class="small kt-warn" role="alert">${esc(KT.warn || '')}</p>
    <div class="row k12-nav"><button type="button" class="btn quiet" data-act="ktMove" data-d="-1" ${k === 0 ? 'disabled' : ''}>Back</button>${k + 1 < n ? `<button type="button" class="btn" data-act="ktMove" data-d="1" id="ktnext">Next</button>` : `<button type="button" class="btn" data-act="ktIn" id="ktnext">Turn it in</button>`}</div></div>`;
}
const ktRight = (it, v) => v != null && v !== '' && (it.typed ? k12TypedOK(it, v) : v === it.a);
const ktShowQ = it => (it.hear ? 'The word you heard: ' + it.hear : it.spell ? 'Spell: ' + it.spell.w : k12Html(it.q));
function ktReview(){
  return `<h3 class="h4" style="margin-top:18px">Go over every question</h3>${KT.items.map((it, k) => { const ok = ktRight(it, KT.picks[k]), v = KT.picks[k];
    return `<details class="kt-rev" ${ok ? '' : 'open'}><summary><span aria-hidden="true">${ok ? '✓' : '✗'}</span> <span class="sr">${ok ? 'Right' : 'Missed'}:</span> ${k + 1}. ${ktShowQ(it)}</summary>${it.pic ? `<div class="k12-pic">${it.pic}</div>` : ''}${ok ? '' : `<p>You said: ${v == null || v === '' ? 'no answer' : k12Html(it.typed ? esc(v) : it.ch[v])}</p>`}<p><b>Answer: ${it.typed ? esc(k12Minus(it.ans)) : k12Html(it.ch[it.a])}</b></p>${it.why ? `<p>${k12Html(it.why)}</p>` : ''}</details>`; }).join('')}`;
}
function ktDraft(key, val){
  try { const d = JSON.parse(localStorage.getItem(KT_DRAFT) || '{}'), id = k12Who() + '|' + key; if (val === undefined) return d[id] && Array.isArray(d[id].items) ? d[id] : null;
    if (val) { const ks = Object.keys(d); if (ks.length > 5 && !d[id]) delete d[ks[0]]; d[id] = val; } else delete d[id]; localStorage.setItem(KT_DRAFT, JSON.stringify(d)); } catch (e) {} return null;
}
const ktKeep = () => { if (KT && !KT.cls && KT.mode === 'ask') ktDraft(KT.key, KT); };
const ktDraw = sel => { redraw(); setTimeout(() => { const e = document.querySelector(sel || '.kt-q h2'); if (e) e.focus({preventScroll:false}); }, 20); };
function ktFinish(){
  const P = ktP(), it = KT.items, ok = it.map((x, k) => ktRight(x, KT.picks[k])); KT.score = ok.filter(Boolean).length; KT.p = MLGate.pct(KT.score, it.length); KT.mode = 'done'; KT.warn = '';
  if (KT.cls) { const k = KT.cid + ':' + KT.sid, r = P.ct[k] || {best:0, n:0}, was = ktOK(r); P.ct[k] = {...r, best:Math.max(r.best, KT.p), n:r.n + 1, last:KT.p, date:new Date().toISOString(), seen:it.map(ktKey).concat(r.seen || []).slice(0, 10)};
    if (!was && KT.p >= KT_PASS) { log(`Passed the class test: ${k12Skills(...KT.cid.split('-')).find(x => x.id === KT.sid).t} (${KT.p}%)`); const c = k12Parse(KT.cid);
      if (!P.done[KT.cid] && k12Skills(c.g, c.sub).every(x => ktMet(KT.cid, x.id))) { P.done[KT.cid] = new Date().toISOString(); KT.cert = true; log(`Earned a McLearn Media certificate of completion: ${k12CName(c.g, c.sub)}`); } } }
  else { KT.by = {}; it.forEach((x, k) => { const b = KT.by[x.sid] = KT.by[x.sid] || [0, 0]; b[1]++; if (ok[k]) b[0]++; }); const k = KT.g + ':' + KT.tid, r = P.gt[k] || {best:0, n:0}; P.gt[k] = {best:Math.max(r.best, KT.p), n:r.n + 1, last:KT.p, date:new Date().toISOString()};
    log(`Finished the ${ktTests(KT.g).find(t => t.id === KT.tid).t}: ${KT.p}%`); ktDraft(KT.key, null); }
  save(); ktDraw('.kt-end h2');
}
Object.assign(A, {
  ktGo(){ const old = KT; if (!old || old.who !== k12Who() || (old.cls && !ktActDone(old))) return; if (!old.cls && ktTestPre(old.g, ktTests(old.g).find(t => t.id === old.tid)).length) return; if (typeof k12vStop === 'function') k12vStop(); let items;
    if (old.cls) { const c = k12Parse(old.cid), sk = k12Skills(c.g, c.sub).find(x => x.id === old.sid), r = ktRec(old.cid, old.sid); items = ktItems(sk, 5, r && r.seen, !(r && r.n)); }
    else { const T = ktTests(old.g).find(t => t.id === old.tid); items = T.list.flatMap(x => ktItems(x.sk, T.per).map(it => ({...it, sid:x.sk.id}))); }
    KT = {...old, mode:'ask', items, i:0, picks:items.map(() => null), warn:'', show:null}; ktKeep(); ktDraw(); },
  ktPick(b){ KT.picks[KT.i] = +b.dataset.j; KT.warn = ''; ktKeep(); redraw(); const e = document.querySelector(`.kt-q .opt[data-j="${b.dataset.j}"]`); if (e) e.focus({preventScroll:true}); },
  ktMove(b){ KT.i = Math.max(0, Math.min(KT.items.length - 1, KT.i + +b.dataset.d)); KT.warn = ''; ktKeep(); ktDraw(); },
  ktShow(){ KT.show = KT.i; redraw(); },
  ktIn(){ const blank = KT.picks.map((x, k) => x == null || x === '' ? k + 1 : 0).filter(Boolean);
    if (blank.length && (KT.cls || !KT.sure)) { KT.sure = true; KT.i = blank[0] - 1; KT.warn = KT.cls ? 'Answer this one first.' : `${blank.length} not answered: ${blank.slice(0, 8).join(', ')}${blank.length > 8 ? ' and more' : ''}. Answer them, or go to the end and turn it in again.`; ktDraw('.kt-warn'); return; } ktFinish(); },
  ktPrintNew(){ KTP = null; redraw(); }
});
document.addEventListener('input', e => { if (e.target && e.target.id === 'ktIn' && KT && KT.mode === 'ask') { KT.picks[KT.i] = e.target.value.trim(); ktKeep(); } });
document.addEventListener('submit', e => { const f = e.target; if (!f.dataset) return;
  if (f.dataset.ktform) { e.preventDefault(); const b = $('#ktnext'); if (b) b.click(); }
  if (f.dataset.ktgate) { e.preventDefault(); if (String(new FormData(f).get('v')).trim() === '56') { KT_OPEN = true; redraw(); } else $('#ktge').textContent = 'Try again.'; } });
addEventListener('hashchange', () => { if (KT && !location.hash.startsWith('#k12t/' + KT.key)) KT = null; });

/* ---------- The hands-on activity: tap only, no dragging ---------- */
function ktActHTML(){
  const a = KT.act, s = KT.as || (KT.as = a.k === 's' ? {I:k12Shuf(a.g.flatMap((g, i) => g[1].map(t => ({t, i})))), got:[], sel:null, msg:''} : a.k === 'o' ? {I:k12Shuf(a.g.map((t, i) => ({t, i}))), got:[], msg:''} : {L:k12Shuf(a.g.map((_, i) => i)), R:k12Shuf(a.g.map((_, i) => i)), got:[], sel:null, msg:''});
  const n = a.k === 's' ? s.I.length : a.g.length, all = s.got.length === n, say = k12Speak(a.p + ' ' + (a.k === 's' ? s.I.map(x => x.t).join(', ') : a.k === 'o' ? s.I.map(x => x.t).join(', ') : s.L.map(i => a.g[i][0]).join(', ') + '. ' + s.R.map(i => a.g[i][1]).join(', ')));
  const head = `<h2 class="h3">Hands on: ${{s:'sort it', o:'put it in order', m:'match it'}[a.k]}</h2><p><b>${esc(a.p)}</b></p><button class="btn sm quiet" data-act="k12Read" data-t="${esc(say)}">${ico('speaker')} Read it to me</button>`;
  const foot = `<p class="kt-msg" role="status">${esc(all ? 'You did it! Now try the 5 questions.' : s.msg)}</p>`, tile = (x, i, on) => `<button class="gm-cell${on ? ' on' : ''}" data-act="ktTile" data-i="${i}" aria-pressed="${!!on}">${k12Html(x)}</button>`;
  if (a.k === 's') return `${head}<p class="small muted">Tap a card, then tap where it goes.</p><div class="kt-tiles">${s.I.map((x, i) => s.got.includes(i) ? '' : tile(x.t, i, s.sel === i)).join('')}</div><div class="kt-bins">${a.g.map((g, b) => `<div class="kt-bin"><button class="btn sm" data-act="ktBin" data-b="${b}">${esc(g[0])}</button><ul>${s.got.filter(i => s.I[i].i === b).map(i => `<li>${esc(s.I[i].t)}</li>`).join('')}</ul></div>`).join('')}</div>${foot}`;
  if (a.k === 'o') return `${head}<p class="small muted">Tap what comes first, then what comes next.</p><ol>${s.got.map(i => `<li>${esc(a.g[i])}</li>`).join('')}</ol><div class="kt-tiles">${s.I.filter(x => !s.got.includes(x.i)).map(x => `<button class="gm-cell" data-act="ktOrd" data-i="${x.i}">${esc(x.t)}</button>`).join('')}</div>${foot}`;
  return `${head}<p class="small muted">Tap one on the left, then its match on the right.</p><div class="kt-two"><div role="group" aria-label="Left side">${s.L.map(i => `<button class="gm-cell term${s.sel === i ? ' on' : ''}${s.got.includes(i) ? ' done' : ''}" data-act="ktL" data-i="${i}" aria-pressed="${s.sel === i}" ${s.got.includes(i) ? 'disabled' : ''}>${k12Html(esc(a.g[i][0]))}</button>`).join('')}</div><div role="group" aria-label="Right side">${s.R.map(i => `<button class="gm-cell def${s.got.includes(i) ? ' done' : ''}" data-act="ktR" data-i="${i}" ${s.got.includes(i) ? 'disabled' : ''}>${k12Html(esc(a.g[i][1]))}</button>`).join('')}</div></div>${foot}`;
}
const ktActDraw = sel => { const b = $('#ktact'); if (!b) return; b.innerHTML = ktActHTML(); const go = $('#ktgo'), nd = $('#ktneed'); if (go && ktActDone(KT)) { go.disabled = false; go.removeAttribute('aria-describedby'); if (nd) nd.remove(); } const e = sel && b.querySelector(sel) || b.querySelector('.gm-cell:not([disabled])') || $('#ktgo'); if (e) e.focus({preventScroll:true}); };
Object.assign(A, {
  ktTile(b){ const s = KT.as; s.sel = +b.dataset.i; s.msg = 'Now tap where it goes.'; ktActDraw(`[data-act=ktTile][data-i="${s.sel}"]`); },
  ktBin(b){ const s = KT.as, k = +b.dataset.b, me = `[data-act=ktBin][data-b="${k}"]`; if (s.sel == null) { s.msg = 'Tap a card first.'; ktActDraw(me); return; } const x = s.I[s.sel];
    if (x.i !== k) { s.msg = 'Not there. Think again about: ' + x.t; ktActDraw(me); return; } s.got.push(s.sel); s.sel = null; s.msg = 'Yes!'; ktActDraw(); },
  ktOrd(b){ const s = KT.as, i = +b.dataset.i; if (i !== s.got.length) { s.msg = s.got.length ? 'Not yet. What comes right after: ' + KT.act.g[s.got.length - 1] : 'Not that one. What comes first?'; ktActDraw(`[data-act=ktOrd][data-i="${i}"]`); return; } s.got.push(i); s.msg = 'Yes!'; ktActDraw(); },
  ktL(b){ const s = KT.as; s.sel = +b.dataset.i; s.msg = 'Now tap its match.'; ktActDraw(`[data-act=ktL][data-i="${s.sel}"]`); },
  ktR(b){ const s = KT.as, i = +b.dataset.i, me = `[data-act=ktR][data-i="${i}"]`; if (s.sel == null) { s.msg = 'Tap one on the left first.'; ktActDraw(me); return; } if (s.sel !== i) { s.msg = 'Not a match. Try another.'; ktActDraw(me); return; } s.got.push(i); s.sel = null; s.msg = 'Yes, that is a match!'; ktActDraw(); }
});

/* ---------- Grown-ups: move ahead, printable tests with answer keys ---------- */
let KTP = null;
const ktGate = back => ktWrap(`${back}<section class="band"><h1 tabindex="-1">For grown-ups</h1><p>This part has answer keys. To open it, what is 7 × 8?</p><form class="row" data-ktgate="1"><label for="ktg">Answer</label><input id="ktg" name="v" inputmode="numeric" autocomplete="off" size="5"><button class="btn">Open</button></form><p id="ktge" role="alert"></p><p class="small muted">This keeps a child from opening it by accident. It is not a lock.</p></section>`);
function ktGrown(g){
  const back = k12Back('#k12t/' + g, 'All tests'); if (!KT_OPEN) return ktGate(back);
  return ktWrap(`${back}<header class="pagehead"><h1 tabindex="-1">For grown-ups: ${esc(g === 'K' ? 'Kindergarten' : 'Grade ' + g)}</h1></header>
  <section class="band"><h2 class="h3">How to use the tests</h2><ol><li>Do the lesson and its practice.</li><li>Open Test your knowledge. 4 of 5 right (80%) passes. 5 of 5 earns Excellence.</li><li>If the score is lower, go over the lesson and try again. Math makes new numbers each time. Other subjects mix in practice questions, so a second score may run a little high.</li><li>Give the subject, quarter and final tests after the classes they cover. You may read questions aloud, but do not help with answers.</li></ol></section>
  <section class="band"><h2 class="h3">Print a test with its answer key</h2><div class="row">${ktTests(g).map(t => `<a class="btn sm quiet" href="#k12t/${g}/print-${t.id}">${esc(t.t)}</a>`).join('')}</div></section>
  <section class="band"><h2 class="h3">Open a class early</h2><p>If you have seen ${esc(k12WhoName(k12Who()) || 'the learner')} do this work another way, go to the locked class. Choose "For a parent or instructor," then give your name, a reason and your PIN.</p><div class="row">${k12Subs(g).map(s => `<a class="btn sm quiet" href="#k12/${g}-${s}">${esc(k12CName(g, s))}</a>`).join('')}<a class="btn sm" href="#overrides">See the history</a></div></section>
  <section class="band"><h2 class="h3">What this is, and what it is not</h2><p>McLearn wrote these questions for study. They are not state test questions, and a teacher has not reviewed them yet. A score here is not school credit.</p></section>`);
}
function ktPrint(g, T){
  const back = k12Back(`#k12t/${g}/grownups`, 'For grown-ups'); if (!KT_OPEN) return ktGate(back);
  if (!KTP || KTP.key !== g + T.id) KTP = {key:g + T.id, items:T.list.flatMap(x => { const L = ktItems(x.sk, T.per * 3).filter(it => !it.hear && !it.spell).slice(0, T.per); return L.map(it => ({...it, t:x.sk.t, std:x.sk.std})); })};
  let last = ''; const I = KTP.items, skip = T.list.filter(x => !I.some(it => it.t === x.sk.t));
  return ktWrap(`${back}<div class="row noprint"><button class="btn" data-act="print">Print</button><button class="btn quiet" data-act="ktPrintNew">Make a new version</button></div><article class="kt-paper"><h1 tabindex="-1">${esc(T.t)}</h1><p>Name ______________________ Date ______________</p>${I.map((it, k) => { const ps = it.passage && it.passage.title !== last ? `<div class="kt-pass"><b>${esc(last = it.passage.title)}</b>${it.passage.text.split('\n').map(p => `<p>${k12Html(p)}</p>`).join('')}</div>` : '';
    return `${ps}<div class="kt-pq"><p><b>${k + 1}.</b> ${k12Html(it.q)}</p>${it.pic ? `<div class="k12-pic">${it.pic}</div>` : ''}${it.typed ? '<p>Answer: ____________</p>' : `<ol type="A">${it.ch.map(x => `<li>${k12Html(x)}</li>`).join('')}</ol>`}</div>`; }).join('')}</article>
  <article class="kt-paper kt-key"><h2>Answer key: ${esc(T.t)}</h2><ol>${I.map(it => `<li><b>${it.typed ? esc(k12Minus(it.ans)) : 'ABCD'[it.a] + '. ' + k12Html(it.ch[it.a])}</b> ${it.why ? k12Html(it.why) : ''} <small>(${esc(it.t)}, ${esc(it.std)})</small></li>`).join('')}</ol>${skip.length ? `<p><small>Give these on the screen, because they need sound: ${skip.map(x => esc(x.sk.t)).join('; ')}.</small></p>` : ''}<p><small>McLearn Media, 601-808-9559. For practice only. Not a state test or school credit.</small></p></article>`);
}
/* Test hook, used by tests/run56-k12tests.js only. */
if (/[?&]k12test\b/.test(location.search)) window.__kt = {all:ktAll, tests:ktTests, items:ktItems, act:ktActivity, rec:ktRec, P:ktP, right:ktRight, key:ktKey, cur:() => KT, data:K12T, open:() => { KT_OPEN = true; }};
