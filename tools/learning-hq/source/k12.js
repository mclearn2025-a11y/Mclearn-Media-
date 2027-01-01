/* ===================== Pre-K to 12 Practice Center (k12.js) =====================
   Grade-level practice for kindergarten to grade 12, inside the Family and Homeschool school.
   Content: k12math.js + k12math2.js (K12M, generated problems) and k12ela.js + k12ela2.js (K12E: generated
   items, banks and original reading passages). This file is the engine and the screens:
     #k12                         hub: who is practicing, grade picker, the two courses, parent and teacher view
     #k12/<grade>-<math|ela>      course home: every skill with stars and mastery, Continue
     #k12/<course>/<skillId>      Learn it, then a practice set (hints, read aloud, Previous, results)
     #k12/<course>/cert           printable Certificate of Completion (all skills mastered)
   Progress stays on this device in S.k12 (and in the learner's own synced copy). Nothing is sent anywhere,
   there is no chat, no groups and no AI here, so it is safe for children under 13.
   A certificate of completion records finished McLearn practice only: it is never school credit, a grade
   placement or an official record. */
I.k12 = '<path d="M4 19V6a2 2 0 0 1 2-2h12v13H6a2 2 0 0 0-2 2zm0 0a2 2 0 0 0 2 2h12"/><path d="M9 8h5M9 11h3"/><path d="M15.5 14.5l1 1 2-2"/>';
I.star = I.star || '<path d="M12 3l2.6 5.6 6.1.7-4.5 4.1 1.2 6L12 16.4 6.6 19.4l1.2-6L3.3 9.3l6.1-.7z"/>';
NAV.push(['k12', 'Pre-K to 12 practice']);

