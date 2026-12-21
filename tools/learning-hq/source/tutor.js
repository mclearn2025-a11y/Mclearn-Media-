/* ===================== AI tutor =====================
   Answers questions on any lesson, explains wrong answers and quizzes by voice. Free in every mode:
   1. On-device AI: Chrome's built-in model (Gemini Nano) when the learner's computer supports it. Nothing leaves the device.
   2. Free cloud tutor: Llama 3.1 8B (fast), with Gemma as backup, on Cloudflare Workers AI through /api/tutor, capped inside the free daily allowance.
      Used only after the learner allows it once.
   3. Offline tutor: always available. It answers from the course's own lessons, examples, key terms and explanations.
   Every answer is grounded in passages found by the virtual professor's search (professor.js). */
I.tutor = '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>';
I.voicequiz = '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>';
NAV.push(['tutor', 'AI tutor']);
const AFTER = [];   // functions run after every screen is drawn (see afterRender in device.js)
function extraAfterRender(){ AFTER.forEach(f => { try { f(); } catch (e) { console.error(e); } }); }
const API = '/api/';
/* Time limits so a question never hangs on "Thinking…". If an AI engine is slow, the learner gets the answer from
   their course instead, and can tap "Answer now" at any time. */
const AI_WAIT = {status:6000, deviceStart:15000, first:30000, gap:20000, retry:900};
const aiCtl = () => typeof AbortController === 'function' ? new AbortController() : {signal:undefined, abort(){}};
function aiTimeSignal(ms){ try { if (typeof AbortSignal !== 'undefined' && AbortSignal.timeout) return AbortSignal.timeout(ms); } catch (e) {} const a = aiCtl(); setTimeout(() => a.abort(), ms); return a.signal; }
const aiLimit = (p, ms, why) => new Promise((ok, no) => { const t = setTimeout(() => no(Object.assign(new Error(why || 'The AI took too long to answer.'), {slow:true})), ms); Promise.resolve(p).then(v => { clearTimeout(t); ok(v); }, e => { clearTimeout(t); no(e); }); });
const aiStopped = sig => { if (sig && sig.aborted) throw Object.assign(new Error('Stopped.'), {stopped:true}); };
/* Read a stream piece by piece, with a limit on the wait for the first piece and between pieces. */
async function aiPump(reader, sig, onPiece){
  let first = true;
  const stop = new Promise((_, no) => sig && sig.addEventListener('abort', () => no(Object.assign(new Error('Stopped.'), {stopped:true})), {once:true}));
  stop.catch(() => {});
  while (true) {
    aiStopped(sig);
    const {value, done} = await Promise.race([aiLimit(reader.read(), first ? AI_WAIT.first : AI_WAIT.gap), stop]).catch(e => { try { reader.cancel(); } catch (x) {} throw e; });
    if (done) return; first = false; onPiece(value);
  }
}
const apiStatus = (() => { let p = null, t = 0; return (fresh) => { if (!navigator.onLine) return Promise.resolve({cloud:false, tutor:false});
  if (!p || fresh || Date.now() - t > 300000) { t = Date.now(); p = fetch(API + 'status', {cache:'no-store', signal:aiTimeSignal(6000)}).then(r => r.ok ? r.json() : {}).then(j => ({cloud:!!j.cloud, tutor:!!j.tutor})).catch(() => ({cloud:false, tutor:false})); } return p; }; })();

const TUT = {cid:null, msgs:[], busy:false, device:null, cloud:false, ready:false, lesson:null, quiz:null, pending:null};
const SR = window.SpeechRecognition || window.webkitSpeechRecognition || null;

/* ---------- Engines ---------- */
async function deviceAvail(){
  if (TUT.device !== null) return TUT.device;
  try { if ('LanguageModel' in self) { const a = await aiLimit(self.LanguageModel.availability({expectedInputs:[{type:'text', languages:['en']}], expectedOutputs:[{type:'text', languages:['en']}]}), 3000); TUT.device = a === 'unavailable' ? false : a; return TUT.device; } } catch (e) {}
  return TUT.device = false;
}
async function tutorEngines(){ const [d, s] = await Promise.all([deviceAvail(), apiStatus()]); TUT.cloud = s.tutor; TUT.ready = true; return {device:d, cloud:s.tutor}; }
/* The on-device model is used only when it is already downloaded ('available'). A model that still has to download
   (several gigabytes) used to leave learners on "Thinking…" for minutes, so it is never started from a question. */
const engineName = () => S.tutorMode === 'offline' ? 'offline' : TUT.device === 'available' && !TUT.deviceSlow ? 'device' : TUT.cloud && navigator.onLine && S.tutorCloud && !(typeof isU13 === 'function' && isU13()) ? 'cloud' : 'offline';
const ENGINE_LABEL = {device:'On-device AI (built into this browser, private and free)', 'device-dl':'On-device AI (downloads once, then private and free)', cloud:'Free cloud tutor (on Cloudflare)', offline:'Offline tutor (answers from this course)'};

const TUTOR_RULES = 'You are the McLearn tutor, a patient expert teacher in a free study app. Use plain language, short paragraphs and a small example when it helps. Base your answer on the COURSE PASSAGES. If they do not cover the question, say so, give a careful general answer and suggest checking official sources. Never invent test rules, passing scores or laws. Keep it under 200 words.';
let LM = null;
/* o.onText(textSoFar) shows the answer as it is written; o.signal stops it. A slow or failing on-device model is
   set aside for the rest of the visit, so the next question goes straight to the cloud or the course. */
