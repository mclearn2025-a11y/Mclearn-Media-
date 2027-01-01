/* ===================== Lesson goals, hints, unit mastery checks, "Was this clear?" (mastery.js) =====================
   Added after aids.js by buildpage.py. Everything here is free and stays on the learner's device.
   - goalsHTML: "By the end of this lesson, you will be able to…" built from the lesson's own objective and key terms,
     plus the success check (quick check + Apply it). Nothing is invented: it only restates what the lesson teaches.
   - Hints on untimed practice questions (never in timed exams, the diagnostic or unit checks). A hint first gives the
     first worked step when the question has one, then rules out wrong choices using the question's own why-not
     rationales. A hint never names the right answer; reasons that mention it are skipped.
   - Unit mastery checks (#mastery-<slug>): 10 questions per unit, 80% to master. Later units show a recommendation to
     pass the earlier unit's check first, with a clear "Continue anyway". Never a lock: self-paced learners decide.
   - "Was this lesson clear?" after every lesson: saved in S.clarity; a confusing lesson can be sent through the
     existing Report a problem flow (saved in S.reports, opens the learner's email app, nothing sent until they press send). */

const MASTER_PCT = 80, MCHECK_N = 10;
const esUI = () => typeof uiLang === 'function' && uiLang() === 'es';
const tx = (en, es) => esUI() ? es : en;
const mObj = k => (S[k] && typeof S[k] === 'object' && !Array.isArray(S[k])) ? S[k] : (S[k] = {});

