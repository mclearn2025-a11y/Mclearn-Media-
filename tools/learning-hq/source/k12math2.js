/* ===================== K-12 Practice Center: math skills, grades 6 to 12 (k12math2.js) =====================
   Same format as k12math.js. High school courses follow the usual order: Algebra I (grade 9), Geometry (10),
   Algebra II (11), Precalculus and Statistics (12). Many schools use a different order or integrated math;
   families can pick any grade's course. Codes are Common Core high school standards (A-REI.3 and so on). */
const kTerm = (c, v, first) => { if (!c) return ''; const a = Math.abs(c), s = (a === 1 && v ? '' : a) + v; return first ? (c < 0 ? '−' : '') + s : (c < 0 ? ' − ' : ' + ') + s; };
/* "3x + 4", "−x − 2", "5" */
function kLin(m, b, v){ v = v || 'x'; const t = kTerm(m, v, true); if (!t) return kNeg(b); return t + (b ? (b < 0 ? ' − ' : ' + ') + Math.abs(b) : ''); }
/* [a, b, c] -> "ax² + bx + c" */
function kPoly(cs, v){ v = v || 'x'; const deg = cs.length - 1; let out = '';
  cs.forEach((c, i) => { const p = deg - i; if (!c) return; const vv = p === 0 ? '' : p === 1 ? v : v + kSup(p); const a = Math.abs(c), s = (a === 1 && p ? '' : a) + vv; out += out ? (c < 0 ? ' − ' : ' + ') + s : (c < 0 ? '−' : '') + s; });
  return out || '0'; }
const kBin = p => p < 0 ? `(x − ${-p})` : `(x + ${p})`;
const kFs = (n, d) => kfr(n, d).replace(/^-/, '−');                 // signed fraction text
const kPt = (x, y) => `(${kNeg(x)}, ${kNeg(y)})`;
const kCx = (re, im) => { if (!im) return kNeg(re); const i = (Math.abs(im) === 1 ? '' : Math.abs(im)) + 'i'; return re ? `${kNeg(re)} ${im < 0 ? '−' : '+'} ${i}` : (im < 0 ? '−' : '') + i; };
const kPi = (n, d) => { const f = kfr(n, d); if (f === '0') return '0'; if (f.includes('/')) { const [a, b] = f.split('/'); return `${a === '1' ? '' : a === '-1' ? '−' : kNeg(+a)}π/${b}`; } return `${f === '1' ? '' : f === '-1' ? '−' : kNeg(+f)}π`; };
const kNZ = (a, b) => { let v = 0; while (!v) v = KR(a, b); return v; };

/* ===== Grade 6 ===== */
K12M['6'] = [
  {id:'m6_ratio', t:'Equivalent ratios', std:'6.RP.3a',
    learn:'A ratio compares two amounts, like 2 cups of flour to 3 cups of milk (2:3). Multiply or divide both parts by the same number to get an equivalent ratio: 2:3 = 4:6 = 6:9.',
    ex:'3 red beads for every 5 blue beads. With 20 blue beads: 5 × 4 = 20, so 3 × 4 = 12 red beads.',
    gen(){ const a = KR(2, 9), b = KR(2, 9), k = KR(2, 9); if (a === b) return this.gen(); return kTy(`A recipe uses ${a} cups of oats for every ${b} cups of milk. How many cups of oats go with ${b * k} cups of milk?`, a * k, `How many times bigger is ${b * k} than ${b}? Multiply the oats by the same number.`, `${b * k} ÷ ${b} = ${k}, so ${a} × ${k} = ${a * k} cups of oats.`); }},
  {id:'m6_rate', t:'Unit rates', std:'6.RP.2',
    learn:'A unit rate tells how much for ONE of something: price per item, miles per hour. Divide the total by the number of units.',
    ex:'$12 for 4 notebooks: 12 ÷ 4 = $3 per notebook.',
    gen(){ if (Math.random() < .5) { const n = KR(2, 12), c = 5 * KR(5, 100); return k12MC(`${n} notebooks cost ${kMoney(n * c)}. What is the price of one notebook?`, kMoney(c), [kMoney(c + 25), kMoney(Math.round(n * c / (n + 1))), kMoney(n * c - c)], 'Divide the total cost by the number of notebooks.', `${kMoney(n * c)} ÷ ${n} = ${kMoney(c)} each.`); }
      const h = KR(2, 8), r = KR(9, 65); return kTy(`A train goes ${h * r} miles in ${h} hours at a steady speed. How many miles does it go in 1 hour?`, r, 'Divide the miles by the hours.', `${h * r} ÷ ${h} = ${r} miles per hour.`); }},
  {id:'m6_pct', t:'Percent of a number', std:'6.RP.3c',
    learn:'Percent means "out of 100". To find a percent of a number, change the percent to a decimal or fraction and multiply. 10% is one tenth, 25% is one fourth, 50% is one half.',
    ex:'30% of 80: 0.30 × 80 = 24. Or 10% of 80 is 8, so 30% is 3 × 8 = 24.',
    gen(){ const p = KP([5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 80, 90]), n = 20 * KR(1, 20); return kTy(`What is ${p}% of ${n}?`, p * n / 100, `Find 10% (or 1%) first, then build up to ${p}%.`, `${p}% of ${n} = ${p / 100} × ${n} = ${p * n / 100}.`); }},
  {id:'m6_fdiv', t:'Divide fractions', std:'6.NS.1',
    learn:'To divide by a fraction, multiply by its reciprocal (flip it). Keep the first fraction, change ÷ to ×, flip the second. Then simplify.',
    ex:'3/4 ÷ 1/2 = 3/4 × 2/1 = 6/4 = 3/2.',
    gen(){ const b = KR(2, 9), d = KR(2, 9), a = KR(1, 9), c = KR(1, d - 1 || 1), r = kfr(a * d, b * c);
      return k12MC(`${a}/${b} ÷ ${c}/${d} = ?`, r, [kfr(a * c, b * d), kfr(b * c, a * d), kfr(a * d + 1, b * c)], 'Keep, change, flip: multiply by the reciprocal of the second fraction.', `${a}/${b} × ${d}/${c} = ${a * d}/${b * c}${r !== `${a * d}/${b * c}` ? ` = ${r}` : ''}.`); }},
  {id:'m6_gcf', t:'Greatest common factor and least common multiple', std:'6.NS.4',
    learn:'The greatest common factor (GCF) is the biggest number that divides both numbers. The least common multiple (LCM) is the smallest number both divide into. List factors or multiples, or use prime factors.',
    ex:'12 and 18: GCF = 6 (6 divides both). LCM = 36 (the first number in both times tables).',
    gen(){ const g = KR(2, 12), pairs = [[1, 2], [1, 3], [2, 3], [3, 4], [2, 5], [3, 5], [1, 4], [4, 5]], [m, n] = KP(pairs), a = g * m, b = g * n;
      return Math.random() < .5 ? kTy(`What is the greatest common factor of ${a} and ${b}?`, g, 'List the factors of each number. Which is the biggest one they share?', `Both ${a} and ${b} divide by ${g}, and no bigger number divides both. GCF = ${g}.`) : kTy(`What is the least common multiple of ${a} and ${b}?`, g * m * n, 'Count by the bigger number until you reach a multiple of the smaller one.', `The LCM of ${a} and ${b} is ${g * m * n}. (GCF × ${m} × ${n} = ${g} × ${m} × ${n}.)`); }},
  {id:'m6_int', t:'Integers and absolute value', std:'6.NS.7',
    learn:'Negative numbers are less than zero. On a number line, numbers to the right are greater, so −2 > −7. Absolute value is the distance from zero, so it is never negative: |−9| = 9. The opposite of 5 is −5.',
    ex:'Which is colder, −4°F or −10°F? −10 is farther left, so −10°F is colder.',
    gen(){ const k = KR(1, 3);
      if (k === 1) { const n = KR(-25, 25); return k12MC(`What is |${kNeg(n)}|?`, Math.abs(n), [kNeg(-Math.abs(n)), Math.abs(n) + 1, 0], 'Absolute value is the distance from 0. Distance is never negative.', `${kNeg(n)} is ${Math.abs(n)} unit${Math.abs(n) === 1 ? '' : 's'} from 0, so |${kNeg(n)}| = ${Math.abs(n)}.`); }
      if (k === 2) { let a = KR(-20, -1), b = KR(-20, 5); while (b === a) b = KR(-20, 5); const r = Math.max(a, b); return k12MC(`Which number is greater: ${kNeg(a)} or ${kNeg(b)}?`, kNeg(r), [kNeg(Math.min(a, b))], 'On a number line, the number farther to the right is greater.', `${kNeg(r)} is to the right of ${kNeg(Math.min(a, b))}, so it is greater.`); }
      const n = kNZ(-30, 30); return k12MC(`What is the opposite of ${kNeg(n)}?`, kNeg(-n), [kNeg(n), 0, kNeg(Math.abs(n) + 1)], 'The opposite is the same distance from 0 on the other side.', `The opposite of ${kNeg(n)} is ${kNeg(-n)}.`); }},
  {id:'m6_eval', t:'Evaluate expressions', std:'6.EE.2c',
    learn:'To evaluate, replace the letter (variable) with its value, then follow the order of operations. 3x means 3 times x.',
    ex:'4x + 7 when x = 5: 4 × 5 + 7 = 20 + 7 = 27.',
    gen(){ const x = KR(2, 9), a = KR(2, 9), b = KR(1, 20), k = KR(1, 3);
      if (k === 1) return kTy(`Evaluate ${a}x + ${b} when x = ${x}.`, a * x + b, 'Replace x, multiply, then add.', `${a} × ${x} + ${b} = ${a * x} + ${b} = ${a * x + b}.`);
      if (k === 2) return kTy(`Evaluate x${kSup(2)} − ${b} when x = ${x}.`, x * x - b, `x${kSup(2)} means x × x.`, `${x} × ${x} − ${b} = ${x * x} − ${b} = ${x * x - b}.`);
      return kTy(`Evaluate ${a}(x + ${b}) when x = ${x}.`, a * (x + b), 'Work inside the parentheses first.', `${a}(${x} + ${b}) = ${a} × ${x + b} = ${a * (x + b)}.`); }},
  {id:'m6_eq1', t:'One-step equations', std:'6.EE.7',
    learn:'An equation is balanced like a scale. Do the opposite operation to both sides to get the variable alone. Undo + with −, − with +, × with ÷, and ÷ with ×.',
    ex:'x + 9 = 23: subtract 9 from both sides, x = 14. 6x = 42: divide both sides by 6, x = 7.',
    gen(){ const x = KR(2, 30), a = KR(2, 12), k = KR(1, 4);
      if (k === 1) return kTy(`Solve: x + ${a} = ${x + a}`, x, `Subtract ${a} from both sides.`, `x = ${x + a} − ${a} = ${x}.`);
      if (k === 2) return kTy(`Solve: x − ${a} = ${x}`, x + a, `Add ${a} to both sides.`, `x = ${x} + ${a} = ${x + a}.`);
      if (k === 3) return kTy(`Solve: ${a}x = ${a * x}`, x, `Divide both sides by ${a}.`, `x = ${a * x} ÷ ${a} = ${x}.`);
      return kTy(`Solve: x ÷ ${a} = ${x}`, a * x, `Multiply both sides by ${a}.`, `x = ${x} × ${a} = ${a * x}.`); }},
  {id:'m6_tri', t:'Area of triangles and parallelograms', std:'6.G.1',
    learn:'A parallelogram\'s area is base × height. A triangle is half of a parallelogram, so its area is ½ × base × height. The height is always measured straight up from the base, at a right angle.',
    ex:'A triangle with base 10 cm and height 6 cm: ½ × 10 × 6 = 30 square cm.',
    gen(){ let b = KR(2, 20), h = KR(2, 15); if ((b * h) % 2) b++; if (Math.random() < .7) return k12MC(`A triangle has a base of ${b} m and a height of ${h} m. What is its area?`, `${b * h / 2} square m`, [`${b * h} square m`, `${b + h} square m`, `${(b * h / 2) + b} square m`], 'Area of a triangle = ½ × base × height.', `½ × ${b} × ${h} = ${b * h / 2} square meters.`);
      return k12MC(`A parallelogram has a base of ${b} ft and a height of ${h} ft. What is its area?`, `${b * h} square ft`, [`${b * h / 2} square ft`, `${2 * (b + h)} square ft`, `${b + h} square ft`], 'Area of a parallelogram = base × height.', `${b} × ${h} = ${b * h} square feet.`); }},
  {id:'m6_mean', t:'Mean and median', std:'6.SP.5c',
    learn:'The mean (average) is the total divided by how many numbers there are. The median is the middle number when the numbers are put in order. With an even count, the median is the mean of the two middle numbers.',
    ex:'3, 7, 8, 10, 12: the median is 8. The mean is 40 ÷ 5 = 8.',
    gen(){ const a = Array.from({length:4}, () => KR(1, 20)); let s = a.reduce((x, y) => x + y, 0), f = KR(1, 20); while ((s + f) % 5) f++; a.push(f); const L = KSH(a), mean = (s + f) / 5, med = a.slice().sort((x, y) => x - y)[2];
      return Math.random() < .5 ? kTy(`Find the mean of ${L.join(', ')}.`, mean, 'Add all five numbers, then divide by 5.', `${L.join(' + ')} = ${s + f}, and ${s + f} ÷ 5 = ${mean}.`) : kTy(`Find the median of ${L.join(', ')}.`, med, 'Put the numbers in order, then find the middle one.', `In order: ${a.slice().sort((x, y) => x - y).join(', ')}. The middle number is ${med}.`); }},
  {id:'m6_exp', t:'Exponents', std:'6.EE.1',
    learn:'An exponent tells how many times to multiply the base by itself. 2' + kSup(4) + ' = 2 × 2 × 2 × 2 = 16. It does NOT mean 2 × 4.',
    ex:'5' + kSup(3) + ' = 5 × 5 × 5 = 125.',
    gen(){ const b = KR(2, 10), e = b <= 3 ? KR(2, 5) : b <= 6 ? KR(2, 4) : KR(2, 3); return kTy(`${b}${kSup(e)} = ?`, Math.pow(b, e), `Multiply ${b} by itself ${e} times.`, `${Array(e).fill(b).join(' × ')} = ${kN(Math.pow(b, e))}.`); }}
];

