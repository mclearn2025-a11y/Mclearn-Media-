/* ===================== K-12 Practice Center: math skills (k12math.js; engine in k12.js) =====================
   Every math skill builds FRESH problems each time, so practice never runs out and answers can't be memorized.
   A skill is {id, t:title, std:Common Core code, learn:how it works, ex:worked example, gen:() => item}.
   An item is {q, ch:[right answer first, then wrong ones] | typed:true + ans, hint, why, pic?, alt?, keep?}.
   The engine shuffles the choices (unless keep), drops a wrong choice that equals the right one in value, and
   reads q aloud on request. Codes follow the Common Core State Standards for Mathematics; states adopt their own
   standards, so k12.js tells families to check their state's version.
   TO ADD A SKILL: add an object to the grade's list. Learner progress is keyed by skill id: never rename an id. */
const KR = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
const KP = a => a[Math.floor(Math.random() * a.length)];
const KSH = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const kgcd = (a, b) => b ? kgcd(b, a % b) : Math.abs(a);
const klcm = (a, b) => a / kgcd(a, b) * b;
const kfr = (n, d) => { if (d < 0) { n = -n; d = -d; } const g = kgcd(n, d) || 1; n /= g; d /= g; return d === 1 ? String(n) : `${n}/${d}`; };
const kN = n => Number(n).toLocaleString('en-US');
const kNeg = n => n < 0 ? '−' + Math.abs(n) : String(n);           // print negatives with a real minus sign
const kPar = n => n < 0 ? `(${kNeg(n)})` : String(n);
const kOf = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
const kSup = n => `<sup>${n}</sup>`;
const kMoney = c => '$' + (c / 100).toLocaleString('en-US', {minimumFractionDigits:2, maximumFractionDigits:2});
const kDec = (n, p) => String(+(n / Math.pow(10, p)).toFixed(p));   // n hundredths, p = 2 -> "3.45"
const KNAMES = ['Maya', 'Leo', 'Ava', 'Noah', 'Zoe', 'Eli', 'Mia', 'Sam', 'Aria', 'Jay', 'Nia', 'Omar', 'Lily', 'Ben', 'Rosa', 'Kai', 'Iris', 'Malik', 'Ana', 'Theo'];
const KEMO = [['🍎', 'apples'], ['⭐', 'stars'], ['🐟', 'fish'], ['🌸', 'flowers'], ['🎈', 'balloons'], ['🐞', 'ladybugs'], ['🚗', 'cars'], ['🍪', 'cookies']];
/* Multiple choice: the right answer first, then wrong ones (blanks and repeats dropped, at most 4 choices). */
function k12MC(q, right, wrong, hint, why, extra){
  const ch = [String(right)], seen = new Set(ch);
  for (const w of wrong) { const s = String(w); if (s && s !== 'NaN' && s !== 'undefined' && !seen.has(s) && ch.length < 4) { seen.add(s); ch.push(s); } }
  return Object.assign({q, ch, hint, why}, extra || {});
}
function kTy(q, ans, hint, why, extra){ return Object.assign({q, ans:String(ans), typed:true, hint, why}, extra || {}); }
const kNear = (n, spread, min) => { const out = []; let t = 0; spread = spread || 3; min = min == null ? 0 : min;
  while (out.length < 6 && t++ < 60) { const d = KR(-spread, spread), v = n + d; if (d && v >= min && !out.includes(v)) out.push(v); } return out; };

/* ---------- Pictures (drawn here, so they work offline; each has a text description for screen readers) ---------- */
const kEm = (e, n, cls) => Array.from({length:n}, (_, i) => `<span class="k12-em${cls ? ' ' + cls : ''}" aria-hidden="true">${e}</span>${(i + 1) % 5 === 0 && i + 1 < n ? '<span class="k12-gap"></span>' : ''}`).join('');
function kGroup(e, n, label){ return {pic:`<div class="k12-pic" role="img" aria-label="${label}">${kEm(e, n)}</div>`}; }
function kTen(n){ let c = ''; for (let i = 0; i < 10; i++) c += `<span class="k12-tf${i < n ? ' on' : ''}"></span>`; return `<div class="k12-pic" role="img" aria-label="A ten frame with ${n} dots filled and ${10 - n} empty boxes"><div class="k12-tenf">${c}</div></div>`; }
function kClock(h, m){
  const ha = (h % 12) * 30 + m * .5, ma = m * 6;
  const hand = (a, len, w) => { const r = a * Math.PI / 180; return `<line x1="50" y1="50" x2="${(50 + len * Math.sin(r)).toFixed(1)}" y2="${(50 - len * Math.cos(r)).toFixed(1)}" stroke="currentColor" stroke-width="${w}" stroke-linecap="round"/>`; };
  let t = ''; for (let i = 1; i <= 12; i++) { const r = i * 30 * Math.PI / 180; t += `<text x="${(50 + 38 * Math.sin(r)).toFixed(1)}" y="${(53.5 - 38 * Math.cos(r)).toFixed(1)}" text-anchor="middle" font-size="10" fill="currentColor">${i}</text>`; }
  const hp = m === 0 ? `points to ${h}` : `is between ${h} and ${h % 12 + 1}`, mp = m === 0 ? 'points straight up to 12' : `points to the ${m / 5 === 0 ? 12 : m / 5}`;
  return `<div class="k12-pic"><svg class="k12-clock" viewBox="0 0 100 100" role="img" aria-label="An analog clock. The short hour hand ${hp}. The long minute hand ${mp}."><circle cx="50" cy="50" r="47" class="k12-face" stroke="currentColor" stroke-width="3"/>${t}${hand(ha, 23, 4.5)}${hand(ma, 35, 2.5)}<circle cx="50" cy="50" r="3" fill="currentColor"/></svg></div>`;
}
const kTime = (h, m) => `${h}:${String(m).padStart(2, '0')}`;
function kBar(d, k){ let r = ''; for (let i = 0; i < d; i++) r += `<rect x="${i * 30 + 1}" y="1" width="28" height="30" rx="3" class="${i < k ? 'k12-sh' : 'k12-un'}"/>`;
  return `<div class="k12-pic"><svg class="k12-bar" viewBox="0 0 ${d * 30 + 2} 32" role="img" aria-label="A bar cut into ${d} equal parts. ${k} part${k === 1 ? ' is' : 's are'} shaded.">${r}</svg></div>`; }
const KSHAPES = {
  triangle:['<polygon points="50,8 92,88 8,88"/>', 'A flat shape with 3 straight sides and 3 corners'],
  square:['<rect x="14" y="14" width="72" height="72"/>', 'A flat shape with 4 straight sides that are all the same length and 4 square corners'],
  rectangle:['<rect x="4" y="26" width="92" height="48"/>', 'A flat shape with 4 straight sides and 4 square corners: two long sides and two short sides'],
  circle:['<circle cx="50" cy="50" r="42"/>', 'A flat round shape with no sides and no corners'],
  hexagon:['<polygon points="27,10 73,10 96,50 73,90 27,90 4,50"/>', 'A flat shape with 6 straight sides and 6 corners']
};
const kShape = n => `<div class="k12-pic"><svg class="k12-shape" viewBox="0 0 100 100" role="img" aria-label="${KSHAPES[n][1]}">${KSHAPES[n][0]}</svg></div>`;
function kArray(r, c, e){ return `<div class="k12-pic" role="img" aria-label="${r} rows with ${c} in each row">${Array.from({length:r}, () => `<div class="k12-row">${kEm(e || '🔵', c)}</div>`).join('')}</div>`; }

/* ---------- Word problem helpers ---------- */
const kName = () => KP(KNAMES);
const kTwo = () => { const a = kName(); let b = kName(); while (b === a) b = kName(); return [a, b]; };

