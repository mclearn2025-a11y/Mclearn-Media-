/* ===================== McLearn Virtual Classroom (classroom.js) =====================
   Every lesson in every course opens in the same classroom, built once and improved for all courses:
   - Six steps with big buttons: Watch (narrated slides with captions and a transcript, listen, the lesson goals),
     Learn (the lesson itself, examples, key terms), See it (diagrams, the key-ideas map, the unit's study aids),
     Check (quick check, practice, think it through), Apply (the task, done-when, reflect, mark complete),
     Notes (my notes, explain it back, sources). A step with nothing in it is left out.
   - "Whole lesson on one page" shows every step in one scroll (saved as S.vcAll); printing always shows everything.
   - Ask your tutor: the subject tutor for this course (helpdesk.js SPEC), grounded in this lesson's text. It is AI,
     labeled as AI, and opens the help chat on the Tutor role.
   - Learner support: my teacher (a real person, only through a class), the study and career counselor assistants (AI),
     and Get help (#gethelp) for crisis, health, mental-health and disability help outside McLearn.
   The lesson page is drawn by V.lesson and decorated by other files first (pictures, lesson video, teaching layer,
   walkfix, structure); this file only sorts the finished parts into steps, so new lesson parts need a line in vcStepOf.
   Built in LAST (after brand.js, see buildpage.py). Styles in classroom.css. */

const VC = {key:'', step:'watch'};
const VC_STEPS = [
  ['watch', 'video', ['Watch', 'Ver'], ['Video, captions and transcript', 'Video, subtítulos y transcripción']],
  ['learn', 'book', ['Learn', 'Aprender'], ['The lesson, examples and key terms', 'La lección, ejemplos y términos']],
  ['see', 'picture', ['See it', 'Visual'], ['Diagrams, the idea map and study aids', 'Diagramas, mapa de ideas y apoyos']],
  ['check', 'quiz', ['Check', 'Comprobar'], ['Quick check and practice', 'Comprobación y práctica']],
  ['apply', 'apply', ['Apply', 'Aplicar'], ['Do the task and finish the lesson', 'Haz la tarea y termina la lección']],
  ['notes', 'pencil', ['Notes', 'Notas'], ['My notes, explain it back, sources', 'Mis notas, explícalo, fuentes']]
];
const vcName = k => { const s = VC_STEPS.find(x => x[0] === k); return s ? tx(s[2][0], s[2][1]) : k; };

/* Which step a part of the lesson belongs to. Unknown parts go to Learn. */
function vcStepOf(el){
  const id = el.id || '', cl = el.classList, h = ((el.querySelector(':scope > h2, :scope > summary, :scope > header h2, :scope > h3') || {}).textContent || '').trim();
  if (el.tagName === 'H1' || cl.contains('vc-eyebrow')) return null;
  if (cl.contains('askai')) return 'hide';
  if (id === 'speak') return 'learn';
  if (cl.contains('voice-studio')) return 'notes';
  if (cl.contains('preview') || cl.contains('wf-prev') || id === 'watch' || cl.contains('watch') || cl.contains('goals') || cl.contains('objective') || cl.contains('mastery-banner') || cl.contains('mb')) return 'watch';
  if (el.tagName === 'FIGURE' || cl.contains('aids')) return 'see';
  if (id === 'qc' || id === 'think' || id === 'lt' || /^(Practice exercises|Ejercicios de práctica|Quick check|Comprobación rápida)/i.test(h)) return 'check';
  if (/^(Apply it|Aplícalo)/i.test(h) || cl.contains('clear') || id === 'clear') return 'apply';
  if ((cl.contains('row') && el.querySelector('[data-act="toggleLesson"], [data-act="startSet"]')) || (el.tagName === 'P' && (cl.contains('tiny') || el.querySelector('[data-act*="eport"], [data-act*="Report"]')))) return 'apply';
  if (/^(Sources and further reading|Fuentes)/i.test(h)) return 'notes';
  return 'learn';
}