async function askDevice(sys, prompt, o){
  o = o || {}; const sig = o.signal;
  try {
    if (!LM) LM = await aiLimit(self.LanguageModel.create({initialPrompts:[{role:'system', content:TUTOR_RULES}], expectedInputs:[{type:'text', languages:['en']}], expectedOutputs:[{type:'text', languages:['en']}]}), AI_WAIT.deviceStart, 'The on-device AI is not ready yet.');
    aiStopped(sig);
    const s = await aiLimit(LM.clone(), AI_WAIT.deviceStart);
    try {
      const text = sys + '\n\n' + prompt;
      if (typeof s.promptStreaming === 'function') {
        let full = ''; const st = s.promptStreaming(text, sig ? {signal:sig} : undefined);
        await aiPump(st.getReader(), sig, piece => { piece = String(piece || ''); full = piece.startsWith(full) && full ? piece : full + piece; o.onText && o.onText(full); });
        if (!full.trim()) throw new Error('The on-device AI gave an empty answer.');
        return full;
      }
      return await aiLimit(s.prompt(text, sig ? {signal:sig} : undefined), AI_WAIT.first);
    } finally { try { s.destroy && s.destroy(); } catch (e) {} }
  } catch (e) { if (!e.stopped && !(sig && sig.aborted)) { TUT.deviceSlow = true; if (e.slow) LM = null; } throw e; }
}
/* The cloud tutor streams its answer (words appear as they are written). One quick retry if the network blips or
   the server is busy before any words arrive; daily limits and age rules are never retried. */
async function askCloud(c, ctx, msgs, o){
  o = Object.assign({}, o || {}); const onText = o.onText, sig = o.signal; delete o.onText; delete o.signal;
  const body = JSON.stringify({course:c ? c.title : '', context:ctx, messages:msgs, ...o, stream:true});
  const headers = {'content-type':'application/json', accept:'text/event-stream', ...(typeof CL !== 'undefined' && CL.token ? {authorization:'Bearer ' + CL.token} : {})};
  for (let attempt = 0; ; attempt++) {
    let full = '';
    try {
      aiStopped(sig);
      const ctl = aiCtl(), kill = () => ctl.abort(); if (sig) sig.addEventListener('abort', kill, {once:true});
      const r = await aiLimit(fetch(API + 'tutor', {method:'POST', headers, body, signal:ctl.signal}), AI_WAIT.first, 'The cloud tutor took too long to answer.').catch(e => { ctl.abort(); throw e; });
      if (!r.ok) { const j = await r.json().catch(() => ({})); throw Object.assign(new Error(j.error || 'The cloud tutor is unavailable.'), {status:r.status}); }
      if (!/event-stream/.test(r.headers.get('content-type') || '') || !r.body) { const j = await r.json().catch(() => ({})); if (!j.answer) throw new Error('The cloud tutor did not answer.'); onText && onText(j.answer); return j.answer; }
      const dec = new TextDecoder(); let buf = '', fail = null, done = false;
      await aiPump(r.body.getReader(), sig, v => {
        buf += dec.decode(v, {stream:true}); let k;
        while ((k = buf.indexOf('\n\n')) >= 0) {
          const ev = buf.slice(0, k); buf = buf.slice(k + 2);
          const d = ev.split('\n').filter(l => l.startsWith('data:')).map(l => l.slice(5).trim()).join('');
          let m; try { m = JSON.parse(d); } catch (e) { continue; }
          if (m.error) fail = m.error; if (m.done) done = true;
          if (typeof m.t === 'string') full += m.t;
          if (typeof m.replace === 'string') full = m.replace;
          if (typeof m.t === 'string' || typeof m.replace === 'string') onText && onText(full);
        }
      });
      if (sig) sig.removeEventListener('abort', kill);
      if (fail && !full.trim()) throw new Error(fail);
      if (!full.trim()) throw new Error('The cloud tutor did not answer.');
      return full;
    } catch (e) {
      if (e.stopped || (sig && sig.aborted)) throw Object.assign(new Error('Stopped.'), {stopped:true});
      if (attempt >= 1 || full || e.slow || e.status === 429 || e.status === 403 || e.status === 400 || !navigator.onLine) throw e;
      await new Promise(res => setTimeout(res, AI_WAIT.retry));
    }
  }
}
function passages(c, q, n){ return c ? profSearch(c, q, n || 5) : []; }
const ctxText = R => R.map(x => `[${x.d.kind}${x.d.li !== undefined ? ', Lesson ' + (x.d.li + 1) + ': ' + x.d.title : ''}] ${x.d.text}`).join('\n\n').slice(0, 5000);

/* The offline tutor: a teacher-style answer built from the course's own words. */
function offlineAnswer(c, q, R){
  if (!R.length) return {html:`<p>I couldn't find that in ${c ? esc(c.title) : 'this course'}. Try other words (a key term usually works best), or ask a free AI assistant below.</p>`, src:[]};
  const top = R[0], more = R.slice(1, 3).filter(x => x.s > top.s * 0.45);
  const terms = R.filter(x => x.d.kind === 'Key term').slice(0, 2);
  let h = `<p>Here's what your course teaches about that${top.d.li !== undefined ? ` in <a href="#lesson-${c.slug}-${top.d.li}">Lesson ${top.d.li + 1}: ${esc(top.d.title)}</a>` : ''}:</p>${paras(top.d.text)}`;
  more.forEach(x => { if (x.d.kind !== 'Key term') h += `<p><b>${x.d.kind === 'Worked example' ? 'For example' : 'It also helps to know'}:</b> ${esc(x.d.kind === 'Practice explanation' ? x.d.text.split(' Answer: ')[1] || x.d.text : x.d.text).slice(0, 700)}</p>`; });
  if (terms.length && top.d.kind !== 'Key term') h += `<p><b>Key term${terms.length > 1 ? 's' : ''}:</b> ${terms.map(x => esc(x.d.text)).join(' · ')}</p>`;
  h += `<p class="small muted">Check yourself: close this page and explain it in one sentence, then <button class="link ilink" data-act="tutorQuiz">let me quiz you on it</button>.</p>`;
  return {html:h, src:R};
}
const mdToHtml = t => esc(String(t || '').trim()).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').split(/\n\s*\n/).map(b => /^\s*([-*•]|\d+\.)\s/.test(b) ? `<ul>${b.split('\n').filter(x => x.trim()).map(x => `<li>${x.replace(/^\s*([-*•]|\d+\.)\s*/, '')}</li>`).join('')}</ul>` : `<p>${b.replace(/\n/g, '<br>')}</p>`).join('');

