/* ===================== Reading Room (reading.js, reading.css) =====================
   The McLearn Media Reading Room, inside Learning HQ. It holds the free opening pages of McLearn Media's novels by
   Michael Shun McLaurin (the same samples as the public Reading Room at RR.site), turned into reading practice:
   - #reading: the shelf. One big cover button per book, with a check mark once its reading check is done.
   - #read/<book id>: the reader. Big, calm text; Listen reads it aloud with the learner's chosen voice and lights up
     the paragraph being read; a few "Words to know"; the songs by MP named in the book (45-second clips on this site);
     then a 4-question reading check (central idea, word meaning, inference, figurative language, the skills SAT and
     ACT reading questions use), with the reason after every answer; then a "Write about it" prompt saved on this device.
   The novels and the readers' list live on the public Reading Room; links there open in a new tab and are hidden for
   under-13 accounts, which also do not see books marked teen (The Silent Tithe deals with the drug trade).
   TO ADD OR CHANGE A BOOK: edit source/reading/books.json (text, questions, words, songs) and put its cover in
   learn/books/covers/. buildpage.py puts books.json into the app. Nothing here counts toward course grades. */
const RR = {site:'', books:[]};
Object.assign(RR, /*RRDATA*/{});
I.pause = I.pause || '<path d="M8 5v14M16 5v14"/>';
I.reading = '<path d="M2 5c3-1.3 6.5-1.3 10 1 3.5-2.3 7-2.3 10-1v14c-3-1.3-6.5-1.3-10 1-3.5-2.3-7-2.3-10-1z"/><path d="M12 6v14"/>';
NAV.push(['reading', 'Reading Room']);
const rrStore = () => { if (!S.reading || typeof S.reading !== 'object') S.reading = {}; const r = S.reading; r.done = r.done || {}; r.notes = r.notes || {}; return r; };
const rrU13 = () => typeof isU13 === 'function' && isU13();
const rrBooks = () => RR.books.filter(b => !(b.teen && rrU13()));
const rrBook = id => rrBooks().find(b => b.id === id);
const rrText = s => esc(s).replace(/&lt;(\/?)(em|i)&gt;/g, '<$1em>');
const rrWords = b => b.paras.filter(Boolean).join(' ').replace(/<[^>]+>/g, '').split(/\s+/).length;
const RRS = {id:null, q:0, pick:null, right:0, done:false, speaking:false, at:-1};

V.reading = () => {
  const st = rrStore(), list = rrBooks(), n = list.filter(b => st.done[b.id]).length;
  return `<header class="pagehead rr-head"><h1 tabindex="-1">${ico('reading')} ${tx('Reading Room', 'Sala de lectura')}</h1>
    <p class="lead muted">${tx('Read the opening pages of McLearn Media novels, or listen to them. Then check your reading.', 'Lee las primeras páginas de las novelas de McLearn Media, o escúchalas. Luego comprueba tu lectura.')}</p>
    ${n ? `<p class="rr-count">${ico('check')} <b>${n} / ${list.length}</b> ${tx('books checked', 'libros comprobados')}</p>` : ''}</header>
  <nav class="rr-shelf" aria-label="${tx('Books', 'Libros')}">${list.map(b => { const d = st.done[b.id];
    return `<a class="rr-book" href="#read/${b.id}"><img src="${esc(b.cover)}" alt="" loading="lazy" width="200" height="300"><span class="rr-bt"><b>${esc(b.title)}</b><small>${esc(b.label ? b.label : tx(`${Math.round(rrWords(b) / 200) || 1}-minute read`, `lectura de ${Math.round(rrWords(b) / 200) || 1} minutos`))}</small>${d ? `<span class="rr-done">${ico('check')} ${d.score}/${d.of}</span>` : ''}</span></a>`; }).join('')}</nav>
  <section class="band rr-how" aria-labelledby="rrhow"><h2 id="rrhow" class="h3">${tx('How it works', 'Cómo funciona')}</h2>
    <ol class="rr-steps"><li>${ico('reading')}<span>${tx('Read or listen', 'Lee o escucha')}</span></li><li>${ico('check')}<span>${tx('Answer 4 questions', 'Responde 4 preguntas')}</span></li><li>${ico('pen')}<span>${tx('Write a few lines', 'Escribe unas líneas')}</span></li></ol>
    <p class="small muted">${tx('These are the same reading skills SAT and ACT reading questions test: central idea, word meaning, inference and figurative language.', 'Son las mismas destrezas de lectura que evalúan el SAT y el ACT: idea central, significado de palabras, inferencias y lenguaje figurado.')}${typeof bySlug === 'function' && bySlug('publishing') ? ` <a href="#course-publishing">${tx('Want to write your own book? Take the Writing and Publishing course.', '¿Quieres escribir tu propio libro? Toma el curso de Escritura y Publicación.')}</a>` : ''}</p>
    ${rrU13() ? '' : `<p class="small"><a href="${esc(RR.site)}" target="_blank" rel="noopener">${tx('Visit the public Reading Room and get a free story for joining the readers\' list', 'Visita la Sala de lectura pública y recibe un cuento gratis al unirte a la lista de lectores')}<span class="sr"> ${tx('(opens in a new tab)', '(se abre en una pestaña nueva)')}</span></a></p>`}
    <p class="tiny muted">${tx('Book samples are in English. Reading checks are for practice and never count toward a course grade.', 'Las muestras de los libros están en inglés. Las comprobaciones de lectura son de práctica y no cuentan para la nota de ningún curso.')}</p></section>`;
};

