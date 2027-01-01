/* ===================== Finish one class before the next (gate.js) =====================
   Uses gatekit.js. A class opens when every tested class before it was passed (80%), or finished before this rule began,
   or opened by a parent or instructor. Counting starts after the furthest class finished earlier or opened by a grown-up,
   so nobody loses their place. Nothing already saved is changed: S.gate is a one-time copy of what was finished before. */
function gtOld(){
  if (S.gate && typeof S.gate === 'object' && S.gate.c && S.gate.k) return S.gate;
  const c = {}, k = {}; Object.keys(S.progress || {}).forEach(id => { const l = (S.progress[id] || {}).completed; if (Array.isArray(l) && l.length) c[id] = l.slice(); });
  const P = (S.k12 && S.k12.p) || {}; Object.keys(P).forEach(w => { const p = P[w] || {}, ok = o => Object.keys(o || {}).filter(x => o[x] && (o[x].best >= 80 || o[x].up)); [...ok(p.sk), ...ok(p.ct)].forEach(x => { k[w + '|' + x] = 1; }); });
  S.gate = {v:1, at:new Date().toISOString(), c, k}; save(); return S.gate;
}
/* The first class that still has to be passed before class i, or -1 when i is open. */
function gtBlock(i, need, pass, old, open){
  if (pass(i) || old(i) || open(i)) return -1; let b = -1;
  for (let j = i - 1; j >= 0; j--) { if (old(j)) break; if (need(j) && !pass(j)) b = j; if (open(j)) break; } return b;
}
/* ---------- Lessons in full courses ---------- */
const GT_READY = {}, gtReady = (c, i) => { const k = c.id + ':' + i; if (!c.full) return false; if (GT_READY[k] === undefined) GT_READY[k] = ltReady(c, i) && !isPrimer(c); return GT_READY[k]; };
const gtOpen = (c, i) => MLGate.has('course', ltKey(c, i));
/* Lessons about getting help, crisis and overdose are never locked, whatever came before them. */
const GT_ALWAYS = {mental_wellness:/^(When and how to ask for help|Therapy and the people|Medicines, costs|Warning signs and 988|Five steps|Your safety and wellness plan|When someone says no)/, substance_recovery:/^(Dependence, withdrawal|Alcohol$|Opioids and fentanyl|Medicines, sedatives|Overdose|What treatment is|Safe withdrawal|Medicines for recovery|Choosing a good program|After a slip|Staying safe|How both are treated|Helping someone who has both|The first conversation|Children, pregnancy)/};
const ltAlways = (c, i) => !!(GT_ALWAYS[c.id] && c.lessons[i] && GT_ALWAYS[c.id].test(c.lessons[i].title));
const ltBlocked = (c, i) => { if (!c.full || isPrimer(c) || ltAlways(c, i)) return -1; const o = gtOld().c[c.id] || []; return gtBlock(i, j => gtReady(c, j), j => ltPassed(c, j), j => o.includes(j), j => gtOpen(c, j)); };
/* Marking a lesson complete by hand works only where there is no test, or after the test is passed. */
const ltMayMark = (c, i) => !c.full || isPrimer(c) || (ltBlocked(c, i) < 0 && (!gtReady(c, i) || ltPassed(c, i) || gtOpen(c, i) || (gtOld().c[c.id] || []).includes(i)));
function ltLockedHTML(c, i, j){
  const es = c.lessons[i].lang === 'es' || document.documentElement.lang === 'es', t = c.lessons[j];
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a></p><section class="band gt-lock"><h1 tabindex="-1">${esc(tx('First, pass an earlier lesson', 'Primero, aprueba una lección anterior'))}</h1>
    <p>${esc(tx('This lesson opens after you pass', 'Esta lección se abre cuando apruebes'))} <b>${esc(tx(`Lesson ${j + 1}: ${t.title}`, `Lección ${j + 1}: ${t.title}`))}</b>. ${esc(tx('You need 80%. Try as many times as you like, with new questions.', 'Necesitas 80%. Inténtalo las veces que quieras, con preguntas nuevas.'))}</p>
    <div class="row"><a class="btn" href="#lesson-${c.slug}-${j}">${esc(tx('Go to that lesson', 'Ir a esa lección'))}</a><button class="btn quiet" data-act="gtTest" data-c="${c.id}" data-i="${j}">${esc(tx('I know it. Take its test', 'Ya lo sé. Hacer la prueba'))}</button></div>
    ${MLGate.form(`course~${c.id}:${i}`, es)}</section>`;
}
/* ---------- K-12 classes ---------- */
const ktWas = (cid, sid, w) => !!gtOld().k[(w || k12Who()) + '|' + cid + ':' + sid];
const ktMet = (cid, sid, w) => { const r = ktRec(cid, sid, w); return !!(r && r.best >= KT_PASS) || ktWas(cid, sid, w); };
const ktOpenBy = (cid, sid, w) => MLGate.has('k12', cid + ':' + sid, w || k12Who());
function ktPre(cid, sid, w){ const c = k12Parse(cid), L = c ? k12Skills(c.g, c.sub) : [], i = L.findIndex(x => x.id === sid); if (i < 0) return null;
  const b = gtBlock(i, () => true, j => { const r = ktRec(cid, L[j].id, w); return !!(r && r.best >= KT_PASS); }, j => ktWas(cid, L[j].id, w), j => ktOpenBy(cid, L[j].id, w)); return b < 0 ? null : L[b]; }
/* Where to go next: the first class not passed, starting from the last one a grown-up opened. */
function ktNextIn(L, cid, w){ let o = 0; L.forEach((x, i) => { if (ktOpenBy(cid, x.id, w)) o = i; }); return L.slice(o).find(x => !ktMet(cid, x.id, w)) || L.find(x => !ktMet(cid, x.id, w)) || null; }
const ktTestPre = (g, T) => MLGate.has('k12', g + ':' + T.id, k12Who()) ? [] : T.list.filter(x => !ktMet(x.cid, x.sk.id) && !ktOpenBy(x.cid, x.sk.id));
function ktLocked(cid, sk, pr){
  return ktWrap(`${k12Back('#k12/' + cid, 'Back to the course')}<section class="band gt-lock"><h1 tabindex="-1">First, pass an earlier class</h1><p><b>${esc(sk.t)}</b> opens after you pass <b>${esc(pr.t)}</b>. You need 4 of 5 right. Try as many times as you like.</p>
    <div class="row"><a class="btn" href="#k12/${cid}/${pr.id}">Learn it</a><a class="btn quiet" href="#k12t/${cid}/${pr.id}">I know it. Take its test</a></div>${MLGate.form(`k12~${cid}:${sk.id}`)}</section>`);
}
/* ---------- Opening a class, and the history ---------- */
const gtTitle = (scope, key) => { if (scope === 'course') { const [id, i] = key.split(':'), c = byId(id); return c ? `${c.title}: Lesson ${+i + 1}${c.lessons[+i] ? ', ' + c.lessons[+i].title : ''}` : key; }
  if (scope === 'k12') { const [cid, sid] = key.split(':'), c = k12Parse(cid), sk = c && k12Skills(c.g, c.sub).find(x => x.id === sid), T = !c && K12_GRADES.includes(cid) && ktTests(cid).find(t => t.id === sid); return sk ? `${k12CName(c.g, c.sub)}: ${sk.t}` : T ? `${k12GName(cid)}: ${T.t}` : key; } return key; };
document.addEventListener('submit', async e => { const f = e.target; if (!f.dataset) return;
  if (f.dataset.mlg) { e.preventDefault(); const d = Object.fromEntries(new FormData(f)), m = f.dataset.mlg.indexOf('~'), scope = f.dataset.mlg.slice(0, m), key = f.dataset.mlg.slice(m + 1), k12 = scope === 'k12', w = k12 ? k12Who() : 'me';
    const r = await MLGate.add({scope, key, title:gtTitle(scope, key), who:w, learner:k12 ? k12WhoName(w) : S.name, by:d.by, role:d.role, why:d.why}, d.pin);
    if (r) { f.querySelector('.mlg-msg').textContent = r; f.elements.pin.value = ''; return; } log(`${d.role} opened a class: ${gtTitle(scope, key)}`); save(); redraw(); toast(tx('Class opened. It is in the move-ahead history.', 'Clase abierta. Quedó en el historial.')); }
  if (f.dataset.mlgundo) { e.preventDefault(); const d = Object.fromEntries(new FormData(f)), r = await MLGate.undo(f.dataset.mlgundo, d.by, d.pin); if (r) { f.querySelector('.mlg-msg').textContent = r; f.elements.pin.value = ''; return; } redraw(); toast('Closed again. Both steps stay in the history.'); } });
Object.assign(A, {
  gtTest(b){ const c = byId(b.dataset.c), i = +b.dataset.i; location.hash = `lesson-${c.slug}-${i}`; setTimeout(() => A.ltStart({dataset:{c:c.id, i:String(i)}}), 60); },
  gtSave(){ const q = v => '"' + String(v == null ? '' : v).replace(/^([=+\-@])/, "'$1").replace(/"/g, '""') + '"', rows = [['Date', 'Learner', 'Class', 'Opened by', 'Role', 'Reason', 'Closed again', 'Closed by'], ...MLGate.list().map(r => [r.at, r.learner || 'Learner', r.title || r.key, r.by, r.role, r.why, r.undone ? r.undone.at : '', r.undone ? r.undone.by : ''])];
    const u = URL.createObjectURL(new Blob(['\ufeff' + rows.map(r => r.map(q).join(',')).join('\r\n')], {type:'text/csv'})), a = document.createElement('a'); a.href = u; a.download = 'mclearn-move-ahead-history.csv'; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 1000); }
});
V.overrides = () => { const L = MLGate.list().slice().reverse();
  return `<header class="pagehead"><h1 tabindex="-1">Move-ahead history</h1><p class="lead muted">Every class a parent or instructor opened early, and why. Closing one again keeps both steps here.</p></header>
  <section class="band">${L.length ? `<div class="row noprint"><button class="btn quiet" data-act="print">Print</button><button class="btn quiet" data-act="gtSave">Save as a spreadsheet file</button></div><ul class="gt-hist">${L.map(r => `<li><b>${esc(r.title || r.key)}</b><p class="small">For ${esc(r.learner || 'the learner')}. Opened by ${esc(r.by)} (${esc(r.role)}) on ${esc(new Date(r.at).toLocaleString())}.<br>Reason: ${esc(r.why)}${r.undone ? `<br>Closed again by ${esc(r.undone.by)} on ${esc(new Date(r.undone.at).toLocaleString())}.` : ''}</p>
    ${r.undone ? '' : `<details class="mlg noprint"><summary>Close this class again</summary><form data-mlgundo="${esc(r.id)}"><label>Your name <input name="by" maxlength="60" required></label><label>Grown-up PIN <input name="pin" type="password" inputmode="numeric" autocomplete="off" maxlength="8" required></label><button class="btn quiet">Close it</button> <span class="mlg-msg" role="status"></span></form></details>`}</li>`).join('')}</ul>` : '<p>No class has been opened early on this device.</p>'}</section>
  <section class="band"><h2 class="h3">How passing works</h2><ul><li>Below 80%: <b>Review and retry</b>. New questions each time, as often as you like.</li><li>80 to 89%: <b>Passed</b>.</li><li>90 to 99%: <b>Mastered</b>. This shows on tests with 10 or more questions. A 5-question test goes from 80% to 100%.</li><li>100%: <b>Excellence</b>.</li></ul>
    <p>A class opens after you pass the one before it. Classes you finished before this rule stay open. Safety questions must all be right, whatever the score. To open a class early, go to it and choose "For a parent or instructor."</p><p class="small muted">This history and the PIN stay in this browser. The PIN helps keep children on task. It is not strong security.</p></section>`; };
/* Test hook, used by tests only (?k12test or ?lttest). unlock() marks every class as finished before the rule, to test other parts. */
if (/[?&](k12test|lttest)\b/.test(location.search)) window.__gate = {MLGate, S:() => S, save, byId, full:c => ensureFull(c), courses, blocked:ltBlocked, pre:ktPre, met:ktMet, block:gtBlock, may:ltMayMark,
  unlock(){ const g = gtOld(); K12_GRADES.forEach(x => ktAll(x).forEach(y => { g.k[k12Who() + '|' + y.cid + ':' + y.sk.id] = 1; })); courses.forEach(c => { g.c[c.id] = Array.from({length:200}, (_, i) => i); }); save(); }};