const K12_GRADES = ['K', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12'];
const K12_BANDS = [['Early grades', ['K', '1', '2']], ['Upper elementary', ['3', '4', '5']], ['Middle school', ['6', '7', '8']], ['High school', ['9', '10', '11', '12']]];
const K12_MATHNAME = {'9':'Algebra I', '10':'Geometry', '11':'Algebra II', '12':'Precalculus and Statistics'};
const k12GName = g => g === 'K' ? 'Kindergarten' : `Grade ${g}`;
const k12Short = g => g === 'K' ? 'K' : g;
/* Subjects: id, card label, data table (looked up when used, since later files add spelling, science and social studies). */
const K12_SUBS = [['math', '123'], ['ela', 'Abc'], ['spell', 'a-b-c'], ['sci', '🔬'], ['soc', '🌎']];
const k12Data = sub => ({math:typeof K12M === 'object' ? K12M : {}, ela:typeof K12E === 'object' ? K12E : {}, spell:typeof K12SP === 'object' ? K12SP : {}, sci:typeof K12SC === 'object' ? K12SC : {}, soc:typeof K12SS === 'object' ? K12SS : {}})[sub] || {};
const k12SubName = (g, sub) => sub === 'math' ? `Math${K12_MATHNAME[g] ? ': ' + K12_MATHNAME[g] : ''}` : sub === 'ela' ? (+g >= 6 ? 'English Language Arts' : 'Reading and English') : sub === 'spell' ? (+g >= 9 ? 'Spelling: Commonly Misspelled Words' : 'Spelling')
  : sub === 'sci' ? `Science${typeof K12_SCI_NAME === 'object' && K12_SCI_NAME[g] ? ': ' + K12_SCI_NAME[g] : ''}` : `Social Studies${typeof K12_SOC_NAME === 'object' && K12_SOC_NAME[g] ? ': ' + K12_SOC_NAME[g] : ''}`;
const k12CName = (g, sub) => `${k12GName(g)} ${k12SubName(g, sub)}`;
const k12Skills = (g, sub) => k12Data(sub)[g] || [];
const k12Subs = g => K12_SUBS.map(x => x[0]).filter(sub => k12Skills(g, sub).length);
const k12Parse = cid => { const m = /^(K|[1-9]|1[0-2])-(math|ela|spell|sci|soc)$/.exec(cid || ''); return m ? {g:m[1], sub:m[2], cid} : null; };

/* ---------- Progress store ---------- */
function k12Store(){
  if (!S.k12 || typeof S.k12 !== 'object') S.k12 = {};
  const s = S.k12; s.p = s.p && typeof s.p === 'object' ? s.p : {}; s.grade = s.grade && typeof s.grade === 'object' ? s.grade : {}; s.names = s.names && typeof s.names === 'object' ? s.names : {};
  if (!s.who) s.who = 'me'; return s;
}
const k12Kids = () => (S.home && Array.isArray(S.home.kids) ? S.home.kids : []).filter(k => k && k.id);
const k12Who = () => { const s = k12Store(); if (s.who !== 'me' && !k12Kids().some(k => k.id === s.who)) s.who = 'me'; return s.who; };
const k12WhoName = w => { const s = k12Store(); if (w === 'me') return s.names.me || S.name || ''; const k = k12Kids().find(x => x.id === w); return k ? k.name : ''; };
function k12P(w){ const s = k12Store(); w = w || k12Who(); const p = s.p[w] = s.p[w] || {}; p.sk = p.sk || {}; p.done = p.done || {}; return p; }
function k12Grade(w){ const s = k12Store(); w = w || k12Who(); if (s.grade[w] && K12_GRADES.includes(s.grade[w])) return s.grade[w];
  const k = k12Kids().find(x => x.id === w); return k && K12_GRADES.includes(String(k.grade)) ? String(k.grade) : ''; }
const k12Rec = (cid, id, w) => k12P(w).sk[cid + ':' + id] || null;
const k12Mastered = (cid, id, w) => ktMet(cid, id, w); // passed its class test, or mastered before tests were added (gate.js)
function k12CourseStat(g, sub, w){ const cid = `${g}-${sub}`, sk = k12Skills(g, sub); let m = 0, st = 0, tried = 0;
  sk.forEach(x => { const r = k12Rec(cid, x.id, w); if (r) { tried++; st += r.stars || 0; } if (k12Mastered(cid, x.id, w)) m++; });
  return {cid, n:sk.length, m, st, tried, pct:sk.length ? Math.round(100 * m / sk.length) : 0, done:k12P(w).done[cid] || ''}; }
const k12Next = (g, sub, w) => { const cid = `${g}-${sub}`; return ktNextIn(k12Skills(g, sub), cid, w); };
const k12Stars = n => `<span class="k12-stars" role="img" aria-label="${n} of 3 stars">${[1, 2, 3].map(i => `<i class="${i <= n ? 'on' : ''}">${ico('star')}</i>`).join('')}</span>`;

/* ---------- Text helpers ---------- */
const k12Html = s => String(s == null ? '' : s).replace(/<(?![a-zA-Z\/!])/g, '&lt;');
const k12Plain = s => String(s == null ? '' : s).replace(/<[^>]+>/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();
const k12Minus = s => String(s).replace(/(^|[\s(=,])-(?=\d|[a-z(])/gi, '$1−');
/* Numeric value of an answer such as "−3", "1,200", "$4.50", "3/4", "2 1/2" or "45%"; NaN when it is not a number. */
function k12Val(s){
  let t = k12Plain(s).replace(/−/g, '-').replace(/[,$\s]/g, ' ').trim().replace(/\s+/g, ' ');
  if (/%$/.test(t)) t = t.slice(0, -1).trim();
  let m;
  if ((m = /^(-?)(\d+) (\d+)\/(\d+)$/.exec(t))) return (m[1] ? -1 : 1) * (+m[2] + +m[3] / +m[4]);
  t = t.replace(/ /g, '');
  if ((m = /^(-?\d+(?:\.\d+)?)\/(-?\d+(?:\.\d+)?)$/.exec(t))) return +m[2] ? +m[1] / +m[2] : NaN;
  return /^-?(\d+\.?\d*|\.\d+)$/.test(t) ? +t : NaN;
}
const k12Norm = s => k12Plain(s).toLowerCase().replace(/[’‘]/g, "'").replace(/−/g, '-').replace(/[\s,$]/g, '').replace(/\.$/, '');
function k12TypedOK(it, v){
  const want = [it.ans].concat(it.alt || []);
  return want.some(a => { const x = k12Val(a), y = k12Val(v); if (!isNaN(x) && !isNaN(y)) return Math.abs(x - y) < 1e-9 * Math.max(1, Math.abs(x)); return k12Norm(a) === k12Norm(v); });
}
/* Words a voice reads more naturally than symbols. */
const k12Speak = s => k12Plain(s).replace(/×/g, ' times ').replace(/÷/g, ' divided by ').replace(/−/g, ' minus ').replace(/ - /g, ' minus ').replace(/=\s*\?/g, ' equals what?').replace(/=/g, ' equals ')
  .replace(/≤/g, ' is less than or equal to ').replace(/≥/g, ' is greater than or equal to ').replace(/ < /g, ' is less than ').replace(/ > /g, ' is greater than ').replace(/≠/g, ' is not equal to ')
  .replace(/π/g, ' pi ').replace(/√/g, ' square root of ').replace(/°/g, ' degrees').replace(/(\d)\/(\d)/g, '$1 over $2').replace(/_{2,}/g, ' blank ').replace(/\s+/g, ' ').trim();
function k12Say(text){
  if (typeof k12vStop === 'function') k12vStop();
  wantSound(); if (!requireSound()) return;
  startVoiceChannel(); rvUnlock(); const h = location.hash;
  rvReady(...mhPack()).then(() => { if (location.hash !== h) return; const u = mkSay(text); speechConfig(u, 'en-US', .95 * Math.max(.75, Math.min(1.5, +S.speechRate || 1))); if (!speechPlay(u)) toast('This device cannot read text aloud.'); });
}

/* ---------- Building a practice set ---------- */
const k12Shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
function k12Prep(raw, extra){
  const it = Object.assign({}, raw, extra || {});
  if (it.typed) { it.ans = String(it.ans); return it; }
  const right = String(it.ch[0]), rv = k12Val(right), seen = new Set([right.trim()]), wrong = [];
  it.ch.slice(1).forEach(c => { c = String(c); const n = c.trim(), v = k12Val(c);
    if (!n || seen.has(n) || (!isNaN(rv) && !isNaN(v) && Math.abs(rv - v) < 1e-9)) return; seen.add(n); wrong.push(c); });
  let ch = [right].concat(wrong.slice(0, 3));
  if (!it.keep) ch = k12Shuf(ch);
  it.ch = ch; it.a = ch.indexOf(right); return it;
}
function k12Set(sk){
  const items = [];
  if (sk.read) {
    const ps = sk.read, k = Math.floor(Math.random() * ps.length), p = ps[k];
    p.qs.forEach(q => items.push(k12Prep(kQ(q[0], q[1], q[2], q[3], {hint:'Look back at the passage. The answer, or the clues for it, are in the text.'}), {passage:p})));
    if (items.length < 6 && ps.length > 1) { const p2 = ps[(k + 1) % ps.length]; p2.qs.forEach(q => items.push(k12Prep(kQ(q[0], q[1], q[2], q[3], {hint:'Look back at the passage. The answer, or the clues for it, are in the text.'}), {passage:p2}))); }
    return items;
  }
  if (sk.spell) {
    sk.spell.forEach(x => { const blank = k12Blank(x.sen, x.w);
      items.push(k12Prep({q:'Listen, then spell the word.', typed:true, ans:x.w, spell:x, hint:`It has ${x.w.length} letters and starts with "${x.w[0]}". Say it slowly and listen for each sound.`, why:`${x.w} is spelled ${x.w.toUpperCase().split('').join('-')}.`}));
      const miss = k12Miss(x.w); if (miss.length >= 2) items.push(k12Prep({q:`Which spelling is correct? <span class="k12-sen">${esc(blank)}</span>`, ch:[x.w].concat(miss), hint:'Say each choice slowly. Which one looks right and matches every sound?', why:`The correct spelling is ${x.w}.`})); });
    return k12Shuf(items);
  }
  if (sk.bank) { k12Shuf(sk.bank).slice(0, 10).forEach(b => items.push(k12Prep(kQ(b[0], b[1], b[2], b[3])))); return items; }
  const seen = new Set();
  for (let t = 0; items.length < 10 && t < 60; t++) {
    let q; try { q = sk.gen(); } catch (e) { console.error(e); continue; }
    if (!q) continue; const key = k12Plain(q.q) + '|' + (q.typed ? q.ans : q.ch[0]) + '|' + (q.hear || '') + '|' + (q.pic || '').length;
    if (seen.has(key) && t < 40) continue; seen.add(key); items.push(k12Prep(q));
  }
  return items;
}

/* ---------- Screens ---------- */
let K12S = null; // the practice set in progress (kept in memory only)
const k12Back = (href, label) => `<p class="small noprint"><a href="${href}">← ${esc(label)}</a></p>`;

function k12WhoBar(){
  const w = k12Who(), kids = k12Kids();
  return `<div class="k12-who" role="radiogroup" aria-label="Who is practicing?"><span class="small muted">Who is practicing?</span>
    <button class="k12-pill${w === 'me' ? ' on' : ''}" role="radio" aria-checked="${w === 'me'}" data-act="k12Who" data-w="me">${esc(k12WhoName('me') || 'Me')}</button>
    ${kids.map(k => `<button class="k12-pill${w === k.id ? ' on' : ''}" role="radio" aria-checked="${w === k.id}" data-act="k12Who" data-w="${esc(k.id)}">${esc(k.name)}</button>`).join('')}
    <a class="small" href="#homeschool">${kids.length ? 'Manage children' : 'Add a child (Homeschool)'}</a></div>`;
}
function k12CourseCard(g, sub){
  const st = k12CourseStat(g, sub), nx = k12Next(g, sub), cid = st.cid;
  return `<article class="k12-course k12-${sub}"><div class="k12-cicon" aria-hidden="true"><b>${(K12_SUBS.find(x => x[0] === sub) || [0, ''])[1]}</b></div>
    <div class="k12-cbody"><h3><a href="#k12/${cid}">${esc(k12CName(g, sub))}</a></h3>
    <p class="small muted">${st.n} skills · ${st.m} mastered${st.st ? ` · ${st.st} stars` : ''}</p>${meter(st.pct)}
    <div class="row">${st.done ? `<a class="btn sm" href="#k12/${cid}/cert">${ico('star')} View certificate</a>` : nx ? `<a class="btn sm" href="#k12/${cid}/${nx.id}">${st.tried ? 'Continue' : 'Start'}: ${esc(nx.t)}</a>` : ''}<a class="btn sm quiet" href="#k12/${cid}">All skills</a></div></div></article>`;
}
V.k12 = () => {
  const w = k12Who(), g = k12Grade(w), nm = k12WhoName(w);
  const started = K12_GRADES.flatMap(x => k12Subs(x).map(sub => [x, sub])).filter(([x, sub]) => x !== g && k12CourseStat(x, sub).tried);
  return `<div class="k12" data-ct>
  <header class="pagehead"><h1 tabindex="-1">${ico('k12')} Pre-K to 12 Practice</h1>
    <p class="lead muted">Math, reading, spelling, science and social studies for every grade. Little ones start in Pre-K. Pick a grade, pick a skill, and practice with hints, pictures and read-aloud. Earn stars, master every skill, and finish the course for a certificate of completion.</p></header>
  <section class="band">${k12WhoBar()}</section>
  ${typeof kpHub === 'function' ? kpHub() : ''}
  <section class="band" aria-labelledby="k12g"><h2 id="k12g" class="h3">${nm ? `Which grade is ${esc(nm)} in?` : 'Choose a grade'}</h2>
    <div class="k12-bands">${K12_BANDS.map(([label, gs]) => `<div class="k12-band"><span class="small muted">${label}</span><div class="k12-grades" role="radiogroup" aria-label="${label}">${gs.map(x => `<button class="k12-grade${x === g ? ' on' : ''}" role="radio" aria-checked="${x === g}" data-act="k12Grade" data-g="${x}" aria-label="${k12GName(x)}"><b>${k12Short(x)}</b><small>${x === 'K' ? 'Kinder' : 'Grade'}</small></button>`).join('')}</div></div>`).join('')}</div>
    <p class="small muted">Practice any grade at any time: go back to review, or move ahead for a challenge.</p></section>
  ${g ? `<section class="band" aria-labelledby="k12c"><h2 id="k12c" class="h3">${esc(k12GName(g))} courses</h2><div class="k12-courses">${k12Subs(g).map(sub => k12CourseCard(g, sub)).join('')}</div>
    ${typeof PV.k12t === 'function' ? `<div class="row" style="margin-top:14px"><a class="btn st-big" href="#k12t/${g}">${ico('star')}<span>Tests for ${esc(k12GName(g))}</span></a><span class="small muted">Class tests, quarter tests and a final</span></div>` : ''}</section>
  <section class="band" aria-labelledby="k12gm"><div class="row" style="justify-content:space-between"><h2 id="k12gm" class="h3">🎮 Learning games for ${esc(k12GName(g))}</h2><a class="small" href="#k12games">All games</a></div>${typeof k12GamesBand === 'function' ? k12GamesBand(g) : ''}</section>` : ''}
  ${started.length ? `<section class="band" aria-labelledby="k12o"><h2 id="k12o" class="h3">Other courses ${nm ? esc(nm) + ' has' : 'you have'} started</h2><div class="k12-courses">${started.map(([x, sub]) => k12CourseCard(x, sub)).join('')}</div></section>` : ''}
  <section class="band k12-parent" aria-labelledby="k12pv"><h2 id="k12pv" class="h3">For parents and teachers</h2>
    ${k12ParentTable()}
    <ul class="k12-notes">
      <li><b>Standards.</b> Each skill shows its code: Common Core for math, English and spelling, and the Next Generation Science Standards (NGSS) for science. States set their own standards and many use their own names and order, so your state's grade-level list may differ. <a href="#mystate">See your state's page</a>.</li>
      <li><b>Homeschool.</b> Add each child once in <a href="#homeschool">Homeschool</a>, then pick them above. Each child keeps their own stars, mastery and certificates. Log practice time in the child's homeschool record.</li>
      <li><b>Mastery.</b> A skill is mastered at 80% or better on a practice set. Problems change every time, so practicing again is real practice, not memorizing.</li>
      <li><b>Certificates.</b> When every skill in a course is mastered, McLearn Media gives a printable certificate of completion. It shows the practice was finished; it is not school credit, a grade placement or an official record, and McLearn Media is not an accredited school.</li>
      <li><b>Safe for kids.</b> No chat, no groups, no ads and no AI in Pre-K to 12 Practice. Progress stays on this device (and your own account copy if you sync).</li>
    </ul></section>
  </div>`;
};
function k12ParentTable(){
  const who = [['me', k12WhoName('me') || 'Me']].concat(k12Kids().map(k => [k.id, k.name]));
  const rows = [];
  who.forEach(([w, n]) => K12_GRADES.forEach(g => k12Subs(g).forEach(sub => { const st = k12CourseStat(g, sub, w), R = {...k12P(w).sk, ...(k12P(w).ct || {})}; if (!Object.keys(R).some(k => k.startsWith(st.cid + ':'))) return;
    const last = [...Object.entries(k12P(w).sk), ...Object.entries(k12P(w).ct || {})].filter(([k]) => k.startsWith(st.cid + ':')).map(([, r]) => r.date || '').sort().pop() || '';
    rows.push(`<tr><td>${esc(n)}</td><td><a href="#k12/${st.cid}">${esc(k12CName(g, sub))}</a></td><td>${st.m} of ${st.n}</td><td>${last ? esc(new Date(last).toLocaleDateString()) : ''}</td><td>${st.done ? `<a href="#k12/${st.cid}/cert">Earned</a>` : ''}</td></tr>`); })));
  return rows.length ? `<div class="k12-tablewrap"><table class="k12-table"><caption class="sr">Practice progress by learner</caption><thead><tr><th scope="col">Learner</th><th scope="col">Course</th><th scope="col">Classes passed</th><th scope="col">Last worked on</th><th scope="col">Certificate</th></tr></thead><tbody>${rows.join('')}</tbody></table></div>`
    : `<p class="small muted">Progress for each learner shows here once they finish a practice set.</p>`;
}
A.k12Who = b => { k12Store().who = b.dataset.w; K12S = null; KT = null; KT_OPEN = false; KCG = null; save(); redraw(); };
A.k12Grade = b => { const s = k12Store(); s.grade[k12Who()] = b.dataset.g; save(); redraw(); const c = $('#k12c'); if (c) c.scrollIntoView({block:'nearest'}); };

PV.k12 = arg => {
  const [cid, sid] = String(arg).split('/'), c = k12Parse(cid);
  if (!c) return V.notFound('k12/' + arg);
  if (sid === 'cert') return k12Cert(c);
  if (sid) { const sk = k12Skills(c.g, c.sub).find(x => x.id === sid); if (!sk) return V.notFound('k12/' + arg); const pr = ktPre(c.cid, sk.id); return pr ? ktLocked(c.cid, sk, pr) : k12SkillView(c, sk); }
  return k12CourseView(c);
};
function k12CourseView(c){
  const w = k12Who(), st = k12CourseStat(c.g, c.sub), nx = k12Next(c.g, c.sub), nm = k12WhoName(w);
  return `<div class="k12" data-ct>${k12Back('#k12', 'Pre-K to 12 Practice')}
  <header class="pagehead"><h1 tabindex="-1">${esc(k12CName(c.g, c.sub))}</h1>
    <p class="lead muted">${st.n} skills${nm ? ` · practicing: <b>${esc(nm)}</b>` : ''}. Do each class in order: learn it, practice it, then pass its test with 80% or better to open the next one.</p></header>
  <section class="band k12-sum"><div class="k12-sumrow"><div>${typeof ring === 'function' ? ring(st.pct, 'passed') : ''}</div><div><p><b>${st.m} of ${st.n}</b> classes passed · <b>${st.st}</b> of ${st.n * 3} stars</p>${meter(st.pct)}
    <div class="row">${nx ? `<a class="btn" href="#k12/${c.cid}/${nx.id}">${st.tried ? 'Continue' : 'Start'}: ${esc(nx.t)}</a>` : `<a class="btn" href="#k12/${c.cid}/cert">${ico('star')} View your certificate</a>`}${typeof PV.k12t === 'function' ? `<a class="btn quiet" href="#k12t/${c.g}">Tests for this grade</a>` : ''}</div>
    ${nx ? `<p class="small muted">Pass all ${st.n} classes to earn your McLearn Media certificate of completion.</p>` : ''}</div></div></section>
  <section class="band" aria-labelledby="k12sk"><h2 id="k12sk" class="h3">Skills</h2><ol class="k12-skills">${k12Skills(c.g, c.sub).map((x, i) => { const r = k12Rec(c.cid, x.id);
    const shut = ktPre(c.cid, x.id); return `<li class="${ktMet(c.cid, x.id) ? 'ok' : ''}"><span class="k12-n" aria-hidden="true">${i + 1}</span><div class="k12-st"><a href="#k12/${c.cid}/${x.id}">${esc(x.t)}</a><small class="muted">${esc(x.std)}${shut ? ' · <b>Locked</b>' : ''}${r ? ` · best practice ${r.best}%` : ''}${ktRec(c.cid, x.id) ? ' · test: ' + esc(ktBadge(ktRec(c.cid, x.id))) : ktWas(c.cid, x.id) ? ' · ✓ finished earlier' : ktOpenBy(c.cid, x.id) ? ' · opened by a grown-up' : ''}</small></div>${k12Stars(r ? r.stars : 0)}</li>`; }).join('')}</ol></section>
  <p class="small muted">Standards codes are ${c.sub === 'sci' ? 'Next Generation Science Standards (NGSS) performance expectations' : c.sub === 'soc' ? 'topics most state social studies standards cover (states write their own social studies standards)' : 'Common Core State Standards' + (c.sub === 'math' ? ' for Mathematics' : ' for English Language Arts')}. Your state may use its own standards. <a href="#mystate">My state</a></p>
  </div>`;
}
function k12SkillView(c, sk){
  const list = k12Skills(c.g, c.sub), i = list.indexOf(sk), r = k12Rec(c.cid, sk.id), key = c.cid + '/' + sk.id;
  const head = `${k12Back('#k12/' + c.cid, k12CName(c.g, c.sub))}`;
  if (K12S && K12S.key === key) return `<div class="k12" data-ct>${head}${k12Run(c, sk)}</div>`;
  return `<div class="k12" data-ct>${head}
  <header class="pagehead"><p class="small muted">Skill ${i + 1} of ${list.length} · ${esc(sk.std)}</p><h1 tabindex="-1">${esc(sk.t)}</h1></header>
  ${kcSteps(c, sk)}${kcWarm(c, sk)}<div id="kc-learn">
  ${typeof k12VidBand === 'function' ? k12VidBand(c, sk) : ''}
  ${mhLearn(sk) || `<section class="band k12-learn" aria-labelledby="k12l"><div class="row" style="justify-content:space-between"><h2 id="k12l" class="h3">Learn it</h2><button class="btn sm quiet" data-act="k12Read" data-t="${esc(k12ReadText(sk))}">${ico('speaker')} Read aloud</button></div>
    <p class="k12-big">${k12Html(sk.learn)}</p>${sk.ex ? `<div class="k12-ex"><b>Example</b><p>${k12Html(sk.ex)}</p></div>` : ''}${sk.act ? `<div class="k12-act"><b>🧪 Try it at home</b><p>${k12Html(sk.act)}</p><p class="tiny muted">Do hands-on activities with an adult nearby. Never taste, heat or mix things unless an adult says it is safe.</p></div>` : ''}</section>`}
  ${kcTeach(sk)}${typeof kpSkill === 'function' ? kpSkill(c, sk) : ''}</div>${kcGuide(c, sk)}
  <section class="band" id="kc-prac"><h2 class="h3">Practice on your own</h2><div class="row k12-go"><button class="btn st-big" data-act="k12Start" data-k="${esc(key)}">${ico('play')}<span>${r ? 'Practice again' : 'Start practice'}</span></button>
    ${r ? `<span class="small muted">Best ${r.best}% · ${r.tries} set${r.tries === 1 ? '' : 's'} done ${k12Stars(r.stars)}</span>` : `<span class="small muted">${sk.read ? 'Read a short passage and answer the questions' : '10 questions'}. Use a hint any time.</span>`}</div></section>
  ${kcHome(c, sk)}${typeof PV.k12t === 'function' ? `<section class="band" id="kc-test"><h2 class="h3">Test your knowledge</h2><p>${ktBadge(ktRec(c.cid, sk.id)) ? `<b>${esc(ktBadge(ktRec(c.cid, sk.id)))}</b> ` : ''}One activity, then 5 questions. 80% passes and opens the next class.</p><a class="btn" href="#k12t/${key}">Test your knowledge</a></section>` : ''}
  <nav class="row k12-pn noprint" aria-label="Other skills">${i > 0 ? `<a class="btn quiet sm" href="#k12/${c.cid}/${list[i - 1].id}">← ${esc(list[i - 1].t)}</a>` : ''}${i < list.length - 1 ? `<a class="btn quiet sm" href="#k12/${c.cid}/${list[i + 1].id}">${esc(list[i + 1].t)} →</a>` : ''}</nav>
  </div>`;
}
A.k12Read = b => k12Say(b.dataset.t);
A.k12Start = b => { if (typeof k12vStop === 'function') k12vStop(); const [cid, sid] = b.dataset.k.split('/'), c = k12Parse(cid), sk = c && k12Skills(c.g, c.sub).find(x => x.id === sid); if (!sk || ktPre(cid, sid)) return;
  const items = k12Set(sk); if (!items.length) { toast('This practice set could not be made. Please try again.'); return; }
  K12S = {key:b.dataset.k, cid, sid, items, i:0, view:null, picks:[], ok:[], hints:[], typed:'', show:false, done:false};
  redraw(); k12Focus(); };
const k12Focus = () => setTimeout(() => { const h = $('#main .k12-q h2, #main .k12-res h2'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({preventScroll:false}); } }, 20);

function k12Run(c, sk){
  const T = K12S, n = T.items.length;
  if (T.done && T.view == null) return k12Results(c, sk);
  const k = T.view != null ? T.view : T.i, it = T.items[k], ans = T.picks[k] != null, ro = T.view != null;
  const score = T.ok.filter(Boolean).length;
  const pass = it.passage ? `<details class="passage k12-passage" ${k === 0 || !ans ? 'open' : ''}><summary><b>${esc(it.passage.title)}</b> <span class="small muted">(passage)</span></summary>
    <div class="k12-ptext">${it.passage.text.split('\n').map(p => `<p>${k12Html(p)}</p>`).join('')}</div>
    <button class="btn sm quiet" data-act="k12Read" data-t="${esc(k12Speak(it.passage.title + '. ' + it.passage.text))}">${ico('speaker')} Read the passage aloud</button></details>` : '';
  const sayQ = it.hear || it.spell ? '' : k12Speak((it.say || it.q) + (it.typed ? '' : '. ' + it.ch.map((x, j) => 'ABCD'[j] + ': ' + k12Plain(x)).join('. ')));
  let body;
  if (it.typed) {
    const v = ans ? T.picks[k] : T.typed;
    body = `<form class="row k12-type" data-k12form="1"><label for="k12In">Your answer</label><input id="k12In" name="v" inputmode="${/[a-z]/i.test(it.ans) ? 'text' : 'decimal'}" autocomplete="off" spellcheck="false" maxlength="40" value="${esc(v || '')}" ${ans ? 'disabled' : ''}><button class="btn" ${ans ? 'disabled' : ''}>Check</button></form>
      <p class="tiny muted">${it.spell ? 'Type the word. Capital letters do not matter.' : 'Type a number. Use - or − for negative numbers and / for fractions, like 3/4.'}</p>`;
  } else {
    body = `<div class="opts k12-opts" role="group" aria-label="Answer choices">${it.ch.map((x, j) => { const cls = ans ? (j === it.a ? 'right' : j === T.picks[k] ? 'wrong' : '') : '';
      return `<button class="opt ${cls}" data-act="k12Pick" data-j="${j}" ${ans ? 'disabled' : ''}><span class="k">${'ABCD'[j]}</span><span>${k12Html(x)}</span></button>`; }).join('')}</div>`;
  }
  const ok = T.ok[k], rightTxt = it.typed ? k12Minus(it.ans) : k12Plain(it.ch[it.a]);
  return `<div class="band qbox k12-q">
    <div class="row" style="justify-content:space-between"><span class="muted small">${esc(sk.t)} · Question ${k + 1} of ${n}${ro ? ' · looking back' : ''}</span><span class="muted small">${score} correct so far</span></div>
    ${meter(Math.round(100 * T.picks.filter(x => x != null).length / n))}
    ${pass}
    ${it.pic ? `<div class="k12-pic">${it.pic}</div>` : ''}
    ${it.spell ? `<div class="k12-hear"><button class="btn" data-act="k12Read" data-t="${esc(it.spell.w + '. ' + it.spell.sen + ' ' + it.spell.w + '.')}">${ico('speaker')} Hear the word</button></div><p class="k12-sen big">${it.spell.emo ? `<span aria-hidden="true">${it.spell.emo}</span> ` : ''}${esc(k12Blank(it.spell.sen, it.spell.w))}</p>` : ''}
    ${it.hear ? `<div class="k12-hear"><button class="btn" data-act="k12Read" data-t="${esc(it.hear)}">${ico('speaker')} Hear the word</button>${T.show || ans ? ` <span class="k12-shown">The word is <b>${esc(it.hear)}</b></span>` : ` <button class="btn sm quiet" data-act="k12Show">I can't hear it: show the word</button>`}</div>` : ''}
    <h2 class="k12-qt">${k12Html(it.q)}</h2>
    ${sayQ ? `<button class="btn sm quiet k12-say" data-act="k12Read" data-t="${esc(sayQ)}">${ico('speaker')} Read the question aloud</button>` : ''}
    ${body}
    ${!ans ? `<div class="k12-hint">${T.hints[k] ? `<p class="fb k12-hinttext" role="status"><b>Hint:</b> ${k12Html(it.hint || 'Read the question again slowly. Cross out the choices you know are wrong.')}</p>` : `<button class="btn sm ghost" data-act="k12Hint">Show a hint</button>`}</div>` : ''}
    ${ans ? `<div class="fb ${ok ? 'good' : 'bad'}" role="status"><b>${ok ? ['Correct!', 'Great job!', 'You got it!', 'Nice work!'][k % 4] : 'Not quite.'}</b> ${ok ? '' : `The answer is <b>${k12Html(rightTxt)}</b>${/[.!?]$/.test(rightTxt) ? '' : '.'}`}${mhAnswer(it, sk, T.picks[k], ok) || (it.why ? `<p style="margin:8px 0 0">${k12Html(it.why)}</p>` : '')}${typeof exK12 === 'function' ? exK12(it, sk, T.picks[k]) : ''}</div>` : ''}
    <div class="row k12-nav">
      <button type="button" class="btn quiet" data-act="k12Prev" data-qb="prev" ${k === 0 ? 'disabled' : ''}>Previous</button>
      ${ro ? `<button type="button" class="btn" data-act="k12Fwd" data-qb="next">${k + 1 >= (T.done ? n : T.i) ? (T.done ? 'Back to results' : 'Back to my question') : 'Next'}</button>`
        : ans ? `<button class="btn" data-act="k12Next" id="k12next" data-qb="next">${k + 1 === n ? 'See my results' : 'Next question'}</button>` : ''}
      <a class="btn ghost sm" href="#k12/${c.cid}" data-act="k12Quit">Stop</a></div>
    <p class="tiny muted kbd">Tip: on a keyboard, press A, B, C or D to answer, P for previous and N for next.</p>
  </div>`;
}
function k12Answer(ok, pick){
  const T = K12S; if (!T || T.done || T.view != null || T.picks[T.i] != null) return;
  T.picks[T.i] = pick; T.ok[T.i] = ok; T.show = false; redraw();
  setTimeout(() => { const nx = $('#k12next'); if (nx) nx.focus(); }, 30);
}
A.k12Pick = b => { const T = K12S; if (!T) return; const it = T.items[T.i]; k12Answer(+b.dataset.j === it.a, +b.dataset.j); };
A.k12Hint = () => { const T = K12S; if (!T) return; T.hints[T.view != null ? T.view : T.i] = 1; redraw(); };
A.k12Show = () => { if (K12S) { K12S.show = true; redraw(); } };
A.k12Prev = () => { const T = K12S; if (!T) return; const k = T.view != null ? T.view : (T.done ? T.items.length : T.i); if (k <= 0) return; T.view = k - 1; redraw(); k12Focus(); };
A.k12Fwd = () => { const T = K12S; if (!T || T.view == null) return; const lim = T.done ? T.items.length : T.i; T.view = T.view + 1 >= lim ? null : T.view + 1; redraw(); k12Focus(); };
A.k12Quit = b => { K12S = null; const h = b && b.getAttribute && b.getAttribute('href'); if (h) location.hash = h; };
A.k12Next = () => { const T = K12S; if (!T || T.picks[T.i] == null) return; T.typed = '';
  if (T.i + 1 >= T.items.length) { T.done = true; k12Finish(); } else T.i++;
  redraw(); k12Focus(); };
A.k12Again = () => { const T = K12S; if (!T) return; A.k12Start({dataset:{k:T.key}}); };
A.k12Review = b => { const T = K12S; if (!T) return; T.view = +b.dataset.k; redraw(); k12Focus(); };
document.addEventListener('submit', e => {
  const f = e.target; if (!f.dataset || !f.dataset.k12form) return; e.preventDefault();
  const T = K12S; if (!T || T.done) return; const it = T.items[T.i], v = String(new FormData(f).get('v') || '').trim();
  if (!v) { toast('Type an answer first.'); return; }
  k12Answer(k12TypedOK(it, v), v);
});
document.addEventListener('input', e => { if (e.target && e.target.id === 'k12In' && K12S) K12S.typed = e.target.value; });
document.addEventListener('keydown', e => {
  if (!location.hash.startsWith('#k12/') || !K12S || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey || document.querySelector('.modal')) return;
  const key = e.key.toLowerCase(), n = 'abcd'.indexOf(key);
  const b = n >= 0 ? document.querySelectorAll('#main .k12-opts .opt')[n] : key === 'p' ? $('#main [data-qb=prev]') : key === 'n' ? $('#main [data-qb=next]') : null;
  if (b && !b.disabled) { e.preventDefault(); b.click(); }
});

function k12Finish(){
  const T = K12S, c = k12Parse(T.cid), sk = k12Skills(c.g, c.sub).find(x => x.id === T.sid), n = T.items.length, sc = T.ok.filter(Boolean).length, p = Math.round(100 * sc / n);
  const stars = p === 100 ? 3 : p >= 80 ? 2 : 1, w = k12Who(), P = k12P(w), key = T.cid + ':' + T.sid, r = P.sk[key] || {best:0, stars:0, tries:0};
  const was = r.best >= 80; gtOld();
  P.sk[key] = {best:Math.max(r.best, p), stars:Math.max(r.stars, stars), tries:r.tries + 1, last:p, date:new Date().toISOString()};
  T.result = {p, sc, n, stars, newMaster:!was && p >= 80};
  if (typeof kpSet === 'function') kpSet(T);
  log(`Pre-K to 12 practice: ${sk ? sk.t : T.sid} (${k12CName(c.g, c.sub)}) ${p}%`);
  save();
}
function k12Results(c, sk){
  const T = K12S, R = T.result || {p:0, sc:0, n:T.items.length, stars:1}, list = k12Skills(c.g, c.sub), nx = k12Next(c.g, c.sub);
  const msg = R.p === 100 ? 'Perfect practice! You are ready for the test.' : R.p >= 80 ? 'Great work! You are ready for the test.' : R.p >= 50 ? 'Good try. Look at the ones you missed, then practice again to reach 80%.' : 'Keep going. Read Learn it again, use the hints, and try another set.';
  return `<div class="band qbox k12-res">
    <h2>Practice set complete</h2><p class="muted">${esc(sk.t)}</p>
    <div class="k12-resrow"><div class="score">${R.sc}/${R.n}</div>${k12Stars(R.stars)}</div>
    <p>${R.p}% correct. ${msg}</p>
    <div class="row"><button class="btn${R.p >= 80 ? ' quiet' : ''}" data-act="k12Again">Practice again</button>${R.p >= 80 && typeof PV.k12t === 'function' ? `<a class="btn" href="#k12t/${c.cid}/${sk.id}" data-act="k12Quit">Test your knowledge</a>` : ''}${nx && nx.id !== sk.id && !ktPre(c.cid, nx.id) ? `<a class="btn quiet" href="#k12/${c.cid}/${nx.id}" data-act="k12Quit">Next skill: ${esc(nx.t)}</a>` : ''}<a class="btn ghost" href="#k12/${c.cid}" data-act="k12Quit">Back to the course</a></div>
    <h3 class="h4" style="margin-top:18px">Go back through every question</h3>
    <ol class="k12-revlist">${T.items.map((it, k) => `<li class="${T.ok[k] ? 'ok' : 'no'}"><button class="linkbtn" data-act="k12Review" data-k="${k}"><span class="k12-mark" aria-hidden="true">${T.ok[k] ? '✓' : '✗'}</span> ${esc(k12Plain(it.hear ? 'Sight word: ' + it.hear : it.spell ? 'Spell: ' + it.spell.w : it.q).slice(0, 110))}</button> <span class="sr">${T.ok[k] ? 'correct' : 'missed'}</span></li>`).join('')}</ol>
  </div>`;
}

/* ---------- Certificate of completion ---------- */
function k12Cert(c){
  const w = k12Who(), st = k12CourseStat(c.g, c.sub, w), nm = k12WhoName(w);
  if (!st.done) {
    const left = k12Skills(c.g, c.sub).filter(x => !k12Mastered(c.cid, x.id, w));
    return `<div class="k12" data-ct>${k12Back('#k12/' + c.cid, k12CName(c.g, c.sub))}<section class="band"><h1 tabindex="-1">Certificate of completion</h1>
      <p>Pass every class in ${esc(k12CName(c.g, c.sub))} (80% or better) to earn your McLearn Media certificate of completion. ${st.m} of ${st.n} done, ${left.length} to go:</p>
      <ul>${left.map(x => `<li><a href="#k12/${c.cid}/${x.id}">${esc(x.t)}</a></li>`).join('')}</ul></section></div>`;
  }
  const d = new Date(st.done), date = d.toLocaleDateString('en-US', {year:'numeric', month:'long', day:'numeric'}), code = 'K12-' + c.cid.toUpperCase() + '-' + st.done.slice(0, 10).replace(/-/g, '');
  return `<div class="k12" data-ct>${k12Back('#k12/' + c.cid, k12CName(c.g, c.sub))}
  <div class="row noprint k12-certbar"><h1 tabindex="-1" class="h3" style="margin:0">Your certificate</h1><button class="btn" data-act="print">Print or save as PDF</button></div>
  ${w === 'me' ? `<form class="row noprint k12-namef" data-k12name="1"><label for="k12nm">Name on the certificate</label><input id="k12nm" name="n" maxlength="60" value="${esc(nm)}" autocomplete="name"><button class="btn quiet sm">Save name</button></form>` : `<p class="small muted noprint">The name comes from this child's profile in <a href="#homeschool">Homeschool</a>.</p>`}
  <article class="k12-cert" aria-label="Certificate of completion">
    <div class="k12-cert-in">
      <p class="k12-cert-brand">McLearn Media · Learning Headquarters</p>
      <h2 class="k12-cert-title">Certificate of Completion</h2>
      <p class="k12-cert-small">This certificate is presented to</p>
      <p class="k12-cert-name">${esc(nm || 'Learner')}</p>
      <p class="k12-cert-small">for completing the McLearn Pre-K to 12 Practice course</p>
      <p class="k12-cert-course">${esc(k12CName(c.g, c.sub))}</p>
      <p class="k12-cert-small">by passing all ${st.n} classes with a score of 80% or better on each. Practice stars: ${st.st} of ${st.n * 3}.</p>
      <div class="k12-cert-foot"><div><b>${esc(date)}</b><small>Date completed</small></div><div><b>${esc(code)}</b><small>Certificate number</small></div><div><b>McLearn Media</b><small>Learning Headquarters</small></div></div>
      <p class="k12-cert-disc">A record of finished practice in McLearn Media's Pre-K to 12 Practice Center. It is not school credit, a grade placement, a report card or an official record, and McLearn Media is not an accredited school. Skills follow the Common Core State Standards as a reference.</p>
    </div></article>
  <section class="band noprint"><h2 class="h4">Classes passed</h2><ol class="k12-certlist">${k12Skills(c.g, c.sub).map(x => { const t = ktRec(c.cid, x.id, w), r = t && t.best >= 80 ? t : k12Rec(c.cid, x.id, w); return `<li>${esc(x.t)} <small class="muted">(${esc(x.std)}, best ${t && t.best >= 80 ? 'class test' : 'practice'} ${r ? r.best : 0}%)</small></li>`; }).join('')}</ol></section>
  </div>`;
}
document.addEventListener('submit', e => {
  const f = e.target; if (!f.dataset || !f.dataset.k12name) return; e.preventDefault();
  const s = k12Store(); s.names.me = String(new FormData(f).get('n') || '').trim().slice(0, 60); save(); redraw(); toast('Name saved.');
});
/* Test hook, used by tests/run33-k12.js only (?k12test): exposes the engine's names on window. */
if (/[?&]k12test\b/.test(location.search)) {
  const T = {K12_GRADES, k12Subs, k12Skills, k12Set, k12TypedOK, k12Norm, k12Val, k12P, PV, save, hsSet};
  Object.keys(T).forEach(k => { window[k] = T[k]; });
  Object.defineProperty(window, 'K12S', {get:() => K12S, set:v => { K12S = v; }, configurable:true});
  Object.defineProperty(window, 'S', {get:() => S, configurable:true});
  window.__kpq = () => KPQ;
  window.__k12hook = true;
}