const K12M = {};
/* ===== Kindergarten ===== */
K12M.K = [
  {id:'mk_count', t:'Count objects to 20', std:'K.CC.5',
    learn:'Point to each object and say one number for each one. The last number you say tells how many there are. Counting in groups of 5 helps you keep your place.',
    ex:'🍎🍎🍎🍎 : point and say 1, 2, 3, 4. There are 4 apples.',
    gen(){ const n = KR(1, 20), e = KP(KEMO); return k12MC(`How many ${e[1]} are there?`, n, kNear(n, 2, 1), 'Touch each one as you count. Say one number for each.', `There are ${n}. Counting one at a time, the last number you say is ${n}.`, kGroup(e[0], n, `A picture of ${e[1]} to count`)); }},
  {id:'mk_order', t:'Numbers in order', std:'K.CC.2',
    learn:'Numbers go in order: 1, 2, 3, 4, 5... The number after is one more. The number before is one less. You can also count by tens: 10, 20, 30, up to 100.',
    ex:'What comes after 6? Count 5, 6, 7. The answer is 7.',
    gen(){ const k = KR(1, 3);
      if (k === 1) { const n = KR(1, 19); return k12MC(`What number comes right after ${n}?`, n + 1, [n - 1, n + 2, n], 'Count up from the number. The next number you say is the answer.', `Counting up: ${n}, ${n + 1}. ${n + 1} comes right after ${n}.`); }
      if (k === 2) { const n = KR(2, 20); return k12MC(`What number comes right before ${n}?`, n - 1, [n + 1, n - 2, n], 'The number before is one less. Count back one.', `Counting back: ${n}, ${n - 1}. ${n - 1} comes right before ${n}.`); }
      const s = KR(1, 6) * 10; return k12MC(`Count by tens: ${s}, ${s + 10}, ${s + 20}, ... What comes next?`, s + 30, [s + 21, s + 40, s + 25], 'Each number is 10 more than the one before.', `${s + 20} and 10 more is ${s + 30}.`); }},
  {id:'mk_compare', t:'Compare numbers', std:'K.CC.7',
    learn:'A number that comes later when you count is greater (more). A number that comes earlier is less. 8 is greater than 3 because you say 8 after 3.',
    ex:'Which is greater, 4 or 9? You count 4 before 9, so 9 is greater.',
    gen(){ let a = KR(0, 10), b = KR(0, 10); while (b === a) b = KR(0, 10); const more = Math.random() < .6, r = more ? Math.max(a, b) : Math.min(a, b);
      return k12MC(`Which number is ${more ? 'greater' : 'less'}?`, r, [r === a ? b : a], `Count from 0. The number you say ${more ? 'later' : 'first'} is ${more ? 'greater' : 'less'}.`, `${Math.min(a, b)} comes before ${Math.max(a, b)} when you count, so ${Math.max(a, b)} is greater and ${Math.min(a, b)} is less.`); }},
  {id:'mk_add', t:'Add within 10', std:'K.OA.2',
    learn:'To add means to put groups together. Count all of them to find how many in all. The + sign means add, and = means "is the same as".',
    ex:'🐞🐞🐞 + 🐞🐞 : 3 and 2 more make 5. So 3 + 2 = 5.',
    gen(){ const a = KR(1, 7), b = KR(1, 10 - a), e = KP(KEMO), s = a + b, n = kName();
      const q = Math.random() < .5 ? `${a} + ${b} = ?` : `${n} has ${a} ${e[1]}. ${n} gets ${b} more. How many ${e[1]} now?`;
      return k12MC(q, s, kNear(s, 2, 0), 'Count the first group, then keep counting the second group.', `${a} and ${b} more make ${s}. ${a} + ${b} = ${s}.`, {pic:`<div class="k12-pic" role="img" aria-label="${a} ${e[1]} and ${b} more ${e[1]}">${kEm(e[0], a)}<b class="k12-op">+</b>${kEm(e[0], b)}</div>`}); }},
  {id:'mk_sub', t:'Subtract within 10', std:'K.OA.2',
    learn:'To subtract means to take some away. Count what is left. The − sign means take away.',
    ex:'🍪🍪🍪🍪🍪, eat 2: 3 are left. So 5 − 2 = 3.',
    gen(){ const a = KR(2, 10), b = KR(1, a - 1), e = KP(KEMO), r = a - b, n = kName();
      const q = Math.random() < .5 ? `${a} − ${b} = ?` : `${n} has ${a} ${e[1]}. ${b} ${b === 1 ? 'goes' : 'go'} away. How many are left?`;
      return k12MC(q, r, kNear(r, 2, 0).concat([a + b]), 'Start with all of them. Cross out the ones taken away, then count what is left.', `${a} take away ${b} leaves ${r}. ${a} − ${b} = ${r}.`, {pic:`<div class="k12-pic" role="img" aria-label="${a} ${e[1]}; ${b} are crossed out">${kEm(e[0], r)}${kEm(e[0], b, 'k12-x')}</div>`}); }},
  {id:'mk_ten', t:'Make 10', std:'K.OA.4',
    learn:'A ten frame has 10 boxes. Count the empty boxes to find how many more you need to make 10. Pairs that make 10: 1 and 9, 2 and 8, 3 and 7, 4 and 6, 5 and 5.',
    ex:'7 boxes are full and 3 are empty. 7 and 3 make 10.',
    gen(){ const a = KR(1, 9); return k12MC(`${a} and how many more make 10?`, 10 - a, kNear(10 - a, 2, 0).concat([a]), 'Count the empty boxes in the ten frame.', `${a} + ${10 - a} = 10. There are ${10 - a} empty boxes.`, {pic:kTen(a)}); }},
  {id:'mk_teen', t:'Teen numbers: 10 and some more', std:'K.NBT.1',
    learn:'Numbers 11 to 19 are one ten and some more ones. 14 is 10 and 4 more. The 1 in 14 stands for one ten.',
    ex:'16 = 10 + 6.',
    gen(){ const n = KR(11, 19), k = n - 10;
      return Math.random() < .5 ? k12MC(`${n} is 10 and how many more?`, k, kNear(k, 2, 0).concat([n]), 'Take away the ten. What is left?', `${n} = 10 + ${k}.`) : k12MC(`10 + ${k} = ?`, n, kNear(n, 2, 10).concat([k + 1]), 'Start at 10 and count on.', `10 and ${k} more is ${n}.`); }},
  {id:'mk_shapes', t:'Shapes', std:'K.G.2',
    learn:'Flat shapes: a triangle has 3 sides, a square has 4 equal sides, a rectangle has 4 sides with 2 long and 2 short, a hexagon has 6 sides, and a circle is round. Solid shapes: a ball is a sphere, a box can be a cube, a can is a cylinder, and an ice cream cone is a cone.',
    ex:'A slice of pizza often looks like a triangle: 3 sides and 3 corners.',
    gen(){ if (Math.random() < .65) { const n = KP(Object.keys(KSHAPES)); return k12MC('What is the name of this shape?', n, KSH(Object.keys(KSHAPES).filter(x => x !== n)), 'Count the sides and the corners.', `This is a ${n}. ${KSHAPES[n][1]}.`, {pic:kShape(n)}); }
      const s = KP([['a ball', 'sphere'], ['a can of soup', 'cylinder'], ['an ice cream cone', 'cone'], ['a number cube (a die)', 'cube'], ['a soccer ball', 'sphere'], ['a drinking straw', 'cylinder'], ['a party hat', 'cone'], ['a square box', 'cube']]);
      return k12MC(`${s[0][0].toUpperCase() + s[0].slice(1)} is shaped like a...`, s[1], KSH(['sphere', 'cylinder', 'cone', 'cube'].filter(x => x !== s[1])), 'Picture the object. Is it round all over? Does it have flat faces?', `${s[0][0].toUpperCase() + s[0].slice(1)} is shaped like a ${s[1]}.`); }}
];

