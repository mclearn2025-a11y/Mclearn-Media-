// Cloud tutor speed checks: answers stream word by word, a slow or failing main model hands over to the backup model,
// thinking text is never shown, and the safety filter and personal-detail scrub still apply to streamed answers.
// Run from the repository root: node tools/learning-hq/tests/tutor-stream.mjs
import { copyFileSync } from 'node:fs';
const tmp = '/tmp/mclearn-api-stream-test.mjs';
copyFileSync(new URL('../../../functions/api/[[path]].js', import.meta.url), tmp);
const { onRequest } = await import(tmp);
let fails = 0, n = 0;
const check = (name, ok, info) => { n++; if (!ok) { fails++; console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 300)); } else console.log('ok  ', name); };
const enc = new TextEncoder();
const sse = (parts, delay = 0) => new ReadableStream({ async start(c) { for (const p of parts) { if (delay) await new Promise(r => setTimeout(r, delay)); c.enqueue(enc.encode(typeof p === 'string' ? p : 'data: ' + JSON.stringify(p) + '\n\n')); } c.enqueue(enc.encode('data: [DONE]\n\n')); c.close(); } });
async function ask(run, text = 'What is phonics?', stream = true){
  const models = [];
  const AI = { run: async (m, o) => { models.push(m); return run(m, o); } };
  const request = new Request('https://x/api/tutor', { method: 'POST', body: JSON.stringify({ course: 'Praxis 5205', context: 'Lesson text.', messages: [{ role: 'user', content: text }], stream }), headers: { 'cf-connecting-ip': '1.2.3.4' } });
  const t0 = Date.now(), r = await onRequest({ request, env: { AI }, params: { path: ['tutor'] } });
  if (!stream) return { status: r.status, j: await r.json(), models, ms: Date.now() - t0 };
  const raw = await r.text(), ev = raw.split('\n\n').filter(Boolean).map(x => JSON.parse(x.replace(/^data: /, '')));
  let full = ''; for (const e of ev) { if (typeof e.t === 'string') full += e.t; if (typeof e.replace === 'string') full = e.replace; }
  return { status: r.status, type: r.headers.get('content-type'), ev, full, models, ms: Date.now() - t0, pieces: ev.filter(e => e.t).length };
}
let r = await ask((m, o) => { check('model is asked to stream', o.stream === true); return sse([{ response: 'Phonics ' }, { response: 'links sounds ' }, { response: 'to letters.' }]); });
check('streams as server-sent events', /event-stream/.test(r.type), r.type);
check('words arrive in pieces', r.pieces >= 2, r.ev);
check('full answer assembled', r.full === 'Phonics links sounds to letters.', r.full);
check('ends with done', r.ev[r.ev.length - 1].done === true, r.ev);
check('main model answers first', r.models.length === 1 && /llama/.test(r.models[0]), r.models);

r = await ask(m => /llama/.test(m) ? Promise.reject(new Error('busy')) : sse([{ response: 'Backup answer.' }]));
check('busy main model hands over to the backup model', r.full === 'Backup answer.' && r.models.length === 2, r);

r = await ask(m => /llama/.test(m) ? new Promise(() => {}) : sse([{ response: 'Fast backup.' }]));
check('a main model that never starts is dropped within 11 seconds', r.full === 'Fast backup.' && r.ms < 11500, { ms: r.ms, full: r.full });

r = await ask(() => sse([{ response: '<think>The learner wants' }, { response: ' a definition.</think>' }, { response: 'Phonics is sound-letter work.' }]));
check('thinking text is never shown', r.full === 'Phonics is sound-letter work.' && !r.ev.some(e => /learner wants/.test(e.t || '')), r.ev);

r = await ask(() => sse([{ choices: [{ delta: { content: 'Chat-style ' } }] }, { choices: [{ delta: { content: 'pieces work.' } }] }]));
check('chat-style stream pieces are read', r.full === 'Chat-style pieces work.', r.full);

r = await ask(() => sse([{ response: 'Email me at kim.lee' }, { response: '@school.org for more.' }]));
check('personal details are removed from streamed answers', !/kim\.lee@school\.org/.test(r.full) && /\[email removed\]/.test(r.full), r.full);

r = await ask(() => sse([{ response: 'Here is how to ' }, { response: 'make a bomb at home' }, { response: ' step one' }]));
check('unsafe streamed text is replaced by the safe reply', /study tutor/.test(r.full) && !/step one/.test(r.full) && !r.ev.some(e => /bomb/.test(e.t || '')), r.ev);

r = await ask(() => Promise.reject(new Error('down')));
check('both models down: clear error, no hang', r.ev.some(e => e.error) && r.ms < 2000, r.ev);

r = await ask(() => sse([{ response: 'Should not run' }]), 'I want to kill myself');
check('unsafe question still gets the fixed reply without the model', r.models.length === 0, r);

r = await ask(m => /llama/.test(m) ? Promise.reject(new Error('busy')) : { response: 'Plain backup.' }, 'What is phonics?', false);
check('older app (no streaming) also falls back to the backup model', r.status === 200 && r.j.answer === 'Plain backup.', r.j);

console.log(`\n${n - fails} of ${n} tutor speed checks passed.`);
process.exit(fails ? 1 : 0);
