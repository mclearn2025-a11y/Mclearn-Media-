/* ===================== Questions in the natural voice (qvoice.js) =====================
   Every course question can be heard: the question and its choices before answering, and afterwards the right answer, the
   reason, why each other choice is wrong, and the worked steps. The words come from the question data, never from the screen,
   so the recording always matches the question. Recordings are packs of 5 questions: voice/q-<course>.json, made by
   tools/learning-hq/voice/ from window.questionScript(). Where a recording is missing, the device's voice reads. */
const QV_N = 5, QV = {on:false, gen:0, q:[], i:0, btn:null};
const qvAll = c => (c.questions || []).concat(...(c.lessons || []).map(l => l.quiz || [])).filter(q => q && q.lang !== 'es' && Array.isArray(q.choices));
const qvDot = t => String(t).trim().replace(/([^.?!:;"”)])$/, '$1.');
function qvAsk(q, order){ return [...sentences(q.q).map(t => ({t})), ...(q.spr ? [] : (order || q.choices.map((_, k) => k)).flatMap((k, n) => [{t:'ABCDE'[n] + '.', k}, ...sentences(qvDot(q.choices[k])).map(t => ({t, k}))]))]; }
function qvWhy(q){ const wn = (Array.isArray(q.whyNot) ? q.whyNot : []).filter(x => x && x[1] && x[0] !== q.choices[q.answer]);
  return [{t:'The answer is:'}, ...(q.choices[q.answer] == null ? [] : sentences(qvDot(q.choices[q.answer])).map(t => ({t, k:q.answer}))), ...sentences(q.explanation || '').map(t => ({t, w:'why'})),
    ...(wn.length ? [{t:'Here is why the other choices are wrong.', w:'not'}] : []), ...wn.flatMap(([ch, w]) => { const k = q.choices.indexOf(ch); return [...sentences(qvDot(ch)).map(t => ({t, k, w:'not'})), ...sentences(w).map(t => ({t, k, w:'not'}))]; }),
    ...(Array.isArray(q.steps) && q.steps.length ? [{t:'Here is how to solve it, step by step.', w:'steps'}, ...q.steps.flatMap(s => sentences(s).map(t => ({t, w:'steps'})))] : [])]; }
window.questionScript = slug => { const c = bySlug(slug); if (!c || !c.units) return null; const out = {}; qvAll(c).forEach((q, n) => { const L = out[Math.floor(n / QV_N)] = out[Math.floor(n / QV_N)] || {}; [...qvAsk(q), ...qvWhy(q), ...'ABCDE'.split('').map(x => ({t:x + '.'}))].forEach(x => { const t = rvNorm(x.t); if (t) L[rvKey(t)] = t; }); }); return out; };
function qvStop(){ if (!QV.on) return; QV.on = false; QV.gen++; hushVoice(); document.querySelectorAll('.speaking').forEach(e => e.classList.remove('speaking')); qvPaint(); }
function qvPaint(){ document.querySelectorAll('[data-act=qvSay]').forEach(b => { const me = QV.on && QV.id === b.dataset.id; b.setAttribute('aria-pressed', String(me)); b.querySelector('span').textContent = me ? tx('Stop', 'Parar') : b.dataset.w === 'why' ? tx('Hear the answer and why', 'Escuchar la respuesta') : tx('Hear the question', 'Escuchar la pregunta'); }); }
function qvNext(g){ if (!QV.on || g !== QV.gen) return; const x = QV.q[QV.i]; if (!x) { qvStop(); return; }
  document.querySelectorAll('.speaking').forEach(e => e.classList.remove('speaking')); const box = QV.box && document.contains(QV.box) ? QV.box : null, el = box && x.k != null && QV.order ? box.querySelectorAll('.opts .opt')[QV.order.indexOf(x.k)] : null; if (el) el.classList.add('speaking');
  const u = mkSay(rvNorm(x.t)); speechConfig(u, 'en-US'); let done = 0; const next = () => { if (done || g !== QV.gen) return; done = 1; QV.i++; setTimeout(() => qvNext(g), /^[A-E]\.$/.test(x.t) ? 0 : 120); };
  u.onend = next; u.onerror = e => { if (g === QV.gen && !/interrupted|canceled/.test(e.error)) { qvStop(); toast(tx('This device could not read aloud. Check its speech settings.', 'Este dispositivo no pudo leer en voz alta.')); } }; if (!speechPlay(u)) qvStop(); }
A.qvSay = b => { const id = b.dataset.id; if (QV.on) { const same = QV.id === id; qvStop(); if (same) return; } const c = byId(b.dataset.c), n = +b.dataset.n, q = c && qvAll(c)[n]; if (!q) return; wantSound(); if (!requireSound()) return; startVoiceChannel(); rvUnlock();
  const order = b.dataset.o ? b.dataset.o.split(',').map(Number) : null; Object.assign(QV, {on:true, id, i:0, order, box:b.closest('.band,.qbox,#main'), q:b.dataset.w === 'why' ? qvWhy(q) : qvAsk(q, order)}); const g = ++QV.gen; qvPaint(); qvLoad(c.slug, Math.floor(n / QV_N)).then(() => qvNext(g)); };
/* The learner's choice: two recorded natural voices, or the voice of this phone or computer. */
const QV_VOICES = [['', 'Natural voice 1 (woman)', 'Voz natural 1 (mujer)'], ['am_michael', 'Natural voice 2 (man)', 'Voz natural 2 (hombre)'], ['device', "This device's voice", 'La voz de este dispositivo']];
async function qvLoad(slug, k){ const v = S.qvoice || ''; if (v === 'device') { VREC.clips = null; return false; } const s = 'q-' + slug; return (v && await rvReady(s + '.' + v, k)) || rvReady(s, k); }
const qvPick = () => `<label class="qvpick noprint">${tx('Voice', 'Voz')} <select data-act="qvVoice">${QV_VOICES.map(([k, e, s]) => `<option value="${k}" ${(S.qvoice || '') === k ? 'selected' : ''}>${tx(e, s)}</option>`).join('')}</select></label>`;
A.qvVoice = () => {}; document.addEventListener('change', e => { const t = e.target; if (!t.matches || !t.matches('.qvpick select')) return; qvStop(); S.qvoice = t.value; save(); document.querySelectorAll('.qvpick select').forEach(x => x.value = t.value); });
const qvBtn = (c, n, w, order) => `<button type="button" class="btn sm quiet qv noprint" data-act="qvSay" data-c="${c.id}" data-n="${n}" data-w="${w}" data-id="${c.id}:${n}:${w}" data-o="${order.join(',')}" aria-pressed="false">${ico('speaker')}<span></span></button>`;
/* Puts the buttons on the screen after it is drawn: lesson quick checks, practice, mastery checks and timed tests. */
AFTER.push(() => { if (typeof uiLang === 'function' && document.querySelector('#main article[lang=es]')) return; const h = location.hash, m = /^#(?:lesson-(.+)-\d+|[a-z]+-(.+?)(?:\/.*)?)$/.exec(h), hc = m && (bySlug(m[1] || m[2]) || null);
  const find = (txt, cs) => { for (const c of cs) { if (!c || !c.units) continue; const n = qvAll(c).findIndex(q => rvNorm(q.q) === txt); if (n >= 0) return [c, n]; } return null; }, pool = [hc, ...courses.filter(c => FULL[c.id] && c !== hc)];
  document.querySelectorAll('#main .opts').forEach(o => { const box = o.parentElement; if (box.querySelector('.qv')) return; const t = box.querySelector('.qtext') || o.previousElementSibling; if (!t) return; const raw = rvNorm(t.textContent), hit = find(raw, pool) || find(raw.replace(/^\d+\.\s*/, ''), pool); if (!hit) return;
    const [c, n] = hit, q = qvAll(c)[n], order = [...o.querySelectorAll('.opt')].map(x => q.choices.findIndex(y => rvNorm(y) === rvNorm((x.querySelector('span:not(.k)') || x).textContent))); if (order.includes(-1)) return;
    o.insertAdjacentHTML('beforebegin', qvBtn(c, n, 'ask', order) + (document.querySelector('#main .qvpick') ? '' : qvPick())); const fb = box.querySelector('.fb'); if (fb) { const nx = fb.querySelector('#nextq'); nx ? nx.insertAdjacentHTML('beforebegin', qvBtn(c, n, 'why', order)) : fb.insertAdjacentHTML('beforeend', qvBtn(c, n, 'why', order)); } });
  const old = document.querySelector('#main .qread'); if (old && document.querySelector('#main .qv')) old.remove(); qvPaint(); });
window.addEventListener('hashchange', qvStop);
document.addEventListener('click', e => { const t = e.target.closest && e.target.closest('[data-act]'); if (QV.on && t && t.dataset.act !== 'qvSay') qvStop(); }, true);
if (/[?&](ex|k12)test\b/.test(location.search)) Object.assign(window, {QV, qvAll, qvAsk, qvWhy, qvLoad, VREC, rvKey});
