/* ===================== Math made plain (mathhelp.js) =====================
   For every K-12 math skill: the big idea, your job, the steps, two worked examples with a moving picture (viz.js),
   the usual mistake and where it is used. Words: math-help-1.txt (K-5) and math-help-2.txt (6-12). Pictures: math-viz.txt.
   After every math question: "How to solve it" with that question's own numbers, and what went wrong with a wrong pick. */
const MH = (() => { const o = {}; MH_TEXT.split(/^@/m).slice(1).forEach(b => { const L = b.trim().split('\n'), h = o[L[0].trim()] = {S:[], X:[], V:[]}; L.slice(1).forEach(l => { const k = l[0], t = l.slice(2); if (k === 'S') h.S = t.split(' | '); else if (k === 'X') { const p = t.split(' > '); h.X.push({q:p[0], s:p.slice(1)}); } else h[k] = t; }); });
  MH_VIZ.trim().split('\n').forEach(l => { const p = l.split(' | '); if (o[p[0]]) o[p[0]].V = p.slice(1); }); return o; })();
/* x^2 and x^(1/2) become raised numbers; everything else is plain text. */
const mhH = s => esc(s).replace(/\^\(([^)]*)\)|\^([−-]?\w+)/g, (_, a, b) => `<sup>${a || b}</sup>`);
const mhSay = s => k12Speak(String(s).replace(/\^2\b/g, ' squared').replace(/\^3\b/g, ' cubed').replace(/\^\(([^)]*)\)|\^([−-]?\w+)/g, (_, a, b) => ' to the power of ' + (a || b)).replace(/(^|[\s(=,])−(?=\d|[a-z]\b)/g, '$1negative ').replace(/·/g, ' times ').replace(/[^\x00-\x7F×÷−=≤≥≠π√°¢θ⟨⟩²³½⅓]/gu, ' ')).replace(/⟨/g, '').replace(/⟩/g, '');
const mhPic = (h, i) => h.V[i] ? vizSVG(h.V[i], h.X[i].s.length, `Picture: ${h.X[i].q}. ${h.X[i].s[h.X[i].s.length - 1]}`) : '';

/* ---------- The lesson on the skill page ---------- */
const mhAll = h => mhSay(`${h.I} Your job: ${h.J} ${h.S.map((s, i) => `Step ${i + 1}. ${s}`).join(' ')} Watch out. ${h.M}`);
function mhLearn(sk){
  const h = MH[sk.id]; if (!h) return '';
  return `<section class="band k12-learn mh" aria-labelledby="k12l"><div class="row" style="justify-content:space-between"><h2 id="k12l" class="h3">Learn it</h2><button class="btn sm quiet" data-act="k12Read" data-t="${esc(mhAll(h))}">${ico('speaker')} Read aloud</button></div>
    <p class="k12-big">${mhH(h.I)}</p>
    <div class="mh-job"><b>Your job</b><p>${mhH(h.J)}</p></div>
    <h3 class="h4">How to do it</h3><ol class="mh-steps">${h.S.map(s => `<li>${mhH(s)}</li>`).join('')}</ol>
    ${h.X.map((x, i) => `<div class="k12-ex mh-ex" data-mhx="${i}"><div class="row" style="justify-content:space-between"><b>Example ${i + 1}</b><button class="btn sm quiet" data-act="mhPlay" data-id="${sk.id}" data-i="${i}">${ico('play')} Show me</button></div>
      <p class="mh-q">${mhH(x.q)}</p>${mhPic(h, i)}<ol class="mh-steps">${x.s.map(s => `<li>${mhH(s)}</li>`).join('')}</ol></div>`).join('')}
    <div class="mh-watch"><b>Watch out</b><p>${mhH(h.M)}</p></div>
    <p class="mh-use"><b>Where you will use it:</b> ${mhH(h.U)}</p>
    <details class="mh-more"><summary>More detail</summary><p>${k12Html(sk.learn)}</p>${sk.ex ? `<p><b>One more example:</b> ${k12Html(sk.ex)}</p>` : ''}</details></section>`;
}
AFTER.push(() => document.querySelectorAll('#main .mh-ex .viz').forEach(v => vizStep(v, -1)));
/* Play one example: each step is spoken while its part of the picture moves. */
let MHP = 0;
function mhStop(){ MHP++; document.querySelectorAll('.mh-ex li.on').forEach(e => e.classList.remove('on')); }
function vSay(text, done){ // speak, or wait as long as reading takes when sound is off
  let fin = false; const end = () => { if (!fin) { fin = true; done(); } }, quiet = Math.max(2200, text.length * 65 + 900);
  if (soundOn()) { const u = mkSay(text); speechConfig(u, 'en-US', .95 * Math.max(.75, Math.min(1.5, +S.speechRate || 1))); u.onend = end; u.onerror = e => { if (!e || e.error !== 'canceled') setTimeout(end, 400); }; if (speechPlay(u)) { setTimeout(end, text.length * 120 + 6000); return; } }
  setTimeout(end, quiet);
}
A.mhPlay = b => { const h = MH[b.dataset.id], x = h.X[+b.dataset.i], box = b.closest('.mh-ex'); if (!box) return; if (typeof k12vStop === 'function') { k12vStop(); k12vPaint(); } startVoiceChannel(); rvUnlock(); hushVoice(); mhStop(); const g = MHP, v = box.querySelector('.viz'), L = [...box.querySelectorAll('.mh-steps li')], parts = [x.q].concat(x.s);
  vizStep(v, -1); v && v.querySelectorAll('.vz').forEach(e => e.classList.remove('on', 'now', 'gone')); box.scrollIntoView({block:'nearest'});
  const go = k => { if (g !== MHP || !box.isConnected) return; if (k >= parts.length) { L.forEach(e => e.classList.remove('on')); return; } vizStep(v, k); L.forEach((e, i) => e.classList.toggle('on', i === k - 1)); const t0 = Date.now(), move = vizTime(v, k); vSay(mhSay(parts[k]), () => setTimeout(() => go(k + 1), Math.max(500, move - (Date.now() - t0)))); };
  rvReady(...mhPack()).then(() => go(0)); };
