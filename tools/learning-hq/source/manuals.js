/* ===================== Printable manuals (manuals.js) =====================
   Three books, built on the device and opened in the Print window (print or save as PDF) or downloaded:
   - User guide: how to use the app (from GUIDE and FAQ in help.js).
   - Student manual: every lesson to read and write in, with a glossary and a final practice test. No answers inside.
   - Instructor manual: the same lessons in the same order: a timed plan, teaching notes and every answer with reasons.
   Every course has both: #manual-<slug>. Languages and K-12 subjects are turned into the same shape by mnLang and
   mnK12: #manuals/lang-<id> and #manuals/k12-<grade>-<subject>. #manuals lists them all. Open to everyone.
   Questions are picked with a fixed seed, so the two manuals always match, whatever day they are printed. */
I.manuals = '<path d="M4 5a2 2 0 0 1 2-2h13v15H6a2 2 0 0 0-2 2z"/><path d="M4 20a2 2 0 0 0 2 2h13v-4M8 7h7M8 11h5"/>';
const MN = {part:{}};
const mnTxt = s => esc(String(s == null ? '' : s));
const mnMain = l => typeof mainText === 'function' ? mainText(l) : l.content;

/* ---------- One shape for every kind of course ---------- */
function mnItem(c, q){ const x = q.p && c.passages && c.passages[q.p];
  return {q:mnTxt(q.q), ch:q.choices.map(mnTxt), a:q.answer, why:mnTxt(q.explanation), steps:(q.steps || []).map(mnTxt), not:(q.whyNot || []).filter(w => w && w[1] && w[0] !== q.choices[q.answer]).map(w => [mnTxt(w[0]), mnTxt(w[1])]), psg:x ? {title:x.title, html:psgBody(x.text)} : null}; }