function vcBuild(){
  const m = location.hash.match(/^#lesson-(.+)-(\d+)$/); if (!m) { document.body.classList.remove('vc-on'); return; }
  const c = bySlug(decodeURIComponent(m[1])), i = +m[2], main = $('#main'), art = main && main.querySelector(':scope > article.band.reading');
  if (!c || !art || !c.lessons || !c.lessons[i] || main.querySelector('.vc')) return;
  const key = c.id + ':' + i, l = c.lessons[i];
  if (VC.key !== key) { VC.key = key; VC.step = S.learnMode === 'text' ? 'learn' : 'watch'; }
  const panes = {}; VC_STEPS.forEach(([k]) => { panes[k] = []; });
  [...art.children].forEach(el => { const k = vcStepOf(el); if (k === 'hide') el.hidden = true; else if (k) panes[k].push(el); });
  /* The extras that walkfix folded under the lesson (tutor, explain it back, my notes) belong in Notes, open. */
  const ex = main.querySelector(':scope > details.wf-extras');
  if (ex) { [...ex.children].filter(x => x.tagName !== 'SUMMARY').forEach(x => { x.classList.remove('band'); panes.notes.push(x); }); ex.remove(); }
  /* Watch opens like the start of class: the video first, then what you will learn, then the 60-second preview and Listen. */
  const wOrd = el => el.id === 'watch' || el.classList.contains('watch') ? 0 : el.classList.contains('goals') || el.classList.contains('objective') ? 1 : 2;
  panes.watch.sort((a, b) => wOrd(a) - wOrd(b));
  panes.learn.sort((a, b) => (b.id === 'speak') - (a.id === 'speak'));
  const steps = VC_STEPS.filter(([k]) => panes[k].length);
  if (!steps.find(s => s[0] === VC.step)) VC.step = steps[0][0];
  const all = !!S.vcAll, sp = typeof tutorSpec === 'function' ? tutorSpec(c, l) : 'academic', tn = typeof specName === 'function' ? specName(sp) : tx('AI tutor', 'Tutor de IA');

  /* Classroom frame: eyebrow + steps inside the article, the tutor and support rail beside it. */
  const h1 = art.querySelector(':scope > h1');
  const strip = `<nav class="vc-steps noprint" aria-label="${esc(tx('Lesson steps', 'Pasos de la lección'))}">${steps.map(([k, ic, t, d], n) => `<button type="button" class="vc-step${!all && k === VC.step ? ' on' : ''}" data-act="vcStep" data-s="${k}"${!all && k === VC.step ? ' aria-current="step"' : ''} title="${esc(tx(d[0], d[1]))}"><span class="vc-n" aria-hidden="true">${n + 1}</span>${ico(ic)}<span class="vc-t">${esc(tx(t[0], t[1]))}</span></button>`).join('')}</nav>`;
  h1.insertAdjacentHTML('beforebegin', `<p class="vc-eyebrow">${ico('teach')}<span>${esc(tx('McLearn Virtual Classroom', 'Aula virtual McLearn'))}</span></p>`);
  h1.insertAdjacentHTML('afterend', lmBar() + strip);
  let after = art.querySelector(':scope > .vc-steps');
  steps.forEach(([k, ic, t, d], n) => {
    const sec = document.createElement('section'); sec.className = 'vc-pane'; sec.dataset.step = k; sec.id = 'vc-' + k; sec.setAttribute('aria-labelledby', 'vch-' + k);
    sec.hidden = !all && k !== VC.step;
    sec.innerHTML = `<h2 class="vc-h" id="vch-${k}" tabindex="-1"><span class="vc-n" aria-hidden="true">${n + 1}</span>${esc(tx(t[0], t[1]))}<small>${esc(tx(d[0], d[1]))}</small></h2>`;
    panes[k].forEach(el => sec.appendChild(el));
    const prev = steps[n - 1], next = steps[n + 1];
    const nextL = i + 1 < c.lessons.length ? `<a class="btn vc-go" href="#lesson-${c.slug}-${i + 1}">${esc(tx('Next lesson', 'Siguiente lección'))}${ico('next')}</a>` : `<a class="btn vc-go" href="#practice-${c.slug}">${esc(tx('Practice this course', 'Practicar este curso'))}${ico('next')}</a>`;
    if (!all) sec.insertAdjacentHTML('beforeend', `<div class="vc-foot noprint">${prev ? `<button type="button" class="btn quiet" data-act="vcStep" data-s="${prev[0]}" data-f="1">${ico('back')}<span>${esc(tx('Back', 'Atrás'))}: ${esc(tx(prev[2][0], prev[2][1]))}</span></button>` : '<span></span>'}
      ${next ? `<button type="button" class="btn vc-go" data-act="vcStep" data-s="${next[0]}" data-f="1"><span>${esc(tx('Next', 'Siguiente'))}: ${esc(tx(next[2][0], next[2][1]))}</span>${ico('next')}</button>` : nextL}</div>`);
    after.after(sec); after = sec;
  });
  art.insertAdjacentHTML('beforeend', `<p class="vc-all noprint"><button type="button" class="link small" data-act="vcAll">${esc(all ? tx('Show one step at a time', 'Mostrar un paso a la vez') : tx('Show the whole lesson on one page', 'Mostrar toda la lección en una página'))}</button></p>`);

  /* Wrong quick-check answers on this lesson, for "Explain my wrong answer". */
  const wrong = (l.quiz || []).map((q, k) => ({q, k, p:LQ[key + ':' + k]})).filter(x => x.p !== undefined && x.p !== x.q.answer);
  const chips = [[tx('Explain this lesson more simply', 'Explícame esta lección más fácil'), 'simple'], [tx('Give me another example', 'Dame otro ejemplo'), 'example'], [tx('Quiz me on this lesson', 'Hazme preguntas de esta lección'), 'quiz'], [tx('What do the key terms mean?', '¿Qué significan los términos clave?'), 'terms']];
  if (wrong.length) chips.unshift([tx('Explain my wrong answer', 'Explica mi respuesta incorrecta'), 'wrong']);
  const rail = `<aside class="vc-rail noprint" aria-label="${esc(tx('Classroom help', 'Ayuda del aula'))}">
    <section class="vc-card vc-tutor" aria-labelledby="vct"><p class="vc-badge">${esc(tx('AI · available any time', 'IA · disponible siempre'))}</p>
      <h2 id="vct">${ico('chat')}<span>${esc(tx(`Ask your ${tn}`, `Pregunta a tu ${tn}`))}</span></h2>
      <p class="small muted">${esc(tx('Answers from this lesson. Ask a question, get it explained another way, or practice what you just learned.', 'Responde con esta lección. Pregunta, pide otra explicación o practica lo que aprendiste.'))}</p>
      <div class="vc-chips">${chips.map(([t, k]) => `<button type="button" class="chip" data-act="vcAsk" data-k="${k}">${esc(t)}</button>`).join('')}</div>
      <form data-form="vcAsk" class="vc-ask"><label class="sr" for="vcq">${esc(tx(`Ask your ${tn} about this lesson`, `Pregunta a tu ${tn} sobre esta lección`))}</label><input id="vcq" name="q" maxlength="600" autocomplete="off" placeholder="${esc(tx('Type a question…', 'Escribe una pregunta…'))}"><button class="btn sm">${esc(tx('Ask', 'Preguntar'))}</button></form>
      <p class="tiny muted">${esc(tx('The tutor is AI, not a person, and can be wrong: check it against the lesson. It says when it is not sure.', 'El tutor es IA, no una persona, y puede equivocarse: compáralo con la lección. Dice cuando no está seguro.'))}</p></section>
    <section class="vc-card vc-support" aria-labelledby="vcs"><h2 id="vcs">${ico('help')}<span>${esc(tx('Learner support', 'Apoyo al estudiante'))}</span></h2>
      <ul class="vc-help">
        <li><button type="button" class="vc-li" data-act="vcRole" data-r="teacher">${ico('account')}<span><b>${esc(tx('My teacher', 'Mi maestro'))}</b><small>${esc(tx('A real person, through your class. Answers when online.', 'Una persona real, por tu clase. Responde cuando esté en línea.'))}</small></span></button></li>
        <li><button type="button" class="vc-li" data-act="vcRole" data-r="counselor">${ico('calendar')}<span><b>${esc(tx('Study counselor assistant', 'Asistente de estudio'))}</b><small>${esc(tx('AI: your pace, schedule and next step.', 'IA: tu ritmo, horario y siguiente paso.'))}</small></span></button></li>
        <li><button type="button" class="vc-li" data-act="vcRole" data-r="advisor">${ico('compass')}<span><b>${esc(tx('Career counselor assistant', 'Asistente de carrera'))}</b><small>${esc(tx('AI: courses, careers and official requirements.', 'IA: cursos, carreras y requisitos oficiales.'))}</small></span></button></li>
        <li><a class="vc-li vc-urgent" href="#gethelp">${ico('flag')}<span><b>${esc(tx('Get help', 'Obtener ayuda'))}</b><small>${esc(tx('Crisis, health and disability help outside McLearn.', 'Ayuda en crisis, salud y discapacidad fuera de McLearn.'))}</small></span></a></li>
      </ul></section></aside>`;
  const wrap = document.createElement('div'); wrap.className = 'vc' + (all ? ' vc-allon' : '');
  art.before(wrap); wrap.appendChild(art); wrap.insertAdjacentHTML('beforeend', rail);
  document.body.classList.add('vc-on');
}

/* Ask the tutor: the help chat opens on the Tutor role, using this lesson, and the question is sent. */
function vcAskText(k){
  const m = location.hash.match(/^#lesson-(.+)-(\d+)$/), c = m && bySlug(decodeURIComponent(m[1])), i = m ? +m[2] : 0, l = c && c.lessons[i]; if (!l) return '';
  if (k === 'simple') return tx(`Explain "${l.title}" more simply, like you are talking to a beginner.`, `Explica "${l.title}" de forma más sencilla, como para alguien que empieza.`);
  if (k === 'example') return tx(`Give me another real-life example of the main idea in "${l.title}".`, `Dame otro ejemplo de la vida real de la idea principal de "${l.title}".`);
  if (k === 'quiz') return tx(`Quiz me with one question about "${l.title}", then tell me if my answer is right.`, `Hazme una pregunta sobre "${l.title}" y luego dime si mi respuesta es correcta.`);
  if (k === 'terms') return tx(`What do the key terms in "${l.title}" mean, in plain words?`, `¿Qué significan los términos clave de "${l.title}", en palabras sencillas?`);
  if (k === 'wrong') { const key = c.id + ':' + i, w = (l.quiz || []).map((q, n) => ({q, p:LQ[key + ':' + n]})).find(x => x.p !== undefined && x.p !== x.q.answer); if (!w) return '';
    return tx(`I got this quick-check question wrong: "${w.q.q}" I chose "${w.q.choices[w.p]}". Why is "${w.q.choices[w.q.answer]}" right, and what did I miss?`, `Fallé esta pregunta: "${w.q.q}" Elegí "${w.q.choices[w.p]}". ¿Por qué "${w.q.choices[w.q.answer]}" es la correcta y qué me faltó?`); }
  return '';
}
function vcOpen(role, text){
  if (typeof hdShow !== 'function') { location.hash = 'studyhelp'; return; }
  HD.role = role; HD.useCtx = true; if (typeof hdKeep === 'function') hdKeep();
  hdShow(true, !text); if (text) hdSend(text);
}
Object.assign(A, {
  vcStep(b){ const k = b.dataset.s; VC.step = k;
    if (S.vcAll) { const t = document.getElementById('vc-' + k); if (t) { t.scrollIntoView({block:'start'}); const h = t.querySelector('.vc-h'); if (h) h.focus({preventScroll:true}); } return; }
    document.querySelectorAll('#main .vc-pane').forEach(p => { p.hidden = p.dataset.step !== k; });
    document.querySelectorAll('#main .vc-step').forEach(s => { const on = s.dataset.s === k; s.classList.toggle('on', on); on ? s.setAttribute('aria-current', 'step') : s.removeAttribute('aria-current'); });
    const strip = document.querySelector('#main .vc-steps'), h = document.getElementById('vch-' + k);
    if (b.dataset.f && strip) strip.scrollIntoView({block:'start'});
    if (h) h.focus({preventScroll:!b.dataset.f}); },
  vcAll(){ S.vcAll = !S.vcAll; save(); redraw(); },
  vcAsk(b){ const t = vcAskText(b.dataset.k); if (t) vcOpen('tutor', t); },
  vcRole(b){ vcOpen(b.dataset.r, ''); }
});
document.addEventListener('submit', e => { const f = e.target; if (!f.dataset || f.dataset.form !== 'vcAsk') return; e.preventDefault(); const q = (f.q.value || '').trim(); if (!q) { f.q.focus(); toast(tx('Type your question first.', 'Escribe tu pregunta primero.')); return; } f.q.value = ''; vcOpen('tutor', q); });
/* A link or "jump" to a part of the lesson (for example #qc) opens the step that holds it first. */
document.addEventListener('click', e => { const a = e.target.closest('#main .vc a[href^="#"]:not([href^="#lesson-"]):not([href^="#gethelp"])'); if (!a) return;
  const t = document.getElementById(a.getAttribute('href').slice(1)), pane = t && t.closest('.vc-pane'); if (pane && pane.hidden) { e.preventDefault(); A.vcStep({dataset:{s:pane.dataset.step}}); t.scrollIntoView({block:'start'}); } }, true);
const _jumpVC = A.jump;
A.jump = b => { const el = document.getElementById(b.dataset.id), pane = el && el.closest('.vc-pane'); if (pane && pane.hidden) A.vcStep({dataset:{s:pane.dataset.step}}); _jumpVC(b); };
addEventListener('beforeprint', () => document.querySelectorAll('#main .vc-pane[hidden]').forEach(p => { p.hidden = false; p.dataset.ph = '1'; }));
addEventListener('afterprint', () => document.querySelectorAll('#main .vc-pane[data-ph]').forEach(p => { p.hidden = p.dataset.step !== VC.step; delete p.dataset.ph; }));
AFTER.push(() => { try { vcBuild(); } catch (e) { if (window.console) console.error('classroom', e); } });

/* ===================== Get help (#gethelp) =====================
   Referral page: McLearn is a learning platform, so it refers learners to real, free services for anything outside
   its role. Numbers checked 2026-12-13 against each service's own site or SAMHSA/VA pages. Recheck each year:
   these change (the 988 LGBTQ+ youth option ended in July 2025, so it is not listed). */
const GH_DATE = '2026-12-31';
const GH = [
  {id:'now', t:['Right now: crisis or danger', 'Ahora mismo: crisis o peligro'], urgent:true, items:[
    ['911', ['Emergency: someone is in danger or badly hurt', 'Emergencia: alguien está en peligro o gravemente herido'], 'tel:911', ['Call 911', 'Llama al 911']],
    ['988 Suicide and Crisis Lifeline', ['Free, 24/7, for anyone in emotional distress or thinking about suicide. Call or text 988, or chat online. Spanish: press 2, or text AYUDA to 988. Veterans: press 1.', 'Gratis, 24/7, para cualquier persona en crisis emocional o con pensamientos de suicidio. Llama o envía un texto al 988, o chatea en línea. En español: marca 2 o envía AYUDA al 988. Veteranos: marca 1.'], 'https://988lifeline.org/', ['Chat online or learn more', 'Chatea en línea o infórmate'], 'tel:988'],
    ['Crisis Text Line', ['Free, 24/7 text support with a trained volunteer. Text HOME to 741741.', 'Apoyo gratis por texto, 24/7. Envía HOME (o AYUDA en español) al 741741.'], 'https://www.crisistextline.org/', ['Visit Crisis Text Line', 'Visitar Crisis Text Line']],
    ['Childhelp National Child Abuse Hotline', ['If a child or teen is being hurt or is not safe: 1-800-422-4453, 24/7.', 'Si un niño o adolescente sufre daño o no está seguro: 1-800-422-4453, 24/7.'], 'https://www.childhelphotline.org/', ['Visit Childhelp', 'Visitar Childhelp'], 'tel:18004224453'],
    ['National Domestic Violence Hotline', ['1-800-799-7233, text START to 88788, or chat online. 24/7.', '1-800-799-7233, envía START al 88788 o chatea en línea. 24/7.'], 'https://www.thehotline.org/', ['Visit the Hotline', 'Visitar la línea'], 'tel:18007997233'],
    ['Poison Help', ['Poisoning or a medicine mistake: 1-800-222-1222, 24/7.', 'Intoxicación o error con medicinas: 1-800-222-1222, 24/7.'], 'tel:18002221222', ['Call Poison Help', 'Llamar a Poison Help']]]},
  {id:'mind', t:['Mental health and substance use', 'Salud mental y uso de sustancias'], items:[
    ['SAMHSA National Helpline', ['Free, confidential treatment referral and information, 24/7, English and Spanish: 1-800-662-4357. It refers you to local help; it is not counseling.', 'Referencias gratis y confidenciales, 24/7, en inglés y español: 1-800-662-4357. Te conecta con ayuda local; no es consejería.'], 'https://www.samhsa.gov/find-help/helplines/national-helpline', ['Visit SAMHSA', 'Visitar SAMHSA'], 'tel:18006624357'],
    ['FindTreatment.gov', ['Search by ZIP code for state-licensed care for mental health and substance use. Run by the federal government.', 'Busca por código postal atención con licencia estatal para salud mental y uso de sustancias. Del gobierno federal.'], 'https://findtreatment.gov/', ['Search for care', 'Buscar atención']],
    ['Mississippi Department of Mental Health', ['Mississippi help with mental health, substance use and developmental disabilities, 24/7: 1-877-210-8513.', 'Ayuda en Mississippi, 24/7: 1-877-210-8513.'], 'https://www.dmh.ms.gov/help/', ['Visit the Mississippi page', 'Visitar la página'], 'tel:18772108513'],
    ['National Maternal Mental Health Hotline', ['For pregnant women, new parents and families. Call or text 1-833-852-6262, 24/7, English and Spanish.', 'Para embarazadas, nuevos padres y familias. Llama o envía un texto al 1-833-852-6262, 24/7.'], 'https://mchb.hrsa.gov/national-maternal-mental-health-hotline', ['Visit the hotline', 'Visitar la línea'], 'tel:18338526262'],
    ['National Alliance for Eating Disorders', ['Helpline run by licensed therapists, Monday to Friday, 9 a.m. to 7 p.m. Eastern: 1-866-662-1235. In a crisis, use 988.', 'Línea con terapeutas, lunes a viernes, 9 a.m. a 7 p.m. hora del Este: 1-866-662-1235. En una crisis, usa el 988.'], 'https://www.allianceforeatingdisorders.com/', ['Visit the Alliance', 'Visitar la Alianza'], 'tel:18666621235'],
    ['NAMI HelpLine', ['Information and support about mental health, Monday to Friday, 10 a.m. to 10 p.m. Eastern: 1-800-950-6264, or text NAMI to 62640.', 'Información y apoyo sobre salud mental, lunes a viernes, 10 a.m. a 10 p.m. hora del Este: 1-800-950-6264.'], 'https://www.nami.org/support-education/nami-helpline/', ['Visit NAMI', 'Visitar NAMI'], 'tel:18009506264']]},
  {id:'health', t:['Health care', 'Atención médica'], items:[
    ['Find a Health Center (HRSA)', ['Community health centers near you. Fees are based on income, and you can get care even if you cannot pay.', 'Centros de salud comunitarios cerca de ti. El costo depende de tus ingresos y te atienden aunque no puedas pagar.'], 'https://findahealthcenter.hrsa.gov/', ['Find a health center', 'Buscar un centro de salud']],
    ['211', ['Local help with food, housing, bills, health care and more. Call or text 211.', 'Ayuda local con comida, vivienda, cuentas, salud y más. Llama o envía un texto al 211.'], 'https://www.211.org/', ['Visit 211', 'Visitar 211'], 'tel:211']]},
  {id:'access', t:['Disability and accommodations', 'Discapacidad y adaptaciones'], items:[
    [['Your school or college', 'Tu escuela o universidad'], ['For testing or class accommodations, contact your school\'s 504 coordinator, special education office or college disability services office. For a test like Praxis, ACT or SAT, request accommodations from the test maker well before test day.', 'Para adaptaciones en clases o exámenes, contacta al coordinador 504, la oficina de educación especial o la oficina de servicios para discapacidad de tu universidad. Para Praxis, ACT o SAT, pide adaptaciones al organizador del examen con tiempo.'], '#testday', ['Test-day toolkit', 'Kit para el día del examen']],
    ['ADA National Network', ['Free, confidential answers about the Americans with Disabilities Act: 1-800-949-4232.', 'Respuestas gratis y confidenciales sobre la ley ADA: 1-800-949-4232.'], 'https://adata.org/', ['Visit the ADA National Network', 'Visitar ADA National Network'], 'tel:18009494232'],
    ['Job Accommodation Network (JAN)', ['Free, confidential guidance on workplace accommodations: 1-800-526-7234.', 'Orientación gratis y confidencial sobre adaptaciones en el trabajo: 1-800-526-7234.'], 'https://askjan.org/', ['Visit JAN', 'Visitar JAN'], 'tel:18005267234'],
    ['Parent Center Hub', ['Find the free parent training and information center for families of children with disabilities in your state.', 'Encuentra el centro gratuito de información para familias de niños con discapacidad en tu estado.'], 'https://www.parentcenterhub.org/find-your-center/', ['Find my parent center', 'Buscar mi centro']]]}
];
/* Human roles McLearn plans. They are shown as roles only: no one is named until a real, qualified person is hired,
   and then their name and qualifications go here (staff: [{name, role, qual}]) and nowhere else first. */
const STAFF_ROLES = [
  [['Academic and career counselors', 'Consejeros académicos y de carrera'], ['Help learners discover interests, choose courses, understand career pathways and build an education plan.', 'Ayudan a descubrir intereses, elegir cursos, entender rutas profesionales y armar un plan.']],
  [['Teachers', 'Maestros'], ['Deliver structured lessons, explain concepts, monitor understanding and support learner growth.', 'Dan lecciones estructuradas, explican, revisan la comprensión y apoyan el avance.']],
  [['Instructors', 'Instructores'], ['Specialized training, demonstrations, practical exercises and technical instruction.', 'Formación especializada, demostraciones, ejercicios prácticos e instrucción técnica.']],
  [['Professors and subject-matter experts', 'Profesores y expertos en la materia'], ['Advanced instruction, academic depth, research-based explanations and subject expertise.', 'Instrucción avanzada, profundidad académica y explicaciones basadas en investigación.']]
];
const STAFF = [];
I.lifebuoy = '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M5.6 5.6l3.6 3.6M14.8 14.8l3.6 3.6M18.4 5.6l-3.6 3.6M9.2 14.8l-3.6 3.6"/>';
NAV.push(['gethelp', 'Get help']);
const ghName = n => Array.isArray(n) ? tx(n[0], n[1]) : n;
const ghExt = h => /^https?:/.test(h);
V.gethelp = () => `<header class="pagehead gh-head"><h1 tabindex="-1">${esc(tx('Get help', 'Obtener ayuda'))}</h1>
  <p class="lead muted">${esc(tx('McLearn helps you learn. For anything outside learning, these free services have trained people ready to help.', 'McLearn te ayuda a aprender. Para todo lo demás, estos servicios gratuitos tienen personas capacitadas para ayudarte.'))}</p></header>
  <div class="gh-now" role="note"><b>${esc(tx('If you or someone else is in danger, call 911 now. If you are thinking about suicide or are in crisis, call or text 988.', 'Si tú u otra persona está en peligro, llama al 911 ahora. Si piensas en el suicidio o estás en crisis, llama o envía un texto al 988.'))}</b>
    <div class="row"><a class="btn" href="tel:911">${esc(tx('Call 911', 'Llamar al 911'))}</a><a class="btn" href="tel:988">${esc(tx('Call 988', 'Llamar al 988'))}</a><a class="btn quiet" href="sms:988">${esc(tx('Text 988', 'Texto al 988'))}</a></div></div>
  ${GH.map(g => `<section class="sec gh-sec${g.urgent ? ' gh-urgent' : ''}" aria-labelledby="gh-${g.id}"><h2 id="gh-${g.id}">${esc(tx(g.t[0], g.t[1]))}</h2><div class="gh-grid">
    ${g.items.filter(x => !(g.urgent && x[2] === 'tel:911')).map(([n, d, href, label, tel]) => `<article class="tile gh-item"><b>${esc(ghName(n))}</b><span class="small">${esc(tx(d[0], d[1]))}</span>
      <span class="row">${tel ? `<a class="btn sm" href="${esc(tel)}">${esc(tx('Call', 'Llamar'))}</a>` : ''}<a class="btn sm ${tel ? 'quiet' : ''}" href="${esc(href)}"${ghExt(href) ? ' target="_blank" rel="noopener"' : ''}>${esc(tx(label[0], label[1]))}${ghExt(href) ? `<span class="sr"> ${esc(tx('(opens in a new tab)', '(se abre en una pestaña nueva)'))}</span>` : ''}</a></span></article>`).join('')}</div></section>`).join('')}
  <section class="sec" aria-labelledby="gh-mc"><h2 id="gh-mc">${esc(tx('Help inside McLearn', 'Ayuda dentro de McLearn'))}</h2><div class="gh-grid">
    <article class="tile gh-item"><b>${esc(tx('AI tutor and study helpers', 'Tutor y ayudas de estudio con IA'))}</b><span class="small">${esc(tx('Any hour, on every screen. They are AI, not people, and they answer from your course.', 'A cualquier hora, en cada pantalla. Son IA, no personas, y responden con tu curso.'))}</span><span class="row"><button class="btn sm" data-act="vcRole" data-r="tutor">${esc(tx('Open the help chat', 'Abrir el chat de ayuda'))}</button></span></article>
    <article class="tile gh-item"><b>${esc(tx('My teacher', 'Mi maestro'))}</b><span class="small">${esc(tx('A real person, if you joined a class. Teachers answer when they are next online.', 'Una persona real, si te uniste a una clase. Responde cuando esté en línea.'))}</span><span class="row"><button class="btn sm quiet" data-act="vcRole" data-r="teacher">${esc(tx('Message my teacher', 'Escribir a mi maestro'))}</button></span></article>
    <article class="tile gh-item"><b>${esc(tx('Live tutoring or a class', 'Tutoría en vivo o una clase'))}</b><span class="small">${esc(tx('Ask McLearn Media. Arranged by request and not guaranteed.', 'Pídelo a McLearn Media. Se organiza por solicitud y no está garantizado.'))}</span><span class="row"><a class="btn sm quiet" href="#request">${esc(tx('Send a request', 'Enviar una solicitud'))}</a></span></article>
    <article class="tile gh-item"><b>${esc(tx('A problem with a lesson or the app', 'Un problema con una lección o la app'))}</b><span class="small">${esc(tx('Report it from the lesson, or read how every part of McLearn works.', 'Repórtalo desde la lección o lee cómo funciona McLearn.'))}</span><span class="row"><a class="btn sm quiet" href="#help">${esc(tx('Help and how-to', 'Ayuda y guía'))}</a></span></article></div></section>
  <section class="sec" aria-labelledby="gh-staff"><h2 id="gh-staff">${esc(tx('McLearn staff', 'Personal de McLearn'))}</h2>
    ${STAFF.length ? `<ul class="list">${STAFF.map(s => `<li><b>${esc(s.name)}</b>, ${esc(s.role)}<br><span class="small muted">${esc(s.qual)}</span></li>`).join('')}</ul>`
      : `<p class="muted">${esc(tx('These roles are planned. They are not staffed yet, so no one is available through them today. When real, qualified people join, their names and qualifications will be listed here.', 'Estos puestos están planeados. Aún no hay personal, así que hoy nadie atiende por ellos. Cuando se unan personas reales y calificadas, sus nombres y credenciales aparecerán aquí.'))}</p>`}
    <div class="gh-grid">${STAFF_ROLES.map(([n, d]) => `<article class="tile gh-item gh-role"><b>${esc(tx(n[0], n[1]))}</b><span class="small muted">${esc(tx(d[0], d[1]))}</span><span class="pill tiny">${esc(STAFF.length ? '' : tx('Not staffed yet', 'Aún sin personal'))}</span></article>`).join('')}</div></section>
  <p class="tiny muted">${esc(tx(`McLearn is not a crisis, medical, mental-health or legal service. Phone numbers checked ${GH_DATE}; services can change, so confirm on their websites. Outside the United States, contact your local emergency number.`, `McLearn no es un servicio de crisis, médico, de salud mental ni legal. Números revisados el ${GH_DATE}; pueden cambiar, así que confírmalos en sus sitios. Fuera de Estados Unidos, llama al número de emergencias local.`))}</p>`;

/* Multimedia standard audit, used by tests/media_report.js (COURSE-STANDARD.md): what each course's lessons carry. */
window.vcMediaAudit = async () => {
  let media = {}; try { media = await (await fetch('media.json')).json(); } catch (e) {}
  const out = [];
  for (const c0 of courses) {
    const pr = typeof ensureFull === 'function' ? ensureFull(c0) : null; if (pr) await pr.catch(() => {});
    const c = byId(c0.id); if (!c || !c.lessons || !c.lessons.length) continue;
    const L = c.lessons, n = L.length, cnt = f => L.filter(f).length, pics = L.map((l, i) => window.lessonPictures ? window.lessonPictures(c, i).filter(x => !x.map) : []);
    out.push({id:c.id, title:c.title, n, withPic:pics.filter(a => a.length).length, pics:pics.flat().length,
      example:cnt(l => l.example), quiz:cnt(l => l.quiz && l.quiz.length), teach:cnt(l => l.teach || l.talk),
      official:(typeof OFFICIAL_VIDEOS !== 'undefined' && OFFICIAL_VIDEOS[c.id] || []).length, own:Object.keys(media).filter(k => k === c.id || k.startsWith(c.id + ':')).length, spec:specName(tutorSpec(c, null))});
  }
  return out;
};
