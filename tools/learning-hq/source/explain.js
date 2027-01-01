/* ===================== Explain it simply (explain.js) =====================
   Every answered question keeps its standard explanation and gets an "Explain it simply" button under it:
   - Level 1, plain words: what the question asks, the answer, why (in short, everyday words), why the learner's pick
     doesn't fit, the worked steps, and one thing to remember.
   - Level 2, "Explain it another way": every choice, one at a time, with why it is right or wrong, words to know
     from the course glossary, and a link back to the lesson that teaches it.
   - Level 3, "Ask about this answer": a box to type what is still confusing. The app answers right away from the
     course itself (free, works offline). The learner can also send it to the AI tutor (after answering only, so the
     answer key never helps during a question) or save it as feedback for McLearn Media.
   Everything is built on the device from the course data (explanation, whyNot, steps, glossary, lessons): no paid
   service. Pre-K to 12 practice uses the same panel in kid mode: no AI and no email, the note is saved on the device for a
   parent or teacher.
   Hooks: solveHTML(q, picked) in quality.js now ends with exWrap(q, picked); mastery.js, games.js and k12.js call
   exWrap directly. Styles in explain.css. Built in after k12.js (see buildpage.py). */

const EXS = new WeakMap();           // question object -> {lvl, typed, reply, helped}
const EXR = new Map(); let exSeq = 0; // on-screen id -> {q, picked, opt}
const EXK = new WeakMap();           // K-12 item -> normalized question
const exTx = (en, es) => typeof tx === 'function' ? tx(en, es) : en;