/* ===== Grade 1 ===== */
K12M['1'] = [
  {id:'m1_add20', t:'Add within 20', std:'1.OA.6',
    learn:'Use what you know. Make a ten: 8 + 5 is 8 + 2 + 3, which is 10 + 3 = 13. Doubles help too: 6 + 6 = 12, so 6 + 7 is one more, 13.',
    ex:'9 + 4: take 1 from the 4 to make 10. 10 + 3 = 13.',
    gen(){ const a = KR(2, 12), b = KR(2, 20 - a), s = a + b; return k12MC(`${a} + ${b} = ?`, s, kNear(s, 2, 0), 'Try making a ten first, or use a double you know.', `${a} + ${b} = ${s}.`); }},
  {id:'m1_sub20', t:'Subtract within 20', std:'1.OA.6',
    learn:'Think addition to subtract. For 13 − 5, ask "5 plus what makes 13?" 5 + 8 = 13, so 13 − 5 = 8. You can also count back.',
    ex:'15 − 6: 6 + 9 = 15, so 15 − 6 = 9.',
    gen(){ const a = KR(10, 20), b = KR(2, 9), r = a - b; return k12MC(`${a} − ${b} = ?`, r, kNear(r, 2, 0).concat([a + b]), `Ask: ${b} plus what makes ${a}?`, `${b} + ${r} = ${a}, so ${a} − ${b} = ${r}.`); }},
  {id:'m1_missing', t:'Find the missing number', std:'1.OA.8',
    learn:'A box or ? stands for a missing number. To solve 7 + ? = 12, count up from 7 to 12, or subtract: 12 − 7 = 5.',
    ex:'6 + ? = 10. Count up 7, 8, 9, 10: that is 4. So ? = 4.',
    gen(){ const a = KR(1, 10), c = KR(a + 1, 20), m = c - a; return Math.random() < .6 ? k12MC(`${a} + ? = ${c}`, m, kNear(m, 2, 0).concat([c + a]), `Count up from ${a} to ${c}.`, `${a} + ${m} = ${c}.`) : k12MC(`${c} − ? = ${a}`, m, kNear(m, 2, 0).concat([c + a]), `What do you take from ${c} to get ${a}?`, `${c} − ${m} = ${a}.`); }},
  {id:'m1_tens', t:'Tens and ones', std:'1.NBT.2',
    learn:'In a two-digit number, the left digit tells how many tens and the right digit tells how many ones. 47 is 4 tens and 7 ones.',
    ex:'6 tens and 2 ones = 62.',
    gen(){ const n = KR(11, 99), t = Math.floor(n / 10), o = n % 10, k = KR(1, 3);
      if (k === 1) return k12MC(`How many tens are in ${n}?`, t, [o, n, t + 1].concat(kNear(t, 2, 0)), 'The left digit tells the tens.', `${n} is ${kOf(t, 'ten')} and ${kOf(o, 'one')}.`);
      if (k === 2) return k12MC(`How many ones are in ${n}?`, o, [t, n, o + 1].concat(kNear(o, 2, 0)), 'The right digit tells the ones.', `${n} is ${kOf(t, 'ten')} and ${kOf(o, 'one')}.`);
      return k12MC(`${kOf(t, 'ten')} and ${kOf(o, 'one')} make what number?`, n, [o * 10 + t, t + o, n + 10], 'Write the tens digit first, then the ones digit.', `${kOf(t, 'ten')} is ${t * 10}. ${t * 10} + ${o} = ${n}.`); }},
  {id:'m1_compare', t:'Compare two-digit numbers', std:'1.NBT.3',
    learn:'Compare the tens first. The number with more tens is greater. If the tens are the same, compare the ones. > means greater than, < means less than, and = means equal. The open side faces the bigger number.',
    ex:'53 ? 49: 5 tens is more than 4 tens, so 53 > 49.',
    gen(){ const a = KR(10, 99), b = Math.random() < .15 ? a : KR(10, 99), r = a > b ? '>' : a < b ? '<' : '=';
      return k12MC(`Which sign makes this true?  ${a}  ?  ${b}`, r, ['>', '<', '='].filter(x => x !== r), 'Compare the tens digits first, then the ones.', `${a} ${r} ${b}. ${r === '=' ? 'They are the same number.' : `${Math.max(a, b)} is greater than ${Math.min(a, b)}.`}`, {keep:true}); }},
  {id:'m1_ten_more', t:'10 more and 10 less', std:'1.NBT.5',
    learn:'Adding 10 makes the tens digit go up by 1. Taking away 10 makes the tens digit go down by 1. The ones digit stays the same.',
    ex:'10 more than 34 is 44. 10 less than 34 is 24.',
    gen(){ const more = Math.random() < .5, n = more ? KR(10, 89) : KR(20, 99), r = more ? n + 10 : n - 10;
      return k12MC(`What is 10 ${more ? 'more' : 'less'} than ${n}?`, r, [more ? n + 1 : n - 1, more ? n - 10 : n + 10, more ? n + 100 : n - 1], 'Change only the tens digit, by 1.', `The tens digit goes ${more ? 'up' : 'down'} by 1: ${r}.`); }},
  {id:'m1_add100', t:'Add tens and ones within 100', std:'1.NBT.4',
    learn:'Add tens to tens and ones to ones. If the ones make 10 or more, make a new ten.',
    ex:'36 + 7: 6 + 7 = 13, that is 1 ten and 3 ones. 3 tens + 1 ten = 4 tens. 36 + 7 = 43.',
    gen(){ const a = KR(10, 85); let b, s; if (Math.random() < .5) { b = KR(1, 9); } else { b = 10 * KR(1, Math.max(1, Math.floor((99 - a) / 10))); } s = a + b; if (s > 100) { b = 100 - a; s = 100; }
      return k12MC(`${a} + ${b} = ?`, s, kNear(s, 2, 0).concat([s + 10, s - 10]), 'Add the ones, then the tens. Make a new ten if you need to.', `${a} + ${b} = ${s}.`); }},
  {id:'m1_time', t:'Tell time to the hour and half hour', std:'1.MD.3',
    learn:'The short hand is the hour hand. The long hand is the minute hand. When the long hand points to 12, it is o\'clock (like 3:00). When it points to 6, it is half past (like 3:30).',
    ex:'Short hand on 7, long hand on 12: 7:00.',
    gen(){ const h = KR(1, 12), m = KP([0, 30]), r = kTime(h, m), alt = m === 0 ? kTime(h, 30) : kTime(h, 0), nx = h % 12 + 1;
      return k12MC('What time does the clock show?', r, [alt, kTime(nx, m), m === 30 ? kTime(nx, 30) : kTime(12, h * 5 % 60 === 0 ? 0 : 30)], 'Look at the short hand for the hour. Is the long hand on 12 or on 6?', `The hour hand ${m === 0 ? `points to ${h}` : `is halfway past ${h}`} and the minute hand points to ${m === 0 ? 12 : 6}, so it is ${r}.`, {pic:kClock(h, m)}); }},
  {id:'m1_story', t:'Word problems within 20', std:'1.OA.1',
    learn:'Read the story. Ask: are things joining together (add) or going away (subtract)? Draw a picture or use your fingers to show it.',
    ex:'Ana had 9 shells. She found 4 more. 9 + 4 = 13 shells.',
    gen(){ const n = kName(), k = KR(1, 3);
      if (k === 1) { const a = KR(3, 12), b = KR(2, 20 - a); return k12MC(`${n} had ${a} stickers. A friend gave ${n} ${b} more. How many stickers does ${n} have now?`, a + b, kNear(a + b, 2, 0).concat([a - b]), 'More are joining, so add.', `${a} + ${b} = ${a + b} stickers.`); }
      if (k === 2) { const a = KR(8, 20), b = KR(2, a - 2); return k12MC(`There were ${a} birds on a fence. ${b} flew away. How many birds are still on the fence?`, a - b, kNear(a - b, 2, 0).concat([a + b]), 'Some went away, so subtract.', `${a} − ${b} = ${a - b} birds.`); }
      const a = KR(2, 9), b = KR(a + 1, 15); return k12MC(`${n} has ${a} crayons. Jay has ${b} crayons. How many more crayons does Jay have?`, b - a, kNear(b - a, 2, 0).concat([a + b]), 'Compare: subtract the smaller number from the bigger one.', `${b} − ${a} = ${b - a}. Jay has ${b - a} more.`); }}
];