/* ===== Grade 7 ===== */
K12M['7'] = [
  {id:'m7_addint', t:'Add and subtract integers', std:'7.NS.1',
    learn:'Same signs: add and keep the sign. Different signs: subtract the absolute values and keep the sign of the number farther from zero. Subtracting a number is the same as adding its opposite: 5 − (−3) = 5 + 3.',
    ex:'−8 + 5 = −3. −4 − 6 = −10. 7 − (−2) = 9.',
    gen(){ const a = kNZ(-20, 20), b = kNZ(-20, 20), add = Math.random() < .5, r = add ? a + b : a - b; return kTy(`${kNeg(a)} ${add ? '+' : '−'} ${kPar(b)} = ?`, r, add ? 'Same signs: add. Different signs: subtract and keep the sign of the bigger absolute value.' : 'Change subtraction to adding the opposite.', `${kNeg(a)} ${add ? '+' : '−'} ${kPar(b)} = ${kNeg(r)}.`); }},
  {id:'m7_mulint', t:'Multiply and divide integers', std:'7.NS.2',
    learn:'Multiply or divide the numbers as usual. Then the sign: same signs give a positive answer, different signs give a negative answer.',
    ex:'−6 × 4 = −24. −36 ÷ −9 = 4.',
    gen(){ const a = kNZ(-12, 12), b = kNZ(-12, 12); return Math.random() < .5 ? kTy(`${kNeg(a)} × ${kPar(b)} = ?`, a * b, 'Same signs: positive. Different signs: negative.', `${Math.abs(a)} × ${Math.abs(b)} = ${Math.abs(a * b)}, and the signs are ${(a < 0) === (b < 0) ? 'the same, so it is positive' : 'different, so it is negative'}: ${kNeg(a * b)}.`) : kTy(`${kNeg(a * b)} ÷ ${kPar(b)} = ?`, a, 'Same signs: positive. Different signs: negative.', `${Math.abs(a * b)} ÷ ${Math.abs(b)} = ${Math.abs(a)}, and the signs make it ${kNeg(a)}.`); }},
  {id:'m7_prop', t:'Proportional relationships', std:'7.RP.2',
    learn:'Two amounts are proportional when y is always the same multiple of x: y = kx. The number k is the constant of proportionality (the unit rate). Find it by dividing y by x.',
    ex:'4 tickets cost $28, 6 tickets cost $42: 28 ÷ 4 = 7 and 42 ÷ 6 = 7, so y = 7x.',
    gen(){ const k = KR(2, 12), xs = KSH([1, 2, 3, 4, 5, 6, 8, 10]).slice(0, 3).sort((a, b) => a - b), tbl = xs.map(x => `(${x}, ${x * k})`).join(', ');
      return Math.random() < .5 ? kTy(`These pairs (x, y) are proportional: ${tbl}. What is the constant of proportionality?`, k, 'Divide each y by its x.', `${xs[0] * k} ÷ ${xs[0]} = ${k}. The constant is ${k}.`) : k12MC(`These pairs (x, y) are proportional: ${tbl}. Which equation fits?`, `y = ${k}x`, [`y = x + ${k}`, `y = ${xs[0] * k}x`, `x = ${k}y`], 'Find y ÷ x. That number goes in y = kx.', `y ÷ x = ${k} every time, so y = ${k}x.`); }},
  {id:'m7_pct', t:'Percent problems: tax, tips and discounts', std:'7.RP.3',
    learn:'A discount takes a percent OFF: sale price = price × (1 − rate). Tax and tips ADD a percent: total = price × (1 + rate). Percent change = change ÷ original × 100.',
    ex:'A $40 shirt is 25% off: 40 × 0.75 = $30. A $20 meal with an 18% tip: 20 × 1.18 = $23.60.',
    gen(){ const k = KR(1, 4), p = 4 * KR(5, 50);
      if (k === 1) { const r = KP([10, 15, 20, 25, 30, 40, 50]), c = p * (100 - r); return k12MC(`A jacket costs $${p}. It is on sale for ${r}% off. What is the sale price?`, kMoney(c), [kMoney(p * r), kMoney(p * (100 + r)), kMoney(p * 100 - r * 100)], `Find ${r}% of $${p}, then subtract it.`, `${r}% of $${p} is ${kMoney(p * r)}. $${p} − ${kMoney(p * r)} = ${kMoney(c)}.`); }
      if (k === 2) { const r = KP([5, 6, 7, 8]), c = p * (100 + r); return k12MC(`A game costs $${p}. Sales tax is ${r}%. What is the total cost?`, kMoney(c), [kMoney(p * r), kMoney(p * (100 - r)), kMoney(p * 100 + r * 100)], `Find ${r}% of $${p}, then add it.`, `${r}% of $${p} is ${kMoney(p * r)}. $${p} + ${kMoney(p * r)} = ${kMoney(c)}.`); }
      if (k === 3) { const r = KP([15, 18, 20, 25]), c = p * (100 + r); return k12MC(`A dinner bill is $${p}. You leave a ${r}% tip. What is the total with the tip?`, kMoney(c), [kMoney(p * r), kMoney(p * (100 - r)), kMoney(p * 100 + r * 100)], `Find ${r}% of $${p}, then add it.`, `${r}% of $${p} is ${kMoney(p * r)}. Total: ${kMoney(c)}.`); }
      const a = 20 * KR(1, 10), r = KP([10, 20, 25, 50]), up = Math.random() < .5, b = up ? a * (100 + r) / 100 : a * (100 - r) / 100;
      return k12MC(`A price changed from $${a} to $${b}. What is the percent change?`, `${r}% ${up ? 'increase' : 'decrease'}`, [`${r}% ${up ? 'decrease' : 'increase'}`, `${Math.abs(b - a)}% ${up ? 'increase' : 'decrease'}`, `${Math.round(Math.abs(b - a) / b * 100) === r ? r + 5 : Math.round(Math.abs(b - a) / b * 100)}% ${up ? 'increase' : 'decrease'}`], 'Percent change = change ÷ ORIGINAL amount × 100.', `The change is $${Math.abs(b - a)}. $${Math.abs(b - a)} ÷ $${a} = ${r / 100}, a ${r}% ${up ? 'increase' : 'decrease'}.`); }},
  {id:'m7_eq2', t:'Two-step equations', std:'7.EE.4a',
    learn:'Undo the operations in reverse order. First undo adding or subtracting, then undo multiplying or dividing. Do the same thing to both sides.',
    ex:'3x + 5 = 20: subtract 5 → 3x = 15, divide by 3 → x = 5.',
    gen(){ const x = kNZ(-10, 10), a = KP([2, 3, 4, 5, 6, 7, 8, 9, -2, -3, -4, -5]), b = kNZ(-20, 20), c = a * x + b; return kTy(`Solve: ${kLin(a, b)} = ${kNeg(c)}`, x, `First ${b > 0 ? 'subtract' : 'add'} ${Math.abs(b)} on both sides, then divide by ${kNeg(a)}.`, `${kTerm(a, 'x', true)} = ${kNeg(c - b)}, so x = ${kNeg(c - b)} ÷ ${kPar(a)} = ${kNeg(x)}.`); }},
  {id:'m7_ineq', t:'Solve inequalities', std:'7.EE.4b',
    learn:'Solve an inequality like an equation, with one rule: when you multiply or divide both sides by a negative number, flip the inequality sign.',
    ex:'−2x + 3 > 11: subtract 3 → −2x > 8, divide by −2 and flip → x < −4.',
    gen(){ const v = KR(-8, 8), a = KP([2, 3, 4, 5, -2, -3, -4]), b = kNZ(-10, 10), c = a * v + b, s = KP(['<', '>', '≤', '≥']), flip = {'<':'>', '>':'<', '≤':'≥', '≥':'≤'}, r = a > 0 ? s : flip[s];
      return k12MC(`Solve: ${kLin(a, b)} ${s} ${kNeg(c)}`, `x ${r} ${kNeg(v)}`, [`x ${flip[r]} ${kNeg(v)}`, `x ${r} ${kNeg(-v)}`, `x ${flip[r]} ${kNeg(-v)}`], a < 0 ? 'You will divide by a negative number. Remember to flip the sign.' : 'Undo the adding, then divide by the positive number.', `${kTerm(a, 'x', true)} ${s} ${kNeg(c - b)}. Divide by ${kNeg(a)}${a < 0 ? ' and flip the sign' : ''}: x ${r} ${kNeg(v)}.`); }},
  {id:'m7_circle', t:'Circumference and area of circles', std:'7.G.4',
    learn:'The radius r goes from the center to the edge; the diameter is twice the radius. Circumference (distance around) = 2πr. Area = πr' + kSup(2) + '. Use 3.14 for π.',
    ex:'r = 5 cm: circumference = 2 × 3.14 × 5 = 31.4 cm; area = 3.14 × 25 = 78.5 square cm.',
    gen(){ const r = KR(1, 12), useD = Math.random() < .3, C = +(6.28 * r).toFixed(2), A = +(3.14 * r * r).toFixed(2), lbl = useD ? `diameter of ${2 * r} cm` : `radius of ${r} cm`;
      return Math.random() < .5 ? k12MC(`A circle has a ${lbl}. What is its circumference? Use 3.14 for π.`, `${C} cm`, [`${A} cm`, `${+(3.14 * r).toFixed(2)} cm`, `${+(6.28 * 2 * r).toFixed(2)} cm`], `Circumference = 2 × π × r${useD ? ' (or π × diameter)' : ''}.`, `2 × 3.14 × ${r} = ${C} cm.`) : k12MC(`A circle has a ${lbl}. What is its area? Use 3.14 for π.`, `${A} square cm`, [`${C} square cm`, `${+(3.14 * 4 * r * r).toFixed(2)} square cm`, `${+(3.14 * 2 * r).toFixed(2)} square cm`], `Area = π × r × r${useD ? '. Halve the diameter first to get r' : ''}.`, `3.14 × ${r} × ${r} = ${A} square cm.`); }},
  {id:'m7_angles', t:'Complementary, supplementary and vertical angles', std:'7.G.5',
    learn:'Complementary angles add to 90°. Supplementary angles add to 180°. Vertical angles (across from each other where two lines cross) are equal.',
    ex:'An angle of 35°: its complement is 55° and its supplement is 145°.',
    gen(){ const a = KR(5, 85), k = KR(1, 3);
      if (k === 1) return k12MC(`What is the complement of a ${a}° angle?`, `${90 - a}°`, [`${180 - a}°`, `${a}°`, `${90 + a}°`], 'Complementary angles add to 90°.', `90° − ${a}° = ${90 - a}°.`);
      if (k === 2) { const b = KR(5, 175); return k12MC(`What is the supplement of a ${b}° angle?`, `${180 - b}°`, [`${Math.abs(90 - b)}°`, `${b}°`, `${180 + b}°`], 'Supplementary angles add to 180°.', `180° − ${b}° = ${180 - b}°.`); }
      const b = KR(20, 160); return k12MC(`Two lines cross. One angle is ${b}°. What is the angle vertical to it (directly across)?`, `${b}°`, [`${180 - b}°`, `${Math.abs(90 - b)}°`, `${360 - b}°`], 'Vertical angles are equal.', `Vertical angles are equal, so it is also ${b}°. (The angles next to it are ${180 - b}°.)`); }},
  {id:'m7_prob', t:'Probability', std:'7.SP.7',
    learn:'Probability = number of ways the event can happen ÷ total number of equally likely outcomes. It is between 0 (impossible) and 1 (certain).',
    ex:'A bag has 3 red and 5 blue marbles. P(red) = 3/8.',
    gen(){ if (Math.random() < .6) { const r = KR(1, 9), b = KR(1, 9), g = KR(1, 9), t = r + b + g, c = KP([['red', r], ['blue', b], ['green', g]]);
        return k12MC(`A bag has ${r} red, ${b} blue and ${g} green marbles. You pick one without looking. What is the probability it is ${c[0]}?`, kfr(c[1], t), [kfr(c[1], t - c[1]), kfr(t - c[1], t), kfr(c[1], t + 1)], 'Probability = number of that color ÷ total number of marbles.', `${c[1]} of the ${t} marbles ${c[1] === 1 ? 'is' : 'are'} ${c[0]}: ${c[1]}/${t}${kfr(c[1], t) !== `${c[1]}/${t}` ? ` = ${kfr(c[1], t)}` : ''}.`); }
      const ev = KP([['an even number', 3], ['a number greater than 4', 2], ['a 6', 1], ['a number less than 3', 2], ['an odd number', 3], ['a number greater than 1', 5]]);
      return k12MC(`You roll a fair number cube (1 to 6). What is the probability of rolling ${ev[0]}?`, kfr(ev[1], 6), [kfr(ev[1], 6 - ev[1] || 1), kfr(6 - ev[1], 6), `${ev[1]}/10`], 'There are 6 equally likely outcomes. Count the ones that fit.', `${ev[1]} of the 6 outcomes fit: ${ev[1]}/6${kfr(ev[1], 6) !== `${ev[1]}/6` ? ` = ${kfr(ev[1], 6)}` : ''}.`); }},
  {id:'m7_like', t:'Combine like terms', std:'7.EE.1',
    learn:'Like terms have the same variable part. Add or subtract their coefficients (the numbers in front). Numbers without a variable combine with each other.',
    ex:'5x + 3 − 2x + 4 = 3x + 7.',
    gen(){ const a = kNZ(-9, 9), b = kNZ(-12, 12), c = kNZ(-9, 9), d = kNZ(-12, 12); if (a + c === 0) return this.gen(); const ex = `${kLin(a, b)}${kTerm(c, 'x')}${d < 0 ? ' − ' + -d : ' + ' + d}`;
      return k12MC(`Simplify: ${ex}`, kLin(a + c, b + d), [kLin(a + c + b + d, 0), kLin(a - c, b + d), kLin(a + c, b - d)], 'Add the x terms together. Add the plain numbers together.', `x terms: ${kNeg(a)} + ${kPar(c)} = ${kNeg(a + c)}. Numbers: ${kNeg(b)} + ${kPar(d)} = ${kNeg(b + d)}. Answer: ${kLin(a + c, b + d)}.`); }}
];