PV.read = id => {
  const b = rrBook(id);
  if (!b) return `<section class="band"><h1 tabindex="-1">${tx('Book not found', 'Libro no encontrado')}</h1><div class="row"><a class="btn" href="#reading">${tx('Back to the Reading Room', 'Volver a la Sala de lectura')}</a></div></section>`;
  if (RRS.id !== id) { rrStop(); Object.assign(RRS, {id, q:0, pick:null, right:0, done:false, at:-1}); }
  const st = rrStore(), i = rrBooks().indexOf(b), next = rrBooks()[i + 1], sp = 'speechSynthesis' in window;
  let pi = -1;
  return `<nav class="rr-top" aria-label="${tx('Reading Room', 'Sala de lectura')}"><a class="btn ghost sm" href="#reading">${ico('back')} ${tx('All books', 'Todos los libros')}</a><span class="small muted">${tx(`Book ${i + 1} of ${rrBooks().length}`, `Libro ${i + 1} de ${rrBooks().length}`)}</span>${next ? `<a class="btn ghost sm" href="#read/${next.id}">${tx('Next book', 'Siguiente libro')} ${ico('next')}</a>` : '<span></span>'}</nav>
  <header class="band rr-hero"><img src="${esc(b.cover)}" alt="${esc(tx('Cover of ' + b.title, 'Portada de ' + b.title))}" width="160" height="240">
    <div><p class="eyebrow">${esc(b.eyebrow || 'McLearn Media')}</p><h1 tabindex="-1">${esc(b.title)}</h1><p class="rr-hook">${esc(b.hook)}</p><p class="muted">${esc(b.pitch)}</p>
    <div class="row rr-ctl">${sp ? `<button class="btn st-big" data-act="rrListen" id="rrPlay">${ico('play')}<span>${RRS.speaking ? tx('Pause', 'Pausa') : tx('Listen', 'Escuchar')}</span></button><button class="btn quiet" data-act="rrStopBtn">${tx('Stop', 'Detener')}</button>` : ''}<a class="btn quiet" href="#rrcheck">${ico('check')} ${tx('Reading check', 'Comprobar lectura')}</a></div>
    ${sp ? `<p class="tiny muted">${tx('The voice comes from your device. Change it in', 'La voz es de tu dispositivo. Cámbiala en')} <a href="#preferences">${tx('Preferences', 'Preferencias')}</a>.</p>` : ''}</div></header>
  ${b.words && b.words.length ? `<section class="band rr-words" aria-labelledby="rrw"><h2 id="rrw" class="h3">${tx('Words to know', 'Palabras clave')}</h2><dl>${b.words.map(([w, d]) => `<div><dt>${esc(w)}</dt><dd>${esc(d)}</dd></div>`).join('')}</dl></section>` : ''}
  <article class="band rr-text" lang="en" aria-labelledby="rrch"><p class="eyebrow" id="rrch">${esc(b.ch)}</p>
    ${b.paras.map(p => p === null ? '<p class="rr-break" aria-hidden="true">⁂</p>' : `<p data-rrp="${++pi}">${rrText(p)}</p>`).join('')}
    <p class="rr-end">${tx('This is where the sample ends. The rest is in the book.', 'Aquí termina la muestra. El resto está en el libro.')}</p>
    <blockquote class="rr-quote"><p>“${esc(b.quote)}”</p><footer>${esc(b.who)}</footer></blockquote></article>
  ${rrCheck(b)}
  ${rrWrite(b)}
  ${b.songs && b.songs.length ? `<section class="band rr-songs" aria-labelledby="rrs"><h2 id="rrs" class="h3">${tx('Songs named in this book', 'Canciones que aparecen en este libro')}</h2><p class="small muted">${tx('45-second clips by MP from McLearn Media.', 'Fragmentos de 45 segundos de MP, de McLearn Media.')}</p>
    <ul class="rr-songlist">${b.songs.map(s => `<li><b>${esc(s.t)}</b> <span class="small muted">${esc(s.w)}</span><audio controls preload="none" src="${esc(s.f)}"></audio></li>`).join('')}</ul></section>` : ''}
  ${rrU13() ? '' : `<p class="small rr-more"><a href="${esc(RR.site)}#${esc(b.id)}" target="_blank" rel="noopener">${tx('This book in the public Reading Room', 'Este libro en la Sala de lectura pública')}<span class="sr"> ${tx('(opens in a new tab)', '(se abre en una pestaña nueva)')}</span></a></p>`}`;
};