/* ---------- plain words ---------- */
const EX_PLAIN = [
  [/\bin order to\b/gi, 'to'], [/\bprior to\b/gi, 'before'], [/\bsubsequent to\b/gi, 'after'], [/\bdue to the fact that\b/gi, 'because'],
  [/\bin the event that\b/gi, 'if'], [/\ba number of\b/gi, 'some'], [/\bwith regard to\b/gi, 'about'], [/\be\.g\.,?/g, 'for example,'], [/\bi\.e\.,?/g, 'that is,'],
  [/\butiliz(e|es|ed|ing)\b/gi, (m, s) => ({e:'use', es:'uses', ed:'used', ing:'using'})[s.toLowerCase()]], [/\butilization\b/gi, 'use'],
  [/\bdemonstrat(e|es|ed|ing)\b/gi, (m, s) => ({e:'show', es:'shows', ed:'showed', ing:'showing'})[s.toLowerCase()]],
  [/\bfacilitat(e|es|ed|ing)\b/gi, (m, s) => ({e:'help', es:'helps', ed:'helped', ing:'helping'})[s.toLowerCase()]],
  [/\bassist(s|ed|ing)?\b/gi, (m, s) => 'help' + (s ? ({s:'s', ed:'ed', ing:'ing'})[s.toLowerCase()] : '')],
  [/\bindicat(e|es|ed|ing)\b/gi, (m, s) => ({e:'show', es:'shows', ed:'showed', ing:'showing'})[s.toLowerCase()]],
  [/\bobtain(s|ed|ing)?\b/gi, (m, s) => ({'':'get', s:'gets', ed:'got', ing:'getting'})[(s || '').toLowerCase()]],
  [/\bcommenc(e|es|ed|ing)\b/gi, (m, s) => ({e:'start', es:'starts', ed:'started', ing:'starting'})[s.toLowerCase()]],
  [/\bapproximately\b/gi, 'about'], [/\binsufficient\b/gi, 'not enough'], [/\bsufficient\b/gi, 'enough'], [/\badequate\b/gi, 'enough'],
  [/\bsubsequently\b/gi, 'later'], [/\bnumerous\b/gi, 'many'], [/\bindividuals\b/gi, 'people'], [/\bconsequently\b/gi, 'so'], [/\btherefore\b/gi, 'so'],
  [/\bnevertheless\b/gi, 'still'], [/\badditionally\b/gi, 'also'], [/\bfurthermore\b/gi, 'also'], [/\bregarding\b/gi, 'about'], [/\binitially\b/gi, 'at first'],
  [/\bprimarily\b/gi, 'mainly'], [/\bfrequently\b/gi, 'often'], [/\bcomprehend\b/gi, 'understand'], [/\beliminat(e|es)\b/gi, (m, s) => s.toLowerCase() === 'e' ? 'remove' : 'removes'],
  [/\bensure(s)?\b/gi, (m, s) => s ? 'makes sure' : 'make sure'], [/\bpurchas(e|es)\b/gi, (m, s) => s.toLowerCase() === 'e' ? 'buy' : 'buys'], [/\bmodif(y|ies)\b/gi, (m, s) => s.toLowerCase() === 'y' ? 'change' : 'changes'],
  [/\bin addition\b/gi, 'also'], [/\bthe majority of\b/gi, 'most'], [/\bat this point in time\b/gi, 'now']
];
const exCase = (from, to) => from[0] === from[0].toUpperCase() && from[0] !== from[0].toLowerCase() ? to[0].toUpperCase() + to.slice(1) : to;
function exPlain(s, lang){
  s = String(s || '').replace(/\s+/g, ' ').trim(); if (!s || lang === 'es') return s;
  EX_PLAIN.forEach(([re, to]) => { s = s.replace(re, (...a) => exCase(a[0], typeof to === 'function' ? to(...a) : to)); });
  return s;
}
/* Split into sentences, without breaking "Dr.", "U.S.", decimals or "e.g.". */
function exSent(s){
  s = String(s || '').replace(/\s+/g, ' ').trim(); if (!s) return [];
  const out = []; let cur = '';
  s.split(/(?<=[.!?])\s+(?=["“(]?[A-Z0-9])/).forEach(p => { cur = cur ? cur + ' ' + p : p; if (!/\b(?:Dr|Mr|Mrs|Ms|St|vs|No|U\.S|e\.g|i\.e|etc)\.$/i.test(cur)) { out.push(cur); cur = ''; } });
  if (cur) out.push(cur);
  /* Very long sentences are split at semicolons so each idea stands alone. */
  return out.flatMap(x => x.split(' ').length > 26 && x.includes('; ') ? x.split('; ').map((y, i, a) => { y = y.trim(); y = y[0].toUpperCase() + y.slice(1); return i < a.length - 1 && !/[.!?]$/.test(y) ? y + '.' : y; }) : [x]);
}
const exWords = s => String(s || '').toLowerCase().replace(/[^a-z0-9áéíóúñ' ]+/g, ' ').split(' ').filter(w => w.length >= 4 && !EX_STOP.has(w));
const EX_STOP = new Set('that this with from they them their there these those what when where which while would could should about because into than then have been were will your also only most more some such each other does doing done just very much many being after before over under between which whom whose here mean means best first next following question answer choice choices true false following correct always never'.split(' '));
const exEnd = s => /[.!?]["”)]?$/.test(s) ? s : s + '.';

/* ---------- what is this question, and from which course ---------- */
function exCourse(q, opt){
  if (opt && opt.c) return opt.c;
  if (typeof courses === 'undefined') return null;
  return courses.find(c => Array.isArray(c.questions) && c.questions.includes(q)) || courses.find(c => Array.isArray(c.lessons) && c.lessons.some(l => l.quiz && l.quiz.includes(q))) || null;
}
const EXG = new WeakMap();
const exGloss = c => { if (!c || !Array.isArray(c.lessons) || typeof glossaryTerms !== 'function') return []; if (!EXG.has(c)) { try { EXG.set(c, glossaryTerms(c)); } catch (e) { EXG.set(c, []); } } return EXG.get(c); };
function exTerms(q, c){
  const text = ' ' + [q.q, q.choices && q.choices[q.answer], q.explanation].join(' ').toLowerCase() + ' ';
  return exGloss(c).filter(t => { const k = t.t.toLowerCase().replace(/\s*\(.*?\)\s*/g, ' ').trim(); if (k.length < 4) return false;
    const re = new RegExp('[^a-z0-9]' + k.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?:s|es)?[^a-z0-9]'); return re.test(text); })
    .sort((a, b) => b.t.length - a.t.length).slice(0, 3);
}
/* The lesson that teaches this question: the lesson of a matching key term, else the lesson whose title, goal and
   terms share the most words with the question. */
function exLesson(q, c, terms){
  if (!c || !Array.isArray(c.lessons) || !c.lessons.length) return null;
  if (terms && terms.length) return terms[0].i;
  const qw = new Set(exWords(q.q + ' ' + (q.choices ? q.choices[q.answer] : '') + ' ' + (q.explanation || '')));
  let best = null, bs = 1;
  c.lessons.forEach((l, i) => { const lw = new Set(exWords(l.title + ' ' + (l.objective || '') + ' ' + (l.terms || []).map(t => t.t).join(' '))); let s = 0; lw.forEach(w => { if (qw.has(w)) s++; }); if (s > bs) { bs = s; best = i; } });
  return best;
}
const exWhyNot = (q, k) => { const ch = q.choices && q.choices[k]; if (ch == null || !Array.isArray(q.whyNot)) return ''; const x = q.whyNot.find(w => w && w[0] === ch); return x ? x[1] : ''; };

/* ---------- the panels ---------- */
function exAsks(q){
  const s = exSent(q.q), last = s[s.length - 1] || '';
  if (/\?["”)]?$/.test(last)) {
    const setup = s.slice(0, -1).join(' ');
    return {setup:setup ? exPlain(setup.split(' ').length > 40 ? s[0] : setup, q.lang) : '', ask:exPlain(last, q.lang)};
  }
  return {setup:s.length > 1 ? exPlain(s.slice(0, -1).join(' '), q.lang) : '', ask:'', finish:exPlain(last, q.lang)};
}
function exLevel1(z){
  const {q, picked, opt} = z, right = q.choices[q.answer], wrong = picked != null && picked !== q.answer && picked >= 0, c = exCourse(q, opt);
  const a = exAsks(q), why = exSent(q.explanation).slice(0, 2).map(s => exPlain(s, q.lang)).join(' ');
  const terms = opt.kid ? [] : exTerms(q, c), wn = wrong ? exWhyNot(q, picked) : '';
  const rows = [];
  rows.push([exTx('What the question is asking', 'Lo que pregunta'), (a.setup ? `<p>${esc(exTx('The situation: ', 'La situación: ') + a.setup)}</p>` : '') +
    (a.ask ? `<p>${esc(a.ask)}</p>` : `<p>${esc(exTx('Finish this idea: ', 'Completa esta idea: '))}“${esc(a.finish)} …”</p>`)]);
  rows.push([exTx('The answer', 'La respuesta'), `<p><b>${esc(right)}</b></p>`]);
  if (why) rows.push([exTx('Why, in plain words', 'Por qué, en palabras sencillas'), `<p>${esc(why)}</p>`]);
  if (wrong) rows.push([exTx('Why your answer doesn\'t fit', 'Por qué tu respuesta no encaja'), `<p>${esc(exTx('You picked ', 'Elegiste ') + '“' + q.choices[picked] + '”. ')}${esc(wn ? exPlain(exEnd(wn), q.lang) : exTx('It is close, but it does not match what the question asks for. The answer above does.', 'Se parece, pero no responde lo que pide la pregunta. La respuesta de arriba sí.'))}</p>`]);
  if (Array.isArray(q.steps) && q.steps.length) rows.push([exTx('Step by step', 'Paso a paso'), `<ol>${q.steps.map(s => `<li>${esc(exPlain(s, q.lang))}</li>`).join('')}</ol>`]);
  const mem = opt.kid && opt.sk && opt.sk.learn ? exPlain(typeof k12Plain === 'function' ? k12Plain(opt.sk.learn) : opt.sk.learn) : terms.length ? `${terms[0].t}: ${exPlain(exSent(terms[0].d)[0] || terms[0].d, q.lang)}` : '';
  if (mem) rows.push([exTx('Remember this', 'Recuerda esto'), `<p>${esc(mem)}</p>`]);
  if (opt.kid && opt.sk && opt.sk.ex) rows.push([exTx('Example', 'Ejemplo'), `<p>${esc(typeof k12Plain === 'function' ? k12Plain(opt.sk.ex) : opt.sk.ex)}</p>`]);
  return `<ol class="exsteps">${rows.map(([h, b]) => `<li><h4>${esc(h)}</h4>${b}</li>`).join('')}</ol>`;
}
function exLevel2(z){
  const {q, picked, opt} = z, c = exCourse(q, opt), terms = opt.kid ? [] : exTerms(q, c), li = opt.kid ? null : exLesson(q, c, terms);
  const ord = Array.isArray(opt.order) && opt.order.length === q.choices.length ? opt.order : q.choices.map((_, k) => k);
  const list = ord.map((k, n) => { const ch = q.choices[k], ok = k === q.answer, r = ok ? exSent(q.explanation)[0] || '' : exWhyNot(q, k);
    return `<li class="${ok ? 'exok' : 'exno'}"><span class="exmark" aria-hidden="true">${ok ? '✓' : '✗'}</span><div><b>${'ABCDE'[n]}. ${esc(ch)}</b>${k === picked ? ` <span class="tiny muted">(${esc(exTx('your answer', 'tu respuesta'))})</span>` : ''}
      <p class="small">${esc(ok ? exTx('Right. ', 'Correcta. ') + exPlain(r, q.lang) : exTx('Not this one. ', 'Esta no. ') + (r ? exPlain(exEnd(r), q.lang) : exTx('It does not answer what the question asks.', 'No responde lo que pide la pregunta.')))}</p></div></li>`; }).join('');
  const typed = q.choices.length < 2;
  return `<h4>${esc(typed ? exTx('Another way to see it', 'Otra forma de verlo') : exTx('Another way: look at each choice', 'Otra forma: mira cada opción'))}</h4>
    ${typed ? `<p>${esc(exSent(q.explanation).map(s => exPlain(s, q.lang)).join(' ') || exTx('Work it again slowly, one step at a time, and compare with the answer.', 'Hazlo otra vez despacio, paso a paso, y compáralo con la respuesta.'))}</p>` : `<ul class="exchoices">${list}</ul>`}
    ${terms.length ? `<h4>${esc(exTx('Words to know', 'Palabras clave'))}</h4><ul class="small">${terms.map(t => `<li><b>${esc(t.t)}</b>: ${esc(exPlain(exSent(t.d).slice(0, 2).join(' '), q.lang))}</li>`).join('')}</ul>` : ''}
    ${li != null && c ? `<p class="small"><a href="#lesson-${c.slug}-${li}">${esc(exTx(`Go back to the lesson: ${c.lessons[li].title}`, `Volver a la lección: ${c.lessons[li].title}`))}</a></p>` : ''}
`;
}
function exLevel3(z, st){
  const kid = z.opt.kid, id = z.id;
  return `<h4>${esc(exTx('Still confused? Ask about this answer', '¿Sigues con dudas? Pregunta sobre esta respuesta'))}</h4>
    <form class="exask" data-exform="${id}"><label class="small" for="exq-${id}">${esc(kid ? exTx('Type what is confusing you.', 'Escribe lo que no entiendes.') : exTx('Type your question or feedback about this answer.', 'Escribe tu pregunta o comentario sobre esta respuesta.'))}</label>
      <textarea id="exq-${id}" name="t" maxlength="1000" rows="3" placeholder="${esc(kid ? exTx('For example: Why is it not B?', 'Por ejemplo: ¿Por qué no es la B?') : exTx('For example: Why is B wrong? or: What does this word mean?', 'Por ejemplo: ¿Por qué la B está mal? o ¿Qué significa esta palabra?'))}">${esc(st.typed || '')}</textarea>
      <div class="row"><button class="btn sm">${esc(exTx('Explain it to me', 'Explícamelo'))}</button>
      ${!kid && typeof hdSend === 'function' ? `<button type="button" class="btn sm quiet" data-act="exTutor" data-x="${id}">${esc(exTx('Ask the AI tutor', 'Preguntar al tutor de IA'))}</button>` : ''}
      <button type="button" class="btn sm ghost" data-act="exSave" data-x="${id}">${esc(kid ? exTx('Save a note for my grown-up', 'Guardar una nota para mi adulto') : exTx('Send as feedback', 'Enviar como comentario'))}</button></div></form>
    ${st.reply ? `<div class="exreply" role="status">${st.reply}</div>` : ''}
    <p class="tiny muted">${esc(kid ? exTx('Notes stay on this device.', 'Las notas se quedan en este dispositivo.') : exTx('"Explain it to me" answers from this course on your device. The AI tutor is labeled AI and can make mistakes. Please don\'t type private information.', '"Explícamelo" responde con este curso, en tu dispositivo. El tutor de IA es IA y puede equivocarse. No escribas información privada.'))}</p>`;
}
function exPanel(z){
  const st = EXS.get(z.q) || {lvl:1}, id = z.id;
  const helped = st.helped ? `<p class="small exthanks" role="status">${esc(exTx('Great! Keep going.', '¡Muy bien! Sigue así.'))}</p>` : '';
  const ask = lvl => st.lvl > lvl || (st.helped && lvl < 3) ? (st.helped && st.lvl < 3 && lvl === st.lvl ? `<p class="small"><button type="button" class="link small" data-act="exType" data-x="${id}">${esc(exTx('Type a question or feedback about this answer', 'Escribir una pregunta o comentario sobre esta respuesta'))}</button></p>` : '') : `<div class="row exhelp"><span class="small">${esc(exTx('Did this help?', '¿Te ayudó?'))}</span>
    <button type="button" class="btn sm quiet" data-act="exYes" data-x="${id}">${esc(exTx('Yes, I get it', 'Sí, ya entiendo'))}</button>
    <button type="button" class="btn sm" data-act="exMore" data-x="${id}">${esc(lvl === 1 ? exTx('Not yet, explain it another way', 'Todavía no, explícalo de otra forma') : exTx('Still confused', 'Sigo con dudas'))}</button>
    ${lvl === 1 ? `<button type="button" class="link small" data-act="exType" data-x="${id}">${esc(exTx('Type a question or feedback', 'Escribir una pregunta o comentario'))}</button>` : ''}</div>`;
  return `<div class="exbox" aria-live="off"><div class="row exhead"><h3 class="h4">${esc(exTx('Explained simply', 'Explicado de forma sencilla'))}</h3>
      <span class="row">${typeof DEV !== 'undefined' && DEV.speech ? `<button type="button" class="btn sm quiet" data-act="exRead" data-x="${id}">🔊 ${esc(exTx('Read it to me', 'Léemelo'))}</button>` : ''}<button type="button" class="btn sm ghost" data-act="exClose" data-x="${id}" aria-label="${esc(exTx('Hide the simple explanation', 'Ocultar la explicación sencilla'))}">${esc(exTx('Hide', 'Ocultar'))}</button></span></div>
    <div class="exlvl">${exLevel1(z)}</div>${ask(1)}
    ${st.lvl >= 2 ? `<div class="exlvl ex2">${exLevel2(z)}</div>${ask(2)}` : ''}
    ${st.lvl >= 3 ? `<div class="exlvl ex3">${exLevel3(z, st)}</div>` : ''}${helped}</div>`;
}
const exStart = id => `<button type="button" class="btn sm exbtn" data-act="exOpen" data-x="${id}" aria-expanded="false">💡 ${esc(exTx('Explain it simply', 'Explícalo fácil'))}</button>`;

/* The hook: call after an answer is shown. picked = index of the learner's choice (or undefined). */
function exWrap(q, picked, opt){
  if (!q || !Array.isArray(q.choices) || q.answer == null || !q.choices[q.answer]) return '';
  const id = 'x' + (++exSeq); EXR.set(id, {id, q, picked:typeof picked === 'number' ? picked : null, opt:opt || {}});
  if (EXR.size > 400) EXR.delete(EXR.keys().next().value);
  const st = EXS.get(q);
  return `<div class="exwrap noprint" data-xw="${id}">${st && st.lvl ? exPanel(EXR.get(id)) : exStart(id)}</div>`;
}
/* K-12 items use their own shape: turn one into a standard question once, and keep it, so the panel stays open. */
function exK12(it, sk, picked){
  if (!it) return '';
  let q = EXK.get(it);
  if (!q) {
    const pl = typeof k12Plain === 'function' ? k12Plain : (s => String(s || ''));
    const right = it.typed ? (typeof k12Minus === 'function' ? k12Minus(it.ans) : String(it.ans)) : pl(it.ch[it.a]);
    q = {q:pl(it.say || it.q), choices:it.typed ? [right] : it.ch.map(pl), answer:it.typed ? 0 : it.a, explanation:pl(it.why || ''), steps:Array.isArray(it.steps) ? it.steps.map(pl) : null};
    EXK.set(it, q);
  }
  return exWrap(q, it.typed ? null : picked, {kid:true, sk});
}

/* ---------- answering a typed question from the course itself ---------- */
function exReply(z, text){
  const {q, opt} = z, c = exCourse(q, opt), tw = exWords(text);
  /* "why not B" / "why is C wrong" / a choice's own words: answer about that choice. */
  const m = String(text).match(/\b(?:not|is|about|choice|option|answer|pick|picked|chose)\s+\(?([A-Ea-e])\)?(?![a-z])/i) || String(text).trim().match(/^\(?([A-Ea-e])\)?[\s?.!]*$/);
  let k = m ? 'abcde'.indexOf(m[1].toLowerCase()) : -1;
  if (k < 0 && q.choices.length > 1) { let bs = 1; q.choices.forEach((ch, n) => { const cw = new Set(exWords(ch)); const s = tw.filter(w => cw.has(w)).length; if (s > bs && s >= Math.min(2, cw.size)) { bs = s; k = n; } }); }
  const out = [];
  if (m && k >= 0 && Array.isArray(opt.order) && opt.order[k] != null) k = opt.order[k];
  if (k >= 0 && k < q.choices.length) {
    out.push(k === q.answer ? exTx(`“${q.choices[k]}” is the right answer. `, `“${q.choices[k]}” es la respuesta correcta. `) + exPlain(exSent(q.explanation).slice(0, 2).join(' '), q.lang)
      : exTx(`Why not “${q.choices[k]}”? `, `¿Por qué no “${q.choices[k]}”? `) + (exWhyNot(q, k) ? exPlain(exEnd(exWhyNot(q, k)), q.lang) : exTx('It does not match what the question asks. ', 'No responde lo que pide la pregunta. ')) + exTx(` The right answer is “${q.choices[q.answer]}”.`, ` La respuesta correcta es “${q.choices[q.answer]}”.`));
  }
  /* Otherwise: the sentences from this question, its words to know and its lesson that best match the learner's words. */
  const pool = [];
  exSent(q.explanation).forEach(s => pool.push(s));
  (q.whyNot || []).forEach(w => w && w[1] && pool.push(`“${w[0]}” ${exTx('is not right', 'no es correcta')}: ${w[1]}`));
  (q.steps || []).forEach((s, i) => pool.push(exTx(`Step ${i + 1}: `, `Paso ${i + 1}: `) + s));
  if (opt.kid && opt.sk) { exSent(typeof k12Plain === 'function' ? k12Plain(opt.sk.learn) : opt.sk.learn).forEach(s => pool.push(s)); if (opt.sk.ex) pool.push(exTx('Example: ', 'Ejemplo: ') + (typeof k12Plain === 'function' ? k12Plain(opt.sk.ex) : opt.sk.ex)); }
  const terms = opt.kid ? [] : exGloss(c), li = opt.kid ? null : exLesson(q, c, exTerms(q, c));
  terms.forEach(t => pool.push(`${t.t}: ${exSent(t.d).slice(0, 2).join(' ')}`));
  if (li != null && c) { const l = c.lessons[li]; exSent(String(l.content || '').replace(/[#*_>|]/g, ' ')).concat(exSent(l.example || '')).forEach(s => pool.push(s)); }
  if (tw.length) {
    const scored = pool.map((s, i) => { const sw = new Set(exWords(s)); let n = 0; tw.forEach(w => { if (sw.has(w) || [...sw].some(x => x.length > 5 && (x.startsWith(w.slice(0, 5)) && w.length > 5))) n++; }); return [n, i, s]; })
      .filter(x => x[0] > 0).sort((a, b) => b[0] - a[0] || a[1] - b[1]).slice(0, 3).map(x => x[2]);
    scored.forEach(s => { s = exPlain(s, q.lang); if (!out.some(o => o.includes(s))) out.push(s); });
  }
  if (!out.length) return `<p>${esc(exTx('I couldn\'t find that in this course. Try asking with other words, for example "Why is B wrong?" or "What does ___ mean?"', 'No lo encontré en este curso. Prueba con otras palabras, por ejemplo "¿Por qué la B está mal?" o "¿Qué significa ___?"'))}${!opt.kid ? ' ' + esc(exTx('You can also ask the AI tutor.', 'También puedes preguntar al tutor de IA.')) : ' ' + esc(exTx('You can also ask your parent or teacher.', 'También puedes preguntarle a tu papá, mamá o maestro.'))}</p>`;
  return `<p class="small muted">${esc(exTx('From this course:', 'De este curso:'))}</p><ul>${out.map(s => `<li>${esc(s)}</li>`).join('')}</ul>${li != null && c ? `<p class="small"><a href="#lesson-${c.slug}-${li}">${esc(exTx('Read the full lesson', 'Leer la lección completa'))}</a></p>` : ''}`;
}

/* ---------- actions ---------- */
const exZ = b => EXR.get(b.dataset.x || (b.dataset.exform || ''));
function exRedraw(z, focusSel){
  const w = document.querySelector(`[data-xw="${z.id}"]`); if (!w) return;
  const st = EXS.get(z.q);
  w.innerHTML = st && st.lvl ? exPanel(z) : exStart(z.id);
  const f = focusSel && w.querySelector(focusSel); if (f) f.focus({preventScroll:false});
}
const exSay = z => { const w = document.querySelector(`[data-xw="${z.id}"] .exbox`); if (!w) return ''; const d = w.cloneNode(true); d.querySelectorAll('button,form,.exhelp,.tiny').forEach(n => n.remove()); return d.textContent.replace(/\s+/g, ' ').trim(); };
function exNote(z, text){
  const {q, picked} = z, kid = z.opt.kid, c = exCourse(q, z.opt);
  const where = [`Question: ${q.q}`, `Right answer: ${q.choices[q.answer]}`, picked != null && picked !== q.answer && q.choices[picked] ? `Learner chose: ${q.choices[picked]}` : ''].filter(Boolean).join('\n');
  const r = {id:uid(), course:c ? c.title : (kid ? 'Pre-K to 12 practice' : 'Practice'), kind:kid ? 'K-12 question I didn\'t understand' : 'Explanation feedback', note:String(text || '').trim(), where, page:location.hash || '#home', date:new Date().toISOString()};
  if (typeof reportList === 'function') { reportList().unshift(r); S.reports = S.reports.slice(0, 100); }
  log(kid ? 'Saved a note about a K-12 question' : 'Sent feedback on an explanation'); save();
  return r;
}
Object.assign(A, {
  exOpen(b){ const z = exZ(b); if (!z) return; { const st = EXS.get(z.q) || {}; st.lvl = st.last || 1; EXS.set(z.q, st); } log('Opened a simple explanation'); exRedraw(z, '.exbox h3'); const h = document.querySelector(`[data-xw="${z.id}"] .exbox h3`); if (h) { h.tabIndex = -1; h.focus(); } },
  exClose(b){ const z = exZ(b); if (!z) return; const st = EXS.get(z.q) || {}; st.last = st.lvl; st.lvl = 0; EXS.set(z.q, st); exRedraw(z, '.exbtn'); },
  exMore(b){ const z = exZ(b); if (!z) return; const st = EXS.get(z.q) || {lvl:1}; st.lvl = Math.min(3, (st.lvl || 1) + 1); EXS.set(z.q, st); exRedraw(z, st.lvl === 3 ? '.ex3 textarea' : '.ex2 h4'); const h = document.querySelector(`[data-xw="${z.id}"] .ex2 h4`); if (h && st.lvl === 2) { h.tabIndex = -1; h.focus(); } },
  exType(b){ const z = exZ(b); if (!z) return; const st = EXS.get(z.q) || {}; st.lvl = 3; EXS.set(z.q, st); exRedraw(z, '.ex3 textarea'); },
  exYes(b){ const z = exZ(b); if (!z) return; const st = EXS.get(z.q) || {lvl:1}; st.helped = true; EXS.set(z.q, st); S.exHelped = (S.exHelped || 0) + 1; save(); exRedraw(z, '.exthanks'); },
  exRead(b){ const z = exZ(b); if (!z || typeof DEV === 'undefined' || !DEV.speech || (typeof requireSound === 'function' && !requireSound())) return; const t = exSay(z); if (!t) return;
    if (typeof startVoiceChannel === 'function') startVoiceChannel(); const u = new SpeechSynthesisUtterance(t); const v = typeof speechConfig === 'function' ? speechConfig(u, z.q.lang === 'es' ? 'es-US' : 'en-US') : u;
    if (typeof speechPlay === 'function') speechPlay(v || u); else speechSynthesis.speak(v || u); },
  exTutor(b){ const z = exZ(b); if (!z || typeof hdSend !== 'function') return; const f = document.querySelector(`[data-exform="${z.id}"] textarea`), t = f ? f.value.trim() : '';
    const {q, picked} = z, mine = picked != null && picked !== q.answer && q.choices[picked] ? ` I chose "${q.choices[picked]}".` : '';
    const msg = `Please explain this answer to me in simple words, step by step. Question: "${q.q}" The correct answer is "${q.choices[q.answer]}".${mine} ${t ? 'My question: ' + t : 'I still don\'t understand why.'}`;
    if (typeof HD !== 'undefined') { HD.role = 'tutor'; HD.useCtx = true; if (typeof hdKeep === 'function') hdKeep(); }
    if (typeof hdShow === 'function') hdShow(true, false); hdSend(msg.slice(0, 1500)); },
  exSave(b){ const z = exZ(b); if (!z) return; const f = document.querySelector(`[data-exform="${z.id}"] textarea`), t = f ? f.value.trim() : '';
    if (t.length < 3) { toast(exTx('Type a few words first.', 'Escribe unas palabras primero.')); if (f) f.focus(); return; }
    const r = exNote(z, t), st = EXS.get(z.q) || {lvl:3}; st.typed = ''; st.reply = `<p>${esc(z.opt.kid ? exTx('Saved. Show this note to your parent or teacher. They can see it under My problem reports.', 'Guardado. Enséñale esta nota a tu papá, mamá o maestro. La pueden ver en Mis reportes.') : exTx('Thank you. Your feedback is saved on this device.', 'Gracias. Tu comentario se guardó en este dispositivo.'))}</p>${!z.opt.kid && typeof REQUEST_EMAIL !== 'undefined' && REQUEST_EMAIL ? `<button type="button" class="btn sm quiet" data-act="rptMail" data-id="${esc(r.id)}">${esc(exTx('Email it to McLearn Media too', 'Enviarlo también por correo a McLearn Media'))}</button>` : ''}`;
    EXS.set(z.q, st); exRedraw(z, '.exreply'); toast(exTx('Saved.', 'Guardado.')); }
});
document.addEventListener('submit', e => {
  const f = e.target; if (!f || !f.dataset || !f.dataset.exform) return; e.preventDefault(); e.stopPropagation();
  const z = EXR.get(f.dataset.exform); if (!z) return; const t = String(new FormData(f).get('t') || '').trim();
  if (t.length < 2) { toast(exTx('Type your question first.', 'Escribe tu pregunta primero.')); return; }
  const st = EXS.get(z.q) || {lvl:3}; st.typed = t; st.reply = exReply(z, t); EXS.set(z.q, st); log('Asked about an answer'); exRedraw(z, '.exreply');
  const r = document.querySelector(`[data-xw="${z.id}"] .exreply`); if (r) { r.tabIndex = -1; r.focus(); }
}, true);
document.addEventListener('input', e => { const t = e.target; if (t && t.tagName === 'TEXTAREA' && t.form && t.form.dataset.exform) { const z = EXR.get(t.form.dataset.exform); if (z) { const st = EXS.get(z.q) || {lvl:3}; st.typed = t.value; EXS.set(z.q, st); } } });

/* Every answered question shows the button: the shared explanation block (solveHTML) carries it. */
if (typeof solveHTML === 'function') { const _exSolve = solveHTML; solveHTML = (q, picked, opt) => _exSolve(q) + exWrap(q, picked, opt); }

/* Test hook, used by tests/run34-explain.js only (?extest). */
if (/[?&]extest\b/.test(location.search)) {
  const T = {solveHTML, exWrap, exPlain, exSent, exReply, exLevel1, exLevel2, exK12, EXR, EXS, byId, redraw, ensureFull, prog, courses, PV:typeof PV !== 'undefined' ? PV : null, save};
  Object.keys(T).forEach(k => { window[k] = T[k]; });
  Object.defineProperty(window, 'S', {get:() => S, configurable:true});
}