/* ===== Grade 8 ===== */
K12M['8'] = [
  {id:'m8_exprules', t:'Exponent rules', std:'8.EE.1',
    learn:'Multiplying with the same base: add the exponents (x' + kSup(2) + ' · x' + kSup(3) + ' = x' + kSup(5) + '). Dividing: subtract them. Power of a power: multiply them. Anything (except 0) to the power 0 is 1. A negative exponent means one over: 2' + kSup('−3') + ' = 1/2' + kSup(3) + ' = 1/8.',
    ex:'(x' + kSup(4) + ')' + kSup(2) + ' = x' + kSup(8) + '. x' + kSup(7) + ' ÷ x' + kSup(2) + ' = x' + kSup(5) + '.',
    gen(){ const m = KR(2, 9), n = KR(2, 6), k = KR(1, 5), X = e => 'x' + kSup(e);
      if (k === 1) return k12MC(`Simplify: ${X(m)} · ${X(n)}`, X(m + n), [X(m * n), '2' + X(m + n), X(Math.abs(m - n) || 1)], 'Same base, multiplying: add the exponents.', `${m} + ${n} = ${m + n}, so ${X(m + n)}.`);
      if (k === 2) return k12MC(`Simplify: (${X(m)})${kSup(n)}`, X(m * n), [X(m + n), X(Math.pow(m, n) > 99 ? m * n + 1 : Math.pow(m, n)), n + X(m)], 'Power of a power: multiply the exponents.', `${m} × ${n} = ${m * n}, so ${X(m * n)}.`);
      if (k === 3) { const a = m + n; return k12MC(`Simplify: ${X(a)} ÷ ${X(n)}`, X(m), [X(a + n), X(a * n), X(a / n % 1 ? a - n + 1 : a / n)], 'Same base, dividing: subtract the exponents.', `${a} − ${n} = ${m}, so ${X(m)}.`); }
      if (k === 4) { const b = KR(2, 15); return k12MC(`What is ${b}${kSup(0)}?`, 1, [0, b, kNeg(-b)], 'Any nonzero number to the power 0 is 1.', `${b}${kSup(0)} = 1.`); }
      const b = KR(2, 5), e = KR(1, 3); return k12MC(`What is ${b}${kSup('−' + e)}?`, `1/${Math.pow(b, e)}`, [kNeg(-Math.pow(b, e)), kNeg(-b * e), `1/${b * e === Math.pow(b, e) ? b * e + 1 : b * e}`], 'A negative exponent means 1 over the positive power.', `${b}${kSup('−' + e)} = 1/${b}${kSup(e)} = 1/${Math.pow(b, e)}.`); }},
  {id:'m8_sci', t:'Scientific notation', std:'8.EE.4',
    learn:'Scientific notation writes a number as (a number from 1 to just under 10) × (a power of 10). Big numbers have a positive exponent: 45,000 = 4.5 × 10' + kSup(4) + '. Small numbers have a negative exponent: 0.0032 = 3.2 × 10' + kSup('−3') + '.',
    ex:'6,700,000 = 6.7 × 10' + kSup(6) + ' (move the decimal point 6 places).',
    gen(){ const d1 = KR(1, 9), d2 = KR(0, 9), m = d2 ? `${d1}.${d2}` : String(d1), e = KP([-6, -5, -4, -3, -2, 2, 3, 4, 5, 6, 7, 8]), dg = d2 ? `${d1}${d2}` : `${d1}`;
      const std = e > 0 ? kN(+(dg + '0'.repeat(e - (dg.length - 1)))) : '0.' + '0'.repeat(-e - 1) + dg, T = x => `${m} × 10${kSup(kNeg(x))}`;
      return k12MC(`Write ${std} in scientific notation.`, T(e), [T(-e), T(e > 0 ? e - 1 : e + 1), T(e > 0 ? e + 1 : e - 1)], e > 0 ? 'Count how many places the decimal point moves LEFT to sit after the first digit. That count is a positive exponent.' : 'Count how many places the decimal point moves RIGHT to sit after the first nonzero digit. That count is a negative exponent.', `${std} = ${T(e)}.`); }},
  {id:'m8_roots', t:'Square roots and cube roots', std:'8.EE.2',
    learn:'The square root of n is the number that times itself makes n: √49 = 7. The cube root of n is the number used three times: ∛64 = 4. A number that is not a perfect square has a root between two whole numbers: √30 is between 5 and 6, because 25 < 30 < 36.',
    ex:'√144 = 12. ∛27 = 3. √50 is between 7 and 8.',
    gen(){ const k = KR(1, 3);
      if (k === 1) { const n = KR(2, 15); return kTy(`√${n * n} = ?`, n, 'What number times itself makes this?', `${n} × ${n} = ${n * n}, so √${n * n} = ${n}.`); }
      if (k === 2) { const n = KR(2, 10); return kTy(`∛${n * n * n} = ?`, n, 'What number times itself three times makes this?', `${n} × ${n} × ${n} = ${n * n * n}, so ∛${n * n * n} = ${n}.`); }
      const a = KR(2, 11); const v = KR(a * a + 1, (a + 1) * (a + 1) - 1); return k12MC(`√${v} is between which two whole numbers?`, `${a} and ${a + 1}`, [`${a - 1} and ${a}`, `${a + 1} and ${a + 2}`, `${Math.floor(v / 2)} and ${Math.floor(v / 2) + 1}`], 'Find the perfect squares just below and just above the number.', `${a}${kSup(2)} = ${a * a} and ${a + 1}${kSup(2)} = ${(a + 1) * (a + 1)}. ${v} is between them, so √${v} is between ${a} and ${a + 1}.`); }},
  {id:'m8_eq', t:'Equations with variables on both sides', std:'8.EE.7',
    learn:'Move all the variable terms to one side and all the numbers to the other, by adding or subtracting on both sides. Then divide.',
    ex:'5x + 2 = 3x + 10: subtract 3x → 2x + 2 = 10, subtract 2 → 2x = 8, x = 4.',
    gen(){ const x = KR(-10, 10), a = KR(2, 9); let c = KR(1, 9); while (c === a) c = KR(1, 9); const b = KR(-15, 15), d = a * x + b - c * x;
      return kTy(`Solve: ${kLin(a, b)} = ${kLin(c, d)}`, x, `Subtract ${c === 1 ? 'x' : c + 'x'} from both sides first.`, `${kLin(a - c, b)} = ${kNeg(d)}, so ${kTerm(a - c, 'x', true)} = ${kNeg(d - b)} and x = ${kNeg(x)}.`); }},
  {id:'m8_slope', t:'Slope of a line', std:'8.F.4',
    learn:'Slope is rise over run: how much y changes for each step in x. From two points, slope = (y₂ − y₁) ÷ (x₂ − x₁). A line going up to the right has positive slope; going down, negative.',
    ex:'(1, 2) and (3, 8): (8 − 2) ÷ (3 − 1) = 6 ÷ 2 = 3.',
    gen(){ const x1 = KR(-6, 6), y1 = KR(-6, 6); let dx = kNZ(-6, 6); const dy = kNZ(-8, 8), x2 = x1 + dx, y2 = y1 + dy; const r = kFs(dy, dx);
      return k12MC(`What is the slope of the line through ${kPt(x1, y1)} and ${kPt(x2, y2)}?`, r, [kFs(dx, dy), kFs(-dy, dx), kFs(dy + dx, dx)], 'Slope = change in y ÷ change in x. Keep the points in the same order.', `(${kNeg(y2)} − ${kPar(y1)}) ÷ (${kNeg(x2)} − ${kPar(x1)}) = ${kNeg(dy)} ÷ ${kPar(dx)} = ${r}.`); }},
  {id:'m8_pyth', t:'The Pythagorean theorem', std:'8.G.7',
    learn:'In a right triangle, a' + kSup(2) + ' + b' + kSup(2) + ' = c' + kSup(2) + ', where c is the hypotenuse (the longest side, across from the right angle). To find a leg, subtract: a' + kSup(2) + ' = c' + kSup(2) + ' − b' + kSup(2) + '.',
    ex:'Legs 6 and 8: 36 + 64 = 100, so the hypotenuse is √100 = 10.',
    gen(){ const t = KP([[3, 4, 5], [5, 12, 13], [8, 15, 17], [7, 24, 25]]), k = KR(1, Math.floor(60 / t[2])), [a, b, c] = t.map(v => v * k);
      return Math.random() < .5 ? kTy(`A right triangle has legs ${a} and ${b}. How long is the hypotenuse?`, c, 'a² + b² = c². Add the squares of the legs, then take the square root.', `${a}${kSup(2)} + ${b}${kSup(2)} = ${a * a} + ${b * b} = ${c * c}, and √${c * c} = ${c}.`) : kTy(`A right triangle has a hypotenuse of ${c} and one leg of ${a}. How long is the other leg?`, b, 'Subtract: b² = c² − a².', `${c}${kSup(2)} − ${a}${kSup(2)} = ${c * c} − ${a * a} = ${b * b}, and √${b * b} = ${b}.`); }},
  {id:'m8_sys', t:'Systems of equations', std:'8.EE.8',
    learn:'A system is two equations that share the same unknowns. The solution is the point (x, y) that makes BOTH true; on a graph, it is where the lines cross. Add or subtract the equations to remove one variable, or substitute.',
    ex:'x + y = 10 and x − y = 4: add them → 2x = 14, x = 7, then y = 3. Solution (7, 3).',
    gen(){ const x = KR(-6, 6), y = KR(-6, 6); if (x === y) return this.gen(); const s = x + y, d = x - y;
      return k12MC(`Solve the system:  x + y = ${kNeg(s)}  and  x − y = ${kNeg(d)}`, kPt(x, y), [kPt(y, x), kPt(-x, -y), kPt(x, -y)], 'Add the two equations: the y terms cancel.', `Adding: 2x = ${kNeg(s + d)}, so x = ${kNeg(x)}. Then y = ${kNeg(s)} − ${kPar(x)} = ${kNeg(y)}. Check: ${kNeg(x)} − ${kPar(y)} = ${kNeg(d)}.`); }},
  {id:'m8_func', t:'Functions', std:'8.F.1',
    learn:'A function gives exactly one output for each input. In a list of (x, y) pairs, if the same x appears with two different y values, it is NOT a function. To evaluate f(x) = 2x + 1 at x = 3, replace x: f(3) = 7.',
    ex:'{(1, 4), (2, 5), (1, 6)} is not a function: x = 1 has two outputs.',
    gen(){ if (Math.random() < .5) { const a = kNZ(-6, 6), b = KR(-10, 10), v = KR(-5, 5); return kTy(`If f(x) = ${kLin(a, b)}, what is f(${kNeg(v)})?`, a * v + b, 'Replace x with the number, then compute.', `f(${kNeg(v)}) = ${kNeg(a)} × ${kPar(v)} ${b < 0 ? '−' : '+'} ${Math.abs(b)} = ${kNeg(a * v + b)}.`); }
      const xs = KSH([1, 2, 3, 4, 5, 6]).slice(0, 4), P = xs.map(x => `(${x}, ${KR(0, 9)})`), bad = P.slice(0, 3).concat([`(${xs[0]}, ${(+P[0].split(', ')[1].slice(0, -1) + KR(1, 5)) % 10 || 1})`]);
      const ok = `{${P.join(', ')}}`, nf = `{${KSH(bad).join(', ')}}`;
      return k12MC('Which set of ordered pairs is NOT a function?', nf, [ok, `{${xs.map(x => `(${x}, ${x + 1})`).join(', ')}}`, `{${xs.map(x => `(${x}, 0)`).join(', ')}}`], 'Look for an x value that appears twice with different y values.', `In ${nf}, x = ${xs[0]} has two different outputs, so it is not a function.`); }},
  {id:'m8_vol', t:'Volume of cylinders, cones and spheres', std:'8.G.9',
    learn:'Cylinder: V = πr' + kSup(2) + 'h. Cone: V = ⅓πr' + kSup(2) + 'h (one third of the cylinder). Sphere: V = (4/3)πr' + kSup(3) + '. Answers "in terms of π" leave π as a symbol.',
    ex:'A cylinder with r = 3 and h = 5: π × 9 × 5 = 45π cubic units.',
    gen(){ const k = KR(1, 3), r = KR(1, 6);
      if (k === 1) { const h = KR(2, 10); return k12MC(`A cylinder has radius ${r} and height ${h}. What is its volume, in terms of π?`, `${r * r * h}π`, [`${2 * r * h}π`, `${kfr(r * r * h, 3)}π`, `${4 * r * r * h}π`], 'V = π × r × r × h.', `π × ${r}${kSup(2)} × ${h} = ${r * r * h}π cubic units.`); }
      if (k === 2) { let h = KR(2, 12); while ((r * r * h) % 3) h++; return k12MC(`A cone has radius ${r} and height ${h}. What is its volume, in terms of π?`, `${r * r * h / 3}π`, [`${r * r * h}π`, `${4 * r * r * h / 3}π`, `${2 * r * h}π`], 'A cone is one third of a cylinder with the same base and height.', `⅓ × π × ${r}${kSup(2)} × ${h} = ${r * r * h / 3}π cubic units.`); }
      const R = KP([3, 6, 3, 6, 9]); return k12MC(`A sphere has radius ${R}. What is its volume, in terms of π?`, `${4 * R * R * R / 3}π`, [`${R * R * R}π`, `${4 * R * R}π`, `${2 * R * R * R}π`], 'V = (4/3) × π × r × r × r.', `(4/3) × π × ${R}${kSup(3)} = (4/3) × ${R * R * R}π = ${4 * R * R * R / 3}π cubic units.`); }},
  {id:'m8_trans', t:'Translations, reflections and rotations', std:'8.G.3',
    learn:'Rules on the coordinate plane: reflect over the x-axis (x, y) → (x, −y); over the y-axis (x, y) → (−x, y); rotate 180° about the origin (x, y) → (−x, −y); rotate 90° counterclockwise (x, y) → (−y, x); translate right a and up b (x, y) → (x + a, y + b).',
    ex:'(3, −2) reflected over the y-axis is (−3, −2).',
    gen(){ const x = kNZ(-8, 8), y = kNZ(-8, 8); if (Math.abs(x) === Math.abs(y)) return this.gen(); const T = KP([['reflected over the x-axis', [x, -y]], ['reflected over the y-axis', [-x, y]], ['rotated 180° about the origin', [-x, -y]], ['rotated 90° counterclockwise about the origin', [-y, x]], ['translated 3 units right and 4 units down', [x + 3, y - 4]]]);
      const pool = [[x, -y], [-x, y], [-x, -y], [-y, x], [y, -x], [y, x]].filter(p => p[0] !== T[1][0] || p[1] !== T[1][1]).map(p => kPt(p[0], p[1]));
      return k12MC(`The point ${kPt(x, y)} is ${T[0]}. Where does it land?`, kPt(T[1][0], T[1][1]), KSH(pool), 'Use the rule for that move, one coordinate at a time.', `${kPt(x, y)} ${T[0]} lands at ${kPt(T[1][0], T[1][1])}.`); }}
];