function mnPick(c, n){
  const cats = {}, pick = [], pool = (c.questions || []).filter(q => !q.p);
  pool.forEach(q => (cats[q.category || 'General'] = cats[q.category || 'General'] || []).push(q));
  const ks = Object.keys(cats); ks.forEach(k => cats[k] = kShuffle(cats[k], c.id + k));
  for (let r = 0; pick.length < Math.min(n, pool.length); r++) ks.forEach(k => { if (pick.length < n && cats[k][r]) pick.push(cats[k][r]); });
  return pick;
}
function mnCourse(c){
  const us = (c.units || [{title:'Lessons'}]).map((u, k) => ({title:u.title, summary:u.summary || '', lessons:unitLessons(c, k)}));
  let n = 0;
  return {key:c.slug, title:c.title, about:paras(c.description), goals:(c.objectives || []).slice(), legal:c.legalNotice || '', publisher:c.publisher || '', kit:c.slug, home:`#course-${c.slug}`,
    units:us.map(u => ({title:u.title, summary:u.summary, lessons:u.lessons.map(l => { const T = l.teach || {}; return {n:++n, title:l.title, goal:l.objective || '', legal:l.legal || '', talk:T.talk || '', body:paras(mnMain(l)), example:l.example ? paras(l.example) : '', example2:T.example2 ? paras(T.example2) : '', deeper:l.deeper ? paras(l.deeper) : '',
      ideas:keyIdeas(l, 6).map(mnTxt), terms:(l.terms || []).map(t => [t.t, t.d]), practice:(l.practice || []).map(p => ({task:paras(p.task), answer:paras(p.answer)})), apply:l.apply ? paras(l.apply) : '', items:(l.quiz || []).map(q => mnItem(c, q)), sources:l.sources || []}; })})),
    final:mnPick(c, 40).map(q => mnItem(c, q)), written:c.written || []};
}
const mnStar = s => String(s || '').replace(/\*([^*\n]+)\*/g, '“$1”').replace(/([^\n|])\n\|/g, '$1\n\n|').replace(/(\|[^\n]*)\n(?!\||\n)/g, '$1\n\n');
function mnLang(id, d){
  const m = lgMeta(id), inst = lgInst(id), t = o => o ? (o[inst] != null ? o[inst] : o.en != null ? o.en : o.es || '') : '', nm = m.name[inst === 'es' ? 1 : 0], all = d.units.flatMap(u => u.lessons.flatMap(l => l.items));
  const say = it => it.t + (it.r ? ` (${it.r})` : '');
  let n = 0;
  return {key:'lang-' + id, title:`${nm} for beginners`, about:`<p>${mnTxt(t(d.about) || t(d.tagline))}</p>`, goals:d.units.map(u => t(u.summary)).filter(Boolean), legal:'Levels follow the CEFR as a guide only. McLearn does not award CEFR levels or a language certificate.', publisher:'', home:'#lang/' + id,
    units:d.units.map(u => ({title:t(u.title), summary:t(u.summary), lessons:u.lessons.map(l => {
      const bank = kShuffle(l.items, l.id), ask = bank.slice(0, 5), write = bank.slice(5, 10);
      const items = ask.map((it, k) => { const right = t(it.m), wrong = [...new Set(kShuffle(l.items.concat(all.slice(0, 60)), l.id + k).map(x => t(x.m)))].filter(x => x !== right).slice(0, 3), ch = kShuffle([right, ...wrong], l.id + 'c' + k);
        return {q:`What does “${mnTxt(say(it))}” mean?`, ch:ch.map(mnTxt), a:ch.indexOf(right), why:`“${mnTxt(say(it))}” means “${mnTxt(right)}”.`, steps:[], not:[]}; })
        .concat(write.map(it => ({q:`Write this in ${mnTxt(nm)}: “${mnTxt(t(it.m))}”`, typed:true, ans:mnTxt(say(it)), why:'', steps:[], not:[]})));
      return {n:++n, title:t(l.title), goal:t(l.goal), talk:'', body:paras(mnStar(t(l.note))), example:`<p class="small">${mnTxt(t(l.scene))}</p>${l.dialog.map(x => `<p><b>${mnTxt(x[0])}:</b> ${mnTxt(x[1])}<br><span class="muted small">${x.slice(2).map(v => typeof v === 'string' ? mnTxt(v) : mnTxt(t(v))).filter(Boolean).join('<br>')}</span></p>`).join('')}`,
        ideas:[`Say each word and phrase out loud, slowly, then at normal speed.`, `Act out the conversation in pairs. Then switch parts.`], terms:l.items.map(it => [say(it), t(it.m)]), termHead:'Words and phrases',
        practice:[{task:'<p>Cover the meanings. Say each word or phrase out loud. Put a check mark next to the ones you know.</p>', answer:'<p>Listen for clear, steady speech. A learner is ready to move on when they can say most of the list without looking.</p>', lines:0}, {task:'<p>Write a short conversation of your own. Use at least three phrases from this lesson.</p>', answer:'<p>Answers will be different. Look for three phrases from the lesson that make sense together.</p>'}], apply:'', items, sources:[]}; })})), final:[], written:[]};
}
function mnSeeded(seed, fn){ const r = Math.random; Math.random = kSeed(seed); try { return fn(); } finally { Math.random = r; } }
function mnK12(g, sub){
  const sk = k12Skills(g, sub), units = [], cid = `${g}-${sub}`, H = s => k12Html(s); let n = 0;
  for (let k = 0; k < sk.length; k += 6) units.push({title:`Skills ${k + 1} to ${Math.min(k + 6, sk.length)}`, summary:'', lessons:sk.slice(k, k + 6).map(x => {
    const set = mnSeeded(cid + x.id, () => k12Set(x)), items = set.map(it => { const o = {steps:[], not:[], why:H(it.why || ''), pic:it.pic || '', hint:H(it.hint || ''), psg:it.passage ? {title:it.passage.title, html:it.passage.text.split('\n').map(p => `<p>${H(p)}</p>`).join('')} : null};
      if (it.spell) return {...o, q:`Listen to your helper say the word. Spell it. <span class="muted">${mnTxt(k12Blank(it.spell.sen, it.spell.w))}</span>`, typed:true, ans:mnTxt(it.ans), read:it.spell.w};
      if (it.hear) return {...o, q:'Listen to your helper read a word. Circle the word you hear.', ch:it.ch.map(H), a:it.a, read:it.hear};
      return {...o, q:H(it.q), ...(it.typed ? {typed:true, ans:H(it.ans)} : {ch:it.ch.map(H), a:it.a})}; });
    return {n:++n, title:k12Plain(x.t), goal:'', std:x.std || '', talk:'', body:String(x.learn || '').split('\n').filter(Boolean).map(p => `<p>${H(p)}</p>`).join(''), example:x.ex ? `<p>${H(x.ex)}</p>` : '', ideas:String(x.learn || '').split('\n').filter(Boolean).map(H), terms:[], practice:x.act ? [{task:`<p>${H(x.act)}</p>`, answer:'<p>Answers will be different. Ask the learner to explain what they did and why.</p>'}] : [], apply:'', items, sources:[]}; })});
  return {key:'k12-' + cid, title:k12CName(g, sub), about:`<p>${sk.length} skills for ${mnTxt(k12GName(g))}. Each one has a short lesson, an example and practice.</p>`, goals:sk.map(x => k12Plain(x.t)), legal:'States set their own standards. Check your state’s version. This is practice, not school credit.', publisher:'', home:'#k12/' + cid, k12:true, units, final:[], written:[]};
}