/* Live answer bubble shared by the tutor page and the help chat: the words as they arrive, or "Thinking… 4s" with an
   "Answer now" button that stops waiting and answers from the course at once. */
function aiLiveHTML(L, act){
  const secs = Math.max(0, Math.round((Date.now() - L.t0) / 1000)), es = typeof esUI === 'function' && esUI();
  if (L.text) return mdToHtml(L.text) + `<p class="tiny muted aiwriting">${es ? 'Escribiendo…' : 'Writing…'} <button type="button" class="link tiny" data-act="${act}">${es ? 'Detener' : 'Stop'}</button></p>`;
  return `<p class="muted aithink"><span class="aidots" aria-hidden="true"></span>${es ? 'Pensando…' : 'Thinking…'} <span class="tiny">${secs}s</span></p>`
    + (secs >= 4 ? `<p class="tiny muted">${es ? '¿Tarda mucho?' : 'Taking a while?'} <button type="button" class="link tiny" data-act="${act}">${es ? 'Responder ya con mi curso' : 'Answer now from my course'}</button></p>` : '');
}
function aiLiveStart(L, el, act){
  L.t0 = Date.now(); L.text = ''; L.ctl = aiCtl();
  const paint = () => { const e = el(); if (e) e.innerHTML = aiLiveHTML(L, act); };
  let raf = 0; L.onText = t => { L.text = t; if (!raf) raf = requestAnimationFrame(() => { raf = 0; paint(); }); };
  L.tick = setInterval(() => { if (!L.text) paint(); }, 1000);
  return L;
}
function aiLiveEnd(L){ if (L && L.tick) clearInterval(L.tick); if (L) L.tick = null; }
const aiNote = e => e && e.stopped ? 'You asked for the answer now, so here it is from your course.' : (e && e.message ? e.message + ' ' : '') + 'Here is the answer from your course instead.';

async function tutorAnswer(c, q, extra, live){
  const R = passages(c, q + ' ' + (extra || ''), 5), eng = engineName(), ctx = ctxText(R), lo = live ? {onText:live.onText, signal:live.ctl.signal} : {};
  const hist = TUT.msgs.filter(m => m.text).slice(-4).map(m => ({role:m.who === 'ai' ? 'assistant' : 'user', content:m.text}));
  try {
    if (eng === 'device') { const t = await askDevice(`COURSE: ${c ? c.title : ''}\nCOURSE PASSAGES:\n${ctx}`, `${extra ? extra + '\n' : ''}Learner: ${q}`, lo); return {html:mdToHtml(t), text:t, src:R, eng:'device'}; }
    if (eng === 'cloud') { const t = await askCloud(c, ctx + (extra ? '\n\n' + extra : ''), [...hist, {role:'user', content:q}], lo); return {html:mdToHtml(t), text:t, src:R, eng:'cloud'}; }
  } catch (e) { const o = offlineAnswer(c, q, R); o.note = aiNote(e); o.eng = 'offline'; return o; }
  const o = offlineAnswer(c, q, R); o.eng = 'offline'; return o;
}