/* ===== Grade 9: Algebra I ===== */
K12M['9'] = [
  {id:'m9_lin', t:'Solve multi-step linear equations', std:'A-REI.3',
    learn:'Distribute to clear parentheses, combine like terms, then use inverse operations on both sides until the variable is alone. Check by substituting your answer.',
    ex:'4(x − 3) = 20: 4x − 12 = 20, 4x = 32, x = 8.',
    gen(){ const x = KR(-10, 10), a = KR(2, 9), b = kNZ(-9, 9), d = KR(-15, 15), c = a * (x + b) + d;
      return kTy(`Solve: ${a}${kBin(b)}${d ? (d < 0 ? ' − ' + -d : ' + ' + d) : ''} = ${kNeg(c)}`, x, 'Distribute first, then undo the adding and the multiplying.', `${kLin(a, a * b + d)} = ${kNeg(c)}, so ${a}x = ${kNeg(c - a * b - d)} and x = ${kNeg(x)}.`); }},
  {id:'m9_slopeint', t:'Slope-intercept form', std:'A-CED.2',
    learn:'y = mx + b: m is the slope and b is the y-intercept (where the line crosses the y-axis). To write a line through two points, find the slope, then solve for b using one point.',
    ex:'Through (0, 3) with slope 2: y = 2x + 3. Through (1, 5) and (3, 9): m = 2, 5 = 2(1) + b, b = 3, so y = 2x + 3.',
    gen(){ const m = kNZ(-6, 6), b = KR(-9, 9), k = KR(1, 3);
      if (k === 1) return k12MC(`What is the slope of y = ${kLin(m, b)}?`, kNeg(m), [kNeg(b), kNeg(-m), kNeg(m + 1)], 'In y = mx + b, the slope is the number in front of x.', `The slope is ${kNeg(m)}.`);
      if (k === 2) return k12MC(`What is the y-intercept of y = ${kLin(m, b)}?`, kPt(0, b), [kPt(b, 0), kPt(0, m), kPt(m, b)], 'The y-intercept is where x = 0.', `When x = 0, y = ${kNeg(b)}. The y-intercept is ${kPt(0, b)}.`);
      const x1 = KR(-4, 4), x2 = x1 + KR(1, 4), y1 = m * x1 + b, y2 = m * x2 + b;
      return k12MC(`Which equation is the line through ${kPt(x1, y1)} and ${kPt(x2, y2)}?`, `y = ${kLin(m, b)}`, [`y = ${kLin(-m, b)}`, `y = ${kLin(m, -b || 1)}`, `y = ${kLin(b || 1, m)}`], 'Find the slope first, then put one point into y = mx + b to find b.', `Slope = ${kNeg(y2 - y1)} ÷ ${x2 - x1} = ${kNeg(m)}. Then ${kNeg(y1)} = ${kNeg(m)}(${kNeg(x1)}) + b, so b = ${kNeg(b)}.`); }},
  {id:'m9_sys', t:'Solve systems by elimination', std:'A-REI.6',
    learn:'Multiply one or both equations so a variable has opposite coefficients, then add the equations to eliminate it. Solve for the remaining variable and substitute back.',
    ex:'2x + y = 7 and x − y = 2: add → 3x = 9, x = 3, then y = 1.',
    gen(){ const x = KR(-5, 5), y = KR(-5, 5), a1 = KR(1, 4), b1 = kNZ(-4, 4), a2 = kNZ(-4, 4), b2 = KR(1, 4); if (a1 * b2 - a2 * b1 === 0 || x === y) return this.gen();
      const e = (a, b) => `${kLin(a, 0).replace(/^0$/, '')}${kTerm(b, 'y', !a)}`, c1 = a1 * x + b1 * y, c2 = a2 * x + b2 * y;
      return k12MC(`Solve the system:  ${e(a1, b1)} = ${kNeg(c1)}  and  ${e(a2, b2)} = ${kNeg(c2)}`, kPt(x, y), [kPt(y, x), kPt(-x, y), kPt(x, -y)], 'Make the x or y coefficients opposites, then add the equations.', `x = ${kNeg(x)}, y = ${kNeg(y)}. Check: ${a1}(${kNeg(x)}) + ${kPar(b1)}(${kNeg(y)}) = ${kNeg(c1)} and ${kPar(a2)}(${kNeg(x)}) + ${b2}(${kNeg(y)}) = ${kNeg(c2)}.`); }},
  {id:'m9_ineq', t:'Multi-step inequalities', std:'A-REI.3',
    learn:'Collect the variable on one side, like an equation. If you multiply or divide by a negative number, reverse the inequality sign. The solution is a range of values.',
    ex:'3x − 4 ≥ 5x + 6: −2x ≥ 10, divide by −2 and flip, x ≤ −5.',
    gen(){ const v = KR(-8, 8), a = KR(-6, 6); let c = KR(-6, 6); while (c === a) c = KR(-6, 6); const b = KR(-12, 12), d = (a - c) * v + b, s = KP(['<', '>', '≤', '≥']), F = {'<':'>', '>':'<', '≤':'≥', '≥':'≤'}, r = a - c > 0 ? s : F[s];
      return k12MC(`Solve: ${kLin(a, b)} ${s} ${kLin(c, d)}`, `x ${r} ${kNeg(v)}`, [`x ${F[r]} ${kNeg(v)}`, `x ${r} ${kNeg(-v)}`, `x ${F[r]} ${kNeg(-v)}`], 'Move the x terms to one side. Did you divide by a negative?', `${kTerm(a - c, 'x', true)} ${s} ${kNeg(d - b)}; divide by ${kNeg(a - c)}${a - c < 0 ? ' and flip' : ''}: x ${r} ${kNeg(v)}.`); }},
  {id:'m9_poly', t:'Add and multiply polynomials', std:'A-APR.1',
    learn:'To add polynomials, combine like terms. To multiply two binomials, multiply every term in the first by every term in the second (First, Outer, Inner, Last), then combine like terms.',
    ex:'(x + 3)(2x − 1) = 2x' + kSup(2) + ' − x + 6x − 3 = 2x' + kSup(2) + ' + 5x − 3.',
    gen(){ const a = KR(1, 4), b = kNZ(-7, 7), c = KR(1, 4), d = kNZ(-7, 7);
      if (Math.random() < .35) { const p = [KR(-5, 5) || 1, KR(-9, 9), KR(-9, 9)], q = [KR(-5, 5), KR(-9, 9), KR(-9, 9)]; if (p[0] + q[0] === 0) return this.gen(); return k12MC(`Simplify: (${kPoly(p)}) + (${kPoly(q)})`, kPoly(p.map((v, i) => v + q[i])), [kPoly(p.map((v, i) => v - q[i])), kPoly([p[0] * q[0], p[1] + q[1], p[2] + q[2]]), kPoly([p[0] + q[0], p[1] + q[1], p[2] - q[2]])], 'Add the x² terms, the x terms and the numbers separately.', `= ${kPoly(p.map((v, i) => v + q[i]))}.`); }
      const t = `(${kLin(a, b)})(${kLin(c, d)})`, r = [a * c, a * d + b * c, b * d];
      return k12MC(`Multiply: ${t}`, kPoly(r), [kPoly([a * c, 0, b * d]), kPoly([a * c, a * d - b * c, b * d]), kPoly([a * c, a * d + b * c, -b * d])], 'Use FOIL: First, Outer, Inner, Last. Then combine the middle terms.', `First ${kPoly([a * c, 0, 0])}, Outer ${kPoly([a * d, 0])}, Inner ${kPoly([b * c, 0])}, Last ${kNeg(b * d)}. Combined: ${kPoly(r)}.`); }},
  {id:'m9_factor', t:'Factor quadratic trinomials', std:'A-SSE.2',
    learn:'To factor x' + kSup(2) + ' + bx + c, find two numbers that MULTIPLY to c and ADD to b. Then write (x + first)(x + second).',
    ex:'x' + kSup(2) + ' + 7x + 12: 3 × 4 = 12 and 3 + 4 = 7, so (x + 3)(x + 4).',
    gen(){ const p = kNZ(-9, 9), q = kNZ(-9, 9), r = kPoly([1, p + q, p * q]);
      return k12MC(`Factor: ${r}`, `${kBin(p)}${kBin(q)}`, [`${kBin(-p)}${kBin(-q)}`, `${kBin(p)}${kBin(-q)}`, `${kBin(p + q)}${kBin(1)}`], `Find two numbers that multiply to ${kNeg(p * q)} and add to ${kNeg(p + q)}.`, `${kNeg(p)} × ${kPar(q)} = ${kNeg(p * q)} and ${kNeg(p)} + ${kPar(q)} = ${kNeg(p + q)}, so ${kBin(p)}${kBin(q)}.`); }},
  {id:'m9_quad', t:'Solve quadratics by factoring', std:'A-REI.4b',
    learn:'Set the equation equal to 0 and factor. If a product is 0, one of the factors must be 0 (the zero product property). Solve each factor.',
    ex:'x' + kSup(2) + ' − x − 6 = 0: (x − 3)(x + 2) = 0, so x = 3 or x = −2.',
    gen(){ const p = kNZ(-9, 9); let q = kNZ(-9, 9); if (q === p) q = -p || 1; const S = (u, v) => `x = ${kNeg(Math.min(u, v))} or x = ${kNeg(Math.max(u, v))}`;
      return k12MC(`Solve: ${kPoly([1, -(p + q), p * q])} = 0`, S(p, q), [S(-p, -q), S(p, -q), S(p * q, 1)], 'Factor, then set each factor equal to 0.', `${kBin(-p)}${kBin(-q)} = 0, so x = ${kNeg(p)} or x = ${kNeg(q)}.`); }},
  {id:'m9_func', t:'Evaluate functions', std:'F-IF.2',
    learn:'Function notation f(x) names the output for input x. To find f(−2), replace every x with (−2) and simplify carefully, using parentheses for negatives.',
    ex:'f(x) = x' + kSup(2) + ' − 3x + 1. f(−2) = 4 + 6 + 1 = 11.',
    gen(){ const a = kNZ(-3, 3), b = KR(-6, 6), c = KR(-9, 9), v = KR(-4, 4); return kTy(`If f(x) = ${kPoly([a, b, c])}, what is f(${kNeg(v)})?`, a * v * v + b * v + c, 'Put the number in parentheses wherever you see x. Square before you multiply.', `f(${kNeg(v)}) = ${kNeg(a)}(${kNeg(v)})${kSup(2)} + ${kPar(b)}(${kNeg(v)}) + ${kPar(c)} = ${kNeg(a * v * v)} + ${kPar(b * v)} + ${kPar(c)} = ${kNeg(a * v * v + b * v + c)}.`); }},
  {id:'m9_growth', t:'Linear and exponential patterns', std:'F-LE.1',
    learn:'Linear patterns change by the same AMOUNT each step (add or subtract a constant). Exponential patterns change by the same FACTOR each step (multiply by a constant). Exponential growth eventually beats any linear growth.',
    ex:'5, 8, 11, 14 adds 3 each time (linear). 5, 10, 20, 40 doubles each time (exponential).',
    gen(){ const lin = Math.random() < .5, a = KR(2, 9), s = lin ? KR(2, 12) : KR(2, 3), seq = Array.from({length:4}, (_, i) => lin ? a + i * s : a * Math.pow(s, i)), nx = lin ? a + 4 * s : a * Math.pow(s, 4);
      return Math.random() < .5 ? k12MC(`Is the pattern ${seq.join(', ')}, ... linear or exponential?`, lin ? 'linear' : 'exponential', [lin ? 'exponential' : 'linear'], 'Check: is the same number ADDED each time, or is each term MULTIPLIED by the same number?', lin ? `It adds ${s} each time, so it is linear.` : `Each term is multiplied by ${s}, so it is exponential.`, {keep:true}) : kTy(`What is the next number: ${seq.join(', ')}, ...?`, nx, 'Find the rule first: add the same amount, or multiply by the same factor?', lin ? `Add ${s}: ${seq[3]} + ${s} = ${nx}.` : `Multiply by ${s}: ${seq[3]} × ${s} = ${nx}.`); }}
];