/* ---------- Pieces of the books ---------- */
const MN_CSS = `:root{--ink:#1d1a17;--text:#1d1a17;--muted:#5f574f;--line:#9e948a;--brand:#8a3a1a;--brand-ink:#fff;--brand-soft:#f6e5db;--brand-deep:#5c2410;--surface:#fff;--card:#fff;--bg:#fff;--gold:#c98a1b}
svg{max-width:100%}img{max-width:100%}.mcover{text-align:center;min-height:8.4in;display:flex;flex-direction:column;justify-content:center;border:3px solid #8a3a1a;border-radius:14px;padding:30px}.mcover h1{font-size:2.5em}.mcover .kind{letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:#8a3a1a}.mcover .own{margin-top:50px;line-height:2.6}
.toc{columns:2;column-gap:30px;font-size:.88em}.toc h3{margin-top:.2em;break-after:avoid}.toc ol{margin:.2em 0 1em;padding-left:2em}.toc li{break-inside:avoid}.toc section{margin:0}
.mles h1{margin-bottom:.2em}.goal{background:#faf0e8;border-left:5px solid #8a3a1a;padding:8px 14px;break-inside:avoid}.warn{border:1px solid #9e948a;padding:6px 12px;font-size:.85em}.ask{margin:0 0 14px;break-inside:avoid}.ask ol{margin:4px 0}.key li{margin-bottom:8px}.key ul{margin:3px 0;font-size:.88em}.psgx{border:1px solid #9e948a;border-radius:8px;padding:6px 16px;margin:12px 0;font-size:.95em}
.plan td:first-child{width:21%;font-weight:700}.plan p{margin:.2em 0}.plan ol,.plan ul{margin:.2em 0;padding-left:1.4em}.anskey{border:1px solid #8a3a1a;border-radius:8px;padding:2px 16px 8px;margin-top:14px}.src{font-size:.75em;color:#5f574f;overflow-wrap:anywhere}.ck{list-style:none;padding-left:.4em}.done{margin-top:14px;font-weight:700}
.pic-s{display:inline-block;max-width:100%;margin:4px 0}h2,h3{break-after:avoid}.sr{position:absolute;left:-9999px}
@page{@bottom-center{content:counter(page);font:9pt sans-serif;color:#5f574f}}`;
/* Pictures and charts keep their own look: copy just those style rules from the app. */
function mnStyles(){ let out = ''; try { [...document.styleSheets].forEach(s => { let R; try { R = s.cssRules; } catch (e) { return; } [...R].forEach(r => { if (r.selectorText && /\.(k12-(pic|em|ten|w|sen|fr|bar|clock|coin|num|grid|dot|shape)|ch(art|t)|psg|viz)/.test(r.selectorText) && !/data-theme/.test(r.selectorText)) out += r.cssText; }); }); } catch (e) {} return out; }
const mnHTML = (title, body) => kitHTML(title, `<style>${mnStyles()}${MN_CSS}</style>${body}`);
const mnCover = (M, kind, line, who) => `<section class="mcover"><p class="kind">${esc(CONTACT.org)}</p><div class="mark" aria-hidden="true">M</div><h1>${esc(M.title)}</h1><p class="lead"><b>${kind}</b></p>${line ? `<p>${esc(line)}</p>` : ''}<p class="own">${who.map(w => kBlank(w, 16)).join('<br>')}</p><p class="tiny">${esc(CONTACT.org)} · ${esc(CONTACT.unit)} · ${esc(CONTACT.city)}<br>${esc(CONTACT.web)} · ${esc(CONTACT.email)} · ${esc(CONTACT.phone)}</p></section>`;
const mnFoot = M => `<p class="docfoot">${esc(CONTACT.org)} · ${esc(CONTACT.unit)} · ${esc(CONTACT.web)}<br>${M.publisher ? `Independent study material, not affiliated with or endorsed by ${esc(M.publisher)}. ` : ''}Free to print and copy for learning and teaching. Not a certification, license or academic credit.</p>`;
const mnUnits = (M, part) => part === 'all' ? M.units.map((u, k) => [u, k]) : [[M.units[+part], +part]];
const mnToc = (M, part) => `<div class="toc">${mnUnits(M, part).map(([u, k]) => `<section><h3>${M.units.length > 1 ? `Unit ${k + 1}: ` : ''}${esc(u.title)}</h3><ol start="${u.lessons[0] ? u.lessons[0].n : 1}">${u.lessons.map(l => `<li>${esc(l.title)}</li>`).join('')}</ol></section>`).join('')}</div>`;
const mnPic = it => it.pic ? `<div class="pic-s">${it.pic}</div>` : '';
/* Questions with room to answer. A passage prints once, above its questions. */
function mnAsk(items){ let last = ''; return items.map((it, k) => { const p = it.psg && it.psg.title !== last ? `<div class="psgx"><h3>${esc(it.psg.title)}</h3>${it.psg.html}</div>` : ''; last = it.psg ? it.psg.title : last;
  return `${p}<div class="ask"><b>${k + 1}.</b> ${it.q}${mnPic(it)}${it.typed ? '<p>Answer: <span class="u" style="min-width:16em"></span></p>' : `<ol type="A">${it.ch.map(x => `<li>${x}</li>`).join('')}</ol>`}</div>`; }).join(''); }