/* How long the movement of step k takes, so a slow count is never cut off. */
function vizTime(v, k){ let m = 0; if (v) v.querySelectorAll(`.vz[data-at="${k}"]`).forEach(g => { m = Math.max(m, (parseFloat(g.style.getPropertyValue('--dl')) || 0) * 1000 + 700); }); return m; }
/* The recorded voice for this skill: pack "k12-<grade>-math", numbered in the order of the skills. */
function mhPack(){ const m = /^#k12\/(\w+)-(\w+)\/([\w-]+)/.exec(location.hash); return m ? [`k12-${m[1].toLowerCase()}-${m[2]}`, k12Skills(m[1], m[2]).findIndex(x => x.id === m[3])] : ['', 0]; }
/* Everything a K-12 course says that does not change from day to day, for the recorder: {pack: [{key: words}, ...]} */
window.k12Script = () => { const out = {}; K12_GRADES.forEach(g => k12Subs(g).forEach(sub => { const c = k12Parse(`${g}-${sub}`); out[`k12-${g.toLowerCase()}-${sub}`] = k12Skills(g, sub).map(sk => { const o = {}, add = t => { t = rvNorm(t); if (t) o[rvKey(t)] = t; };
  k12vSlides(c, sk).forEach(s => { (s.sayParts || [s.say]).forEach(add); }); add(sub === 'math' && MH[sk.id] ? mhAll(MH[sk.id]) : k12ReadText(sk)); return o; }); })); return out; };
const k12ReadText = sk => k12Speak(sk.learn + ' Example: ' + (sk.ex || ''));

/* ---------- The video: slides with parts that move while they are spoken ---------- */
function mhSlides(c, sk){
  const h = MH[sk.id]; if (!h) return null;
  const S = [{kind:'title', emo:'🔢', big:sk.t, small:k12CName(c.g, c.sub), say:`${sk.t}. Let's learn it together.`}];
  S.push({kind:'learn', head:'The big idea', big:h.I, viz:h.V[0], n:h.X[0].s.length, only:0, say:h.I});
  S.push({kind:'learn', head:'Your job', emo:'🎯', big:h.J, say:'Here is your job. ' + h.J});
  h.X.forEach((x, i) => S.push({kind:'scene', head:`Example ${i + 1}`, viz:h.V[i], n:x.s.length, parts:[x.q].concat(x.s), say:x.q}));
  S.push({kind:'steps', head:'The steps', list:h.S, parts:['Let\'s go over the steps.'].concat(h.S), say:'Let\'s go over the steps.'});
  S.push({kind:'learn', head:'Watch out', emo:'⚠️', big:h.M, say:'Watch out. ' + h.M});
  S.push(...k12vCheck(c, sk));
  S.push({kind:'learn', head:'Where you will use it', emo:'🌎', big:h.U, say:'You will use this in real life. ' + h.U});
  S.push({kind:'end', emo:'🌟', big:'Now you try!', small:'Start practice when you are ready.', say:'Great watching! Now you try. Press Start practice when you are ready.'});
  S.forEach(s => { if (s.kind !== 'check') s.say = mhSay(s.say); if (s.parts) s.sayParts = s.parts.map(mhSay); });
  return S;
}

/* ---------- After a question: how to solve THIS one ---------- */
const mhNum = s => +String(s).replace(/,/g, '').replace(/−/g, '-');
const mhSolve = it => mhSolve0(it).map(t => t.replace(/(^|[\s(=,])-(?=[\d$x])/g, '$1−'));
function mhSolve0(it){
  if (Array.isArray(it.steps)) return it.steps;
  const q = k12Plain(it.q), F = n => kN(n), why = String(it.why || '').replace(/<sup>\s*([^<]*?)\s*<\/sup>/g, '^($1)'), W = k12Plain(why).replace(/ ?\^ ?\( ?/g, '^(').replace(/\s+\)/g, ')'); let m;
  const split = t => t.split(/(?<=[^\d][.;]|\d[.;])\s+(?=[A-Z0-9√(−x$])|;\s+|,\s+(?=so |then )/).map(s => s.trim().replace(/^(so|then) /, x => x[0].toUpperCase() + x.slice(1)).replace(/;$/, '')).filter(Boolean);
  if ((m = /^([\d,]+) ([+−]) ([\d,]+) = \?$/.exec(q))) { const a = mhNum(m[1]), b = mhNum(m[3]), add = m[2] === '+', r = add ? a + b : a - b;
    if (add && a <= 10 && b <= 10 && a + b > 10) { const hi = Math.max(a, b), lo = Math.min(a, b), need = 10 - hi; return need ? [`${hi} needs ${need} more to make 10. Take ${need} from the ${lo}.`, `That leaves ${lo - need}.`, `10 + ${lo - need} = ${r}, so ${a} + ${b} = ${r}.`] : [`Start at 10.`, `Add ${lo}: 10 + ${lo} = ${r}.`]; }
    if (add && a + b <= 20) return [`Start at ${Math.max(a, b)}. It is the bigger number.`, `Count on ${Math.min(a, b)} more.`, `You land on ${r}, so ${a} + ${b} = ${r}.`];
    if (!add && a < b) return [`${b} is bigger than ${a}, so you go below zero.`, `How far apart are they? ${b} − ${a} = ${b - a}.`, `You are on the negative side: ${a} − ${b} = −${b - a}.`];
    if (!add && a <= 10) return b ? [`Start at ${a}.`, `Count back ${b}: ${Array.from({length:b}, (_, i) => a - 1 - i).join(', ')}.`, `So ${a} − ${b} = ${r}.`] : [`Taking away 0 changes nothing. ${a} − 0 = ${a}.`];
    if (!add && a <= 20) return [`Ask: ${b} plus what makes ${a}?`, `${b} + ${r} = ${a}.`, `So ${a} − ${b} = ${r}.`];
    const P = ['ones', 'tens', 'hundreds', 'thousands'], out = []; let c = 0; const A = String(a).split('').reverse().map(Number), B = String(b).split('').reverse().map(Number);
    for (let i = 0; i < A.length || i < B.length; i++) { const x = A[i] || 0, y = B[i] || 0; if (!P[i]) return split(W);
      if (add) { const s = x + y + c, more = i + 1 < Math.max(A.length, B.length); out.push(`${P[i][0].toUpperCase() + P[i].slice(1)}: ${[i < A.length || i >= B.length ? x : '', i < B.length ? y : '', c ? 1 : ''].filter(z => z !== '').join(' + ')}${(i < A.length) + (i < B.length) + (c ? 1 : 0) > 1 ? ` = ${s}` : ''}.${s > 9 && more ? ` Write ${s - 10} and carry 1.` : ''}`); c = s > 9 ? 1 : 0; }
      else { const t = x - c, need = t < y; out.push(`${P[i][0].toUpperCase() + P[i].slice(1)}: ${c ? `${x} is now ${t < 0 ? 'one less than 0' : t} because you traded. ` : ''}${need ? `${t < 0 ? 'That' : t} is less than ${y}, so trade: ${t + 10} − ${y} = ${t + 10 - y}.` : `${t} − ${y} = ${t - y}.`}`); c = need ? 1 : 0; } }
    out.push(`The answer is ${F(r)}.${add ? '' : ` Check: ${F(r)} + ${F(b)} = ${F(a)}.`}`); return out; }
  if ((m = /^(\d+) × (\d+) = \?$/.exec(q)) && +m[1] <= 12 && +m[2] <= 12) { const a = +m[1], b = +m[2], r = a * b; const near = a > 5 && a < 10 ? (a === 9 ? 10 : 5) : 0; return near ? [`${a} × ${b} means ${a} groups of ${b}.`, `Start with a fact you know: ${near} × ${b} = ${near * b}.`, near > a ? `Take away 1 group of ${b}: ${near * b} − ${b} = ${r}.` : `Add ${a - near} more group${a - near > 1 ? 's' : ''} of ${b}: ${near * b} + ${(a - near) * b} = ${r}.`] : [`${a} × ${b} means ${a} group${a === 1 ? '' : 's'} of ${b}.`, a > 1 && a < 6 ? `${Array(a).fill(b).join(' + ')} = ${r}.` : `Count by ${b}, ${a} times.`, `${a} × ${b} = ${r}.`]; }
  if ((m = /^([\d.,]+) ([+−]) ([\d.,]+) = \?$/.exec(q)) && /\./.test(q)) { const a = mhNum(m[1]), b = mhNum(m[3]), r = (m[2] === '+' ? a + b : a - b).toFixed(2); return ['Line up the decimal points.', `Write both with two places: ${a.toFixed(2)} ${m[2]} ${b.toFixed(2)}.`, `${m[2] === '+' ? 'Add' : 'Subtract'} like whole numbers, and bring the point straight down: ${r}.`, +r === +(+r).toFixed(1) ? `${r} is the same as ${+r}.` : `The answer is ${+r}.`]; }
  const ap = (s, x) => s.replace(/x \^?\(?(\d)\)?/g, 'x^($1)'), P3 = {ones:1, ten:10, hundred:100, thousand:1000, 'ten thousand':10000, 'hundred thousand':100000};
  if ((m = /^What is 10 (more|less) than (\d+)\?/.exec(q))) { const n = +m[2], t = Math.floor(n / 10), u = m[1] === 'more' ? 1 : -1; return [`${n} has ${t} ten${t === 1 ? '' : 's'} and ${n % 10} one${n % 10 === 1 ? '' : 's'}.`, `10 ${m[1]} means 1 ${u > 0 ? 'more' : 'less'} ten: ${t} ${u > 0 ? '+' : '−'} 1 = ${t + u} tens.`, `Keep the ${n % 10} in the ones place. The answer is ${n + 10 * u}.`]; }
  if ((m = /^How much money is (.*)\?$/.exec(q))) { const V = {quarter:25, dime:10, nickel:5, penny:1, pennie:1}; let t = 0; const o = m[1].split(', ').map(p => { const [n, w] = p.split(' '), v = V[w.replace(/s$/, '')]; t += n * v; return `${p}: ${n} × ${v}¢ = ${n * v}¢.`; }), A = m[1].split(', ').map(p => p.split(' ')[0] * V[p.split(' ')[1].replace(/s$/, '')]); return o.concat(A.length > 1 ? `Add them: ${A.join(' + ')} = ${t}¢.` : `That is ${t}¢.`); }
  if ((m = /starts at (\d+):(\d\d) and lasts (\d+) minutes/.exec(q))) { const h = +m[1], mi = +m[2], d = +m[3], to = 60 - mi, f = x => `${(Math.floor(x / 60) + 11) % 12 + 1}:${String(x % 60).padStart(2, '0')}`, st = h * 60 + mi; return mi && d > to ? [`${m[1]}:${m[2]} to ${f(st + to)} is ${to} minutes.`, `${d} − ${to} = ${d - to} minutes left.`, `${f(st + to)} and ${d - to} more minutes is ${f(st + d)}.`] : [`Start at ${m[1]}:${m[2]}.`, `Add ${d} minutes: ${mi} + ${d} = ${mi + d}.${mi + d >= 60 ? ' 60 minutes makes 1 hour.' : ''}`, `It ends at ${f(st + d)}.`]; }
  if ((m = /^Round ([\d,]+) to the nearest ([a-z ]+|\d+)\.?$/.exec(q))) { const n = mhNum(m[1]), pl = P3[m[2]] || +m[2]; if (pl > 1) { const d = Math.floor(n / pl) % 10, x = Math.floor(n / (pl / 10)) % 10, up = x >= 5; return [`Find the ${pl === 10 ? 'tens' : pl === 100 ? 'hundreds' : m[2] + 's'} digit: ${d}.`, `Look one digit to the right: ${x}.`, up ? `${x} is 5 or more, so round up.` : `${x} is 4 or less, so keep the ${d}.`, `Change the digits after it to 0. The answer is ${F(up ? (Math.floor(n / pl) + 1) * pl : Math.floor(n / pl) * pl)}.`]; } }
  if ((m = /^\(?(−?\d+)\)? ([×÷]) \(?(−?\d+)\)? = \?$/.exec(q)) && /−/.test(q + it.ans)) { const a = mhNum(m[1]), b = mhNum(m[3]), v = m[2] === '×' ? Math.abs(a * b) : Math.abs(a / b), same = a < 0 === b < 0; return [`Do the math without the signs: ${Math.abs(a)} ${m[2]} ${Math.abs(b)} = ${F(v)}.`, `The signs are ${same ? 'the same, so the answer is positive' : 'different, so the answer is negative'}.`, `The answer is ${same || !v ? '' : '−'}${F(v)}.`]; }
  if ((m = /^\(?(−?\d+)\)? ([+−]) \(?(−?\d+)\)? = \?$/.exec(q)) && /−/.test(q)) { const a = mhNum(m[1]), b = mhNum(m[3]), c = m[2] === '−' ? -b : b, r = a + c, o = []; if (m[2] === '−') o.push(`Subtracting ${kNeg(b)} is the same as adding ${kNeg(c)}.`); o.push(`Start at ${kNeg(a)} on the number line.`, `Move ${c < 0 ? 'left' : 'right'} ${Math.abs(c)}.`, `You land on ${kNeg(r)}.`); return o; }
  if ((m = /^The point \(([−\d]+), ([−\d]+)\) is (.*?)\. W/.exec(q))) { const how = [[/over the x-axis/, 'Flipping over the x-axis keeps x and changes the sign of y.'], [/over the y-axis/, 'Flipping over the y-axis keeps y and changes the sign of x.'], [/y = −x/, 'Flipping over y = −x trades the two numbers and changes both signs.'], [/y = x/, 'Flipping over y = x trades the two numbers.'], [/180/, 'A half turn changes the sign of both numbers.'], [/90/, 'A quarter turn to the left: trade the two numbers, then change the sign of the first one.'], [/dilated.*?factor of ([\d\/]+)/, 'Multiply both numbers by the scale factor.'], [/translated|moved|slid/, 'Add the side move to x and the up or down move to y.']].find(z => z[0].test(m[3])); if (how) return [`Start with x = ${m[1]} and y = ${m[2]}.`, how[1], `The point lands at ${k12Plain(it.ch[it.a])}.`]; }
  if ((m = /^A transversal crosses two parallel lines\. One angle is (\d+)°\. What is its (.*?)( angle)?\?/.exec(q))) return /same-side|consecutive/.test(m[2]) ? [`Same-side interior angles add to 180°.`, `180 − ${m[1]} = ${180 - m[1]}.`, `The answer is ${180 - m[1]}°.`] : [`Find the ${m[2]} angle in the picture in your mind: ${/corr/.test(m[2]) ? 'the same spot at the other crossing' : 'on the opposite side of the crossing line'}.`, `These two angles are always equal.`, `So it is also ${m[1]}°.`];
  if ((m = /^What is the remainder when (.*) is divided by \(x ([+−]) (\d+)\)/.exec(q))) { const a = m[2] === '+' ? -m[3] : +m[3], T = [...m[1].replace(/\s+/g, '').matchAll(/([+−]?)(\d*)(x?)(\d*)/g)].filter(z => z[0]).map(z => (z[1] === '−' ? -1 : 1) * (z[2] ? +z[2] : 1) * (z[3] ? Math.pow(a, +(z[4] || 1)) : 1)); const sum = T.reduce((x, y) => x + y, 0); if (sum === mhNum(it.ans)) return [`You divide by (x ${m[2]} ${m[3]}), so put ${kNeg(a)} in for x.`, `Work out each part: ${T.map((v, i) => i ? (v < 0 ? '− ' : '+ ') + Math.abs(v) : kNeg(v)).join(' ')}.`, `That makes ${kNeg(sum)}. The remainder is ${kNeg(sum)}.`]; }
  const L = split(W.replace(/x = (\S+?) and x = \1\b/, 'x = $1')); return L.length ? L : [`The answer is ${it.typed ? it.ans : k12Plain(it.ch[it.a])}.`];
}
/* A likely reason for a wrong answer, worked out from the numbers. Says nothing it cannot tell. */
function mhWrong(it, picked){
  const right = it.typed ? it.ans : it.ch[it.a], v = typeof picked === 'number' && !it.typed ? it.ch[picked] : picked, a = k12Val(right), b = k12Val(v), q = k12Plain(it.q); if (v == null || isNaN(a) || isNaN(b)) return '';
  const N = (q.match(/−?\d[\d,]*(?:\.\d+)?/g) || []).map(mhNum), near = (x, y) => Math.abs(x - y) < 1e-9; if (near(b, -a) && a) return 'You have the right number, but the sign is wrong. Check if it should be positive or negative.';
  if (N.length === 2) { const [x, y] = N, op = near(a, x + y) ? '+' : near(a, x - y) ? '−' : near(a, x * y) ? '×' : y && near(a, x / y) ? '÷' : ''; if (op) { if (op !== '+' && near(b, x + y)) return `It looks like you added. This one needs ${op}.`; if (op !== '−' && near(b, Math.abs(x - y))) return `It looks like you subtracted. This one needs ${op}.`; if (op !== '×' && near(b, x * y)) return `It looks like you multiplied. This one needs ${op}.`; } if (N.some(t => near(t, b))) return `${k12Plain(v)} is a number from the question. You still need to do the math with it.`; }
  if (a && (near(b, a * 10) || near(b, a * 100) || near(b, a / 10) || near(b, a / 100))) return 'Your digits are right, but they are in the wrong place. Check the zeros or the decimal point.';
  if (a && b && near(b, 1 / a)) return 'You have the fraction upside down.'; if (Math.abs(a - b) === 1 && Number.isInteger(a)) return 'So close! You are off by 1. Count again slowly.'; if (Math.abs(a - b) === 10 && Number.isInteger(a) && Math.abs(a) > 10) return 'You are off by 10. Check the tens, and any 1 you carried or traded.'; return '';
}
function mhAnswer(it, sk, picked, ok){
  const h = MH[sk.id]; if (!h) return ''; const st = mhSolve(it), w = ok ? '' : mhWrong(it, picked), how = st.length < 3 && !/^m[k1]_/.test(sk.id);
  return `${w ? `<p class="mh-why"><b>What happened:</b> ${esc(w)}</p>` : ''}${how ? `<div class="mh-solve"><b>The way to do it</b><ol class="mh-steps">${h.S.map(s => `<li>${mhH(s)}</li>`).join('')}</ol></div>` : ''}<div class="mh-solve"><b>${how ? 'Now with these numbers' : 'How to solve it'}</b><ol class="mh-steps">${st.map(s => `<li>${mhH(s)}</li>`).join('')}</ol></div>${ok ? '' : `<p class="mh-why"><b>Remember:</b> ${mhH(h.M)}</p>`}`;
}