/* ===== Grade 10: Geometry ===== */
K12M['10'] = [
  {id:'m10_tri', t:'Angles in triangles', std:'G-CO.10',
    learn:'The three angles of any triangle add to 180°. An exterior angle equals the sum of the two remote interior angles. In an isosceles triangle, the two base angles are equal.',
    ex:'Angles 50° and 70°: the third is 180 − 120 = 60°.',
    gen(){ const k = KR(1, 3), a = KR(20, 100), b = KR(20, 160 - a);
      if (k === 1) return kTy(`Two angles of a triangle measure ${a}° and ${b}°. How many degrees is the third angle?`, 180 - a - b, 'All three angles add to 180°.', `180 − ${a} − ${b} = ${180 - a - b}°.`);
      if (k === 2) return kTy(`An exterior angle of a triangle is next to an interior angle. The two remote interior angles are ${a}° and ${b}°. How many degrees is the exterior angle?`, a + b, 'An exterior angle equals the sum of the two interior angles that are not next to it.', `${a} + ${b} = ${a + b}°.`);
      const v = 2 * KR(10, 70); return kTy(`An isosceles triangle has a vertex angle of ${v}°. How many degrees is each base angle?`, (180 - v) / 2, 'The two base angles are equal, and all three add to 180°.', `(180 − ${v}) ÷ 2 = ${(180 - v) / 2}°.`); }},
  {id:'m10_par', t:'Parallel lines and transversals', std:'G-CO.9',
    learn:'When a transversal crosses two parallel lines, corresponding angles are equal, alternate interior angles are equal, and same-side (consecutive) interior angles add to 180°.',
    ex:'If one angle is 65°, its alternate interior angle is 65° and the same-side interior angle is 115°.',
    gen(){ const a = KR(30, 150), t = KP([['corresponding angle', a], ['alternate interior angle', a], ['alternate exterior angle', a], ['same-side interior angle', 180 - a]]); if (a === 90) return this.gen();
      return k12MC(`A transversal crosses two parallel lines. One angle is ${a}°. What is its ${t[0]}?`, `${t[1]}°`, [`${t[1] === a ? 180 - a : a}°`, `${Math.abs(90 - a)}°`, `${360 - a}°`], 'Corresponding and alternate angles are equal. Same-side interior angles are supplementary.', `The ${t[0]} is ${t[1]}°.`); }},
  {id:'m10_sim', t:'Similar triangles', std:'G-SRT.5',
    learn:'Similar figures have the same shape: equal angles and proportional sides. Find the scale factor by dividing matching sides, then multiply (or set up a proportion) to find a missing side.',
    ex:'Sides 3, 4, 5 and a similar triangle with shortest side 9: scale factor 3, so the others are 12 and 15.',
    gen(){ const s = [KR(2, 9), KR(3, 12), KR(4, 15)].sort((x, y) => x - y), k = KR(2, 5), i = KR(1, 2); return kTy(`Triangle ABC has sides ${s.join(', ')}. A similar triangle has shortest side ${s[0] * k}. How long is the side that matches ${s[i]}?`, s[i] * k, 'Scale factor = new shortest side ÷ old shortest side.', `Scale factor ${s[0] * k} ÷ ${s[0]} = ${k}, so ${s[i]} × ${k} = ${s[i] * k}.`); }},
  {id:'m10_special', t:'Special right triangles', std:'G-SRT.8',
    learn:'In a 45-45-90 triangle the legs are equal and the hypotenuse is leg × √2. In a 30-60-90 triangle, if the short leg is s, the long leg is s√3 and the hypotenuse is 2s.',
    ex:'45-45-90 with leg 5: hypotenuse 5√2. 30-60-90 with short leg 4: long leg 4√3, hypotenuse 8.',
    gen(){ const s = KR(2, 12), k = KR(1, 3);
      if (k === 1) return k12MC(`A 45-45-90 triangle has legs of length ${s}. How long is the hypotenuse?`, `${s}√2`, [`${s}√3`, `${2 * s}`, `${s * s}`], 'Hypotenuse = leg × √2.', `${s} × √2 = ${s}√2.`);
      if (k === 2) return k12MC(`A 30-60-90 triangle has a short leg of ${s}. How long is the hypotenuse?`, `${2 * s}`, [`${s}√3`, `${s}√2`, `${3 * s}`], 'Hypotenuse = 2 × short leg.', `2 × ${s} = ${2 * s}.`);
      return k12MC(`A 30-60-90 triangle has a short leg of ${s}. How long is the long leg?`, `${s}√3`, [`${s}√2`, `${2 * s}`, `${s}/√3`], 'Long leg = short leg × √3.', `${s} × √3 = ${s}√3.`); }},
  {id:'m10_trig', t:'Sine, cosine and tangent', std:'G-SRT.6',
    learn:'For an acute angle A in a right triangle: sin A = opposite ÷ hypotenuse, cos A = adjacent ÷ hypotenuse, tan A = opposite ÷ adjacent. Remember SOH CAH TOA.',
    ex:'Opposite 3, adjacent 4, hypotenuse 5: sin A = 3/5, cos A = 4/5, tan A = 3/4.',
    gen(){ const t = KP([[3, 4, 5], [5, 12, 13], [8, 15, 17], [7, 24, 25], [4, 3, 5], [12, 5, 13]]), [o, a, h] = t, f = KP([['sin', o, h], ['cos', a, h], ['tan', o, a]]);
      return k12MC(`In right triangle ABC, the side opposite angle A is ${o}, the side adjacent to A is ${a}, and the hypotenuse is ${h}. What is ${f[0]} A?`, `${f[1]}/${f[2]}`, [`${f[2]}/${f[1]}`].concat([`${o}/${h}`, `${a}/${h}`, `${o}/${a}`, `${a}/${o}`].filter(x => x !== `${f[1]}/${f[2]}`)), 'SOH CAH TOA: Sine = Opposite/Hypotenuse, Cosine = Adjacent/Hypotenuse, Tangent = Opposite/Adjacent.', `${f[0]} A = ${f[0] === 'sin' ? 'opposite ÷ hypotenuse' : f[0] === 'cos' ? 'adjacent ÷ hypotenuse' : 'opposite ÷ adjacent'} = ${f[1]}/${f[2]}.`, {keepText:true}); }},
  {id:'m10_arc', t:'Arc length and sector area', std:'G-C.5',
    learn:'An arc is part of a circle\'s edge. Arc length = (angle ÷ 360) × 2πr. A sector is a pizza-slice piece. Sector area = (angle ÷ 360) × πr' + kSup(2) + '.',
    ex:'r = 6, angle 60°: arc = (60/360) × 12π = 2π; sector area = (60/360) × 36π = 6π.',
    gen(){ const th = KP([30, 45, 60, 90, 120, 180, 270]), r = KP([2, 3, 4, 6, 8, 9, 10, 12]);
      return Math.random() < .5 ? k12MC(`A circle has radius ${r}. What is the length of an arc with a central angle of ${th}°? Answer in terms of π.`, kPi(th * r, 180), [kPi(th * r * r, 360), kPi(th * r, 360), kPi(2 * r, 1)], 'Arc length = (angle ÷ 360) × 2πr.', `(${th}/360) × 2π(${r}) = ${kPi(th * r, 180)}.`) : k12MC(`A circle has radius ${r}. What is the area of a sector with a central angle of ${th}°? Answer in terms of π.`, kPi(th * r * r, 360), [kPi(th * r, 180), kPi(r * r, 1), kPi(th * r * r, 180)], 'Sector area = (angle ÷ 360) × πr².', `(${th}/360) × π(${r})${kSup(2)} = ${kPi(th * r * r, 360)}.`); }},
  {id:'m10_vol', t:'Volume of solids', std:'G-GMD.3',
    learn:'Prism and cylinder: V = (area of base) × height. Pyramid and cone: V = ⅓ × (area of base) × height. Sphere: V = (4/3)πr' + kSup(3) + '.',
    ex:'A square pyramid with base side 6 and height 5: ⅓ × 36 × 5 = 60 cubic units.',
    gen(){ const k = KR(1, 3);
      if (k === 1) { const s = KR(2, 12); let h = KR(2, 15); while ((s * s * h) % 3) h++; return k12MC(`A square pyramid has a base side of ${s} and a height of ${h}. What is its volume?`, `${s * s * h / 3} cubic units`, [`${s * s * h} cubic units`, `${s * h} cubic units`, `${s * s * h / 2} cubic units`], 'Pyramid: ⅓ × base area × height.', `⅓ × ${s}${kSup(2)} × ${h} = ⅓ × ${s * s * h} = ${s * s * h / 3} cubic units.`); }
      if (k === 2) { const l = KR(2, 12), w = KR(2, 12), h = KR(2, 12); return kTy(`A rectangular prism is ${l} by ${w} by ${h}. What is its volume, in cubic units?`, l * w * h, 'Prism: base area × height.', `${l} × ${w} × ${h} = ${l * w * h}.`); }
      const d = 2 * KR(1, 8), h = KR(2, 12), r = d / 2; return k12MC(`A cylinder has a diameter of ${d} and a height of ${h}. What is its volume, in terms of π?`, `${r * r * h}π`, [`${d * d * h}π`, `${d * h}π`, `${kfr(r * r * h, 3)}π`], 'Use the radius, which is half the diameter: V = πr²h.', `r = ${r}, so π × ${r * r} × ${h} = ${r * r * h}π.`); }},
  {id:'m10_dist', t:'Distance and midpoint', std:'G-GPE.6',
    learn:'Midpoint: average the x values and average the y values. Distance: d = √((x₂ − x₁)' + kSup(2) + ' + (y₂ − y₁)' + kSup(2) + '), which is the Pythagorean theorem on the coordinate plane.',
    ex:'(1, 2) and (4, 6): midpoint (2.5, 4); distance √(9 + 16) = 5.',
    gen(){ if (Math.random() < .5) { const t = KP([[3, 4, 5], [6, 8, 10], [5, 12, 13], [8, 6, 10], [4, 3, 5]]), x1 = KR(-6, 6), y1 = KR(-6, 6), sx = KP([1, -1]), sy = KP([1, -1]), x2 = x1 + sx * t[0], y2 = y1 + sy * t[1];
        return kTy(`What is the distance between ${kPt(x1, y1)} and ${kPt(x2, y2)}?`, t[2], 'Find the change in x and the change in y, square them, add, and take the square root.', `Δx = ${t[0]}, Δy = ${t[1]}; √(${t[0] * t[0]} + ${t[1] * t[1]}) = √${t[2] * t[2]} = ${t[2]}.`); }
      const x1 = KR(-8, 8), y1 = KR(-8, 8), x2 = x1 + 2 * KR(-5, 5), y2 = y1 + 2 * KR(-5, 5), M = kPt((x1 + x2) / 2, (y1 + y2) / 2);
      return k12MC(`What is the midpoint of ${kPt(x1, y1)} and ${kPt(x2, y2)}?`, M, [kPt(x2 - x1, y2 - y1), kPt((x2 - x1) / 2, (y2 - y1) / 2), kPt(x1 + x2, y1 + y2)], 'Average the x values, then average the y values.', `((${kNeg(x1)} + ${kPar(x2)}) ÷ 2, (${kNeg(y1)} + ${kPar(y2)}) ÷ 2) = ${M}.`); }},
  {id:'m10_dil', t:'Dilations and reflections', std:'G-SRT.1',
    learn:'A dilation centered at the origin with scale factor k multiplies both coordinates by k: (x, y) → (kx, ky). A reflection over the line y = x swaps the coordinates: (x, y) → (y, x). Over y = −x: (x, y) → (−y, −x).',
    ex:'(2, −3) dilated by 3 is (6, −9). Reflected over y = x, it is (−3, 2).',
    gen(){ const x = kNZ(-6, 6), y = kNZ(-6, 6); if (x === y || x === -y) return this.gen(); const k = KR(2, 4), T = KP([[`dilated by a scale factor of ${k} centered at the origin`, [k * x, k * y]], ['reflected over the line y = x', [y, x]], ['reflected over the line y = −x', [-y, -x]]]);
      const pool = [[k * x, k * y], [x + k, y + k], [y, x], [-y, -x], [-x, -y], [x, -y]].filter(p => p[0] !== T[1][0] || p[1] !== T[1][1]).map(p => kPt(p[0], p[1]));
      return k12MC(`The point ${kPt(x, y)} is ${T[0]}. What is its image?`, kPt(T[1][0], T[1][1]), KSH(pool), 'Use the coordinate rule for that transformation.', `The image is ${kPt(T[1][0], T[1][1])}.`); }},
  {id:'m10_circle', t:'Equations of circles', std:'G-GPE.1',
    learn:'A circle with center (h, k) and radius r has the equation (x − h)' + kSup(2) + ' + (y − k)' + kSup(2) + ' = r' + kSup(2) + '. Watch the signs: (x + 2) means h = −2.',
    ex:'(x − 3)' + kSup(2) + ' + (y + 1)' + kSup(2) + ' = 16 has center (3, −1) and radius 4.',
    gen(){ const h = KR(-9, 9), k = KR(-9, 9), r = KR(1, 9), sq = v => v === 0 ? '' : '', P = (v, c) => v === 0 ? `${c}${kSup(2)}` : `(${c} ${v > 0 ? '−' : '+'} ${Math.abs(v)})${kSup(2)}`, eq = `${P(h, 'x')} + ${P(k, 'y')} = ${r * r}`;
      return Math.random() < .5 ? k12MC(`What is the center of the circle ${eq}?`, kPt(h, k), [kPt(-h, -k), kPt(h, -k), kPt(k, h)], 'The center is (h, k). Flip the signs you see inside the parentheses.', `(x − h) and (y − k) give h = ${kNeg(h)} and k = ${kNeg(k)}. Center ${kPt(h, k)}.`) : k12MC(`What is the radius of the circle ${eq}?`, r, [r * r, 2 * r, r + 1], 'The number on the right is r². Take its square root.', `r${kSup(2)} = ${r * r}, so r = ${r}.`); }}
];