/* ---------- Chat page: #tutor-<course> ---------- */
const srcLine = (c, R) => { const ls = [...new Set(R.filter(x => x.d.li !== undefined).map(x => x.d.li))].slice(0, 3); return ls.length ? `<p class="tiny muted">Read more: ${ls.map(li => `<a href="#lesson-${c.slug}-${li}">Lesson ${li + 1}: ${esc(c.lessons[li].title)}</a>`).join(' · ')}</p>` : ''; };
function chatHTML(c){
  return TUT.msgs.map((m, k) => m.who === 'me' ? `<div class="msg me"><p>${esc(m.text)}</p></div>`
    : `<div class="msg ai" ${k === TUT.msgs.length - 1 ? 'id="tlast"' : ''}>${m.html}${m.note ? `<p class="tiny note">${esc(m.note)}</p>` : ''}${m.src ? srcLine(c, m.src) : ''}${m.eng ? `<p class="tiny muted">${m.eng === 'offline' ? 'Offline tutor' : m.eng === 'device' ? 'On-device AI' : 'Free cloud tutor'}${m.eng === 'offline' ? '' : ' · AI can be wrong: check it against your lesson'}</p>` : ''}</div>`).join('')
    + (TUT.busy ? `<div class="msg ai" id="tlive" aria-busy="true">${TUT.live ? aiLiveHTML(TUT.live, 'tutorStop') : '<p class="muted">Thinking…</p>'}</div>` : '');
}
CV.tutor = c => {
  if (TUT.cid !== c.id) Object.assign(TUT, {cid:c.id, msgs:[], quiz:null, lesson:null});
  if (!TUT.ready) tutorEngines().then(() => { if (location.hash === '#tutor-' + c.slug) redraw(); });
  if (TUT.pending) { const p = TUT.pending; TUT.pending = null; setTimeout(() => p.quiz ? A.tutorQuiz() : tutorSend(p.q, p.extra), 0); }
  const n = nextLesson(c), l = TUT.lesson !== null ? c.lessons[TUT.lesson] : null, eng = engineName();
  const starters = [l ? `Explain "${l.title}" simply` : n !== null ? `Explain "${c.lessons[n].title}" simply` : `What are the most important ideas in this course?`,
    ...c.lessons.flatMap(x => (x.terms || []).slice(0, 1).map(t => `What is ${t.t}?`)).sort(() => Math.random() - 0.5).slice(0, 3)];
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a>${l ? ` · <a href="#lesson-${c.slug}-${TUT.lesson}">Lesson ${TUT.lesson + 1}</a>` : ''}</p><h1 tabindex="-1">AI tutor</h1>
  <p class="muted reading">Ask anything about ${l ? `<b>${esc(l.title)}</b> or ` : ''}this course. The tutor teaches from the course's own lessons and shows you where to read more. It can also quiz you and explain your mistakes.</p>
  <section class="band"><p class="small" style="margin:0" id="tstat">${TUT.ready ? `<b>Tutor:</b> ${esc(ENGINE_LABEL[eng])}` : 'Checking which free tutor this device can use…'}</p>
  ${TUT.ready && eng === 'offline' && TUT.cloud && S.tutorMode !== 'offline' && !S.tutorCloud && !(typeof isU13 === 'function' && isU13()) ? `<div class="note small" style="margin-top:10px"><b>Want fuller, conversational answers?</b> Turn on the free cloud tutor (ages 13 and up). Your question and the related lesson text go to McLearn's server and Cloudflare's AI to write the answer. Personal details are removed first, nothing is stored, and nothing is used for advertising. <div class="row" style="margin-top:8px"><button class="btn sm" data-act="tutorCloudOn">Turn on the cloud tutor</button></div></div>` : ''}
  <div class="row" style="margin-top:10px"><label class="small" for="tmode">Tutor mode</label><select id="tmode" data-act="tutorMode" style="width:auto">${opt('auto', S.tutorMode, 'Best free option')}${opt('offline', S.tutorMode, 'Offline only')}</select>
  ${S.tutorCloud ? '<button class="btn sm ghost" data-act="tutorCloudOff">Turn off the cloud tutor</button>' : ''}</div></section>
  <section class="band" id="tchatwrap"><div class="chat" id="tchat" aria-live="polite">${TUT.msgs.length ? chatHTML(c) : '<p class="muted">Start with a question, or tap one of these:</p>'}</div>
  ${TUT.quiz && !TUT.quiz.done ? quizCard(c) : ''}
  <div class="chips" style="margin:10px 0">${starters.map(s => `<button class="chip" data-act="tutorAsk" data-q="${esc(s)}">${esc(s)}</button>`).join('')}<button class="chip" data-act="tutorQuiz">Quiz me</button></div>
  <form data-form="tutor" class="row"><label class="sr" for="tq">Your question</label><input id="tq" name="q" maxlength="500" placeholder="Ask the tutor…" style="flex:3 1 240px" enterkeyhint="send" autocomplete="off">
  ${SR ? '<button type="button" class="btn quiet" data-act="tutorMic" aria-label="Ask by voice">🎤 Speak</button>' : ''}<button class="btn">Ask</button></form>
  <div class="row" style="margin-top:10px">${DEV.speech && TUT.msgs.some(m => m.who === 'ai') ? `<button class="btn sm quiet" data-act="tutorListen">${PLAY}Read the last answer aloud</button>` : ''}<a class="btn sm quiet" href="#voicequiz-${c.slug}">Voice quiz</a>${TUT.msgs.length ? '<button class="btn sm ghost" data-act="tutorClear">Clear chat</button>' : ''}</div>
  <details style="margin-top:12px"><summary>Ask a different AI assistant</summary>${aiPanel(`I am studying ${c.title}. ${(TUT.msgs.filter(m => m.who === 'me').pop() || {text:''}).text}`, 'tai')}</details></section>
  <p class="tiny muted">The tutor is a study aid. It can be wrong, and it is not an official source for any test, license or requirement.</p>`;
};
V.tutor = () => `<h1 tabindex="-1">AI tutor</h1><p class="muted reading">Pick a course. The tutor answers your questions from that course's lessons, explains the questions you miss, and quizzes you, by voice if you like. It is free and works offline.</p>
  <div class="grid">${courses.slice().sort((a, b) => !!prog(b.id).started - !!prog(a.id).started || !!FULL[b.id] - !!FULL[a.id]).map(c => `<article class="card"><div>${divTag(c)}</div><h3>${esc(c.title)}</h3><p>${nLessons(c)} lessons${prog(c.id).started ? ' · ' + cpct(c) + '% done' : ''}</p><div class="row"><a class="btn quiet" href="#tutor-${c.slug}">Ask the tutor</a><a class="btn ghost sm" href="#voicequiz-${c.slug}">Voice quiz</a></div></article>`).join('')}</div>`;

async function tutorSend(q, extra){
  const c = byId(TUT.cid); if (!c || TUT.busy) return; q = String(q || '').trim(); if (!q) return;
  TUT.msgs.push({who:'me', text:q}); TUT.busy = true; TUT.live = aiLiveStart({}, () => document.getElementById('tlive'), 'tutorStop'); drawChat();
  let a;
  try { if (!TUT.ready) await aiLimit(tutorEngines(), AI_WAIT.status + 1000).catch(() => { TUT.ready = true; }); a = await tutorAnswer(c, q, extra, TUT.live); }
  catch (e) { console.error(e); const o = offlineAnswer(c, q, passages(c, q, 5)); a = {...o, eng:'offline'}; }
  aiLiveEnd(TUT.live); TUT.live = null; TUT.busy = false; TUT.msgs.push({who:'ai', ...a}); TUT.msgs = TUT.msgs.slice(-30);
  log(`Asked the tutor: ${q.slice(0, 80)}`); drawChat(); const el = $('#tlast'); if (el) el.scrollIntoView({block:'nearest'});
}
function drawChat(){ const el = $('#tchat'); if (!el) return redraw(); const c = byId(TUT.cid); el.innerHTML = chatHTML(c); const l = $('#tlast'); if (l) l.scrollIntoView({block:'nearest'}); }

/* ---------- Quiz me (in the chat) ---------- */
function pickQuizItem(c){
  const lastQ = TUT.msgs.filter(m => m.who === 'me').pop(), R = lastQ ? passages(c, lastQ.text, 12).filter(x => x.d.qi !== undefined) : [];
  const missed = missedIn(c), pool = R.length ? R.map(x => x.d.qi) : missed.length ? missed : c.questions.map((_, i) => i);
  return pool[Math.floor(Math.random() * pool.length)];
}
function quizCard(c){ const Z = TUT.quiz, q = c.questions[Z.qi];
  return `<div class="band qbox tquiz" style="box-shadow:none"><p class="small muted" style="margin:0">Quick quiz</p><p style="font-weight:600">${esc(q.q)}</p><div class="opts">${q.choices.map((ch, n) => { const cls = Z.picked === undefined ? '' : n === q.answer ? 'right' : n === Z.picked ? 'wrong' : '';
    return `<button class="opt ${cls}" data-act="tutorPick" data-n="${n}" ${Z.picked === undefined ? '' : 'disabled'}><span class="k">${'ABCDE'[n]}</span><span>${esc(ch)}</span></button>`; }).join('')}</div></div>`; }
function recordAnswer(cid, qi, ok){ S.questionAttempts++; if (ok) S.correctAnswers++; S.qLast[cid + ':' + qi] = ok ? 1 : 0;
  if (typeof srsGrade === 'function') { const k = `q|${cid}|${qi}`; if (!ok) srsGrade(k, 0); else if (S.srs[k]) srsGrade(k, 2); } save(); }

/* ---------- Explain my mistake (practice, review, diagnostics; never in timed exams) ---------- */
async function explainMistake(c, qi, picked, box){
  const q = c.questions[qi], right = q.choices[q.answer], mine = picked >= 0 ? q.choices[picked] : 'a typed answer that matches none of the choices';
  const R = passages(c, `${q.q} ${right}`, 4), eng = TUT.ready ? engineName() : (await tutorEngines(), engineName());
  box.innerHTML = '<p class="muted small">The tutor is looking at your answer…</p>';
  const ask = `The learner answered a practice question wrongly. Question: ${q.q}\nChoices: ${q.choices.map((x, n) => 'ABCDE'[n] + ') ' + x).join(' ')}\nLearner chose: ${mine}\nCorrect answer: ${right}\nOfficial explanation: ${q.explanation}\nExplain kindly why their choice is tempting but wrong, why the correct answer is right, and give one memory tip. End with one short self-check question.`;
  let html, used = 'offline';
  const L = aiLiveStart({}, () => box.querySelector('.tutorlive'), 'tutorStopBox'); box.innerHTML = '<div class="tutorlive" aria-busy="true"></div>'; box._live = L; L.onText(''); 
  try {
    const lo = {onText:L.onText, signal:L.ctl.signal};
    if (eng === 'device') { html = mdToHtml(await askDevice('COURSE PASSAGES:\n' + ctxText(R), ask, lo)); used = 'device'; }
    else if (eng === 'cloud') { html = mdToHtml(await askCloud(c, ctxText(R), [{role:'user', content:ask}], lo)); used = 'cloud'; }
  } catch (e) { html = null; }
  aiLiveEnd(L); box._live = null;
  if (!html) {
    const lesson = R.find(x => x.d.li !== undefined && x.d.kind !== 'Practice explanation');
    html = `<p><b>Why "${esc(mine)}" is tempting:</b> it ${/all|always|never|only/i.test(mine) ? 'uses an absolute word, and absolutes are rarely right in this field' : q.choices.indexOf(mine) >= 0 && mine.length > right.length + 20 ? 'sounds thorough, but extra detail does not make it answer this question' : 'is related to the topic, but it does not answer exactly what was asked'}. Reread the last line of the question and ask: which choice does that, first and best?</p>
    <p><b>Why "${esc(right)}" is right:</b> ${esc(q.explanation)}</p>
    ${lesson ? `<p><b>From your lesson</b> (<a href="#lesson-${c.slug}-${lesson.d.li}">Lesson ${lesson.d.li + 1}: ${esc(lesson.d.title)}</a>): ${esc(lesson.d.text.length > 500 ? lesson.d.text.slice(0, 500) + '…' : lesson.d.text)}</p>` : ''}
    <p class="small"><b>Memory tip:</b> say the rule in your own words, out loud, then write it on a flashcard. This question is now in your spaced review, so it will come back right before you would forget it.</p>`;
  }
  box.innerHTML = `<div class="tutorbox"><p class="small" style="margin:0 0 6px"><b>Tutor:</b> <span class="muted">${used === 'offline' ? 'from your course' : used === 'device' ? 'on-device AI' : 'free cloud tutor'}</span></p>${html}
    <div class="row" style="margin-top:8px"><a class="btn sm quiet" href="#tutor-${c.slug}" data-act="tutorFollow" data-c="${c.id}" data-q="${esc(q.q.slice(0, 200))}">Ask a follow-up</a>${DEV.speech ? `<button class="btn sm ghost" data-act="tutorReadBox">${PLAY}Read aloud</button>` : ''}</div></div>`;
}
AFTER.push(() => {
  const fb = document.querySelector('#main .qbox .fb.bad'), next = document.getElementById('nextq');
  if (fb && next && P && !P.exam && !P.done && /^#practice-/.test(location.hash) && !fb.querySelector('.tutorx')) {
    next.insertAdjacentHTML('beforebegin', `<div class="tutorx noprint"><button class="btn sm quiet" data-act="tutorExplain">Explain my mistake</button></div>`);
  }
  const art = document.querySelector('#main article.reading'), m = location.hash.match(/^#lesson-(.+)-(\d+)$/);
  if (art && m && !document.getElementById('lessontutor')) {
    const c = bySlug(m[1]), i = +m[2];
    art.insertAdjacentHTML('afterend', `<section class="band reading noprint" id="lessontutor"><h2>Ask the tutor about this lesson</h2><form data-form="lessonTutor" data-c="${c.slug}" data-i="${i}" class="row"><label class="sr" for="ltq">Your question about this lesson</label><input id="ltq" name="q" maxlength="500" placeholder="What part is unclear?" style="flex:3 1 240px"><button class="btn">Ask</button></form>
      <div class="chips" style="margin-top:8px"><button class="chip" data-act="lessonTutorAsk" data-c="${c.slug}" data-i="${i}" data-q="Explain this lesson simply, like I'm new to it.">Explain it simply</button><button class="chip" data-act="lessonTutorAsk" data-c="${c.slug}" data-i="${i}" data-q="Give me a new real-world example of this lesson's main idea.">Another example</button><button class="chip" data-act="lessonTutorQuiz" data-c="${c.slug}" data-i="${i}">Quiz me on it</button></div></section>`);
  }
});
document.addEventListener('submit', e => { const f = e.target, d = f.dataset.form;
  if (d === 'tutor') { e.preventDefault(); const q = String(new FormData(f).get('q') || '').trim(); if (!q) { toast('Type a question first.'); return; } f.reset(); tutorSend(q); }
  if (d === 'lessonTutor') { e.preventDefault(); const q = String(new FormData(f).get('q') || '').trim(); if (!q) { toast('Type a question first.'); return; } A.lessonTutorAsk({dataset:{c:f.dataset.c, i:f.dataset.i, q}}); }
});
function listenOnce(onText, onEnd){
  const r = new SR(); r.lang = /^en/i.test(DEV.lang) ? DEV.lang : 'en-US'; r.interimResults = false; r.maxAlternatives = 3;
  r.onresult = e => onText([...e.results[0]].map(x => x.transcript)); r.onerror = e => onEnd && onEnd(e.error); r.onend = () => onEnd && onEnd(); r.start(); return r;
}
Object.assign(A, {
  tutorAsk(b){ tutorSend(b.dataset.q); },
  tutorClear(){ TUT.msgs = []; TUT.quiz = null; redraw(); },
  tutorStop(){ if (TUT.live && TUT.live.ctl) TUT.live.ctl.abort(); },
  tutorStopBox(b){ let el = b; while (el && !el._live) el = el.parentElement; if (el && el._live) el._live.ctl.abort(); },
  tutorMode(t){ S.tutorMode = t.value === 'offline' ? 'offline' : 'auto'; save(); redraw(); },
  tutorCloudOn(){ if (typeof isU13 === 'function' && isU13()) { toast('The cloud tutor is for learners 13 and older. The offline tutor still works.'); return; }
    ask('The cloud tutor is for learners 13 and older. Your question and the related lesson text are sent to McLearn\'s server and Cloudflare Workers AI to write the answer. Personal details such as emails and phone numbers are removed first, and nothing is stored. Please don\'t type your full name, address or school.', () => { S.tutorCloud = true; save(); toast('The free cloud tutor is on. You can turn it off here at any time.'); redraw(); }, 'I am 13 or older. Turn it on'); },
  tutorCloudOff(){ S.tutorCloud = false; save(); redraw(); },
  tutorListen(){ if (SPK.on) { speakStop(); return; } speakStart(() => [...document.querySelectorAll('#tlast :is(p, li):not(.tiny)')]); },
  tutorReadBox(b){ if (SPK.on) { speakStop(); return; } const box = b.closest('.tutorbox'); speakStart(() => [...box.querySelectorAll(':scope > p:not(.small), :scope li')]); },
  tutorMic(b){ if (!SR) return; b.disabled = true; b.textContent = '🎤 Listening…';
    try { listenOnce(t => { const i = $('#tq'); if (i) i.value = t[0]; tutorSend(t[0]); }, () => { b.disabled = false; b.textContent = '🎤 Speak'; }); } catch (e) { b.disabled = false; toast('This browser could not use the microphone.'); } },
  tutorQuiz(){ const c = byId(TUT.cid); if (!c) return; TUT.quiz = {qi:pickQuizItem(c)}; redraw(); const z = document.querySelector('.tquiz'); if (z) z.scrollIntoView({block:'center'}); },
  tutorPick(b){ const c = byId(TUT.cid), Z = TUT.quiz; if (!Z || Z.picked !== undefined) return; Z.picked = +b.dataset.n; const q = c.questions[Z.qi], ok = Z.picked === q.answer; recordAnswer(c.id, Z.qi, ok);
    TUT.msgs.push({who:'me', text:`Quiz: ${q.q}  My answer: ${q.choices[Z.picked]}`});
    TUT.msgs.push({who:'ai', html:`<p><b>${ok ? 'Correct!' : 'Not quite.'}</b> ${ok ? '' : `The answer is <b>${esc(q.choices[q.answer])}</b>.`}</p><p>${esc(q.explanation)}</p><p class="small"><button class="link ilink" data-act="tutorQuiz">Another question</button>${ok ? '' : ` · <button class="link ilink" data-act="tutorWhy" data-qi="${Z.qi}" data-n="${Z.picked}">Explain my mistake in more depth</button>`}</p>`, text:(ok ? 'Correct. ' : 'Not quite. ') + q.explanation});
    TUT.quiz = null; redraw(); const l = $('#tlast'); if (l) l.scrollIntoView({block:'center'}); },
  tutorWhy(b){ const c = byId(TUT.cid); TUT.msgs.push({who:'ai', html:'<div class="tw"></div>', text:''}); redraw(); const el = [...document.querySelectorAll('#tchat .tw')].pop(); explainMistake(c, +b.dataset.qi, +b.dataset.n, el).then(() => { TUT.msgs[TUT.msgs.length - 1].html = el.innerHTML; }); },
  tutorExplain(b){ if (!P || P.picked === null) return; const it = P.list[P.i], c = byId(it.c); b.disabled = true; explainMistake(c, it.qi, P.picked, b.closest('.tutorx')); },
  tutorFollow(b, e){ const c = byId(b.dataset.c); TUT.cid = c.id; TUT.msgs = []; TUT.lesson = null; TUT.quiz = null; TUT.pending = {q:`I missed this question: "${b.dataset.q}". Can you explain the idea behind it another way?`}; location.hash = 'tutor-' + c.slug; },
  lessonTutorAsk(b){ const c = bySlug(b.dataset.c), i = +b.dataset.i; Object.assign(TUT, {cid:c.id, msgs:[], quiz:null, lesson:i, pending:{q:b.dataset.q, extra:`The learner is reading Lesson ${i + 1}: ${c.lessons[i].title}. Objective: ${c.lessons[i].objective}`}}); location.hash = 'tutor-' + c.slug; },
  lessonTutorQuiz(b){ const c = bySlug(b.dataset.c), i = +b.dataset.i; Object.assign(TUT, {cid:c.id, msgs:[{who:'me', text:`Quiz me on ${c.lessons[i].title}`}], lesson:i, quiz:null, pending:{quiz:true}}); location.hash = 'tutor-' + c.slug; }
});

/* ---------- Voice quiz: #voicequiz-<course>. Hands-free where the browser can listen; tap to answer anywhere. ---------- */
const VQ = {cid:null, list:[], i:0, score:0, picked:null, on:false, heard:'', rec:null, gen:0};
function say(text){ return new Promise(res => { if (!DEV.speech || !soundOn()) return res(); const u = new SpeechSynthesisUtterance(text);
  speechConfig(u, esUI() ? 'es-US' : 'en-US'); u.onend = u.onerror = () => res(); if(!speechPlay(u))res(); }); }
function parseChoice(alts, q){
  for (const raw of alts) { const t = ' ' + lc(raw).replace(/[^a-z0-9 ]/g, ' ') + ' ';
    if (/\b(stop|quit|end|finish)\b/.test(t)) return 'stop'; if (/\b(repeat|again|say that)\b/.test(t)) return 'repeat'; if (/\b(skip|pass|next)\b/.test(t)) return 'skip';
    const m = t.match(/\b(?:option|answer|letter|choice|it s|its|is)?\s*(a|b|c|d|ay|eh|bee|be|see|sea|si|dee|de)\b/); const W = {a:0, ay:0, eh:0, b:1, bee:1, be:1, c:2, see:2, sea:2, si:2, d:3, dee:3, de:3};
    const o = t.match(/\b(first|one|second|two|third|three|fourth|four|last)\b/); const O = {first:0, one:0, second:1, two:1, third:2, three:2, fourth:3, four:3, last:q.choices.length - 1};
    if (m && W[m[1]] !== undefined && W[m[1]] < q.choices.length && t.trim().split(' ').length <= 4) return W[m[1]];
    if (o) return O[o[1]];
    const tw = new Set(toks(raw)); let best = -1, bs = 0; q.choices.forEach((ch, n) => { const ct = toks(ch), hit = ct.filter(w => tw.has(w)).length / Math.max(1, ct.length); if (hit > bs) { bs = hit; best = n; } }); if (bs >= 0.5) return best;
    if (m && W[m[1]] !== undefined && W[m[1]] < q.choices.length) return W[m[1]]; }
  return null;
}
const vqQ = () => { const it = VQ.list[VQ.i]; return it && byId(it.c).questions[it.qi]; };
CV.voicequiz = c => {
  if (VQ.cid !== c.id) Object.assign(VQ, {cid:c.id, list:[], i:0, score:0, picked:null, on:false});
  const q = vqQ(), done = VQ.list.length && VQ.i >= VQ.list.length;
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a> · <a href="#tutor-${c.slug}">AI tutor</a></p><h1 tabindex="-1">Voice quiz</h1>
  <p class="muted reading">The tutor reads each question and its choices aloud. ${SR ? 'Say the letter (for example "B") or the answer itself. You can also say "repeat", "skip" or "stop".' : 'Tap your answer. (This browser can read aloud but cannot listen; Chrome, Edge and Safari can.)'} Great for practicing on a walk, in the car as a passenger, or with tired eyes.</p>
  ${!VQ.list.length ? `<section class="band"><h2>Start a voice quiz</h2><div class="row">${[5, 10, 20].map(n => `<button class="btn ${n === 10 ? '' : 'quiet'}" data-act="vqStart" data-n="${n}">${n} questions</button>`).join('')}${missedIn(c).length ? `<button class="btn ghost" data-act="vqStart" data-n="10" data-missed="1">My missed questions</button>` : ''}</div>
    ${DEV.speech ? '' : '<p class="note small">This device cannot read aloud, so the quiz will show the questions on screen.</p>'}</section>`
  : done ? `<section class="band qbox"><h2>Voice quiz complete</h2><div class="score">${VQ.score}/${VQ.list.length}</div><p>${pct(VQ.score, VQ.list.length)}% correct. Missed questions are now in your spaced review.</p><div class="row"><button class="btn" data-act="vqReset">Another voice quiz</button><a class="btn quiet" href="#tutor-${c.slug}">Talk it over with the tutor</a></div></section>`
  : `<section class="band qbox"><div class="row" style="justify-content:space-between"><span class="muted small">Question ${VQ.i + 1} of ${VQ.list.length}</span><span class="muted small">${VQ.score} correct</span></div>${meter(pct(VQ.i, VQ.list.length))}
    <h2 class="qtext">${esc(q.q)}</h2><div class="opts">${q.choices.map((ch, n) => { const cls = VQ.picked === null ? '' : n === q.answer ? 'right' : n === VQ.picked ? 'wrong' : ''; return `<button class="opt ${cls}" data-act="vqPick" data-n="${n}" ${VQ.picked === null ? '' : 'disabled'}><span class="k">${'ABCDE'[n]}</span><span>${esc(ch)}</span></button>`; }).join('')}</div>
    ${VQ.picked !== null ? `<div class="fb ${VQ.picked === q.answer ? 'good' : 'bad'}"><b>${VQ.picked === q.answer ? 'Correct.' : 'Not quite.'}</b> ${VQ.picked === q.answer ? '' : 'The answer is ' + esc(q.choices[q.answer]) + '.'}<p style="margin:8px 0 0">${esc(q.explanation)}</p></div>` : ''}
    <p class="small" role="status" id="vqstat">${VQ.heard ? 'Heard: "' + esc(VQ.heard) + '"' : ''}</p>
    <div class="row">${VQ.on ? '<button class="btn quiet" data-act="vqStop">Pause voice</button>' : DEV.speech ? `<button class="btn" data-act="vqGo">${PLAY}${VQ.i || VQ.picked !== null ? 'Resume voice' : 'Start voice'}</button>` : ''}
    ${SR && !VQ.on ? '<button class="btn quiet" data-act="vqListen">🎤 Answer by voice</button>' : ''}${VQ.picked !== null ? '<button class="btn quiet" data-act="vqNext" id="vqnext">Next question</button>' : ''}<button class="btn ghost" data-act="vqReset">End quiz</button></div></section>`}`;
};
async function vqRun(){
  const g = ++VQ.gen;
  while (VQ.on && g === VQ.gen && VQ.i < VQ.list.length) {
    const q = vqQ(); if (!q) break;
    if (VQ.picked === null) {
      await say(`Question ${VQ.i + 1}. ${q.q}`); if (!VQ.on || g !== VQ.gen) return;
      for (let n = 0; n < q.choices.length; n++) { await say(`${'ABCDE'[n]}. ${q.choices[n]}`); if (!VQ.on || g !== VQ.gen) return; }
      if (!SR) { VQ.on = false; redraw(); return; }
      const r = await vqHear(q); if (!VQ.on || g !== VQ.gen) return;
      if (r === 'stop') { VQ.on = false; await say('Pausing the quiz. Tap resume when you are ready.'); redraw(); return; }
      if (r === 'repeat') continue;
      if (r === 'skip') { VQ.i++; VQ.picked = null; redraw(); continue; }
      if (r === null) { await say('I did not catch that. Say A, B, C or D. Or say repeat.'); const r2 = await vqHear(q); if (!VQ.on || g !== VQ.gen) return; if (typeof r2 !== 'number') { VQ.on = false; await say('Pausing. Tap your answer, or tap resume.'); redraw(); return; } vqAnswer(r2); }
      else vqAnswer(r);
    }
    const ok = VQ.picked === q.answer;
    await say(ok ? `Correct. ${q.explanation}` : `Not quite. The answer is ${'ABCDE'[q.answer]}, ${q.choices[q.answer]}. ${q.explanation}`); if (!VQ.on || g !== VQ.gen) return;
    VQ.i++; VQ.picked = null; VQ.heard = ''; redraw();
  }
  if (VQ.i >= VQ.list.length && VQ.on) { VQ.on = false; finishVQ(); await say(`Quiz complete. You got ${VQ.score} out of ${VQ.list.length}.`); }
}
function vqHear(q){ return new Promise(res => { let got = null; const st = $('#vqstat'); if (st) st.textContent = '🎤 Listening… say A, B, C or D';
  try { VQ.rec = listenOnce(t => { VQ.heard = t[0]; got = parseChoice(t, q); }, () => { VQ.rec = null; res(got); }); } catch (e) { res('stop'); } }); }