/* ---------- Lesson goals ---------- */
const lowerFirst = s => { s = String(s || '').trim(); const w = s.split(/\s+/)[0] || ''; return /^[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+,?$/.test(w) ? s.charAt(0).toLowerCase() + s.slice(1) : s; };
const andList = (a, es) => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + (es ? ' y ' : ' and ') + a[a.length - 1];
function goalsHTML(c, l){
  const es = l.lang === 'es' || esUI(), ce = l.lang === 'es';
  const terms = (l.terms || []).map(t => String(t.t || '').trim()).filter(Boolean), shown = terms.slice(0, 4);
  const items = [];
  if (l.objective) items.push(`<span lang="${ce ? 'es' : 'en'}" data-ct>${esc(lowerFirst(l.objective).replace(/\.$/, ''))}.</span>`);
  if (shown.length) items.push(`${es ? 'definir y usar' : 'define and use'} ${es ? (terms.length > shown.length ? 'términos clave como' : 'estos términos clave:') : (terms.length > shown.length ? 'key terms such as' : 'these key terms:')} <span lang="${ce ? 'es' : 'en'}" data-ct>${esc(andList(shown, ce))}</span>.`);
  if (l.apply) items.push(es ? 'aplicarlo en una tarea práctica (Aplícalo) y guardar tu trabajo en tu portafolio.' : 'apply it in a short task (Apply it) and save your work to your portfolio.');
  const nq = (l.quiz || []).length;
  const check = nq ? (es ? `Sabrás que lo lograste cuando respondas bien ${nq === 1 ? 'la pregunta' : `las ${nq} preguntas`} de la comprobación rápida sin volver a mirar la lección.` : `You'll know you've got it when you can answer ${nq === 1 ? 'the quick-check question' : `all ${nq} quick-check questions`} correctly without looking back at the lesson.`) : '';
  return `<div class="objective goals"><p style="margin:0 0 6px"><b>${es ? 'Al final de esta lección podrás:' : 'By the end of this lesson, you will be able to:'}</b></p><ul class="list tight" style="margin:0">${items.map(x => `<li>${x}</li>`).join('')}</ul>${check ? `<p class="small" style="margin:8px 0 0"><b>${es ? 'Cómo saberlo:' : 'How you will know:'}</b> ${check}</p>` : ''}</div>`;
}

/* ---------- Units ---------- */
function unitOf(c, i){ if (!c.units) return -1; let n = 0; for (let u = 0; u < c.units.length; u++){ n += c.units[u].lessons.length; if (i < n) return u; } return -1; }
function mUnitLessons(c, u){ let n = 0; for (let k = 0; k < u; k++) n += c.units[k].lessons.length; return c.units[u].lessons.map((_, k) => n + k); }
/* Original courses: each bank category belongs to one unit (12 questions per unit topic). Exam courses: bank questions
   whose wording uses one of the unit's own key terms. Either way, the check also uses the unit's quick-check questions. */
const UNIT_CATS = {
  small_biz_money:[['Starting Smart'], ['Pricing and Profit'], ['Managing Cash'], ['Funding a Business'], ['Business Taxes and Records'], ['Protecting and Growing']],
  taxes101:[['How Taxes Work'], ['Taxes on Your Paycheck'], ['Filing Your Return'], ['Credits and Refunds'], ['Self-Employment and Side Income'], ['Tax Problems and Planning']],
  investing_basics:[['Getting Ready to Invest'], ['What You Can Invest In'], ['Building a Portfolio'], ['Retirement and Tax-Advantaged Accounts'], ['Investing in Practice'], ['Protecting Yourself and Your Plan']],
  college_pay:[['Planning for College Costs'], ['The FAFSA'], ['Grants and Scholarships'], ['Student Loans'], ['Repaying Student Loans'], ['Making College Work']],
  credit_debt:[['How Credit Works'], ['Building Credit From Scratch'], ['Credit Cards'], ['Loans and Borrowing'], ['Managing and Paying Off Debt'], ['Collections, Court and Recovery']],
  financial_literacy:[['Money Foundations and Budgeting'], ['Banking, Saving and Financial Services'], ['Credit and Borrowing'], ['Taxes, Paychecks and Benefits'], ['Investing and Retirement'], ['Protecting Your Money and Your Plan']],
  money_basics:[['Money, goals and your paycheck'], ['Building a budget'], ['Banking and payments'], ['Saving and interest'], ['Smart spending and consumer protection'], ['Protecting your plan']],
  entrepreneurship:[['Opportunity and validation'], ['Business model and pricing'], ['Legal and setup'], ['Money and cash flow'], ['Marketing and sales'], ['Operations, team and growth']],
  filmmaking:[['Story development'], ['Screenwriting'], ['Pre-production and producing'], ['Directing and cinematography'], ['Sound and production'], ['Post-production and distribution']],
  music:[['Music foundations'], ['Songwriting'], ['Recording'], ['Mixing and mastering'], ['Rights and royalties'], ['Release and career']],
  publishing:[['Storytelling craft'], ['Drafting and revision'], ['Drafting and revision'], ['Traditional publishing'], ['Self-publishing'], ['Author platform and marketing', 'Writing career and rights']],
  thinking:[['How thinking works'], ['Patterns'], ['Reasoning'], ['Memory'], ['Sequencing and planning'], ['Problem solving']],
  prompting:[['How AI works'], ['Building a prompt'], ['Techniques'], ['Saving time and tokens'], ['Fixing prompts'], ['Safe and honest use'], ['Prompts for tasks'], ['Prompting in your field']],
  ai:[['Digital productivity'], ['Understanding AI'], ['Prompting'], ['AI at work and school'], ['Responsible AI'], ['Automation and workflows']],
  leadership:[['Leading yourself'], ['Communication'], ['Feedback and coaching'], ['Teams and trust'], ['Decisions and conflict'], ['Leading change and growth']],
  electrician:[['The trade, the path and safety first'], ['Electrical theory for the trade'], ['Materials, protection and the service'], ['Wiring practice: homes, businesses and equipment'], ['Testing, troubleshooting and modern systems'], ['Licensing exams, the business and your capstone']],
  carpentry:[['The carpentry trade, safety and tools'], ['Construction math, drawings and layout'], ['Foundations, floors and materials handling'], ['Walls, roofs, stairs and the building envelope'], ['Exterior finishes, interiors and remodeling'], ['Working in the trade, business and your capstone']],
  jobsite_safety:[['Safety foundations, OSHA and your rights'], ['Falls, ladders and scaffolds'], ['Struck-by, caught-in and electrical hazards'], ['Health hazards'], ['Equipment, fire and everyday jobsite hazards'], ['Supervising safety and your capstone']],
  hvac:[['The HVAC trade, safety and the science of comfort'], ['The refrigeration cycle and EPA Section 608'], ['Electricity, motors and controls'], ['Heating systems'], ['Airflow, indoor air quality and installation'], ['Service, commercial systems, licensing and your capstone']],
  plumbing:[['The plumbing trade, safety and the codes'], ['Water supply and distribution'], ['Drainage, waste and vent systems'], ['Fixtures, appliances and fuel gas'], ['Service, repair and troubleshooting'], ['Licensing exams, specialties, business and your capstone']],
  management:[['Business acumen and integrated decisions'], ['Operations and performance management'], ['Leading managers and people'], ['Change, innovation and transformation'], ['The manager as coach'], ['Integrated simulation and capstone']],
  civil_service:[['Government Hiring and Certifications'], ['Reading and Written Material'], ['English Usage'], ['Arithmetic and Record Keeping'], ['Clerical Speed and Accuracy'], ['Reasoning', 'Judgment and Public Service'], ['Government Hiring and Certifications']],
  medterm:[['How medical words work'], ['The body as a whole'], ['Structure, movement and control'], ['Blood, breath and hormones'], ['Digestion, elimination and reproduction'], ['Putting medical language to work']],
  cna:[['Member of the Health Care Team'], ['Client Rights', 'Legal and Ethical Behavior'], ['Communication', 'Psychosocial Care Skills'], ['Basic Nursing Skills'], ['Activities of Daily Living'], ['Basic Nursing Skills'], ['Self-Care and Independence']],
  citizenship:[['Your path to citizenship and the N-400'], ['Green cards: permanent residence'], ['Civics: American government'], ['Civics: American history and symbols'], ['The naturalization test: English and civics'], ['The interview, the oath and life as a citizen']],
  ministry:[['The call, ordination and the minister\'s life'], ['Reading and interpreting Scripture'], ['Preaching: from study to sermon'], ['Pastoral care and counseling basics'], ['Leading worship and a congregation'], ['Ethics, safety, the law and your capstone']],
  mental_wellness:[['Understanding mental health'], ['Mental fatigue and burnout'], ['Mental health conditions'], ['Coping and daily regulation'], ['Finding care'], ['Supporting someone you love'], ['Home, school and work'], ['Crisis help and your plan']],
  substance_recovery:[['Understanding addiction'], ['Know the substances'], ['Spotting the signs and overdose'], ['Treatment that works'], ['Coping and recovery'], ['When it is both'], ['Helping someone get help']],
  autism:[['What autism is'], ['History, myths and ways of seeing autism'], ['Senses, stress and health'], ['Communication and connection'], ['Support, treatment and school rights'], ['Living with autism across a lifetime']],
  black_history:[['Human origins and the Nile'], ['African science and technology'], ['Kings, queens and empires'], ['Africans in Europe and the medieval world'], ['The Americas and Afro-Indigenous history'], ['The paper trail: law, the slave trade and colonization'], ['Hard truths and the wider diaspora'], ['Freedom won: Maroons, Haiti and Adwa'], ['Resistance, Reconstruction and Mississippi'], ['Pan-Africanism, Mississippi frontlines and today']]
};
const reEsc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
function unitBank(c, u){
  const cats = UNIT_CATS[c.id] && UNIT_CATS[c.id][u];
  if (cats) return c.questions.map((q, qi) => cats.includes(q.category) ? qi : -1).filter(qi => qi >= 0);
  const terms = mUnitLessons(c, u).flatMap(i => (c.lessons[i].terms || []).map(t => String(t.t || '').replace(/\s*\(.*?\)/g, '').trim())).filter(t => t.length >= 5);
  if (!terms.length) return [];
  const re = new RegExp('(^|[^A-Za-z0-9])(' + terms.map(reEsc).join('|') + ')(?![A-Za-z0-9])', 'i');
  return c.questions.map((q, qi) => !q.p && re.test(q.q) ? qi : -1).filter(qi => qi >= 0);
}
const unitAsk = (c, u) => c.full ? unitPool(c, u).length : MCHECK_N;
function unitPool(c, u){
  const quiz = shuffle(mUnitLessons(c, u).flatMap(i => (c.lessons[i].quiz || []).map((_, k) => ({t:'quiz', i, k}))));
  const asked = new Set(quiz.map(x => c.lessons[x.i].quiz[x.k].q)); // the short courses reuse their quick checks as the question bank
  const bank = shuffle(unitBank(c, u)).filter(qi => !asked.has(c.questions[qi].q)).slice(0, Math.max(5, MCHECK_N - quiz.length)).map(qi => ({t:'bank', qi}));
  const list = [...bank, ...quiz].slice(0, MCHECK_N);
  return shuffle(list).map(x => ({...x, order:choiceOrder(mQ(c, x))}));
}
const mQ = (c, x) => x.t === 'bank' ? c.questions[x.qi] : c.lessons[x.i].quiz[x.k];
const mKey = (c, u) => c.id + ':' + u;
const mRec = (c, u) => mObj('mastery')[mKey(c, u)] || null;
const mastered = (c, u) => { const r = mRec(c, u); return !!(r && r.best >= MASTER_PCT); };

function unitMasteryHTML(c, u){
  if (!c.full || !c.units) return '';
  const r = mRec(c, u);
  const st = !r ? tx('Not taken yet', 'Aún no la tomas') : r.best >= MASTER_PCT ? tx(`Mastered (${r.best}%)`, `Dominada (${r.best}%)`) : tx(`Best so far ${r.best}%. ${MASTER_PCT}% masters it.`, `Mejor resultado ${r.best}%. Con ${MASTER_PCT}% la dominas.`);
  return `<div class="row mchk" style="margin:10px 0;align-items:center"><span class="small"><b>${tx('Unit mastery check', 'Prueba de dominio de la unidad')}:</b> ${esc(st)}</span><button class="btn sm ${r && r.best >= MASTER_PCT ? 'quiet' : ''}" data-act="mStart" data-c="${c.slug}" data-u="${u}">${r ? tx('Take it again', 'Tomarla de nuevo') : tx(`Take the Unit ${u + 1} check`, `Tomar la prueba de la unidad ${u + 1}`)}</button>${typeof ltPassed === 'function' ? (() => { const L = mUnitLessons(c, u).filter(i => ltReady(c, i)), n = L.filter(i => ltPassed(c, i)).length; return L.length ? `<span class="small muted">${tx(`Lesson tests passed: ${n} of ${L.length}`, `Pruebas de lección aprobadas: ${n} de ${L.length}`)}</span>` : ''; })() : ''}</div>`;
}
const masteryChip = (c, u) => c.full && mastered(c, u) ? ` <span class="pill small">${tx('Mastered', 'Dominada')}</span>` : '';

/* Recommendation shown at the top of a lesson in a later unit when the unit before it is not mastered yet. */
function masteryBanner(c, i){
  if (!c.full || !c.units) return '';
  const u = unitOf(c, i); if (u < 1) return '';
  const p = u - 1; if (mastered(c, p) || mObj('masterySkip')[mKey(c, u)]) return '';
  return `<div class="note small mrec" role="note"><b>${tx('Recommended first:', 'Recomendado primero:')}</b> ${tx(`Unit ${u + 1} builds on Unit ${p + 1}. Pass the Unit ${p + 1} mastery check (${unitAsk(c, p)} question${unitAsk(c, p) === 1 ? '' : 's'}, ${MASTER_PCT}% to pass) so you start this unit on solid ground. If you already know it, the check takes a few minutes.`, `La unidad ${u + 1} se basa en la unidad ${p + 1}. Aprueba la prueba de dominio de la unidad ${p + 1} (${unitAsk(c, p)} pregunta${unitAsk(c, p) === 1 ? '' : 's'}, ${MASTER_PCT}% para aprobar) para empezar esta unidad con buena base. Si ya lo sabes, la prueba toma pocos minutos.`)}
    <div class="row" style="margin-top:8px"><button class="btn sm" data-act="mStart" data-c="${c.slug}" data-u="${p}">${tx(`Take the Unit ${p + 1} check`, `Tomar la prueba de la unidad ${p + 1}`)}</button><button class="btn sm quiet" data-act="mSkip" data-c="${c.id}" data-u="${u}">${tx('Continue with this unit anyway', 'Seguir con esta unidad de todos modos')}</button></div></div>`;
}

/* ---------- The check itself ---------- */
let MC = null;
CV.mastery = c => {
  const back = `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a></p>`;
  if (!c.units) return back + `<div class="band"><h1 tabindex="-1">${tx('Unit mastery checks', 'Pruebas de dominio')}</h1><p>${tx('This course has no units yet.', 'Este curso aún no tiene unidades.')}</p></div>`;
  if (!MC || MC.cid !== c.id) {
    const n = c.units.filter((_, u) => mastered(c, u)).length;
    return back + `<div class="band"><h1 tabindex="-1">${tx('Unit mastery checks', 'Pruebas de dominio de las unidades')}</h1>
      <p class="muted">${tx(`Each unit has a check of up to ${MCHECK_N} questions. Score ${MASTER_PCT}% or better to master the unit. We recommend mastering a unit before starting the next one, but you can always go on: you are in charge of your pace. Checks mix the unit's quick-check questions with practice questions on the same topics, so some will be new to you. No hints during a check.`, `Cada unidad tiene una prueba de hasta ${MCHECK_N} preguntas. Con ${MASTER_PCT}% o más dominas la unidad. Te recomendamos dominar una unidad antes de empezar la siguiente, pero siempre puedes seguir: tú decides tu ritmo. Las pruebas mezclan preguntas de las comprobaciones rápidas con preguntas de práctica de los mismos temas, así que algunas serán nuevas. Sin pistas durante la prueba.`)}</p>
      <p><b>${tx(`${n} of ${c.units.length} units mastered`, `${n} de ${c.units.length} unidades dominadas`)}</b></p>
      <table class="stack"><thead><tr><th>${tx('Unit', 'Unidad')}</th><th class="num">${tx('Best', 'Mejor')}</th><th>${tx('Status', 'Estado')}</th><th></th></tr></thead><tbody>
      ${c.units.map((un, u) => { const r = mRec(c, u); return `<tr><td>${tx('Unit', 'Unidad')} ${u + 1}: ${esc(un.title)}</td><td class="num" data-l="${tx('Best', 'Mejor')}">${r ? r.best + '%' : '–'}</td><td data-l="${tx('Status', 'Estado')}">${!r ? tx('Not taken', 'Sin tomar') : r.best >= MASTER_PCT ? '✓ ' + tx('Mastered', 'Dominada') : tx('Not yet', 'Todavía no')}</td>
        <td class="num" data-l=""><button class="btn sm ${r && r.best >= MASTER_PCT ? 'quiet' : ''}" data-act="mStart" data-c="${c.slug}" data-u="${u}">${r ? tx('Retake', 'Repetir') : tx('Start', 'Empezar')}</button></td></tr>`; }).join('')}</tbody></table>
      <p class="tiny muted">${tx('Informal practice result saved on this device. Not an official score.', 'Resultado de práctica informal guardado en este dispositivo. No es una calificación oficial.')}</p></div>`;
  }
  const un = c.units[MC.u], head = `${back}<div class="band qbox"><p class="muted small">${tx('Unit', 'Unidad')} ${MC.u + 1} ${tx('mastery check', '· prueba de dominio')}: ${esc(un.title)}</p>`;
  if (MC.done) {
    const p = pct(MC.score, MC.list.length), ok = p >= MASTER_PCT, nx = MC.u + 1 < c.units.length ? mUnitLessons(c, MC.u + 1)[0] : null;
    const weak = [...new Set(MC.missed.map(x => x.t === 'quiz' ? x.i : null).filter(x => x !== null))];
    return head + `<h1 tabindex="-1">${ok ? tx('Unit mastered', 'Unidad dominada') : tx('Not mastered yet', 'Todavía no dominada')}</h1><div class="score">${MC.score}/${MC.list.length}</div>
      <p>${p}%. ${ok ? tx(`You reached ${MASTER_PCT}%. You're ready for the next unit.`, `Llegaste a ${MASTER_PCT}%. Estás listo para la siguiente unidad.`) : tx(`${MASTER_PCT}% masters the unit. Review the lessons below, then try the check again: you'll get a new mix of questions.`, `Con ${MASTER_PCT}% dominas la unidad. Repasa las lecciones de abajo y vuelve a intentarlo: tendrás una mezcla nueva de preguntas.`)}</p>
      ${!ok && weak.length ? `<h2>${tx('Lessons to review', 'Lecciones para repasar')}</h2><ul class="list">${weak.map(i => `<li><a href="#lesson-${c.slug}-${i}">${esc(c.lessons[i].title)}</a></li>`).join('')}</ul>` : ''}
      ${MC.missed.length ? `<h2>${tx('Review what you missed', 'Repasa lo que fallaste')}</h2>${MC.missed.map(x => { const q = mQ(c, x); return `<details><summary>${esc(q.q)}</summary><p style="margin-top:10px"><b>${tx('Answer', 'Respuesta')}:</b> ${esc(q.choices[q.answer])}</p><p>${esc(q.explanation)}</p>${typeof solveHTML === 'function' ? solveHTML(q) : ''}</details>`; }).join('')}` : ''}
      <div class="row" style="margin-top:12px">${ok && nx !== null ? `<a class="btn" href="#lesson-${c.slug}-${nx}">${tx(`Start Unit ${MC.u + 2}`, `Empezar la unidad ${MC.u + 2}`)}</a>` : ''}<button class="btn ${ok ? 'quiet' : ''}" data-act="mStart" data-c="${c.slug}" data-u="${MC.u}">${tx('Try a new check', 'Intentar otra prueba')}</button><button class="btn ghost" data-act="mHome">${tx('All unit checks', 'Todas las pruebas')}</button></div>${typeof qbResults === 'function' ? qbResults('mastery', MC, x => mQ(c, x)) : ''}
      <p class="tiny muted">${tx('Informal practice result. Not an official score.', 'Resultado de práctica informal. No es una calificación oficial.')}</p></div>`;
  }
  if (MC.view != null && MC.list[MC.view]) return qbMasteryView(c, head);
  const x = MC.list[MC.i], q = mQ(c, x), ans = MC.picked !== null;
  return head + `${meter(pct(MC.i, MC.list.length))}<p class="muted small">${tx('Question', 'Pregunta')} ${MC.i + 1} ${tx('of', 'de')} ${MC.list.length}</p>
    ${x.t === 'bank' && typeof psg === 'function' ? psg(c, q) : ''}<h1 class="qtext" tabindex="-1">${esc(q.q)}</h1>
    <div class="opts" role="group" aria-label="${tx('Answer choices', 'Opciones de respuesta')}">${x.order.map((k, n) => { const cls = ans ? (k === q.answer ? 'right' : k === MC.picked ? 'wrong' : '') : ''; return `<button class="opt ${cls}" data-act="mAnswer" data-k="${k}" ${ans ? 'disabled' : ''}><span class="k">${'ABCDE'[n]}</span><span>${esc(q.choices[k])}</span></button>`; }).join('')}</div>
    ${ans ? `<div class="fb ${MC.picked === q.answer ? 'good' : 'bad'}" role="status"><b>${MC.picked === q.answer ? tx('Correct.', 'Correcto.') : tx('Not quite.', 'No exactamente.')}</b> ${MC.picked === q.answer ? '' : tx('The answer is ', 'La respuesta es ') + esc(q.choices[q.answer]) + '.'}<p style="margin:8px 0 12px">${esc(q.explanation)}</p>${typeof solveHTML === 'function' ? solveHTML(q, MC.picked, {order:x.order, c}) : ''}
    <button class="btn" data-act="mNext" id="nextq" data-qb="next">${MC.i + 1 === MC.list.length ? tx('See results', 'Ver resultados') : tx('Next question', 'Siguiente pregunta')}</button></div>` : ''}${typeof qbBar === 'function' ? qbBar('mastery') + qbMap('mastery') : ''}</div>`;
};

/* ---------- Hints for untimed practice ---------- */
const normT = s => String(s || '').toLowerCase().replace(/[^a-z0-9áéíóúñ%$.\/-]+/g, ' ').replace(/\.(\s|$)/g, ' ').replace(/\s+/g, ' ').trim();
const bigWords = s => normT(s).split(' ').filter(w => w.length >= 5 && !/^\d/.test(w));
function hintSteps(q){
  /* A reason or step is held back when it names the right answer, or uses one of the right answer's own longer words
     that the question and the ruled-out choice do not already use, so a hint never points at the answer. */
  const right = normT(q.choices[q.answer]), given = new Set(bigWords(q.q));
  const names = (t, ch) => { if (right.length >= 1 && (' ' + normT(t) + ' ').includes(' ' + right + ' ')) return true;
    const tw = new Set(bigWords(t)), cw = new Set(bigWords(ch || '')); return bigWords(q.choices[q.answer]).some(w => tw.has(w) && !given.has(w) && !cw.has(w)); };
  const tells = /correct answer|the answer is|right answer|is correct|is the answer|the key is/i, out = [];
  if (Array.isArray(q.steps) && q.steps.length >= 3 && !names(q.steps[0]) && !tells.test(q.steps[0])) out.push({kind:'step', text:q.steps[0]});
  const wrong = q.choices.map((ch, k) => k).filter(k => k !== q.answer);
  const why = q.lang !== 'es' && Array.isArray(q.whyNot) ? new Map(q.whyNot.filter(x => x && x[1]).map(x => [x[0], x[1]])) : new Map();
  const safe = wrong.filter(k => why.has(q.choices[k]) && !names(why.get(q.choices[k]), q.choices[k]) && !tells.test(why.get(q.choices[k])));
  safe.sort((a, b) => why.get(q.choices[a]).length - why.get(q.choices[b]).length);   // shortest reason first: it gives the least away
  const rest = wrong.filter(k => !safe.includes(k)), maxOut = q.choices.length - 2;   // always leave at least two choices
  if (maxOut < 1) return out;
  [...safe, ...rest].slice(0, Math.min(2, maxOut)).forEach(k => out.push({kind:'cut', k, text:safe.includes(k) ? why.get(q.choices[k]) : ''}));
  return out;
}
function hintHTML(q, it){
  const hs = hintSteps(q); if (!hs.length) return '';
  const n = Math.min(it.hint || 0, hs.length);
  const shown = hs.slice(0, n).map(h => h.kind === 'step' ? `<li><b>${tx('Start here', 'Empieza aquí')}:</b> <span lang="en" data-ct>${esc(h.text)}</span></li>`
    : `<li><b>${tx('Rule out', 'Descarta')}:</b> <span data-ct>${esc(q.choices[h.k])}</span>${h.text ? ` <span class="muted" lang="en" data-ct>(${esc(h.text)})</span>` : ''}</li>`).join('');
  return `<div class="hintbox" style="margin-top:10px">${n ? `<ul class="list small" role="status">${shown}</ul>` : ''}${n < hs.length ? `<button class="btn sm quiet" data-act="hint">${n ? tx('Another hint', 'Otra pista') : tx('Need a hint?', '¿Necesitas una pista?')}</button>` : ''}${n ? `<p class="tiny muted" style="margin:6px 0 0">${tx('Hints never give the answer away. Try it, then read the explanation.', 'Las pistas nunca dan la respuesta. Inténtalo y luego lee la explicación.')}</p>` : ''}</div>`;
}

/* ---------- "Was this lesson clear?" ---------- */
const CLEAR = [['yes', 'Yes, clear', 'Sí, clara'], ['partly', 'Partly', 'En parte'], ['no', 'No, confusing', 'No, confusa']];
function lessonClearHTML(c, i){
  if (!c.full) return '';
  const key = c.id + ':' + i, r = mObj('clarity')[key], es = (c.lessons[i] || {}).lang === 'es' || esUI();
  const L = (en, sp) => es ? sp : en;
  return `<section class="clear noprint" style="margin:22px 0" aria-labelledby="clh"><h2 id="clh">${L('Was this lesson clear?', '¿Te quedó clara esta lección?')}</h2>
    <div class="row" role="group" aria-labelledby="clh">${CLEAR.map(([v, en, sp]) => `<button class="btn sm ${r && r.r === v ? '' : 'quiet'}" data-act="clear" data-c="${c.id}" data-i="${i}" data-v="${v}" aria-pressed="${!!(r && r.r === v)}">${L(en, sp)}</button>`).join('')}</div>
    ${r && r.r === 'yes' ? `<p class="small muted" role="status" style="margin-top:8px">${L('Thanks! Your answer is saved on this device.', '¡Gracias! Tu respuesta se guardó en este dispositivo.')}</p>` : ''}
    ${r && r.r !== 'yes' ? `<div style="margin-top:10px"><label for="clnote">${L('What was confusing? (optional)', '¿Qué no quedó claro? (opcional)')}</label><textarea id="clnote" maxlength="1500" placeholder="${L('For example: the second example skipped a step.', 'Por ejemplo: el segundo ejemplo se saltó un paso.')}">${esc(r.note || '')}</textarea>
      <div class="row" style="margin-top:8px"><button class="btn sm quiet" data-act="clearSave" data-c="${c.id}" data-i="${i}">${L('Save', 'Guardar')}</button>${typeof reportMail === 'function' ? `<button class="btn sm" data-act="clearSend" data-c="${c.id}" data-i="${i}">${typeof REQUEST_EMAIL !== 'undefined' && REQUEST_EMAIL ? L('Save and email to McLearn Media', 'Guardar y enviar a McLearn Media') : L('Save as a problem report', 'Guardar como reporte')}</button>` : ''}</div>
      <p class="tiny muted" style="margin-top:6px">${L('Saved on this device. Emailing opens your own email app, so nothing is sent until you press send. Please leave out private information.', 'Se guarda en este dispositivo. Enviar abre tu propia app de correo, así que nada se envía hasta que presiones enviar. No incluyas información privada.')}</p>
      ${r.r === 'no' || r.r === 'partly' ? `<p class="small" style="margin-top:6px">${L('Want it explained another way?', '¿Quieres otra explicación?')} ${c.lessons[i] && c.lessons[i].example ? L('Re-read the Show me example, ', 'Vuelve a leer el ejemplo, ') : ''}${L('try the flashcards, or ask the tutor.', 'usa las tarjetas o pregúntale al tutor.')}</p>` : ''}</div>` : ''}</section>`;
}

Object.assign(A, {
  mStart(b){ const c = bySlug(b.dataset.c), u = +b.dataset.u, go = () => { MC = {cid:c.id, u, list:unitPool(c, u), i:0, picked:null, score:0, missed:[], done:false}; const h = '#mastery-' + c.slug; if (location.hash === h) render(); else location.hash = h; };
    const w = ensureFull(c); if (w) w.then(go, () => toast(tx('This course could not be loaded. Check your connection and try again.', 'No se pudo cargar este curso. Revisa tu conexión e inténtalo de nuevo.'))); else go(); },
  mHome(){ MC = null; render(); },
  mAnswer(b){ if (!MC || MC.picked !== null) return; const c = byId(MC.cid), x = MC.list[MC.i], q = mQ(c, x), k = +b.dataset.k, ok = k === q.answer;
    MC.picked = k; x.pk = k; S.questionAttempts++; if (ok) { MC.score++; S.correctAnswers++; } else MC.missed.push(x); if (x.t === 'bank') S.qLast[c.id + ':' + x.qi] = ok ? 1 : 0; save(); redraw(); const n = $('#nextq'); if (n) n.focus(); },
  mNext(){ const c = byId(MC.cid); MC.i++; MC.picked = null; MC.view = null;
    if (MC.i >= MC.list.length) { MC.done = true; const p = pct(MC.score, MC.list.length), m = mObj('mastery'), k = mKey(c, MC.u), r = m[k] || {best:0, tries:0};
      m[k] = {best:Math.max(r.best, p), last:p, tries:r.tries + 1, date:new Date().toISOString()}; startCourse(c);
      log(`Unit ${MC.u + 1} mastery check (${c.title}): ${MC.score}/${MC.list.length}${p >= MASTER_PCT ? ', mastered' : ''}`); }
    save(); render(); },
  mSkip(b){ mObj('masterySkip')[b.dataset.c + ':' + b.dataset.u] = new Date().toISOString(); save(); redraw(); },
  hint(){ if (!P || P.exam || P.picked !== null) return; const it = P.list[P.i]; it.hint = (it.hint || 0) + 1; redraw(); const h = document.querySelector('.hintbox [role=status]'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({preventScroll:true}); } },
  clear(b){ const key = b.dataset.c + ':' + b.dataset.i, m = mObj('clarity'), old = m[key] || {}; m[key] = {r:b.dataset.v, note:b.dataset.v === 'yes' ? '' : (old.note || ''), date:new Date().toISOString()}; save(); redraw(); },
  clearSave(b){ const key = b.dataset.c + ':' + b.dataset.i, m = mObj('clarity'), ta = $('#clnote'); if (!m[key]) return; m[key].note = ta ? ta.value.trim().slice(0, 1500) : ''; save(); toast(tx('Saved. Thank you.', 'Guardado. Gracias.')); },
  clearSend(b){ const c = byId(b.dataset.c), i = +b.dataset.i, key = c.id + ':' + i, m = mObj('clarity'), ta = $('#clnote'), l = c.lessons[i]; if (!m[key]) return;
    m[key].note = ta ? ta.value.trim().slice(0, 1500) : ''; m[key].sent = new Date().toISOString();
    const r = {id:uid(), course:c.title, kind:'This lesson was unclear', note:(m[key].r === 'partly' ? 'Partly clear. ' : 'Confusing. ') + (m[key].note || ''), where:`Course: ${c.title}\nLesson ${i + 1}: ${l ? l.title : ''}`, page:location.hash || '#home', date:new Date().toISOString()};
    if (typeof reportList === 'function') { reportList().unshift(r); S.reports = S.reports.slice(0, 100); }
    log('Lesson feedback: ' + (l ? l.title : '')); save(); toast(tx('Saved. Thank you.', 'Guardado. Gracias.')); if (typeof reportMail === 'function') reportMail(r); }
});
if (typeof REPORT_KINDS !== 'undefined' && !REPORT_KINDS.includes('This lesson was unclear')) REPORT_KINDS.splice(REPORT_KINDS.length - 1, 0, 'This lesson was unclear');

/* Course page: add a link to the unit checks next to the other study tools. */
function masteryAfterRender(){
  const m = (location.hash.slice(1)).match(/^course-(.+)$/), c = m && bySlug(m[1]);
  if (!c || !c.full || !c.units) return;
  const g = document.querySelector(`#main a[href="#guide-${c.slug}"]`);
  if (g && !document.querySelector(`#main a[href="#mastery-${c.slug}"]`)) g.insertAdjacentHTML('afterend', `<a class="btn sm quiet" href="#mastery-${c.slug}">${tx('Unit mastery checks', 'Pruebas de dominio')}</a>`);
}
const _afterRenderMastery = afterRender;
afterRender = function(){ _afterRenderMastery.apply(this, arguments); masteryAfterRender(); };