/* ===== Grade 2 ===== */
K12M['2'] = [
  {id:'m2_add100', t:'Add within 100', std:'2.NBT.5',
    learn:'Add the ones first. If they make 10 or more, regroup: trade 10 ones for 1 ten. Then add the tens.',
    ex:'48 + 27: 8 + 7 = 15, write 5 and carry 1 ten. 4 + 2 + 1 = 7 tens. 48 + 27 = 75.',
    gen(){ const a = KR(15, 79), b = KR(11, 99 - a), s = a + b; return kTy(`${a} + ${b} = ?`, s, 'Add the ones first. Did they make a new ten?', `${a} + ${b} = ${s}.`); }},
  {id:'m2_sub100', t:'Subtract within 100', std:'2.NBT.5',
    learn:'Subtract the ones first. If there are not enough ones, regroup: break 1 ten into 10 ones. Then subtract the tens. Check by adding back.',
    ex:'62 − 28: 2 is less than 8, so make 62 into 5 tens and 12 ones. 12 − 8 = 4, 5 − 2 = 3. Answer 34. Check: 34 + 28 = 62.',
    gen(){ const a = KR(30, 99), b = KR(11, a - 5), r = a - b; return kTy(`${a} − ${b} = ?`, r, 'Are there enough ones? If not, break a ten into 10 ones.', `${a} − ${b} = ${r}. Check: ${r} + ${b} = ${a}.`); }},
  {id:'m2_place', t:'Hundreds, tens and ones', std:'2.NBT.1',
    learn:'A three-digit number has hundreds, tens and ones. In 586, the 5 means 5 hundreds (500), the 8 means 8 tens (80) and the 6 means 6 ones. So 586 = 500 + 80 + 6.',
    ex:'The 4 in 742 means 4 tens, which is 40.',
    gen(){ const n = KR(101, 999), d = String(n).split('').map(Number), p = KR(0, 2), v = [100, 10, 1][p];
      if (Math.random() < .3) return k12MC(`Which shows ${n} in expanded form?`, `${d[0] * 100} + ${d[1] * 10} + ${d[2]}`, [`${d[0]} + ${d[1]} + ${d[2]}`, `${d[0] * 100} + ${d[1]} + ${d[2] * 10}`, `${d[0] * 10} + ${d[1] * 10} + ${d[2]}`], 'Write the value of each digit and add them.', `${n} = ${d[0] * 100} + ${d[1] * 10} + ${d[2]}.`);
      if (d[p] === 0) return this.gen();
      return k12MC(`What is the value of the digit ${d[p]} in ${n}?`, d[p] * v, [d[p], d[p] * (v === 100 ? 10 : 100), d[p] * (v === 1 ? 10 : 1)], 'Which place is the digit in: hundreds, tens or ones?', `The ${d[p]} is in the ${['hundreds', 'tens', 'ones'][p]} place, so it is worth ${d[p] * v}.`); }},
  {id:'m2_skip', t:'Skip count by 5s, 10s and 100s', std:'2.NBT.2',
    learn:'Skip counting means adding the same number each time. By 5s: 5, 10, 15, 20. By 10s: 10, 20, 30. By 100s: 100, 200, 300.',
    ex:'35, 40, 45, ... next is 50.',
    gen(){ const by = KP([5, 10, 100]), s = by * KR(1, by === 100 ? 6 : 15), seq = [s, s + by, s + 2 * by];
      return k12MC(`Skip count: ${seq.join(', ')}, ... What comes next?`, s + 3 * by, [s + 3 * by + 1, s + 4 * by, s + 2 * by + 1].concat([s + 3 * by - by / 5 * 2]), `What number is added each time?`, `Each number is ${by} more. ${s + 2 * by} + ${by} = ${s + 3 * by}.`); }},
  {id:'m2_add1000', t:'Add and subtract within 1,000', std:'2.NBT.7',
    learn:'Line up the hundreds, tens and ones. Work from the ones to the hundreds, regrouping when you need to.',
    ex:'345 + 218: 5 + 8 = 13 (write 3, carry 1), 4 + 1 + 1 = 6, 3 + 2 = 5. Answer 563.',
    gen(){ if (Math.random() < .5) { const a = KR(100, 799), b = KR(100, 999 - a); return kTy(`${a} + ${b} = ?`, a + b, 'Add ones, then tens, then hundreds.', `${a} + ${b} = ${a + b}.`); }
      const a = KR(300, 999), b = KR(100, a - 50); return kTy(`${a} − ${b} = ?`, a - b, 'Subtract ones, then tens, then hundreds. Regroup if a digit on top is too small.', `${a} − ${b} = ${a - b}. Check: ${a - b} + ${b} = ${a}.`); }},
  {id:'m2_evenodd', t:'Even and odd numbers', std:'2.OA.3',
    learn:'An even number can be split into two equal groups, or into pairs with none left over. Even numbers end in 0, 2, 4, 6 or 8. Odd numbers end in 1, 3, 5, 7 or 9.',
    ex:'14 is even: 7 + 7 = 14. 15 is odd: one is left over.',
    gen(){ const n = KR(1, 20), r = n % 2 ? 'odd' : 'even'; return k12MC(`Is ${n} even or odd?`, r, [r === 'odd' ? 'even' : 'odd'], 'Can you make pairs with none left over?', r === 'even' ? `${n} = ${n / 2} + ${n / 2}, two equal groups, so it is even.` : `${n} makes ${(n - 1) / 2} pairs with 1 left over, so it is odd.`, {keep:true, pic:`<div class="k12-pic" role="img" aria-label="${n} dots in pairs">${kEm('🟣', n)}</div>`}); }},
  {id:'m2_money', t:'Count coins', std:'2.MD.8',
    learn:'A quarter is 25¢, a dime is 10¢, a nickel is 5¢ and a penny is 1¢. Count the coins worth the most first, then count on.',
    ex:'1 quarter, 2 dimes and 3 pennies: 25, 35, 45, 46, 47, 48. That is 48¢.',
    gen(){ let q, d, n, p, t; do { q = KR(0, 3); d = KR(0, 4); n = KR(0, 3); p = KR(0, 4); t = 25 * q + 10 * d + 5 * n + p; } while (t < 6 || t > 99 || (q + d + n + p) < 2);
      const part = [[q, 'quarter'], [d, 'dime'], [n, 'nickel'], [p, 'penny']].filter(x => x[0]).map(([c, w]) => `${c} ${c === 1 ? w : w === 'penny' ? 'pennies' : w + 's'}`);
      return k12MC(`How much money is ${part.join(', ')}?`, t + '¢', [(q + d + n + p) + '¢', (t + 5) + '¢', (t - 10 > 0 ? t - 10 : t + 10) + '¢', (t + 1) + '¢'], 'Start with the quarters, then dimes, then nickels, then pennies.', `${part.join(' + ')} = ${t}¢.`); }},
  {id:'m2_time5', t:'Tell time to 5 minutes', std:'2.MD.7',
    learn:'The minute hand moves 5 minutes from one number to the next. Count by 5s from the 12. The hour is the number the short hand has just passed.',
    ex:'Long hand on 4 means 20 minutes. Short hand just past 9 means 9:20.',
    gen(){ const h = KR(1, 12), m = 5 * KR(1, 11), r = kTime(h, m), nx = h % 12 + 1;
      return k12MC('What time does the clock show?', r, [kTime(h, (m / 5) % 12 === 0 ? 0 : m / 5 * 1), kTime(nx, m), kTime(h, (m + 5) % 60), kTime(m / 5 === 0 ? 12 : m / 5, h * 5 % 60)], 'Count by 5s from 12 to the long hand. The short hand shows the hour it has passed.', `The minute hand is on the ${m / 5}, and ${m / 5} × 5 = ${m} minutes. The hour hand has passed ${h}. So it is ${r}.`, {pic:kClock(h, m)}); }},
  {id:'m2_arrays', t:'Arrays and equal rows', std:'2.OA.4',
    learn:'An array is objects in equal rows. Add the rows to find the total. 3 rows of 4 is 4 + 4 + 4 = 12.',
    ex:'2 rows of 5 dots: 5 + 5 = 10 dots.',
    gen(){ const r = KR(2, 5), c = KR(2, 5); return k12MC(`There are ${r} rows with ${c} in each row. How many in all?`, r * c, [r + c, r * c + c, r * c - 1].concat(kNear(r * c, 2, 1)), `Add ${c} again for each row: ${Array(r).fill(c).join(' + ')}.`, `${Array(r).fill(c).join(' + ')} = ${r * c}.`, {pic:kArray(r, c)}); }},
  {id:'m2_story', t:'Word problems within 100', std:'2.OA.1',
    learn:'Read the whole problem. Find what you know and what you need. Some problems take two steps: solve the first part, then use that answer.',
    ex:'A class has 24 pencils and buys 30 more, then gives away 12. 24 + 30 = 54, 54 − 12 = 42 pencils.',
    gen(){ const [a1, b1] = kTwo(), k = KR(1, 3);
      if (k === 1) { const a = KR(20, 60), b = KR(10, 99 - a); return kTy(`${a1} read ${a} pages on Monday and ${b} pages on Tuesday. How many pages in all?`, a + b, 'In all means add.', `${a} + ${b} = ${a + b} pages.`); }
      if (k === 2) { const a = KR(40, 99), b = KR(11, a - 10); return kTy(`A store had ${a} balloons. It sold ${b}. How many balloons are left?`, a - b, 'Sold means they are gone. Subtract.', `${a} − ${b} = ${a - b} balloons.`); }
      const a = KR(20, 50), b = KR(10, 30), c = KR(5, Math.min(30, a + b - 5)); return kTy(`${b1} had ${a} marbles. ${b1} won ${b} more, then gave ${c} to ${a1}. How many marbles does ${b1} have now?`, a + b - c, 'Two steps: first add what was won, then subtract what was given away.', `${a} + ${b} = ${a + b}, then ${a + b} − ${c} = ${a + b - c} marbles.`); }}
];