/* ===== Grade 11: Algebra II ===== */
K12M['11'] = [
  {id:'m11_disc', t:'The discriminant and the quadratic formula', std:'A-REI.4b',
    learn:'For ax' + kSup(2) + ' + bx + c = 0, x = (−b ± √(b' + kSup(2) + ' − 4ac)) ÷ 2a. The discriminant b' + kSup(2) + ' − 4ac tells how many real solutions: positive means two, zero means one, negative means none (two complex solutions).',
    ex:'x' + kSup(2) + ' − 6x + 7 = 0: x = (6 ± √8) ÷ 2 = 3 ± √2.',
    gen(){ if (Math.random() < .5) { const a = kNZ(-4, 4), b = KR(-9, 9), c = kNZ(-9, 9), D = b * b - 4 * a * c, r = D > 0 ? 'two real solutions' : D === 0 ? 'one real solution' : 'no real solutions (two complex solutions)';
        return k12MC(`How many real solutions does ${kPoly([a, b, c])} = 0 have?`, r, ['two real solutions', 'one real solution', 'no real solutions (two complex solutions)'].filter(x => x !== r), 'Compute b² − 4ac and check its sign.', `b² − 4ac = ${kPar(b)}${kSup(2)} − 4(${kNeg(a)})(${kNeg(c)}) = ${kNeg(D)}, so ${r}.`, {keep:true}); }
      const p = kNZ(-6, 6), n = KP([2, 3, 5, 6, 7, 10, 11]), R = (u, s) => `x = ${kNeg(u)} ± ${s}`;
      return k12MC(`Solve: ${kPoly([1, -2 * p, p * p - n])} = 0`, R(p, '√' + n), [R(-p, '√' + n), R(p, String(n)), R(p, '√' + (2 * n))], 'Use the quadratic formula. Simplify the square root at the end.', `x = (${kNeg(2 * p)} ± √(${4 * p * p} − ${4 * (p * p - n) < 0 ? '(' + kNeg(4 * (p * p - n)) + ')' : 4 * (p * p - n)})) ÷ 2 = (${kNeg(2 * p)} ± √${4 * n}) ÷ 2 = ${kNeg(p)} ± √${n}.`); }},
  {id:'m11_cx', t:'Complex numbers', std:'N-CN.2',
    learn:'i is the number with i' + kSup(2) + ' = −1. Powers of i repeat every 4: i, −1, −i, 1. Add complex numbers by adding real parts and imaginary parts. Multiply with FOIL and replace i' + kSup(2) + ' with −1.',
    ex:'(2 + 3i)(1 − i) = 2 − 2i + 3i − 3i' + kSup(2) + ' = 2 + i + 3 = 5 + i.',
    gen(){ const k = KR(1, 3);
      if (k === 1) { const n = KR(2, 40), v = ['1', 'i', '−1', '−i'][n % 4]; return k12MC(`Simplify: i${kSup(n)}`, v, ['1', 'i', '−1', '−i'].filter(x => x !== v), 'Divide the exponent by 4 and use the remainder: 0 → 1, 1 → i, 2 → −1, 3 → −i.', `${n} ÷ 4 leaves remainder ${n % 4}, so i${kSup(n)} = ${v}.`, {keep:true}); }
      const a = KR(-6, 6), b = kNZ(-6, 6), c = KR(-6, 6), d = kNZ(-6, 6);
      if (k === 2) return k12MC(`Simplify: (${kCx(a, b)}) + (${kCx(c, d)})`, kCx(a + c, b + d), [kCx(a + c, b - d), kCx(a * c, b * d), kCx(a - c, b + d)], 'Add the real parts. Add the imaginary parts.', `Real: ${kNeg(a)} + ${kPar(c)} = ${kNeg(a + c)}; imaginary: ${kNeg(b)} + ${kPar(d)} = ${kNeg(b + d)}.`);
      return k12MC(`Multiply: (${kCx(a, b)})(${kCx(c, d)})`, kCx(a * c - b * d, a * d + b * c), [kCx(a * c + b * d, a * d + b * c), kCx(a * c, b * d), kCx(a * c - b * d, a * d - b * c)], 'FOIL, then change i² to −1.', `${kNeg(a * c)} + ${kPar(a * d)}i + ${kPar(b * c)}i + ${kPar(b * d)}i² = ${kNeg(a * c)} + ${kPar(a * d + b * c)}i − ${kPar(b * d)} = ${kCx(a * c - b * d, a * d + b * c)}.`); }},
  {id:'m11_rad', t:'Radicals and rational exponents', std:'N-RN.2',
    learn:'Simplify a square root by pulling out perfect square factors: √50 = √(25 × 2) = 5√2. A rational exponent means a root and a power: b' + kSup('m/n') + ' = (ⁿ√b)' + kSup('m') + '. So 8' + kSup('2/3') + ' = (∛8)' + kSup(2) + ' = 4.',
    ex:'√72 = √(36 × 2) = 6√2. 16' + kSup('3/4') + ' = 2' + kSup(3) + ' = 8.',
    gen(){ if (Math.random() < .5) { const k = KR(2, 9), m = KP([2, 3, 5, 6, 7]); return k12MC(`Simplify: √${k * k * m}`, `${k}√${m}`, [`${m}√${k}`, `${k * m}√${k}`, `${k * k}√${m}`], 'Find the largest perfect square that divides the number.', `${k * k * m} = ${k * k} × ${m}, so √${k * k * m} = ${k}√${m}.`); }
      const t = KP([[8, 2, 3, 4], [27, 2, 3, 9], [16, 3, 4, 8], [32, 2, 5, 4], [64, 1, 2, 8], [81, 3, 4, 27], [125, 2, 3, 25], [4, 3, 2, 8], [9, 3, 2, 27], [16, 1, 4, 2], [100, 3, 2, 1000]]);
      return k12MC(`Evaluate: ${t[0]}${kSup(t[1] + '/' + t[2])}`, kN(t[3]), [kN(Math.round(t[0] * t[1] / t[2])), kN(Math.pow(Math.round(Math.pow(t[0], 1 / t[2])), t[1]) + 1), kN(Math.round(Math.pow(t[0], 1 / t[2])))].filter(x => x !== kN(t[3])), `Take the ${t[2] === 2 ? 'square' : t[2] === 3 ? 'cube' : t[2] + 'th'} root first, then raise it to the power ${t[1]}.`, `The ${t[2] === 2 ? 'square' : t[2] === 3 ? 'cube' : t[2] + 'th'} root of ${t[0]} is ${Math.round(Math.pow(t[0], 1 / t[2]))}, and ${Math.round(Math.pow(t[0], 1 / t[2]))}${kSup(t[1])} = ${kN(t[3])}.`); }},
  {id:'m11_expo', t:'Exponential growth and decay', std:'F-IF.8b',
    learn:'In y = a(b)' + kSup('x') + ', a is the starting amount. If b > 1, it grows by (b − 1) × 100% each step. If 0 < b < 1, it decays by (1 − b) × 100% each step. A = P(1 + r)' + kSup('t') + ' models growth at rate r per period.',
    ex:'y = 500(1.08)' + kSup('x') + ' grows 8% per year. y = 200(0.75)' + kSup('x') + ' decays 25% per step.',
    gen(){ if (Math.random() < .55) { const b = KP([1.02, 1.05, 1.08, 1.1, 1.2, 1.5, 0.98, 0.95, 0.9, 0.8, 0.75, 0.6, 0.5]), a = 50 * KR(1, 40), g = b > 1, p = Math.round(Math.abs(b - 1) * 100);
        return k12MC(`What does y = ${kN(a)}(${b})${kSup('x')} model?`, `${g ? 'growth' : 'decay'} of ${p}% per step`, [`${g ? 'decay' : 'growth'} of ${p}% per step`, `${g ? 'growth' : 'decay'} of ${Math.round(b * 100)}% per step`, `${g ? 'growth' : 'decay'} of ${b}% per step`], 'Compare b with 1. The rate is the distance from 1, written as a percent.', `b = ${b} is ${g ? 'greater' : 'less'} than 1, and |${b} − 1| = ${(+Math.abs(b - 1).toFixed(2))}, so ${g ? 'growth' : 'decay'} of ${p}% per step.`); }
      const P = 1000 * KR(1, 5), r = KP([10, 20, 50, 100]), t = KR(2, 3), A = P * Math.pow(1 + r / 100, t);
      return kTy(`$${kN(P)} grows ${r}% each year, compounded once a year. How many dollars is it worth after ${t} years?`, Math.round(A), `Use A = P(1 + r)^t with r = ${r / 100}.`, `${kN(P)} × ${1 + r / 100}${kSup(t)} = $${kN(Math.round(A))}.`); }},
  {id:'m11_log', t:'Logarithms', std:'F-LE.4',
    learn:'A logarithm answers "what exponent?": log' + '<sub>b</sub>' + '(x) = y means b' + kSup('y') + ' = x. So log<sub>2</sub>(8) = 3 because 2' + kSup(3) + ' = 8. Rules: log(xy) = log x + log y, log(x/y) = log x − log y, log(x' + kSup('n') + ') = n log x.',
    ex:'log<sub>10</sub>(1000) = 3. log<sub>3</sub>(1/9) = −2.',
    gen(){ const b = KP([2, 3, 5, 10]), e = KR(b === 10 ? -2 : -2, b === 2 ? 6 : 4), x = e >= 0 ? kN(Math.pow(b, e)) : `1/${Math.pow(b, -e)}`;
      if (Math.random() < .65) return kTy(`Evaluate: log<sub>${b}</sub>(${x})`, e, `Ask: ${b} to what power gives ${x}?`, `${b}${kSup(kNeg(e))} = ${x}, so log<sub>${b}</sub>(${x}) = ${kNeg(e)}.`, {say:`log base ${b} of ${x}`});
      const m = KR(2, 9), n = KR(2, 9); return k12MC(`Which is equal to log<sub>${b}</sub>(${m}) + log<sub>${b}</sub>(${n})?`, `log<sub>${b}</sub>(${m * n})`, [`log<sub>${b}</sub>(${m + n})`, `log<sub>${b * 2}</sub>(${m * n})`, `log<sub>${b}</sub>(${m})·log<sub>${b}</sub>(${n})`], 'The log of a product is the sum of the logs.', `log(${m}) + log(${n}) = log(${m} × ${n}) = log<sub>${b}</sub>(${m * n}).`); }},
  {id:'m11_comp', t:'Composition and inverse functions', std:'F-BF.4a',
    learn:'f(g(x)) means put x into g first, then put that result into f. The inverse f' + kSup('−1') + ' undoes f. To find it, write y = f(x), swap x and y, and solve for y.',
    ex:'f(x) = 2x + 1, g(x) = x − 3: f(g(5)) = f(2) = 5. Inverse of f: x = 2y + 1, so f' + kSup('−1') + '(x) = (x − 1)/2.',
    gen(){ const a = kNZ(-5, 5), b = KR(-9, 9), c = kNZ(-5, 5), d = KR(-9, 9), v = KR(-4, 4);
      if (Math.random() < .55) { const g = c * v + d; return kTy(`f(x) = ${kLin(a, b)} and g(x) = ${kLin(c, d)}. What is f(g(${kNeg(v)}))?`, a * g + b, 'Find g first. Then put that answer into f.', `g(${kNeg(v)}) = ${kNeg(g)}, and f(${kNeg(g)}) = ${kNeg(a * g + b)}.`); }
      const A = KR(2, 7), B = kNZ(-9, 9), inv = `f${kSup('−1')}(x) = (x ${B < 0 ? '+' : '−'} ${Math.abs(B)})/${A}`;
      return k12MC(`What is the inverse of f(x) = ${kLin(A, B)}?`, inv, [`f${kSup('−1')}(x) = (x ${B < 0 ? '−' : '+'} ${Math.abs(B)})/${A}`, `f${kSup('−1')}(x) = ${A}x ${B < 0 ? '+' : '−'} ${Math.abs(B)}`, `f${kSup('−1')}(x) = 1/(${kLin(A, B)})`], 'Swap x and y, then solve for y: undo the adding, then undo the multiplying.', `x = ${A}y ${B < 0 ? '−' : '+'} ${Math.abs(B)}, so y = (x ${B < 0 ? '+' : '−'} ${Math.abs(B)})/${A}.`); }},
  {id:'m11_rem', t:'The remainder theorem', std:'A-APR.2',
    learn:'When a polynomial p(x) is divided by (x − a), the remainder is p(a). If p(a) = 0, then (x − a) is a factor.',
    ex:'p(x) = x' + kSup(3) + ' − 2x + 5 divided by (x − 2): p(2) = 8 − 4 + 5 = 9, so the remainder is 9.',
    gen(){ const c = [1, KR(-5, 5), KR(-9, 9), KR(-9, 9)], a = kNZ(-3, 3), r = c[0] * a * a * a + c[1] * a * a + c[2] * a + c[3];
      return kTy(`What is the remainder when ${kPoly(c)} is divided by ${kBin(-a)}?`, r, `By the remainder theorem, evaluate p(${kNeg(a)}).`, `p(${kNeg(a)}) = ${kNeg(r)}, so the remainder is ${kNeg(r)}.`); }},
  {id:'m11_seq', t:'Arithmetic and geometric sequences', std:'F-BF.2',
    learn:'Arithmetic: add the same difference d: aₙ = a₁ + (n − 1)d. Geometric: multiply by the same ratio r: aₙ = a₁ · r' + kSup('n−1') + '.',
    ex:'3, 7, 11, ...: a₁₀ = 3 + 9 × 4 = 39. 2, 6, 18, ...: a₆ = 2 × 3' + kSup(5) + ' = 486.',
    gen(){ if (Math.random() < .5) { const a = KR(-10, 20), d = kNZ(-7, 9), n = KR(8, 40); return kTy(`An arithmetic sequence starts ${a}, ${a + d}, ${a + 2 * d}, ... What is term number ${n}?`, a + (n - 1) * d, 'aₙ = a₁ + (n − 1)d.', `${kNeg(a)} + (${n} − 1)(${kNeg(d)}) = ${kNeg(a + (n - 1) * d)}.`); }
      const a = KR(1, 6), r = KP([2, 3, -2]), n = KR(4, r === 3 ? 6 : 8); return kTy(`A geometric sequence starts ${a}, ${a * r}, ${a * r * r}, ... What is term number ${n}?`, a * Math.pow(r, n - 1), 'aₙ = a₁ · r^(n − 1).', `${a} × (${kNeg(r)})${kSup(n - 1)} = ${kNeg(a * Math.pow(r, n - 1))}.`); }},
  {id:'m11_rat', t:'Simplify rational expressions', std:'A-APR.6',
    learn:'Factor the top and the bottom, then cancel common factors. Note values that make the original bottom zero; they are excluded.',
    ex:'(x' + kSup(2) + ' − 9)/(x − 3) = (x − 3)(x + 3)/(x − 3) = x + 3, for x ≠ 3.',
    gen(){ const p = kNZ(-9, 9), q = kNZ(-9, 9); if (p === q) return this.gen(); return k12MC(`Simplify: (${kPoly([1, p + q, p * q])}) ÷ ${kBin(p)}`, kBin(q).slice(1, -1), [kBin(-q).slice(1, -1), kBin(p).slice(1, -1), kBin(p + q).slice(1, -1)], 'Factor the top into two binomials, then cancel the one that matches the bottom.', `${kPoly([1, p + q, p * q])} = ${kBin(p)}${kBin(q)}. Cancel ${kBin(p)} to get ${kBin(q).slice(1, -1)} (x ≠ ${kNeg(-p)}).`); }}
];