function rrCheck(b){
  const st = rrStore(), d = st.done[b.id], n = b.qs.length;
  if (RRS.done) return `<section class="band qbox rr-check" id="rrcheck" aria-labelledby="rrq"><h2 id="rrq" tabindex="-1">${tx('Reading check: done', 'Comprobación: lista')}</h2>
    <div class="score">${RRS.right}/${n}</div><p>${RRS.right === n ? tx('Every answer right. Strong reading.', 'Todas correctas. Muy buena lectura.') : RRS.right >= n - 1 ? tx('Nicely done.', 'Bien hecho.') : tx('Good start. Reread the passage and try again.', 'Buen comienzo. Vuelve a leer el texto e inténtalo de nuevo.')}</p>
    <div class="row"><button class="btn quiet" data-act="rrAgain">${ico('retry')} ${tx('Try again', 'Intentar de nuevo')}</button><a class="btn" href="#rrwrite">${ico('pen')} ${tx('Write about it', 'Escribe sobre esto')}</a></div></section>`;
  if (RRS.q === 0 && RRS.pick === null && !RRS.started) return `<section class="band rr-check" id="rrcheck" aria-labelledby="rrq"><h2 id="rrq" tabindex="-1">${tx('Reading check', 'Comprueba tu lectura')}</h2>
    <p>${tx(`${n} questions about the pages you just read. You see why after each answer.`, `${n} preguntas sobre lo que acabas de leer. Después de cada respuesta ves el porqué.`)}${d ? ' ' + tx(`Last time: ${d.score}/${d.of}.`, `La última vez: ${d.score}/${d.of}.`) : ''}</p>
    <div class="row"><button class="btn st-big" data-act="rrStart">${ico('play')}<span>${d ? tx('Check again', 'Comprobar otra vez') : tx('Start the check', 'Empezar')}</span></button></div></section>`;
  const q = b.qs[RRS.q], p = RRS.pick, ans = p !== null;
  return `<section class="band qbox rr-check" id="rrcheck" aria-labelledby="rrq"><p class="small muted">${tx(`Question ${RRS.q + 1} of ${n}`, `Pregunta ${RRS.q + 1} de ${n}`)} · ${esc((b.skills || [])[RRS.q] || '')}</p>
    <h2 class="qtext" id="rrq" tabindex="-1">${esc(q.q)}</h2>
    <div class="opts" role="group" aria-label="${tx('Answer choices', 'Opciones de respuesta')}">${q.choices.map((c, k) => `<button class="opt ${ans ? (k === q.answer ? 'right' : k === p ? 'wrong' : '') : ''}" data-act="rrPick" data-k="${k}"${ans ? ' disabled' : ''}><span class="k">${'ABCD'[k]}</span><span>${esc(c)}</span></button>`).join('')}</div>
    ${ans ? `<div class="fb ${p === q.answer ? 'good' : 'bad'}" role="status"><b>${p === q.answer ? tx('Right.', 'Correcto.') : tx('Not quite.', 'Casi.') + ' ' + tx('The answer is', 'La respuesta es') + ' ' + esc(q.choices[q.answer]) + '.'}</b><p style="margin:8px 0 12px">${esc(q.why)}</p>
      <button class="btn" data-act="rrNext" id="rrNext">${RRS.q + 1 < n ? tx('Next question', 'Siguiente pregunta') : tx('See my score', 'Ver mi resultado')}</button></div>` : ''}</section>`;
}
function rrWrite(b){
  const v = rrStore().notes[b.id] || '';
  return `<section class="band rr-write" id="rrwrite" aria-labelledby="rrwr"><h2 id="rrwr" class="h3">${ico('pen')} ${tx('Write about it', 'Escribe sobre esto')}</h2>
    <p><label for="rrNote">${esc(b.write)}</label></p><textarea id="rrNote" rows="4" maxlength="4000" data-rrnote="${esc(b.id)}">${esc(v)}</textarea>
    <p class="tiny muted" id="rrSaved" aria-live="polite">${v ? tx('Saved on this device.', 'Guardado en este dispositivo.') : tx('Saved on this device as you type.', 'Se guarda en este dispositivo mientras escribes.')}</p></section>`;
}
const rrFocus = sel => setTimeout(() => { const e = $(sel); if (e) { e.focus(); e.scrollIntoView({block:'nearest'}); } }, 30);
A.rrStart = () => { Object.assign(RRS, {q:0, pick:null, right:0, done:false, started:true}); render(); rrFocus('#rrq'); };
A.rrAgain = A.rrStart;
A.rrPick = el => { const b = rrBook(RRS.id); if (!b || RRS.pick !== null) return; RRS.pick = +el.dataset.k; if (RRS.pick === b.qs[RRS.q].answer) RRS.right++; render(); rrFocus('#rrNext'); };
A.rrNext = () => { const b = rrBook(RRS.id); if (!b) return; RRS.pick = null;
  if (RRS.q + 1 < b.qs.length) { RRS.q++; render(); rrFocus('#rrq'); return; }
  RRS.done = true; const st = rrStore(), old = st.done[b.id];
  st.done[b.id] = {score:Math.max(RRS.right, old ? old.score : 0), of:b.qs.length, at:new Date().toISOString()};
  log(`Reading Room: read the opening of ${b.title} (${RRS.right}/${b.qs.length} on the reading check)`); save(); render(); rrFocus('#rrq'); };