/* ===== Grade 3 ===== */
K12M['3'] = [
  {id:'m3_mult', t:'Multiplication facts', std:'3.OA.7',
    learn:'Multiplying is adding equal groups. 4 × 3 means 4 groups of 3: 3 + 3 + 3 + 3 = 12. You can switch the order: 4 × 3 = 3 × 4. Tricks: × 2 is a double, × 5 ends in 0 or 5, × 10 adds a zero, × 9: the digits add to 9.',
    ex:'6 × 7 = 42. Think 5 × 7 = 35, plus one more 7 = 42.',
    gen(){ const a = KR(2, 10), b = KR(2, 10); return kTy(`${a} × ${b} = ?`, a * b, `Think of ${a} groups of ${b}. Use a fact you know and add or take away a group.`, `${a} × ${b} = ${a * b}.`); }},
  {id:'m3_div', t:'Division facts', std:'3.OA.7',
    learn:'Division splits a total into equal groups. 20 ÷ 4 asks "4 times what is 20?" Since 4 × 5 = 20, 20 ÷ 4 = 5. Every division fact has a matching multiplication fact.',
    ex:'36 ÷ 6: 6 × 6 = 36, so 36 ÷ 6 = 6.',
    gen(){ const b = KR(2, 10), q = KR(2, 10); return kTy(`${b * q} ÷ ${b} = ?`, q, `Ask: ${b} times what number makes ${b * q}?`, `${b} × ${q} = ${b * q}, so ${b * q} ÷ ${b} = ${q}.`); }},
  {id:'m3_story', t:'Equal groups word problems', std:'3.OA.3',
    learn:'Look for equal groups. If you know the number of groups and how many in each, multiply. If you know the total and need to share it equally, divide.',
    ex:'5 bags with 6 apples each: 5 × 6 = 30 apples. 30 apples shared by 5 friends: 30 ÷ 5 = 6 each.',
    gen(){ const n = kName(), a = KR(3, 9), b = KR(3, 9), k = KR(1, 3);
      if (k === 1) return kTy(`${n} has ${a} boxes of crayons. Each box holds ${b} crayons. How many crayons in all?`, a * b, 'Equal groups: multiply the number of boxes by how many are in each.', `${a} × ${b} = ${a * b} crayons.`);
      if (k === 2) return kTy(`${a * b} students sit at ${a} tables. Each table has the same number of students. How many sit at each table?`, b, 'Share the total equally: divide.', `${a * b} ÷ ${a} = ${b} students at each table.`);
      return kTy(`A garden has ${a} rows of plants with ${b} plants in each row. How many plants are there?`, a * b, 'Rows of the same size make an array. Multiply.', `${a} × ${b} = ${a * b} plants.`); }},
  {id:'m3_twostep', t:'Two-step word problems', std:'3.OA.8',
    learn:'Solve one step at a time. Write what you found after step one, then use it in step two. Check: does the answer make sense?',
    ex:'4 packs of 6 juice boxes, and 5 are drunk: 4 × 6 = 24, 24 − 5 = 19 left.',
    gen(){ const n = kName(), a = KR(3, 8), b = KR(4, 9), c = KR(2, 15), k = KR(1, 2);
      if (k === 1) return kTy(`${n} buys ${a} packs of stickers with ${b} stickers in each pack, then gives away ${c}. How many stickers are left?`, a * b - c, 'Step 1: multiply to find all the stickers. Step 2: subtract the ones given away.', `${a} × ${b} = ${a * b}, then ${a * b} − ${c} = ${a * b - c}.`);
      const t = a * b; return kTy(`A class has ${t} pencils. They put them in ${a} equal cups, then add ${c} more pencils to one cup. How many pencils are in that cup now?`, b + c, 'Step 1: divide to find how many in each cup. Step 2: add the extra pencils.', `${t} ÷ ${a} = ${b}, then ${b} + ${c} = ${b + c}.`); }},
  {id:'m3_round', t:'Round to the nearest 10 or 100', std:'3.NBT.1',
    learn:'Look at the digit to the right of the place you are rounding to. If it is 5 or more, round up. If it is 4 or less, round down. The digits after become zeros.',
    ex:'Round 347 to the nearest 10: the ones digit is 7, so round up to 350. To the nearest 100: the tens digit is 4, so round down to 300.',
    gen(){ const n = KR(101, 999), p = KP([10, 100]), r = Math.round(n / p) * p, lo = Math.floor(n / p) * p, hi = lo + p;
      return k12MC(`Round ${n} to the nearest ${p}.`, r, [r === lo ? hi : lo, Math.round(n / (p === 10 ? 100 : 10)) * (p === 10 ? 100 : 10), n], `Look at the ${p === 10 ? 'ones' : 'tens'} digit. 5 or more rounds up.`, `The ${p === 10 ? 'ones' : 'tens'} digit is ${p === 10 ? n % 10 : Math.floor(n / 10) % 10}, so ${n} rounds ${r > n ? 'up' : 'down'} to ${r}.`); }},
  {id:'m3_tens', t:'Multiply by multiples of 10', std:'3.NBT.3',
    learn:'To multiply by 20, 30, 40 and so on, multiply by the digit, then multiply by 10 (add a zero). 4 × 30 = 4 × 3 tens = 12 tens = 120.',
    ex:'7 × 50: 7 × 5 = 35, so 7 × 50 = 350.',
    gen(){ const a = KR(2, 9), b = 10 * KR(2, 9); return kTy(`${a} × ${b} = ?`, a * b, `Multiply ${a} × ${b / 10}, then add a zero.`, `${a} × ${b / 10} = ${a * b / 10}, so ${a} × ${b} = ${a * b}.`); }},
  {id:'m3_frac', t:'Understand fractions', std:'3.NF.1',
    learn:'A fraction names equal parts of a whole. The bottom number (denominator) tells how many equal parts the whole is cut into. The top number (numerator) tells how many parts you are talking about.',
    ex:'A bar cut into 4 equal parts with 3 shaded shows 3/4.',
    gen(){ const d = KP([2, 3, 4, 6, 8]), k = KR(1, d - 1); return k12MC('What fraction of the bar is shaded?', `${k}/${d}`, [`${d - k}/${d}`, `${d}/${k}`, `${k}/${d + 1}`, `1/${d}`], 'Count all the equal parts for the bottom number. Count the shaded parts for the top number.', `There are ${d} equal parts and ${k} ${k === 1 ? 'is' : 'are'} shaded, so ${k}/${d} is shaded.`, {pic:kBar(d, k)}); }},
  {id:'m3_fcompare', t:'Compare fractions', std:'3.NF.3d',
    learn:'Same bottom number: more parts is bigger, so 5/8 > 3/8. Same top number: bigger pieces win, so 1/3 > 1/6 because cutting into fewer parts makes each part bigger.',
    ex:'2/4 ? 2/6: same top number; fourths are bigger than sixths, so 2/4 > 2/6.',
    gen(){ let a, b, c, d; if (Math.random() < .5) { d = b = KP([3, 4, 6, 8]); a = KR(1, d - 1); c = KR(1, d - 1); } else { a = c = KR(1, 3); b = KP([2, 3, 4, 6, 8].filter(x => x > a)); d = KP([2, 3, 4, 6, 8].filter(x => x > a)); }
      const v = a / b - c / d, r = Math.abs(v) < 1e-9 ? '=' : v > 0 ? '>' : '<';
      return k12MC(`Which sign makes this true?  ${a}/${b}  ?  ${c}/${d}`, r, ['>', '<', '='].filter(x => x !== r), b === d ? 'Same bottom number: compare the top numbers.' : 'Same top number: fewer parts means bigger pieces.', `${a}/${b} ${r} ${c}/${d}. ${b === d ? (r === '=' ? 'They have the same number of parts.' : `${Math.max(a, c)} parts is more than ${Math.min(a, c)} parts.`) : (r === '=' ? 'They are the same.' : `${Math.min(b, d)} equal parts makes bigger pieces than ${Math.max(b, d)}.`)}`, {keep:true}); }},
  {id:'m3_area', t:'Area of rectangles', std:'3.MD.7',
    learn:'Area is how many unit squares cover a shape. For a rectangle, multiply the length by the width. Area is measured in square units.',
    ex:'A rectangle 6 units long and 3 units wide has area 6 × 3 = 18 square units.',
    gen(){ const l = KR(2, 10), w = KR(2, 9); return k12MC(`A rectangle is ${l} units long and ${w} units wide. What is its area?`, `${l * w} square units`, [`${2 * (l + w)} square units`, `${l + w} square units`, `${l * w + l} square units`], 'Area of a rectangle = length × width.', `${l} × ${w} = ${l * w} square units. (Adding all the sides, ${2 * (l + w)}, would be the perimeter.)`); }},
  {id:'m3_perim', t:'Perimeter', std:'3.MD.8',
    learn:'Perimeter is the distance all the way around a shape. Add the lengths of all the sides. For a rectangle, that is length + width + length + width.',
    ex:'A 5 by 3 rectangle: 5 + 3 + 5 + 3 = 16 units.',
    gen(){ if (Math.random() < .6) { const l = KR(2, 12), w = KR(2, 10); return k12MC(`What is the perimeter of a rectangle ${l} cm long and ${w} cm wide?`, `${2 * (l + w)} cm`, [`${l * w} cm`, `${l + w} cm`, `${2 * l + w} cm`], 'Add all four sides.', `${l} + ${w} + ${l} + ${w} = ${2 * (l + w)} cm.`); }
      const s = [KR(3, 12), KR(3, 12), KR(3, 12)]; while (s[0] + s[1] <= s[2] || s[0] + s[2] <= s[1] || s[1] + s[2] <= s[0]) s[2] = KR(3, 12); const p = s[0] + s[1] + s[2];
      return k12MC(`A triangle has sides ${s.join(' m, ')} m. What is its perimeter?`, `${p} m`, [`${p + 2} m`, `${p - 1} m`, `${s[0] * s[1]} m`], 'Add the three sides.', `${s.join(' + ')} = ${p} m.`); }},
  {id:'m3_elapsed', t:'Elapsed time', std:'3.MD.1',
    learn:'Elapsed time is how much time passes. Count on from the start: first to the next hour, then the rest of the minutes.',
    ex:'Start 2:40, 35 minutes later: 20 minutes gets to 3:00, then 15 more is 3:15.',
    gen(){ const h = KR(1, 11), m = 5 * KR(0, 11), add = 5 * KR(3, 18), t = h * 60 + m + add, eh = Math.floor(t / 60), em = t % 60, H = ((eh - 1) % 12) + 1, r = kTime(H, em);
      const wrong = [kTime(H, (em + 10) % 60), kTime(((eh) % 12) + 1, em), kTime(h, (m + add) % 60 === em ? (em + 5) % 60 : em)];
      return k12MC(`A movie starts at ${kTime(h, m)} and lasts ${add} minutes. What time does it end?`, r, wrong, 'Count on to the next hour first, then add the minutes that are left.', `${kTime(h, m)} plus ${add} minutes is ${r}.`); }}
];