/* The reason, without repeating the answer it follows. */
const mnWhy = it => { const a = it.typed ? it.ans : it.ch[it.a], w = String(it.why || ''), r = w.startsWith(a) ? w.slice(a.length).replace(/^[\s.,;:]+/, '') : w; return !r ? '' : (/[.!?]$/.test(a) ? ' ' : '. ') + r[0].toUpperCase() + r.slice(1); };
const mnKey = items => `<ol class="key">${items.map(it => `<li>${it.read ? `<i>Read aloud: “${esc(it.read)}.”</i> ` : ''}<b>${it.typed ? it.ans : `${LET[it.a]}. ${it.ch[it.a]}`}</b>${mnWhy(it)}${it.steps.length ? `<ul>${it.steps.map(s => `<li>${s}</li>`).join('')}</ul>` : ''}${it.not.length ? `<ul>${it.not.map(w => `<li>Why not “${w[0]}”? ${w[1]}</li>`).join('')}</ul>` : ''}</li>`).join('')}</ol>`;
const mnGloss = (M, part) => { const seen = new Set(), T = mnUnits(M, part).flatMap(([u]) => u.lessons).flatMap(l => l.terms).filter(t => { const k = String(t[0]).toLowerCase(); return !seen.has(k) && seen.add(k); }).sort((a, b) => String(a[0]).localeCompare(String(b[0])));
  return T.length ? `<section class="page"><h1>Glossary</h1><table><tbody>${T.map(t => `<tr><td style="width:32%"><b>${esc(t[0])}</b></td><td>${esc(t[1])}</td></tr>`).join('')}</tbody></table></section>` : ''; };
const mnUnitHead = (M, u, k) => M.units.length > 1 ? `<p class="muted small">Unit ${k + 1}: ${esc(u.title)}</p>` : '';
const mnPart = (M, part) => part === 'all' ? '' : `Unit ${+part + 1}: ${M.units[+part].title}`;

/* ---------- Student manual ---------- */
function mnStudent(M, part){
  const U = mnUnits(M, part);
  return mnHTML(`${M.title}: student manual`, mnCover(M, 'Student Manual', mnPart(M, part), ['Name', 'Class or teacher', 'Start date']) + `
  <section class="page"><h1>Welcome</h1>${M.about}${M.legal ? `<p class="warn">${esc(M.legal)}</p>` : ''}
  <h2>How to use this manual</h2><ol><li>Read the goal first. It tells you what you will be able to do.</li><li>Read the lesson. Mark any part you do not understand.</li><li>Study the example. Then cover it and explain it in your own words.</li><li>Do the practice and the quick check. Write your answers here.</li><li>Check your answers in the app, or with your teacher. If you miss one, find out why. Then try it again.</li></ol>
  <p>You will find every lesson in the free app, with sound, slides and pictures: <b>${esc(CONTACT.web)}</b></p>
  ${M.goals.length ? `<h2>What you will learn</h2><ul>${M.goals.map(g => `<li>${esc(g)}</li>`).join('')}</ul>` : ''}</section>
  <section class="page"><h1>Contents</h1>${mnToc(M, part)}</section>
  <section class="page"><h1>My progress</h1><p>Check off each lesson. Circle how sure you feel.</p><table><thead><tr><th>Lesson</th><th style="width:6em">Date done</th><th style="width:11em">How sure am I?</th></tr></thead><tbody>${U.flatMap(([u]) => u.lessons).map(l => `<tr><td>☐ ${l.n}. ${esc(l.title)}</td><td></td><td class="small">Not yet · Almost · Got it</td></tr>`).join('')}</tbody></table></section>
  ${U.map(([u, k]) => u.lessons.map((l, i) => `<section class="page mles">${mnUnitHead(M, u, k)}${i === 0 && u.summary ? `<p class="box">${esc(u.summary)}</p>` : ''}<h1>${l.n}. ${esc(l.title)}</h1>
    ${l.goal ? `<p class="goal"><b>Goal:</b> ${esc(l.goal)}</p>` : ''}${l.legal ? `<p class="warn">${esc(l.legal)}</p>` : ''}
    ${l.talk ? `<h2>Let’s talk</h2>${paras(l.talk)}` : ''}<h2>Learn</h2>${l.body}
    ${l.example ? `<h2>Example</h2><div class="box">${l.example}</div>` : ''}${l.example2 ? `<h2>Another example</h2><div class="box">${l.example2}</div>` : ''}${l.deeper ? `<h2>Go deeper</h2>${l.deeper}` : ''}
    ${l.terms.length ? `<h2>${l.termHead || 'Key words'}</h2><table><tbody>${l.terms.map(t => `<tr><td style="width:${l.termHead ? 50 : 30}%"><b>${esc(t[0])}</b></td><td>${esc(t[1])}</td></tr>`).join('')}</tbody></table>` : ''}
    ${l.practice.length ? `<h2>Practice</h2>${l.practice.map((p, j) => `<div class="ask"><b>Task ${j + 1}</b>${p.task}${p.lines === 0 ? '' : kLines(5)}</div>`).join('')}` : ''}
    ${l.items.length ? `<h2>${M.k12 ? 'Try it' : 'Quick check'}</h2>${mnAsk(l.items)}` : ''}
    ${l.apply ? `<h2>Use it</h2>${l.apply}${kLines(5)}` : ''}
    <div class="ask"><h2>My notes</h2>${kLines(4)}<p class="done">☐ I finished this lesson.</p></div></section>`).join('')).join('')}
  ${part === 'all' && M.final.length ? `<section class="page"><h1>Final practice test</h1><p>${M.final.length} questions from the whole course. Try it without your notes. ${M.publisher ? 'This is practice. It is not an official test or score.' : ''}</p><p>${kBlank('Name', 13)} ${kBlank('Date', 8)}</p>${mnAsk(M.final)}<p class="score">Score: ______ / ${M.final.length}</p></section>` : ''}
  ${mnGloss(M, part)}${mnFoot(M)}`);
}