let rrT = null;
document.addEventListener('input', e => { const t = e.target; if (!t.dataset || !t.dataset.rrnote) return; clearTimeout(rrT);
  rrT = setTimeout(() => { rrStore().notes[t.dataset.rrnote] = t.value.slice(0, 4000); save(); const s = $('#rrSaved'); if (s) s.textContent = tx('Saved on this device.', 'Guardado en este dispositivo.'); }, 500); });

/* ---------- Read aloud: one paragraph at a time, so the one being read can be lit up ---------- */
function rrStop(){ RRS.speaking = false; RRS.paused = false; RRS.at = -1; try { if ('speechSynthesis' in window) speechSynthesis.cancel(); } catch (_) {} document.querySelectorAll('.rr-text .rr-now').forEach(p => p.classList.remove('rr-now')); rrBtn(); }
function rrBtn(){ const b = $('#rrPlay'); if (b) b.innerHTML = `${ico(RRS.speaking && !RRS.paused ? 'pause' : 'play')}<span>${RRS.speaking && !RRS.paused ? tx('Pause', 'Pausa') : RRS.paused ? tx('Resume', 'Seguir') : tx('Listen', 'Escuchar')}</span>`; }
function rrSay(i){
  const ps = [...document.querySelectorAll('.rr-text [data-rrp]')];
  document.querySelectorAll('.rr-text .rr-now').forEach(p => p.classList.remove('rr-now'));
  if (!RRS.speaking || i >= ps.length) { rrStop(); return; }
  const p = ps[i]; RRS.at = i; p.classList.add('rr-now'); p.scrollIntoView({block:'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'});
  const u = new SpeechSynthesisUtterance(p.textContent), v = S.voice && speechSynthesis.getVoices().find(x => x.voiceURI === S.voice);
  if (v && /^en/i.test(v.lang)) { u.voice = v; u.lang = v.lang; } else u.lang = 'en-US';
  u.rate = Math.max(.6, Math.min(1.6, +S.speechRate || 1)) * .95;
  u.onend = () => { if (RRS.speaking && !RRS.paused && RRS.at === i) rrSay(i + 1); };
  speechSynthesis.speak(u);
}
A.rrListen = () => { if (!('speechSynthesis' in window)) return;
  if (RRS.speaking && !RRS.paused) { RRS.paused = true; speechSynthesis.pause(); rrBtn(); return; }
  if (RRS.paused) { RRS.paused = false; speechSynthesis.resume(); rrBtn(); return; }
  speechSynthesis.cancel(); RRS.speaking = true; rrBtn(); rrSay(0); };
A.rrStopBtn = () => rrStop();
addEventListener('hashchange', () => { if (RRS.speaking && !/^#read\//.test(location.hash)) rrStop(); });

/* Reading Room is also offered on Take a break and on the Humanities and Creative Arts school pages. */
AFTER.push(() => {
  const h = location.hash, main = $('#main'); if (!main) return;
  if (h === '#break' && !main.querySelector('.rr-brk')) { const f = main.querySelector('.brk-faith'); if (f) f.insertAdjacentHTML('beforebegin', `<section class="band rr-brk" aria-labelledby="rrbk"><h2 id="rrbk">${tx('Read a few pages', 'Lee unas páginas')}</h2><p>${tx('Rest your mind with a story. Read or listen to the opening of a McLearn Media novel.', 'Descansa la mente con una historia. Lee o escucha el comienzo de una novela de McLearn Media.')}</p><div class="row"><a class="btn" href="#reading">${ico('reading')} ${tx('Open the Reading Room', 'Abrir la Sala de lectura')}</a></div></section>`); }
});
if (/[?&]gametest\b/.test(location.search)) window.__rr = {RR, RRS};  // used by tests/run29-reading.js only