/* ===== Grade 4 ===== */
K12M['4'] = [
  {id:'m4_mult', t:'Multiply multi-digit numbers', std:'4.NBT.5',
    learn:'Break numbers into place values and multiply each part (an area model), then add. For 2-digit by 2-digit, multiply by the ones, then by the tens, then add the partial products.',
    ex:'23 × 14 = 23 × 10 + 23 × 4 = 230 + 92 = 322.',
    gen(){ if (Math.random() < .5) { const a = KR(1000, 9999), b = KR(2, 9); return kTy(`${a} × ${b} = ?`, a * b, `Multiply each place value by ${b}, starting with the ones, and regroup.`, `${kN(a)} × ${b} = ${kN(a * b)}.`); }
      const a = KR(11, 99), b = KR(11, 99); return kTy(`${a} × ${b} = ?`, a * b, `Find ${a} × ${b % 10} and ${a} × ${b - b % 10}, then add them.`, `${a} × ${b % 10} = ${a * (b % 10)} and ${a} × ${b - b % 10} = ${a * (b - b % 10)}; ${a * (b % 10)} + ${a * (b - b % 10)} = ${kN(a * b)}.`); }},
  {id:'m4_div', t:'Divide with remainders', std:'4.NBT.6',
    learn:'Divide one place at a time: divide, multiply, subtract, bring down. Whatever is left that is smaller than the divisor is the remainder (R).',
    ex:'87 ÷ 4: 4 × 21 = 84, and 87 − 84 = 3. So 87 ÷ 4 = 21 R 3.',
    gen(){ const b = KR(3, 9), q = KR(12, 999), r = KR(0, b - 1), a = b * q + r; const s = (x, y) => y ? `${x} R ${y}` : String(x);
      return k12MC(`${kN(a)} ÷ ${b} = ?`, s(q, r), [s(q + 1, r), s(q, (r + 1) % b), s(q - 1, r + b > b - 1 ? r : r + b), s(q * 10, r)], 'Divide, multiply, subtract, bring down. The remainder must be smaller than the divisor.', `${b} × ${q} = ${kN(b * q)}, and ${kN(a)} − ${kN(b * q)} = ${r}. So the answer is ${s(q, r)}.`); }},
  {id:'m4_equiv', t:'Equivalent fractions', std:'4.NF.1',
    learn:'Multiply (or divide) the top and the bottom by the same number to get an equal fraction. 2/3 = 4/6 = 6/9, because each is cut into more pieces but the same amount is shaded.',
    ex:'3/4 = ?/12: 4 × 3 = 12, so multiply the top by 3 too. 3/4 = 9/12.',
    gen(){ const d = KR(2, 6), n = KR(1, d - 1), k = KR(2, 5); return k12MC(`Which fraction is equal to ${n}/${d}?`, `${n * k}/${d * k}`, [`${n + k}/${d + k}`, `${n * k}/${d}`, `${n}/${d * k}`, `${n * k + 1}/${d * k}`], 'Multiply the top AND the bottom by the same number.', `${n} × ${k} = ${n * k} and ${d} × ${k} = ${d * k}, so ${n}/${d} = ${n * k}/${d * k}.`); }},
  {id:'m4_fadd', t:'Add and subtract fractions (same denominator)', std:'4.NF.3',
    learn:'When the bottom numbers are the same, add or subtract the top numbers and keep the bottom number. The size of the pieces does not change.',
    ex:'3/8 + 4/8 = 7/8. 5/6 − 2/6 = 3/6.',
    gen(){ const d = KR(3, 12); if (Math.random() < .5) { const a = KR(1, d - 1), b = KR(1, d); return k12MC(`${a}/${d} + ${b}/${d} = ?`, `${a + b}/${d}`, [`${a + b}/${2 * d}`, `${a * b}/${d}`, `${a + b + 1}/${d}`], 'Add the top numbers. Keep the bottom number the same.', `${a} + ${b} = ${a + b} parts of size 1/${d}: ${a + b}/${d}.`); }
      const a = KR(2, d), b = KR(1, a - 1); return k12MC(`${a}/${d} − ${b}/${d} = ?`, `${a - b}/${d}`, [`${a - b}/${2 * d}`, `${a + b}/${d}`, `${a - b + 1}/${d}`], 'Subtract the top numbers. Keep the bottom number the same.', `${a} − ${b} = ${a - b}, so the answer is ${a - b}/${d}.`); }},
  {id:'m4_fwhole', t:'Multiply a fraction by a whole number', std:'4.NF.4',
    learn:'A whole number times a fraction is repeated addition. 3 × 2/5 = 2/5 + 2/5 + 2/5 = 6/5. Multiply the whole number by the top number and keep the bottom number.',
    ex:'4 × 3/8 = 12/8.',
    gen(){ const d = KR(3, 10), n = KR(1, d - 1), w = KR(2, 6); return k12MC(`${w} × ${n}/${d} = ?`, `${w * n}/${d}`, [`${w * n}/${w * d}`, `${n}/${w * d}`, `${w + n}/${d}`], 'Multiply the whole number by the top number only.', `${w} × ${n} = ${w * n}, so ${w} × ${n}/${d} = ${w * n}/${d}.`); }},
  {id:'m4_decfrac', t:'Decimals and fractions', std:'4.NF.6',
    learn:'Tenths and hundredths can be written as fractions or decimals. 7/10 = 0.7 (seven tenths). 45/100 = 0.45 (forty-five hundredths). The first place after the decimal point is tenths, the second is hundredths.',
    ex:'0.06 is 6 hundredths, or 6/100.',
    gen(){ if (Math.random() < .5) { const n = KR(1, 99), r = n < 10 ? '0.0' + n : '0.' + String(n).replace(/0$/, ''); return k12MC(`Write ${n}/100 as a decimal.`, r, [n < 10 ? '0.' + n : String(n / 10), String(n), '0.' + String(n).padStart(3, '0')], 'Hundredths use two places after the decimal point.', `${n}/100 is ${n} hundredths: ${r}.`); }
      const n = KR(1, 9); return k12MC(`Write 0.${n} as a fraction.`, `${n}/10`, [`${n}/100`, `1/${n}`, `${n}/1`], 'One place after the decimal point is tenths.', `0.${n} is ${n} tenths: ${n}/10.`); }},
  {id:'m4_deccomp', t:'Compare decimals', std:'4.NF.7',
    learn:'Line up the decimal points and compare place by place: ones, then tenths, then hundredths. It helps to write 0.5 as 0.50 so both have the same number of places.',
    ex:'0.5 ? 0.45: 0.50 > 0.45, because 5 tenths beats 4 tenths.',
    gen(){ let a = KR(1, 99), b = KR(1, 99); if (Math.random() < .3) b = a; const f = x => x % 10 === 0 ? '0.' + x / 10 : '0.' + String(x).padStart(2, '0'), r = a > b ? '>' : a < b ? '<' : '=';
      return k12MC(`Which sign makes this true?  ${f(a)}  ?  ${f(b)}`, r, ['>', '<', '='].filter(x => x !== r), 'Write both with two decimal places, then compare.', `${(a / 100).toFixed(2)} ${r} ${(b / 100).toFixed(2)}.`, {keep:true}); }},
  {id:'m4_factors', t:'Factors, multiples and primes', std:'4.OA.4',
    learn:'Factors are numbers that multiply to make a number: the factors of 12 are 1, 2, 3, 4, 6 and 12. A prime number has exactly two factors, 1 and itself (like 7). A composite number has more than two. 1 is neither prime nor composite.',
    ex:'Is 21 prime? 3 × 7 = 21, so 21 is composite.',
    gen(){ const n = KR(4, 100), fs = []; for (let i = 1; i <= n; i++) if (n % i === 0) fs.push(i);
      if (Math.random() < .5) { const r = fs.length === 2 ? 'prime' : 'composite'; return k12MC(`Is ${n} prime or composite?`, r, [r === 'prime' ? 'composite' : 'prime'], 'Try dividing by 2, 3, 5 and 7. Does anything besides 1 and the number itself divide evenly?', fs.length === 2 ? `${n} has only two factors, 1 and ${n}, so it is prime.` : `${n} has factors ${fs.join(', ')}, so it is composite.`, {keep:true}); }
      const mid = fs.filter(x => x > 1 && x < n); if (!mid.length) return this.gen(); const f = KP(mid), non = []; for (let i = 2; i < 13; i++) if (n % i) non.push(i);
      return k12MC(`Which number is a factor of ${n}?`, f, KSH(non), `A factor divides ${n} with no remainder.`, `${n} ÷ ${f} = ${n / f}, so ${f} is a factor of ${n}.`); }},
  {id:'m4_roundbig', t:'Round large numbers', std:'4.NBT.3',
    learn:'Find the place you are rounding to. Look one digit to the right: 5 or more rounds up, 4 or less rounds down. Every digit after the rounding place becomes 0.',
    ex:'Round 46,382 to the nearest thousand: the hundreds digit is 3, so round down to 46,000.',
    gen(){ const n = KR(1000, 999999), p = KP([10, 100, 1000, 10000]), r = Math.round(n / p) * p, lo = Math.floor(n / p) * p, nm = {10:'ten', 100:'hundred', 1000:'thousand', 10000:'ten thousand'};
      return k12MC(`Round ${kN(n)} to the nearest ${nm[p]}.`, kN(r), [kN(r === lo ? lo + p : lo), kN(Math.round(n / (p * 10)) * p * 10), kN(Math.floor(n / p) * p + p * 2)], `Look at the digit just to the right of the ${nm[p]}s place.`, `${kN(n)} rounded to the nearest ${nm[p]} is ${kN(r)}.`); }},
  {id:'m4_angles', t:'Add and find angles', std:'4.MD.7',
    learn:'Angles are measured in degrees (°). A right angle (square corner) is 90°. A straight line is 180°. When angles fit together, their measures add up: if two angles make a right angle, they add to 90°.',
    ex:'Two angles make a straight line. One is 130°, so the other is 180° − 130° = 50°.',
    gen(){ const right = Math.random() < .5, tot = right ? 90 : 180, a = right ? 5 * KR(2, 16) : 5 * KR(4, 32); return k12MC(`Two angles together make ${right ? 'a right angle (90°)' : 'a straight line (180°)'}. One angle is ${a}°. What is the other angle?`, `${tot - a}°`, [`${(right ? 180 : 90) - a > 0 ? (right ? 180 : 90) - a : tot - a + 10}°`, `${tot + a}°`, `${tot - a + 5}°`], `The two angles add up to ${tot}°.`, `${tot}° − ${a}° = ${tot - a}°.`); }},
  {id:'m4_side', t:'Find a missing side with area or perimeter', std:'4.MD.3',
    learn:'Area = length × width, so a missing side = area ÷ the side you know. Perimeter = 2 × (length + width), so half the perimeter minus the known side gives the missing side.',
    ex:'Area 48 square feet and length 8 feet: width = 48 ÷ 8 = 6 feet.',
    gen(){ const l = KR(3, 15), w = KR(2, 12); if (Math.random() < .5) return kTy(`A rectangle has an area of ${l * w} square feet. Its length is ${l} feet. What is its width, in feet?`, w, 'Divide the area by the length.', `${l * w} ÷ ${l} = ${w} feet.`);
      return kTy(`A rectangle has a perimeter of ${2 * (l + w)} meters. Its length is ${l} meters. What is its width, in meters?`, w, 'Half the perimeter is length + width.', `Half of ${2 * (l + w)} is ${l + w}; ${l + w} − ${l} = ${w} meters.`); }}
];