/* ---------- Instructor manual ---------- */
function mnTeacher(M, part){
  const U = mnUnits(M, part), k = kitSet(), T = +k.minutes || 60, m = {a:kMin(T, .1), b:kMin(T, .3), c:kMin(T, .2), d:kMin(T, .25), e:kMin(T, .15)}, flat = M.units.flatMap(u => u.lessons), nL = U.reduce((s, [u]) => s + u.lessons.length, 0);
  const plan = (l, u, uk) => { const pv = flat[l.n - 2], pq = pv && pv.items.find(x => !x.psg && !x.read && !x.pic), hard = l.terms.slice(0, 3).map(t => esc(t[0]));
    return `<section class="page mles">${mnUnitHead(M, u, uk)}<h1>${l.n}. ${esc(l.title)}</h1><p class="goal"><b>Goal:</b> ${l.goal ? esc(l.goal) : `The learner can do this skill alone and explain how: ${esc(l.title)}.`}${l.std ? ` <span class="small muted">Standard: ${esc(l.std)}</span>` : ''}</p>${l.legal ? `<p class="warn">${esc(l.legal)}</p>` : ''}
    <table class="plan"><tbody>
    <tr><td>Open<br><span class="small muted">${m.a} minutes</span></td><td>${pq ? `<p><b>Ask from last time:</b> ${pq.q}</p><p class="small">Answer: ${pq.typed ? pq.ans : pq.ch[pq.a]}</p>` : `<p>Ask, “What do you already know about ${esc(l.title)}?” Let learners write two things, then share.</p>`}</td></tr>
    <tr><td>Teach<br><span class="small muted">${m.b} minutes</span></td><td>${l.ideas.length ? `<ol>${l.ideas.map(x => `<li>${x}</li>`).join('')}</ol>` : l.body}${hard.length ? `<p class="small"><b>Say and explain these words first:</b> ${hard.join(', ')}</p>` : ''}</td></tr>
    <tr><td>Do it together<br><span class="small muted">${m.c} minutes</span></td><td>${l.example ? '<p>Read the example in the student manual. Stop after each step and ask, “Why did we do that?”</p>' : ''}${l.practice.length ? '<p>Do Task 1 as a group. Think out loud. Let pairs finish it.</p>' : '<p>Do the first two questions as a group. Think out loud.</p>'}</td></tr>
    <tr><td>On their own<br><span class="small muted">${m.d} minutes</span></td><td><p>${l.practice.length > 1 ? 'Learners do the other tasks in the student manual.' : 'Learners work on the questions in the student manual.'} Walk around. Ask, “How do you know?” Note who needs more help.</p></td></tr>
    <tr><td>Check and close<br><span class="small muted">${m.e} minutes</span></td><td><p>Go over the answers. For each miss, talk about why the other choice looked right. Then ask, “What is the one big idea from today?”</p></td></tr>
    <tr><td>Reach everyone</td><td><ul><li><b>More help:</b> read the lesson aloud, use one task, and work with a partner.</li><li><b>Learning English:</b> show the key words with pictures or objects. Let learners answer by pointing or drawing.</li><li><b>Ready for more:</b> have learners write a new question about this lesson and explain the answer.</li></ul></td></tr></tbody></table>
    <div class="anskey"><h2>Answers</h2>${l.practice.length ? l.practice.map((p, j) => `<p><b>Task ${j + 1}</b></p>${p.answer}`).join('') : ''}${l.items.length ? `<p><b>${M.k12 ? 'Try it' : 'Quick check'}</b></p>${mnKey(l.items)}` : ''}${l.apply ? '<p><b>Use it.</b> Answers will be different. Look for the lesson’s main idea, a real example and a clear reason.</p>' : ''}</div>
    ${l.sources.length ? `<p class="src"><b>Sources:</b> ${l.sources.map(s => `${esc(s[0])}${s[1] ? ` (${esc(s[1])})` : ''}`).join('; ')}</p>` : ''}<div class="ask"><h2>My teaching notes</h2>${kLines(3)}</div></section>`; };
  return mnHTML(`${M.title}: instructor manual`, mnCover(M, 'Instructor Manual', mnPart(M, part), ['Instructor', 'Class', 'Term']) + `
  <section class="page"><h1>Before you teach</h1><p class="warn"><b>This book has all the answers.</b> Keep it apart from the student manual during quizzes and tests.</p>${M.about}${M.legal ? `<p class="warn">${esc(M.legal)}</p>` : ''}
  <h2>How this manual works</h2><ul><li>It has the same lessons, in the same order, as the student manual. The question numbers match.</li><li>Each lesson has a plan for ${T} minutes, then every answer with the reason.</li><li>This book covers ${nL} lesson${nL === 1 ? '' : 's'}. With ${k.days} class${k.days == 1 ? '' : 'es'} a week, that is about ${Math.ceil(nL / (k.days || 2))} week${Math.ceil(nL / (k.days || 2)) === 1 ? '' : 's'}, plus time to review.</li></ul>
  <h2>Before the first class</h2><ul class="ck"><li>☐ Print a student manual for each learner.</li><li>☐ Read the first lesson. Do the practice yourself.</li><li>☐ Check that the facts, rules and test details still match the official source. Rules change.</li><li>☐ Ask learners what helps them learn, such as large print, extra time or sound.</li><li>☐ Try the app on the device you will use: ${esc(CONTACT.web)}</li></ul>
  <div class="ask"><h2>How to grade</h2><p class="small">These are only suggestions. Follow your program’s rules.</p><table><thead><tr><th>Part</th><th>What to look for</th><th class="num">Share</th></tr></thead><tbody><tr><td>Taking part</td><td>Comes ready, asks questions, helps others</td><td class="num">10%</td></tr><tr><td>Practice tasks</td><td>Tries every task and fixes mistakes</td><td class="num">30%</td></tr><tr><td>Quick checks</td><td>Right answers, and can say why</td><td class="num">30%</td></tr><tr><td>Final or project</td><td>Uses ideas from the whole course</td><td class="num">30%</td></tr></tbody></table></div></section>
  <section class="page"><h1>Contents</h1>${mnToc(M, part)}</section>
  ${U.map(([u, uk]) => u.lessons.map(l => plan(l, u, uk)).join('')).join('')}
  ${part === 'all' && M.final.length ? `<section class="page"><h1>Final practice test: answers</h1>${mnKey(M.final)}</section>` : ''}
  <section class="page"><h1>Class record</h1><p>${kBlank('Class', 14)} ${kBlank('Term', 8)}</p><table class="att"><thead><tr><th>Learner</th><th>Days here</th><th>Practice</th><th>Quick checks</th><th>Final</th><th>Notes</th></tr></thead><tbody>${'<tr><td style="width:32%"></td><td></td><td></td><td></td><td></td><td style="width:24%"></td></tr>'.repeat(+k.rows || 25)}</tbody></table></section>${mnFoot(M)}`);
}