function vqAnswer(n){ const it = VQ.list[VQ.i], q = vqQ(); if (VQ.picked !== null || !q) return; VQ.picked = n; const ok = n === q.answer; if (ok) VQ.score++; recordAnswer(it.c, it.qi, ok); redraw(); }
function finishVQ(){ const c = byId(VQ.cid); S.practiceHistory.unshift({course:c.id, date:new Date().toISOString(), score:VQ.score, total:VQ.list.length}); log(`Voice quiz: ${c.title}, ${VQ.score}/${VQ.list.length}`); save(); redraw(); }
Object.assign(A, {
  vqStart(b){ const c = byId(VQ.cid), n = +b.dataset.n, pool = b.dataset.missed ? missedIn(c) : c.questions.map((_, i) => i); Object.assign(VQ, {list:shuffle(pool).slice(0, n).map(qi => ({c:c.id, qi})), i:0, score:0, picked:null, heard:''});
    startCourse(c); if (DEV.speech && soundOn()) { startVoiceChannel(); VQ.on = true; redraw(); vqRun(); } else redraw(); },
  vqGo(){ if(!DEV.speech||!requireSound())return; startVoiceChannel(); VQ.on = true; redraw(); vqRun(); },
  vqStop(){ VQ.on = false; VQ.gen = (VQ.gen || 0) + 1; if (DEV.speech) speechSynthesis.cancel(); if (VQ.rec) try { VQ.rec.abort(); } catch (e) {} redraw(); },
  vqPick(b){ if (VQ.on) { VQ.gen++; speechSynthesis.cancel(); if (VQ.rec) try { VQ.rec.abort(); } catch (e) {} } vqAnswer(+b.dataset.n); if (VQ.on) vqRun(); },
  vqNext(){ VQ.i++; VQ.picked = null; VQ.heard = ''; if (VQ.i >= VQ.list.length) finishVQ(); else redraw(); },
  vqListen(){ const q = vqQ(); if (!q) return; vqHear(q).then(r => { if (typeof r === 'number') vqAnswer(r); else { const st = $('#vqstat'); if (st) st.textContent = VQ.heard ? `Heard "${VQ.heard}", but couldn't match it to a choice. Try saying just the letter.` : 'Nothing heard. Check the microphone permission.'; } }); },
  vqReset(){ A.vqStop(); Object.assign(VQ, {list:[], i:0, score:0, picked:null}); redraw(); }
});
addEventListener('hashchange', () => { if (VQ.on && !location.hash.startsWith('#voicequiz-')) A.vqStop(); });