/* ===== Grade 5 ===== */
K12M['5'] = [
  {id:'m5_mult', t:'Multiply multi-digit whole numbers', std:'5.NBT.5',
    learn:'Use the standard algorithm: multiply the top number by each digit of the bottom number, shifting one place left for the tens digit, then add the partial products.',
    ex:'324 × 26: 324 × 6 = 1,944 and 324 × 20 = 6,480. 1,944 + 6,480 = 8,424.',
    gen(){ const a = KR(102, 999), b = KR(12, 99); return kTy(`${a} × ${b} = ?`, a * b, `Multiply ${a} by ${b % 10}, then by ${b - b % 10}, then add.`, `${a} × ${b % 10} = ${kN(a * (b % 10))}; ${a} × ${b - b % 10} = ${kN(a * (b - b % 10))}; total ${kN(a * b)}.`); }},
  {id:'m5_div', t:'Divide by two-digit numbers', std:'5.NBT.6',
    learn:'Estimate how many times the divisor fits, using rounding (for 23, think 20). Multiply, subtract, bring down, and repeat. Check by multiplying the quotient by the divisor.',
    ex:'1,512 ÷ 24: 24 × 60 = 1,440, 1,512 − 1,440 = 72, 24 × 3 = 72. Answer 63.',
    gen(){ const b = KR(11, 49), q = KR(12, 99); return kTy(`${kN(b * q)} ÷ ${b} = ?`, q, `Round ${b} to estimate. How many ${b}s fit in ${kN(b * q)}?`, `${b} × ${q} = ${kN(b * q)}, so the answer is ${q}.`); }},
  {id:'m5_decadd', t:'Add and subtract decimals', std:'5.NBT.7',
    learn:'Line up the decimal points. Fill empty places with zeros. Add or subtract like whole numbers, then bring the decimal point straight down.',
    ex:'4.6 + 2.75: 4.60 + 2.75 = 7.35.',
    gen(){ const a = KR(100, 9999), b = KR(10, 999); const add = Math.random() < .5 || a <= b; const r = add ? a + b : a - b;
      return kTy(`${kDec(a, 2)} ${add ? '+' : '−'} ${kDec(b, 2)} = ?`, kDec(r, 2), 'Line up the decimal points and add zeros so both numbers have two decimal places.', `${(a / 100).toFixed(2)} ${add ? '+' : '−'} ${(b / 100).toFixed(2)} = ${(r / 100).toFixed(2)}.`); }},
  {id:'m5_decmul', t:'Multiply decimals', std:'5.NBT.7',
    learn:'Multiply as if there were no decimal points. Then count the decimal places in both factors and put that many places in the answer.',
    ex:'0.6 × 0.4: 6 × 4 = 24; two decimal places in all, so 0.24.',
    gen(){ if (Math.random() < .5) { const a = KR(2, 99), b = KR(2, 9); return k12MC(`${kDec(a, 1)} × ${b} = ?`, kDec(a * b, 1), [kDec(a * b, 2), String(a * b), kDec(a * b + b, 1)], 'Multiply the digits, then put back one decimal place.', `${a} × ${b} = ${a * b}; one decimal place gives ${kDec(a * b, 1)}.`); }
      const a = KR(1, 9), b = KR(1, 9); return k12MC(`0.${a} × 0.${b} = ?`, kDec(a * b, 2), [kDec(a * b, 1), String(a * b), kDec(a * b, 3)], 'Count the decimal places in both numbers.', `${a} × ${b} = ${a * b}; two decimal places in all gives ${kDec(a * b, 2)}.`); }},
  {id:'m5_fadd', t:'Add and subtract fractions (unlike denominators)', std:'5.NF.1',
    learn:'Fractions must have the same denominator before you add or subtract. Find a common denominator (a multiple of both), rewrite each fraction, then add or subtract the tops. Simplify at the end.',
    ex:'1/2 + 1/3 = 3/6 + 2/6 = 5/6.',
    gen(){ const ds = [2, 3, 4, 5, 6, 8, 10, 12]; let b = KP(ds), d = KP(ds); while (d === b) d = KP(ds); const a = KR(1, b - 1), c = KR(1, d - 1), add = Math.random() < .55 || a / b <= c / d;
      const L = klcm(b, d), n = add ? a * (L / b) + c * (L / d) : a * (L / b) - c * (L / d), r = kfr(n, L), op = add ? '+' : '−';
      return k12MC(`${a}/${b} ${op} ${c}/${d} = ?`, r, [kfr(add ? a + c : Math.abs(a - c) || 1, b + d), kfr(add ? a + c : Math.abs(a - c) || 1, L), kfr(n + 1, L), kfr(Math.max(1, n - 1), L)], `Rewrite both fractions with the common denominator ${L}.`, `${a}/${b} = ${a * L / b}/${L} and ${c}/${d} = ${c * L / d}/${L}. ${a * L / b} ${op} ${c * L / d} = ${n}, so ${n}/${L}${kfr(n, L) !== n + '/' + L ? ` = ${r}` : ''}.`); }},
  {id:'m5_fmul', t:'Multiply fractions', std:'5.NF.4',
    learn:'Multiply the tops, multiply the bottoms, then simplify. You do not need a common denominator to multiply.',
    ex:'2/3 × 3/4 = 6/12 = 1/2.',
    gen(){ const b = KR(2, 9), d = KR(2, 9), a = KR(1, b - 1), c = KR(1, d - 1), r = kfr(a * c, b * d);
      return k12MC(`${a}/${b} × ${c}/${d} = ?`, r, [kfr(a + c, b + d), kfr(a * d, b * c), kfr(a * c, b + d), kfr(a * c + 1, b * d)], 'Top times top, bottom times bottom. Then simplify.', `${a} × ${c} = ${a * c} and ${b} × ${d} = ${b * d}: ${a * c}/${b * d}${r !== `${a * c}/${b * d}` ? ` = ${r}` : ''}.`); }},
  {id:'m5_fdiv', t:'Divide with unit fractions', std:'5.NF.7',
    learn:'Dividing by a unit fraction asks how many pieces fit. 3 ÷ 1/4 = 12, because each whole holds 4 fourths. Dividing a unit fraction by a whole number makes smaller pieces: 1/3 ÷ 2 = 1/6.',
    ex:'4 ÷ 1/2 = 8 halves. 1/2 ÷ 4 = 1/8.',
    gen(){ const b = KR(2, 8), w = KR(2, 9); if (Math.random() < .5) return k12MC(`${w} ÷ 1/${b} = ?`, w * b, [kfr(w, b), `1/${w * b}`, w + b], `How many 1/${b} pieces fit in ${w} wholes?`, `Each whole has ${b} pieces of size 1/${b}, so ${w} × ${b} = ${w * b}.`);
      return k12MC(`1/${b} ÷ ${w} = ?`, `1/${b * w}`, [kfr(w, b), String(b * w), `1/${b + w}`], `Split 1/${b} into ${w} equal parts. Each part is smaller.`, `1/${b} ÷ ${w} = 1/(${b} × ${w}) = 1/${b * w}.`); }},
  {id:'m5_volume', t:'Volume of rectangular prisms', std:'5.MD.5',
    learn:'Volume is how many unit cubes fill a solid. For a box (rectangular prism), multiply length × width × height. Volume is measured in cubic units.',
    ex:'A box 4 cm by 3 cm by 5 cm: 4 × 3 × 5 = 60 cubic cm.',
    gen(){ const l = KR(2, 12), w = KR(2, 10), h = KR(2, 10); return k12MC(`A box is ${l} in long, ${w} in wide and ${h} in tall. What is its volume?`, `${l * w * h} cubic inches`, [`${l + w + h} cubic inches`, `${2 * (l * w + l * h + w * h)} cubic inches`, `${l * w} cubic inches`], 'Volume = length × width × height.', `${l} × ${w} × ${h} = ${l * w * h} cubic inches.`); }},
  {id:'m5_order', t:'Order of operations', std:'5.OA.1',
    learn:'Do the work inside parentheses first. Then multiply and divide from left to right. Then add and subtract from left to right.',
    ex:'3 + 4 × 2 = 3 + 8 = 11. But (3 + 4) × 2 = 7 × 2 = 14.',
    gen(){ const a = KR(2, 12), b = KR(2, 9), c = KR(2, 9), k = KR(1, 4);
      if (k === 1) return kTy(`${a} + ${b} × ${c} = ?`, a + b * c, 'Multiply before you add.', `${b} × ${c} = ${b * c}, then ${a} + ${b * c} = ${a + b * c}.`);
      if (k === 2) return kTy(`(${a} + ${b}) × ${c} = ?`, (a + b) * c, 'Parentheses first.', `${a} + ${b} = ${a + b}, then ${a + b} × ${c} = ${(a + b) * c}.`);
      if (k === 3) { const big = b * c + KR(1, 9); return kTy(`${big} − ${b} × ${c} = ?`, big - b * c, 'Multiply before you subtract.', `${b} × ${c} = ${b * c}, then ${big} − ${b * c} = ${big - b * c}.`); }
      return kTy(`${a * b} ÷ ${b} + ${c} = ?`, a + c, 'Divide first, then add.', `${a * b} ÷ ${b} = ${a}, then ${a} + ${c} = ${a + c}.`); }},
  {id:'m5_coord', t:'The coordinate plane', std:'5.G.1',
    learn:'A point is named by an ordered pair (x, y). Start at the origin (0, 0). The first number tells how far to move right along the x-axis. The second tells how far to move up along the y-axis.',
    ex:'(4, 2): move right 4, then up 2.',
    gen(){ const x = KR(1, 9), y = KR(1, 9); if (x === y) return this.gen(); return k12MC(`Start at (0, 0). Move ${kOf(x, 'unit')} right and ${kOf(y, 'unit')} up. Which point are you at?`, `(${x}, ${y})`, [`(${y}, ${x})`, `(${x}, 0)`, `(${x + y}, ${y})`], 'The first number is how far right (x). The second is how far up (y).', `Right ${x} is x = ${x}; up ${y} is y = ${y}. The point is (${x}, ${y}).`); }},
  {id:'m5_pow10', t:'Multiply and divide by powers of 10', std:'5.NBT.2',
    learn:'Multiplying by 10, 100 or 1,000 moves each digit 1, 2 or 3 places to the left (the number gets bigger). Dividing moves digits to the right (smaller). 10' + kSup(2) + ' = 100 and 10' + kSup(3) + ' = 1,000.',
    ex:'3.42 × 100 = 342. 56 ÷ 1,000 = 0.056.',
    gen(){ const p = KP([10, 100, 1000]), z = String(p).length - 1, n = KR(11, 999), dp = KR(0, 2), x = n / Math.pow(10, dp), mul = Math.random() < .5;
      const r = mul ? n * p / Math.pow(10, dp) : n / Math.pow(10, dp + z), fmt = v => { const t = String(+v.toFixed(8)).split('.'); return kN(+t[0]) + (t[1] ? '.' + t[1] : ''); };
      return k12MC(`${fmt(x)} ${mul ? '×' : '÷'} ${kN(p)} = ?`, fmt(r), [fmt(mul ? r / 10 : r * 10), fmt(mul ? r * 10 : r / 10), fmt(mul ? x / p : x * p)], `${mul ? 'Multiplying' : 'Dividing'} by ${kN(p)} moves each digit ${z} place${z > 1 ? 's' : ''} to the ${mul ? 'left' : 'right'}.`, `${fmt(x)} ${mul ? '×' : '÷'} ${kN(p)} = ${fmt(r)}.`); }}
];