/* ---------- User guide ---------- */
const mnUser = () => { const M = {title:'Learning Headquarters'};
  return mnHTML('McLearn Learning Headquarters: user guide', mnCover(M, 'User Guide', 'How to use the app', ['Name']) + `<section class="page"><h1>Contents</h1><ol>${GUIDE.map(g => `<li>${esc(g[1])}</li>`).join('')}<li>Questions and answers</li></ol></section>
  <section class="page">${GUIDE.map((g, k) => `<h2>${k + 1}. ${esc(g[1])}</h2><ol>${g[2].map(s => `<li>${esc(s)}</li>`).join('')}</ol>`).join('')}</section>
  <section class="page"><h1>Questions and answers</h1>${FAQ.map(f => `<div class="ask"><b>${esc(f[0])}</b><br>${esc(f[1])}</div>`).join('')}</section>${mnFoot(M)}`); };

/* ---------- Screens ---------- */
async function mnLoad(key){
  let m;
  if ((m = /^lang-([a-z]+)$/.exec(key)) && lgReady().some(l => l.id === m[1])) return mnLang(m[1], await lgLoad(m[1]));
  if ((m = /^k12-(.+)$/.exec(key)) && k12Parse(m[1])) { const p = k12Parse(m[1]); return k12Skills(p.g, p.sub).length ? mnK12(p.g, p.sub) : null; }
  const c = bySlug(key); if (!c) return null; await ensureFull(c); return mnCourse(c);
}
const mnRow = (kind, key, t) => `<div class="row"><button class="btn" data-act="mnPrint" data-k="${kind}" data-key="${esc(key)}">${tx('Print', 'Imprimir')}<span class="sr"> ${esc(t)}</span></button><button class="btn quiet" data-act="mnDl" data-k="${kind}" data-key="${esc(key)}">${tx('Download', 'Descargar')}<span class="sr"> ${esc(t)}</span></button></div>`;
function mnScreen(key, title, home, units){
  const p = MN.part[key] || 'all', nL = units.reduce((s, u) => s + u.n, 0), en = tx('', '<p class="small muted">Los manuales están en inglés.</p>');
  return `<p class="small"><a href="${home}">${esc(title)}</a> · <a href="#manuals">${tx('All manuals', 'Todos los manuales')}</a></p><h1 tabindex="-1">${esc(title)}: ${tx('manuals', 'manuales')}</h1>
  <p class="reading">${tx('Tap Print. To keep a file, choose Save as PDF in the Print window. If your phone does not print from here, tap Download and open the file.', 'Toca Imprimir. Para guardar un archivo, elige Guardar como PDF. Si tu teléfono no imprime desde aquí, toca Descargar y abre el archivo.')}</p>${en}
  ${units.length > 1 ? `<section class="sec band"><label for="mnp"><b>${tx('How much do you want?', '¿Cuánto quieres?')}</b></label> <select id="mnp" data-act="mnPart" data-key="${esc(key)}" style="width:100%;max-width:520px">${opt('all', p, tx(`Whole course (${nL} lessons)`, `Curso completo (${nL} lecciones)`))}${units.map((u, k) => opt(String(k), p, `${tx('Unit', 'Unidad')} ${k + 1}: ${u.title} (${u.n})`)).join('')}</select>${nL > 25 ? `<p class="small muted" style="margin:8px 0 0">${tx('The whole course is a big book: about 3 to 5 pages for each lesson. To save paper, print one unit at a time.', 'El curso completo es un libro grande: unas 3 a 5 páginas por lección. Para ahorrar papel, imprime una unidad a la vez.')}</p>` : ''}</section>` : ''}
  <section class="sec band"><h2>${tx('Student manual', 'Manual del estudiante')}</h2><p>${tx('Every lesson to read and write in: examples, key words, practice, quick checks and room for notes. No answers inside.', 'Cada lección para leer y escribir: ejemplos, palabras clave, práctica y espacio para notas. Sin respuestas.')}</p>${mnRow('student', key, 'student manual')}</section>
  <section class="sec band"><h2>${tx('Instructor manual', 'Manual del instructor')}</h2><p>${tx('The same lessons, with a timed plan for each one and every answer with the reason. Good for teachers, parents and tutors.', 'Las mismas lecciones, con un plan para cada una y todas las respuestas con la razón. Para maestros, padres y tutores.')}</p>${mnRow('teacher', key, 'instructor manual')}${bySlug(key) && FULL[bySlug(key).id] ? `<p class="small" style="margin-top:10px">${tx('Need handouts, quizzes or a certificate too?', '¿También necesitas hojas, pruebas o un diploma?')} <a href="#kit-${key}">${tx('Open the class kit', 'Abrir el kit de clase')}</a></p>` : ''}</section>`;
}
CV.manual = c => mnScreen(c.slug, c.title, '#course-' + c.slug, (c.units || [{title:'Lessons', lessons:c.lessons}]).map(u => ({title:u.title, n:u.lessons.length})));
PV.manuals = key => {
  const m = MN.cache && MN.cache.key === key ? MN.cache : null;
  if (m) return mnScreen(key, m.title, m.home, m.units.map(u => ({title:u.title, n:u.lessons.length})));
  const h = location.hash, back = `<p class="small"><a href="#manuals">${tx('All manuals', 'Todos los manuales')}</a></p>`;
  if (MN.err === key) { MN.err = ''; return back + `<h1 tabindex="-1">${tx('Manual not found', 'Manual no encontrado')}</h1><p class="note">${tx('This manual could not be opened. Check your connection, or pick another one.', 'No se pudo abrir este manual. Revisa tu conexión o elige otro.')}</p>`; }
  mnLoad(key).then(x => { if (x) MN.cache = x; else MN.err = key; }, () => { MN.err = key; }).then(() => { if (location.hash === h) redraw(); });
  return back + `<h1 tabindex="-1">${tx('Manuals', 'Manuales')}</h1><p class="muted" role="status">${tx('Opening…', 'Abriendo…')}</p>`;
};
V.manuals = () => { const fold = (t, L) => L.length ? `<details class="band sec"><summary><b>${esc(t)}</b> <span class="muted small">(${L.length})</span></summary><ul class="list">${L.map(x => `<li><a href="${x[0]}">${esc(x[1])}</a></li>`).join('')}</ul></details>` : '';
  return `<h1 tabindex="-1">${tx('Print a manual', 'Imprimir un manual')}</h1><p class="reading">${tx('Every course has a student manual and an instructor manual. Pick a group, then a course.', 'Cada curso tiene un manual del estudiante y un manual del instructor. Elige un grupo y luego un curso.')}</p>
  <section class="sec band"><h2>${tx('User guide', 'Guía del usuario')}</h2><p>${tx('How to use the app, with answers to common questions.', 'Cómo usar la aplicación, con respuestas a preguntas comunes (en inglés).')}</p>${mnRow('user', '', 'user guide')}</section>
  ${['academic', 'original', 'finance'].map(dv => fold(DIV[dv].short, courses.filter(c => c.division === dv).map(c => ['#manual-' + c.slug, c.title]))).join('')}
  ${fold(tx('World languages', 'Idiomas'), lgReady().map(l => ['#manuals/lang-' + l.id, l.name[typeof uiLang === 'function' && uiLang() === 'es' ? 1 : 0]]))}
  ${fold(tx('Kindergarten to grade 12', 'Kínder a 12.º grado'), K12_GRADES.flatMap(g => k12Subs(g).map(s => [`#manuals/k12-${g}-${s}`, k12CName(g, s)])))}
  <section class="sec band"><h2>${tx('Elementary lessons with pictures', 'Lecciones de primaria con imágenes')}</h2><p>${tx('These print from the Teacher’s desk: a plan, a worksheet and an answer key for each lesson.', 'Se imprimen desde el escritorio del maestro: un plan, una hoja y las respuestas de cada lección (en inglés).')}</p><a class="btn quiet" href="kids/#desk">${tx('Open the Teacher’s desk', 'Abrir el escritorio del maestro')}</a></section>`; };
async function mnMake(b){
  const kind = b.dataset.k, key = b.dataset.key, name = {student:'student-manual', teacher:'instructor-manual', user:'user-guide'}[kind];
  if (kind === 'user') return {name:'mclearn-user-guide.html', html:mnUser(), title:'User guide'};
  const M = MN.cache && MN.cache.key === key && !bySlug(key) ? MN.cache : await mnLoad(key); if (!M) return null;
  let p = MN.part[key] || 'all'; if (p !== 'all' && !M.units[+p]) p = 'all';
  return {name:`mclearn-${key}-${name}${p === 'all' ? '' : '-unit' + (+p + 1)}.html`, html:(kind === 'student' ? mnStudent : mnTeacher)(M, p), title:`${M.title}, ${name.replace('-', ' ')}`};
}
const mnGo = (b, fn) => { if (b.disabled) return; b.disabled = true; toast(tx('Making your manual…', 'Preparando tu manual…')); setTimeout(() => mnMake(b).then(x => { if (!x) throw new Error('none'); fn(x); }).catch(e => { console.error('manual', e); toast(tx('That manual could not be made. Check your connection and try again.', 'No se pudo preparar el manual. Revisa tu conexión e inténtalo de nuevo.')); }).finally(() => { b.disabled = false; }), 30); };
Object.assign(A, {
  mnPart(t){ MN.part[t.dataset.key] = t.value; },
  mnPrint(b){ mnGo(b, x => { printHTML(x.html); log('Printed: ' + x.title); }); },
  mnDl(b){ mnGo(b, x => { dl(x.name, x.html, 'text/html'); log('Downloaded: ' + x.title); toast(tx('Downloaded. Open the file, then print it.', 'Descargado. Abre el archivo e imprímelo.')); }); }
});
/* Links to the manuals from every course page, language and K-12 subject. */
const _courseMn = V.course;
V.course = c => { const html = _courseMn(c), g = `<a class="btn sm quiet" href="#guide-${c.slug}">Printable study guide</a>`, a = `<a class="btn sm" href="#manual-${c.slug}">${tx('Student and instructor manuals', 'Manuales del estudiante y del instructor')}</a>`; return html.includes(g) ? html.replace(g, a + g) : html; };
AFTER.push(() => { const m = /^#(lang|k12)\/([^/]+)$/.exec(decodeURIComponent(location.hash)), main = document.querySelector('#main'), key = m && (m[1] === 'lang' ? 'lang-' : 'k12-') + m[2];
  if (!m || !main || main.querySelector('.mn-link') || !(m[1] === 'lang' ? lgReady().some(l => l.id === m[2]) : k12Parse(m[2]))) return;
  main.insertAdjacentHTML('beforeend', `<p class="mn-link noprint" style="margin-top:16px"><a class="btn quiet" href="#manuals/${key}">${tx('Print the student or instructor manual', 'Imprimir el manual del estudiante o del instructor')}</a></p>`); });