/* ===== Grade 12: Precalculus and Statistics ===== */
const KUC = {0:[0, 1], 30:[1, 2], 45:[2, 2], 60:[3, 2], 90:[4, 0]};   // [sin index, cos index] into the value table
const KUV = ['0', '1/2', '√2/2', '√3/2', '1'];
K12M['12'] = [
  {id:'m12_rad', t:'Degrees and radians', std:'F-TF.1',
    learn:'180° = π radians. To change degrees to radians, multiply by π/180. To change radians to degrees, multiply by 180/π.',
    ex:'60° = 60 × π/180 = π/3. 3π/4 radians = 3/4 × 180 = 135°.',
    gen(){ const d = KP([30, 45, 60, 90, 120, 135, 150, 180, 210, 225, 240, 270, 300, 315, 330, 360]), r = kPi(d, 180);
      if (Math.random() < .5) return k12MC(`Convert ${d}° to radians.`, r, [kPi(d, 360), kPi(180, d), kPi(d, 90)], 'Multiply by π/180 and simplify.', `${d} × π/180 = ${r}.`);
      return k12MC(`Convert ${r} radians to degrees.`, `${d}°`, [`${d / 2}°`, `${d * 2}°`, `${180 - d === 0 ? 90 : Math.abs(180 - d)}°`], 'Replace π with 180°.', `${r} = ${d}°.`); }},
  {id:'m12_unit', t:'Exact values on the unit circle', std:'F-TF.3',
    learn:'On the unit circle, a point at angle θ is (cos θ, sin θ). Memorize 30°, 45° and 60°: sin is 1/2, √2/2, √3/2 and cos runs the other way. Then use the quadrant for the sign: sin is positive in quadrants I and II, cos in I and IV.',
    ex:'sin 150° = sin 30° = 1/2 (quadrant II, sin positive). cos 240° = −cos 60° = −1/2.',
    gen(){ const d = KP([0, 30, 45, 60, 90, 120, 135, 150, 180, 210, 225, 240, 270, 300, 315, 330]), f = KP(['sin', 'cos']), ref = d % 180 === 0 ? 0 : d % 90 === 0 ? 90 : [30, 45, 60].find(a => [a, 180 - a, 180 + a, 360 - a].includes(d));
      const base = KUV[KUC[ref][f === 'sin' ? 0 : 1]], q = d < 90 ? 1 : d < 180 ? 2 : d < 270 ? 3 : 4, rad = d * Math.PI / 180, val = f === 'sin' ? Math.sin(rad) : Math.cos(rad), neg = val < -1e-9 && base !== '0', r = (neg ? '−' : '') + base;
      const pool = ['0', '1/2', '√2/2', '√3/2', '1', '−1/2', '−√2/2', '−√3/2', '−1'].filter(x => x !== r);
      return k12MC(`What is ${f} ${d}°?`, r, KSH([(neg ? '' : '−') + base, KUV[KUC[ref][f === 'sin' ? 1 : 0]]].concat(KSH(pool))), 'Find the reference angle, use the 30-45-60 values, then decide the sign by the quadrant.', `${d}° has reference angle ${ref}°${d % 90 ? `, in quadrant ${['I', 'II', 'III', 'IV'][q - 1]}` : ''}. ${f} ${d}° = ${r}.`); }},
  {id:'m12_count', t:'Permutations and combinations', std:'S-CP.9',
    learn:'When ORDER matters (1st, 2nd, 3rd place), count permutations: nPr = n! ÷ (n − r)!. When order does NOT matter (choosing a group), count combinations: nCr = n! ÷ (r!(n − r)!).',
    ex:'Gold, silver and bronze among 8 runners: 8 × 7 × 6 = 336. A 3-person committee from 8 people: 336 ÷ 6 = 56.',
    gen(){ const n = KR(5, 10), r = KR(2, 4), P = Array.from({length:r}, (_, i) => n - i).reduce((x, y) => x * y, 1), f = [1, 1, 2, 6, 24][r], C = P / f;
      return Math.random() < .5 ? kTy(`${n} students run for ${['', '', 'president and vice president', 'president, vice president and secretary', 'president, vice president, secretary and treasurer'][r]}. One student fills each office. How many ways can the ${r} offices be filled?`, P, 'Different offices means order matters: permutations.', `${n}P${r} = ${Array.from({length:r}, (_, i) => n - i).join(' × ')} = ${P}.`) : kTy(`How many ways can a group of ${r} be chosen from ${n} students, when the order does not matter?`, C, 'A group with no roles: order does not matter, so use combinations.', `${n}C${r} = ${P} ÷ ${r}! = ${P} ÷ ${f} = ${C}.`); }},
  {id:'m12_prob', t:'Probability rules', std:'S-CP.7',
    learn:'Independent events: P(A and B) = P(A) × P(B). Either event: P(A or B) = P(A) + P(B) − P(A and B). If A and B cannot happen together, P(A and B) = 0.',
    ex:'Flip a coin and roll a die: P(heads and 6) = 1/2 × 1/6 = 1/12.',
    gen(){ if (Math.random() < .5) { const e = KP([['heads on a coin', 1, 2], ['a 6 on a die', 1, 6], ['an even number on a die', 3, 6], ['a heart from a full deck of cards', 13, 52], ['a red card from a full deck', 26, 52]]); let f = KP([['heads on a coin', 1, 2], ['a 5 on a die', 1, 6], ['a number less than 3 on a die', 2, 6], ['a spinner landing on blue (1 of 4 equal parts)', 1, 4]]); if (f[0] === e[0]) return this.gen();
        return k12MC(`Two independent events: getting ${e[0]} and getting ${f[0]}. What is the probability of both?`, kfr(e[1] * f[1], e[2] * f[2]), [kfr(e[1] * f[2] + f[1] * e[2], e[2] * f[2]), kfr(e[1] + f[1], e[2] + f[2]), kfr(e[1] * f[1], e[2] + f[2])], 'Independent events: multiply the probabilities.', `${kfr(e[1], e[2])} × ${kfr(f[1], f[2])} = ${kfr(e[1] * f[1], e[2] * f[2])}.`); }
      const a = KR(2, 6) * 5, b = KR(2, 6) * 5, both = KR(1, 4) * 5; return k12MC(`P(A) = ${a / 100}, P(B) = ${b / 100} and P(A and B) = ${both / 100}. What is P(A or B)?`, String((a + b - both) / 100), [String((a + b) / 100), String(+(a * b / 10000).toFixed(4)), String((a + b + both) / 100)], 'Add the two probabilities, then subtract the overlap so it is not counted twice.', `${a / 100} + ${b / 100} − ${both / 100} = ${(a + b - both) / 100}.`); }},
  {id:'m12_z', t:'z-scores and the normal curve', std:'S-ID.4',
    learn:'A z-score tells how many standard deviations a value is from the mean: z = (x − mean) ÷ SD. In a normal distribution, about 68% of values are within 1 SD, 95% within 2 SD and 99.7% within 3 SD (the empirical rule).',
    ex:'Mean 70, SD 5, score 80: z = 10 ÷ 5 = 2. About 95% of scores are between 60 and 80.',
    gen(){ const mu = 5 * KR(8, 20), sd = KP([2, 4, 5, 8, 10, 12, 15]), z = KP([-2.5, -2, -1.5, -1, -0.5, 0.5, 1, 1.5, 2, 2.5, 3]), x = mu + z * sd;
      if (Math.random() < .6 && Number.isInteger(x)) return kTy(`Test scores have a mean of ${mu} and a standard deviation of ${sd}. What is the z-score of a score of ${x}?`, z, 'z = (score − mean) ÷ standard deviation.', `(${x} − ${mu}) ÷ ${sd} = ${kNeg(z)}.`);
      const k = KP([[1, '68%'], [2, '95%'], [3, '99.7%']]); return k12MC(`Heights are normally distributed with a mean of ${mu} cm and a standard deviation of ${sd} cm. About what percent of heights are between ${mu - k[0] * sd} cm and ${mu + k[0] * sd} cm?`, k[1], ['68%', '95%', '99.7%', '50%'].filter(v => v !== k[1]), 'How many standard deviations from the mean is each end? Then use the 68-95-99.7 rule.', `${mu - k[0] * sd} to ${mu + k[0] * sd} is within ${k[0]} standard deviation${k[0] > 1 ? 's' : ''} of the mean, which holds about ${k[1]} of values.`); }},
  {id:'m12_interest', t:'Compound interest', std:'A-SSE.3c',
    learn:'A = P(1 + r/n)' + kSup('nt') + ', where P is the starting amount, r the yearly rate as a decimal, n the number of times interest is added each year, and t the years. Simple interest (I = Prt) only earns on the original amount.',
    ex:'$1,000 at 6% compounded monthly for 2 years: 1000(1 + 0.005)' + kSup(24) + ' ≈ $1,127.16.',
    gen(){ const P = 500 * KR(2, 20), r = KP([2, 3, 4, 5, 6]), n = KP([[1, 'once a year'], [4, 'quarterly'], [12, 'monthly']]), t = KR(2, 6), A = Math.round(P * Math.pow(1 + r / 100 / n[0], n[0] * t) * 100), S = Math.round(P * (1 + r / 100 * t) * 100), Y = Math.round(P * Math.pow(1 + r / 100, t) * 100);
      return k12MC(`You deposit $${kN(P)} at ${r}% interest compounded ${n[1]}. About how much is in the account after ${t} years?`, kMoney(A), [kMoney(S), kMoney(n[0] === 1 ? A + 100 * KR(5, 30) : Y === A ? A + 1000 : Y), kMoney(Math.round(P * r / 100 * t * 100))], `Use A = P(1 + r/n)^(nt) with r = ${r / 100}, n = ${n[0]}, t = ${t}.`, `${kN(P)}(1 + ${r / 100}/${n[0]})${kSup(n[0] * t)} ≈ ${kMoney(A)}. (Simple interest would give only ${kMoney(S)}.)`); }},
  {id:'m12_series', t:'Arithmetic and geometric series', std:'A-SSE.4',
    learn:'An arithmetic series adds terms of an arithmetic sequence: Sₙ = n(a₁ + aₙ) ÷ 2. A geometric series: Sₙ = a₁(1 − r' + kSup('n') + ') ÷ (1 − r), for r ≠ 1.',
    ex:'1 + 2 + ... + 100 = 100 × 101 ÷ 2 = 5,050. 3 + 6 + 12 + 24 + 48 = 3(1 − 2' + kSup(5) + ')/(1 − 2) = 93.',
    gen(){ if (Math.random() < .5) { const a = KR(1, 15), d = KR(1, 6), n = KR(8, 30), l = a + (n - 1) * d; return kTy(`Find the sum of the arithmetic series ${a} + ${a + d} + ${a + 2 * d} + ... + ${l} (${n} terms).`, n * (a + l) / 2, 'Sum = number of terms × (first + last) ÷ 2.', `${n} × (${a} + ${l}) ÷ 2 = ${kN(n * (a + l) / 2)}.`); }
      const a = KR(1, 5), r = KP([2, 3]), n = KR(4, r === 2 ? 8 : 6), S = a * (Math.pow(r, n) - 1) / (r - 1); return kTy(`Find the sum of the first ${n} terms of the geometric series ${a} + ${a * r} + ${a * r * r} + ...`, S, 'Sum = a₁(1 − rⁿ) ÷ (1 − r).', `${a}(1 − ${r}${kSup(n)}) ÷ (1 − ${r}) = ${kN(S)}.`); }},
  {id:'m12_vec', t:'Vectors', std:'N-VM.4',
    learn:'A vector ⟨a, b⟩ has a direction and a length (magnitude). Magnitude = √(a' + kSup(2) + ' + b' + kSup(2) + '). Add vectors by adding matching parts. A scalar times a vector multiplies each part.',
    ex:'⟨3, 4⟩ has magnitude 5. ⟨1, 2⟩ + ⟨4, −1⟩ = ⟨5, 1⟩. 3⟨2, −1⟩ = ⟨6, −3⟩.',
    gen(){ const V = (a, b) => `⟨${kNeg(a)}, ${kNeg(b)}⟩`, k = KR(1, 3);
      if (k === 1) { const t = KP([[3, 4, 5], [6, 8, 10], [5, 12, 13], [8, 15, 17]]), sa = KP([1, -1]), sb = KP([1, -1]); return kTy(`What is the magnitude of ${V(sa * t[0], sb * t[1])}?`, t[2], 'Square each part, add, then take the square root.', `√(${t[0] * t[0]} + ${t[1] * t[1]}) = √${t[2] * t[2]} = ${t[2]}.`); }
      const a = KR(-8, 8), b = KR(-8, 8), c = KR(-8, 8), d = KR(-8, 8);
      if (k === 2) return k12MC(`${V(a, b)} + ${V(c, d)} = ?`, V(a + c, b + d), [V(a - c, b - d), V(a * c, b * d), V(a + b, c + d)], 'Add the first parts together and the second parts together.', `⟨${kNeg(a)} + ${kPar(c)}, ${kNeg(b)} + ${kPar(d)}⟩ = ${V(a + c, b + d)}.`);
      const s = kNZ(-5, 5); return k12MC(`${kNeg(s)}${V(a, b)} = ?`, V(s * a, s * b), [V(s * a, b), V(s + a, s + b), V(-s * a, -s * b)], 'Multiply each part by the scalar.', `${V(s * a, s * b)}.`); }},
  {id:'m12_expeq', t:'Solve exponential and logarithmic equations', std:'F-LE.4',
    learn:'If both sides have the same base, set the exponents equal. To solve log' + '<sub>b</sub>' + '(x) = k, rewrite it as x = b' + kSup('k') + '. When bases do not match, take a logarithm of both sides.',
    ex:'3' + kSup('x + 1') + ' = 81 = 3' + kSup(4) + ', so x + 1 = 4 and x = 3. log<sub>2</sub>(x) = 5 means x = 32.',
    gen(){ if (Math.random() < .5) { const b = KP([2, 3, 5]), m = KR(2, b === 2 ? 7 : 4), c = KR(-3, 3), x = m - c; return kTy(`Solve: ${b}${kSup(c ? `x ${c < 0 ? '−' : '+'} ${Math.abs(c)}` : 'x')} = ${kN(Math.pow(b, m))}`, x, `Write ${kN(Math.pow(b, m))} as a power of ${b}, then set the exponents equal.`, `${kN(Math.pow(b, m))} = ${b}${kSup(m)}, so x ${c ? (c < 0 ? '− ' : '+ ') + Math.abs(c) + ' ' : ''}= ${m} and x = ${kNeg(x)}.`); }
      const b = KP([2, 3, 10]), k = KR(2, b === 10 ? 4 : 5); return kTy(`Solve: log<sub>${b}</sub>(x) = ${k}`, Math.pow(b, k), 'Rewrite in exponential form: x = base^k.', `x = ${b}${kSup(k)} = ${kN(Math.pow(b, k))}.`, {say:`log base ${b} of x equals ${k}`}); }}
];
