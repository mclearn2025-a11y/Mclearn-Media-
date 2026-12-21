/* ===================== K-12 learning games: content (k12gamedata.js) =====================
   Sort It rules and Memory Match pairs for four grade bands, across math, English, science and social studies.
   Band 0 = K-2, 1 = grades 3-5, 2 = grades 6-8, 3 = grades 9-12.
   Sort It rule: {s:subject, t:'Tap every ...', yes:[...], no:[...]} or {s, t, gen()} returning {yes, no}.
   Every item is checked: an item is in yes only if it always fits the rule.
   Match set: {s, t:title, a:label for left side, b:label for right side, p:[[left, right], ...]} or gen(). */
const K12_SUBJ = {math:'Math', ela:'English', sci:'Science', soc:'Social studies'};
const k12Band = g => g === 'K' || +g <= 2 ? 0 : +g <= 5 ? 1 : +g <= 8 ? 2 : 3;
const k12Nums = (lo, hi, n) => { const s = new Set(); while (s.size < n) s.add(KR(lo, hi)); return [...s]; };
const k12IsPrime = n => { if (n < 2) return false; for (let i = 2; i * i <= n; i++) if (n % i === 0) return false; return true; };

const K12_SORT = [
  /* ---------- K-2 ---------- */
  [{s:'math', t:'Tap every even number', gen(){ const a = k12Nums(1, 30, 12); return {yes:a.filter(n => n % 2 === 0), no:a.filter(n => n % 2)}; }},
   {s:'math', t:'Tap every number greater than 50', gen(){ const a = k12Nums(10, 99, 12); if (!a.some(n => n > 50)) a[0] = 77; return {yes:a.filter(n => n > 50), no:a.filter(n => n <= 50)}; }},
   {s:'math', t:'Tap every sum that equals 10', gen(){ const y = [], n = []; for (let i = 0; i < 5; i++) { const a = KR(0, 10); y.push(`${a} + ${10 - a}`); }
     while (n.length < 7) { const a = KR(0, 9), b = KR(0, 9); if (a + b !== 10) n.push(`${a} + ${b}`); } return {yes:[...new Set(y)], no:[...new Set(n)]}; }},
   {s:'math', t:'Tap every shape with 4 sides', yes:['square', 'rectangle', 'rhombus', 'trapezoid'], no:['triangle', 'circle', 'pentagon', 'hexagon', 'oval', 'octagon']},
   {s:'ela', t:'Tap every word that rhymes with cat', yes:['hat', 'bat', 'mat', 'sat', 'rat', 'flat'], no:['cut', 'dog', 'cap', 'top', 'can', 'kit']},
   {s:'ela', t:'Tap every naming word (noun)', yes:['dog', 'teacher', 'apple', 'park', 'ball', 'house'], no:['run', 'happy', 'jump', 'quickly', 'big', 'sing']},
   {s:'ela', t:'Tap every action word (verb)', yes:['run', 'jump', 'eat', 'swim', 'read', 'sing'], no:['cat', 'blue', 'tree', 'soft', 'chair', 'tall']},
   {s:'ela', t:'Tap every word with a long a sound', yes:['cake', 'rain', 'day', 'gate', 'play', 'tail'], no:['cat', 'hat', 'map', 'bag', 'ran', 'hand']},
   {s:'sci', t:'Tap every living thing', yes:['tree', 'dog', 'mushroom', 'bird', 'grass', 'fish'], no:['rock', 'water', 'chair', 'cloud', 'car', 'sand']},
   {s:'sci', t:'Tap every animal that can fly', yes:['eagle', 'bat', 'bee', 'butterfly', 'owl', 'duck'], no:['penguin', 'dog', 'snake', 'cow', 'ostrich', 'fish']},
   {s:'sci', t:'Tap everything that is a solid', yes:['ice cube', 'rock', 'pencil', 'apple', 'book', 'spoon'], no:['milk', 'juice', 'air', 'steam', 'rain', 'water']},
   {s:'soc', t:'Tap every community helper', yes:['firefighter', 'nurse', 'teacher', 'police officer', 'mail carrier', 'doctor'], no:['robot toy', 'cloud', 'tree', 'bicycle', 'puppy', 'rainbow']},
   {s:'soc', t:'Tap every need (not a want)', yes:['water', 'food', 'shelter', 'clothing'], no:['video game', 'candy', 'toy car', 'skateboard', 'movie ticket', 'stickers']}],
  /* ---------- 3-5 ---------- */
  [{s:'math', t:'Tap every multiple of 3', gen(){ const a = k12Nums(2, 40, 12); if (!a.some(n => n % 3 === 0)) a[0] = 21; return {yes:a.filter(n => n % 3 === 0), no:a.filter(n => n % 3)}; }},
   {s:'math', t:'Tap every fraction equal to 1/2', yes:['2/4', '3/6', '4/8', '5/10', '6/12', '50/100'], no:['1/3', '2/3', '3/4', '2/5', '4/6', '5/8']},
   {s:'math', t:'Tap every product greater than 40', gen(){ const y = [], n = []; let t = 0; while ((y.length < 5 || n.length < 7) && t++ < 400) { const a = KR(2, 10), b = KR(2, 10), s = `${a} × ${b}`; if (a * b > 40) { if (y.length < 5 && !y.includes(s)) y.push(s); } else if (n.length < 7 && !n.includes(s)) n.push(s); } return {yes:y, no:n}; }},
   {s:'math', t:'Tap every prime number', gen(){ const a = k12Nums(2, 50, 12); if (!a.some(k12IsPrime)) a[0] = 13; return {yes:a.filter(k12IsPrime), no:a.filter(n => !k12IsPrime(n))}; }},
   {s:'ela', t:'Tap every adjective (describing word)', yes:['shiny', 'enormous', 'gentle', 'brave', 'purple', 'noisy'], no:['quickly', 'jump', 'table', 'under', 'they', 'river']},
   {s:'ela', t:'Tap every word with a prefix that means "not"', yes:['unhappy', 'impossible', 'dislike', 'incorrect', 'unfair', 'nonsense'], no:['repeat', 'preview', 'under', 'invite', 'uncle', 'display']},
   {s:'ela', t:'Tap every word that means the same as "happy"', yes:['glad', 'joyful', 'cheerful', 'delighted', 'pleased'], no:['angry', 'gloomy', 'tired', 'nervous', 'bored', 'upset']},
   {s:'sci', t:'Tap every mammal', yes:['whale', 'bat', 'dolphin', 'human', 'horse', 'mouse'], no:['shark', 'penguin', 'frog', 'snake', 'salmon', 'turtle']},
   {s:'sci', t:'Tap every planet', yes:['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune'], no:['the Moon', 'the Sun', 'Pluto', 'Polaris', 'Halley\'s Comet', 'Orion']},
   {s:'sci', t:'Tap every renewable energy source', yes:['solar', 'wind', 'hydroelectric', 'geothermal'], no:['coal', 'oil', 'natural gas', 'gasoline', 'propane']},
   {s:'sci', t:'Tap every change that is physical (not chemical)', yes:['melting ice', 'cutting paper', 'boiling water', 'dissolving sugar', 'breaking glass'], no:['burning wood', 'rusting iron', 'baking a cake', 'rotting fruit', 'frying an egg']},
   {s:'soc', t:'Tap every continent', yes:['Africa', 'Asia', 'Europe', 'Antarctica', 'Australia', 'North America', 'South America'], no:['Greenland', 'Pacific', 'Mexico', 'Canada', 'Brazil']},
   {s:'soc', t:'Tap every ocean', yes:['Pacific', 'Atlantic', 'Indian', 'Arctic', 'Southern'], no:['Mediterranean', 'Mississippi', 'Lake Superior', 'Amazon', 'Nile', 'Gulf of Mexico']},
   {s:'soc', t:'Tap every one of the original 13 colonies', yes:['Virginia', 'Massachusetts', 'New York', 'Georgia', 'Pennsylvania', 'Maryland'], no:['Texas', 'Ohio', 'Florida', 'California', 'Vermont', 'Maine']}],
  /* ---------- 6-8 ---------- */
  [{s:'math', t:'Tap every negative number', gen(){ const a = k12Nums(-20, 20, 12).filter(n => n !== 0); if (!a.some(n => n < 0)) a[0] = -7; return {yes:a.filter(n => n < 0).map(kNeg), no:a.filter(n => n > 0).map(String)}; }},
   {s:'math', t:'Tap every value that is a solution of x + 4 > 10', gen(){ const a = k12Nums(-3, 15, 12); if (!a.some(n => n > 6)) a[0] = 9; return {yes:a.filter(n => n + 4 > 10).map(kNeg), no:a.filter(n => n + 4 <= 10).map(kNeg)}; }},
   {s:'math', t:'Tap every perfect square', yes:['1', '4', '9', '16', '25', '36', '49', '64', '81', '100', '121', '144'], no:['2', '8', '12', '18', '20', '24', '32', '45', '50', '75', '90', '99']},
   {s:'math', t:'Tap every rational number', yes:['3/4', '−5', '0.25', '2', '0.333...', '√9', '−1/2'], no:['π', '√2', '√5', '√10']},
   {s:'ela', t:'Tap every pronoun', yes:['she', 'they', 'him', 'we', 'its', 'myself'], no:['quickly', 'mother', 'because', 'under', 'bright', 'Jordan']},
   {s:'ela', t:'Tap every word built on the root "port" (carry)', yes:['transport', 'portable', 'import', 'export', 'porter'], no:['pottery', 'poster', 'pocket', 'opera', 'polite']},
   {s:'ela', t:'Tap every coordinating conjunction (FANBOYS)', yes:['for', 'and', 'nor', 'but', 'or', 'yet', 'so'], no:['because', 'although', 'while', 'since', 'unless', 'if']},
   {s:'sci', t:'Tap every part of a plant cell (not found in animal cells)', yes:['cell wall', 'chloroplast', 'large central vacuole'], no:['nucleus', 'cell membrane', 'mitochondria', 'cytoplasm', 'ribosome']},
   {s:'sci', t:'Tap every element (not a compound)', yes:['oxygen', 'gold', 'iron', 'helium', 'carbon', 'neon'], no:['water', 'salt', 'carbon dioxide', 'sugar', 'rust', 'ammonia']},
   {s:'sci', t:'Tap every producer', yes:['grass', 'oak tree', 'algae', 'sunflower', 'phytoplankton'], no:['rabbit', 'hawk', 'mushroom', 'deer', 'lion', 'earthworm']},
   {s:'sci', t:'Tap every renewable resource', yes:['sunlight', 'wind', 'trees', 'fresh water', 'fish'], no:['coal', 'oil', 'natural gas', 'uranium', 'copper']},
   {s:'soc', t:'Tap every power of Congress', yes:['make laws', 'declare war', 'collect taxes', 'coin money', 'approve treaties (Senate)'], no:['veto bills', 'command the military', 'interpret the Constitution', 'appoint judges', 'pardon crimes']},
   {s:'soc', t:'Tap every country in South America', yes:['Brazil', 'Argentina', 'Peru', 'Chile', 'Colombia', 'Venezuela'], no:['Mexico', 'Spain', 'Cuba', 'Panama', 'Portugal', 'Guatemala']},
   {s:'soc', t:'Tap every right in the First Amendment', yes:['freedom of speech', 'freedom of religion', 'freedom of the press', 'right to assemble', 'right to petition'], no:['right to bear arms', 'right to a jury trial', 'right to vote at 18', 'protection from unreasonable searches']}],
  /* ---------- 9-12 ---------- */
  [{s:'math', t:'Tap every function that is linear', yes:['y = 3x + 2', 'y = −x', 'y = 5', 'y = x/2 − 1', '2x + y = 7'], no:['y = x²', 'y = 2^x', 'y = 1/x', 'y = √x', 'y = |x|']},
   {s:'math', t:'Tap every equation whose solution is x = 3', yes:['2x = 6', 'x + 5 = 8', '3x − 1 = 8', 'x/3 = 1', '4x = 12', '9 − x = 6'], no:['x − 3 = 3', '2x = 3', 'x + 3 = 0', '5x = 10', 'x/2 = 3']},
   {s:'math', t:'Tap every irrational number', yes:['π', '√2', '√3', 'e', '√7'], no:['√16', '2/3', '0.75', '−4', '1.5', '√25']},
   {s:'ela', t:'Tap every example of figurative language', yes:['Time is a thief.', 'Her smile was as bright as the sun.', 'The wind whispered.', 'I\'ve told you a million times.'], no:['The car is red.', 'She walked to school.', 'It rained on Tuesday.', 'The door was locked.']},
   {s:'ela', t:'Tap every word that is spelled correctly', yes:['necessary', 'separate', 'definitely', 'occurred', 'rhythm'], no:['neccessary', 'seperate', 'definately', 'occured', 'rythm']},
   {s:'sci', t:'Tap every noble gas', yes:['helium', 'neon', 'argon', 'krypton', 'xenon', 'radon'], no:['hydrogen', 'oxygen', 'nitrogen', 'chlorine', 'fluorine', 'sodium']},
   {s:'sci', t:'Tap every vector quantity', yes:['velocity', 'acceleration', 'force', 'displacement', 'momentum'], no:['speed', 'mass', 'temperature', 'time', 'energy', 'distance']},
   {s:'sci', t:'Tap every organelle', yes:['mitochondrion', 'ribosome', 'Golgi apparatus', 'nucleus', 'chloroplast', 'lysosome'], no:['neuron', 'tissue', 'organ', 'protein', 'glucose', 'enzyme']},
   {s:'soc', t:'Tap every power of the President', yes:['veto bills', 'command the armed forces', 'make treaties (with Senate approval)', 'appoint federal judges', 'grant pardons'], no:['declare war', 'pass laws', 'collect taxes', 'impeach officials', 'coin money']},
   {s:'soc', t:'Tap every amendment that expanded voting rights', yes:['15th (race)', '19th (women)', '24th (no poll taxes)', '26th (age 18)'], no:['1st (speech)', '2nd (arms)', '13th (ended slavery)', '18th (prohibition)', '22nd (term limits)']},
   {s:'soc', t:'Tap every cause of World War I', yes:['militarism', 'alliances', 'imperialism', 'nationalism', 'assassination of Archduke Franz Ferdinand'], no:['the Great Depression', 'the attack on Pearl Harbor', 'the Cold War', 'the fall of the Berlin Wall']}]
];

const K12_MATCH = [
  /* ---------- K-2 ---------- */
  [{s:'math', t:'Add it up', a:'Problem', b:'Sum', gen(){ const p = [], seen = new Set(); while (p.length < 6) { const s = KR(2, 12); if (seen.has(s)) continue; seen.add(s); const a = KR(1, s - 1); p.push([`${a} + ${s - a}`, String(s)]); } return p; }},
   {s:'ela', t:'Opposites', a:'Word', b:'Opposite', p:[['hot', 'cold'], ['up', 'down'], ['big', 'small'], ['happy', 'sad'], ['fast', 'slow'], ['day', 'night'], ['open', 'closed'], ['wet', 'dry']]},
   {s:'ela', t:'Rhyme time', a:'Word', b:'Rhymes with', p:[['cat', 'hat'], ['dog', 'log'], ['bee', 'tree'], ['cake', 'lake'], ['star', 'car'], ['bug', 'rug'], ['ring', 'king'], ['goat', 'boat']]},
   {s:'sci', t:'Animal babies', a:'Animal', b:'Baby', p:[['cow', 'calf'], ['dog', 'puppy'], ['cat', 'kitten'], ['sheep', 'lamb'], ['horse', 'foal'], ['frog', 'tadpole'], ['duck', 'duckling'], ['bear', 'cub'], ['kangaroo', 'joey']]},
   {s:'sci', t:'Where animals live', a:'Animal', b:'Home', p:[['bird', 'nest'], ['bee', 'hive'], ['fish', 'pond'], ['spider', 'web'], ['rabbit', 'burrow'], ['beaver', 'lodge'], ['camel', 'desert']]},
   {s:'soc', t:'Community helpers', a:'Helper', b:'Job', p:[['firefighter', 'puts out fires'], ['doctor', 'helps sick people'], ['teacher', 'helps us learn'], ['mail carrier', 'brings letters'], ['farmer', 'grows food'], ['police officer', 'keeps us safe']]}],
  /* ---------- 3-5 ---------- */
  [{s:'math', t:'Times tables', a:'Problem', b:'Product', gen(){ const p = [], seen = new Set(); while (p.length < 6) { const a = KR(2, 12), b = KR(2, 12); if (seen.has(a * b)) continue; seen.add(a * b); p.push([`${a} × ${b}`, String(a * b)]); } return p; }},
   {s:'math', t:'Fractions and decimals', a:'Fraction', b:'Decimal', p:[['1/2', '0.5'], ['1/4', '0.25'], ['3/4', '0.75'], ['1/10', '0.1'], ['1/5', '0.2'], ['3/10', '0.3'], ['1/100', '0.01'], ['2/5', '0.4']]},
   {s:'ela', t:'Synonyms', a:'Word', b:'Means the same', p:[['big', 'large'], ['quick', 'fast'], ['begin', 'start'], ['shut', 'close'], ['tiny', 'small'], ['smart', 'clever'], ['scared', 'afraid'], ['yell', 'shout']]},
   {s:'ela', t:'Prefixes', a:'Prefix', b:'Meaning', p:[['un-', 'not'], ['re-', 'again'], ['pre-', 'before'], ['mis-', 'wrongly'], ['dis-', 'opposite of'], ['sub-', 'under'], ['tri-', 'three']]},
   {s:'sci', t:'Planets', a:'Planet', b:'Fact', p:[['Mercury', 'closest to the Sun'], ['Venus', 'hottest planet'], ['Earth', 'has liquid oceans'], ['Mars', 'the Red Planet'], ['Jupiter', 'largest planet'], ['Saturn', 'famous bright rings']]},
   {s:'sci', t:'States of water', a:'Change', b:'Name', p:[['solid to liquid', 'melting'], ['liquid to solid', 'freezing'], ['liquid to gas', 'evaporation'], ['gas to liquid', 'condensation'], ['water falling from clouds', 'precipitation']]},
   {s:'soc', t:'Branches of government', a:'Branch', b:'Job', p:[['legislative', 'makes laws'], ['executive', 'carries out laws'], ['judicial', 'interprets laws'], ['Congress', 'legislative branch'], ['President', 'executive branch'], ['Supreme Court', 'judicial branch']]},
   {s:'soc', t:'Explorers', a:'Explorer', b:'Known for', p:[['Christopher Columbus', 'reached the Caribbean in 1492'], ['Ferdinand Magellan', 'expedition first to sail around the world'], ['Lewis and Clark', 'explored the Louisiana Purchase'], ['Sacagawea', 'guided Lewis and Clark'], ['Neil Armstrong', 'first person on the Moon']]}],
  /* ---------- 6-8 ---------- */
  [{s:'math', t:'Percents', a:'Fraction', b:'Percent', p:[['1/2', '50%'], ['1/4', '25%'], ['3/4', '75%'], ['1/5', '20%'], ['1/10', '10%'], ['2/5', '40%'], ['1/8', '12.5%'], ['3/5', '60%']]},
   {s:'math', t:'Squares and roots', a:'Square root', b:'Value', p:[['√16', '4'], ['√25', '5'], ['√49', '7'], ['√64', '8'], ['√81', '9'], ['√100', '10'], ['√144', '12'], ['√36', '6']]},
   {s:'ela', t:'Greek and Latin roots', a:'Root', b:'Meaning', p:[['bio', 'life'], ['geo', 'earth'], ['graph', 'write'], ['tele', 'far'], ['phon', 'sound'], ['aud', 'hear'], ['vis', 'see'], ['dict', 'say']]},
   {s:'ela', t:'Figurative language', a:'Example', b:'Type', p:[['as fast as lightning', 'simile'], ['The classroom was a zoo.', 'metaphor'], ['The leaves danced.', 'personification'], ['buzz, sizzle, pop', 'onomatopoeia'], ['I\'m so hungry I could eat a horse.', 'hyperbole'], ['Sally sells seashells', 'alliteration']]},
   {s:'sci', t:'Cell parts', a:'Organelle', b:'Job', p:[['nucleus', 'holds DNA, controls the cell'], ['mitochondria', 'releases energy from food'], ['cell membrane', 'controls what enters and leaves'], ['chloroplast', 'makes food from sunlight'], ['ribosome', 'makes proteins'], ['cell wall', 'supports a plant cell']]},
   {s:'sci', t:'Element symbols', a:'Element', b:'Symbol', p:[['hydrogen', 'H'], ['oxygen', 'O'], ['carbon', 'C'], ['sodium', 'Na'], ['iron', 'Fe'], ['gold', 'Au'], ['silver', 'Ag'], ['potassium', 'K']]},
   {s:'soc', t:'State capitals', a:'State', b:'Capital', p:[['Mississippi', 'Jackson'], ['Texas', 'Austin'], ['California', 'Sacramento'], ['New York', 'Albany'], ['Florida', 'Tallahassee'], ['Georgia', 'Atlanta'], ['Illinois', 'Springfield'], ['Louisiana', 'Baton Rouge'], ['Alabama', 'Montgomery'], ['Ohio', 'Columbus']]},
   {s:'soc', t:'Founding documents', a:'Document', b:'What it did', p:[['Declaration of Independence', 'announced the colonies\' break from Britain (1776)'], ['Articles of Confederation', 'first plan of U.S. government'], ['U.S. Constitution', 'set up the federal government (1787)'], ['Bill of Rights', 'first ten amendments'], ['Emancipation Proclamation', 'declared enslaved people in Confederate states free (1863)']]}],
  /* ---------- 9-12 ---------- */
  [{s:'math', t:'Solve for x', a:'Equation', b:'x', gen(){ const p = [], seen = new Set(); while (p.length < 6) { const x = KR(-9, 12), a = KR(2, 9), b = KR(-15, 15); if (seen.has(x)) continue; seen.add(x); p.push([`${a}x ${b < 0 ? '−' : '+'} ${Math.abs(b)} = ${kNeg(a * x + b)}`, kNeg(x)]); } return p; }},
   {s:'math', t:'Function families', a:'Equation', b:'Family', p:[['y = 2x + 1', 'linear'], ['y = x²', 'quadratic'], ['y = 2^x', 'exponential'], ['y = |x|', 'absolute value'], ['y = √x', 'square root'], ['y = 1/x', 'rational'], ['y = log x', 'logarithmic']]},
   {s:'ela', t:'Rhetorical appeals and devices', a:'Term', b:'Meaning', p:[['ethos', 'appeal to credibility'], ['pathos', 'appeal to emotion'], ['logos', 'appeal to logic'], ['irony', 'the opposite of what is expected'], ['allusion', 'reference to a known work or event'], ['foreshadowing', 'hint of what comes later']]},
   {s:'sci', t:'Element symbols', a:'Element', b:'Symbol', p:[['lead', 'Pb'], ['copper', 'Cu'], ['mercury', 'Hg'], ['tin', 'Sn'], ['chlorine', 'Cl'], ['calcium', 'Ca'], ['helium', 'He'], ['nitrogen', 'N'], ['potassium', 'K']]},
   {s:'sci', t:'Physics formulas', a:'Quantity', b:'Formula', p:[['force', 'F = ma'], ['speed', 'v = d/t'], ['momentum', 'p = mv'], ['weight', 'W = mg'], ['density', 'ρ = m/V'], ['work', 'W = Fd'], ['Ohm\'s law', 'V = IR']]},
   {s:'soc', t:'Amendments', a:'Amendment', b:'What it does', p:[['1st', 'speech, religion, press, assembly, petition'], ['2nd', 'right to bear arms'], ['4th', 'no unreasonable searches'], ['5th', 'no self-incrimination; due process'], ['13th', 'abolished slavery'], ['14th', 'citizenship; equal protection'], ['19th', 'women\'s right to vote'], ['26th', 'voting age 18']]},
   {s:'soc', t:'Landmark Supreme Court cases', a:'Case', b:'Decided', p:[['Marbury v. Madison (1803)', 'judicial review'], ['Brown v. Board of Education (1954)', 'school segregation unconstitutional'], ['Miranda v. Arizona (1966)', 'police must state your rights'], ['Gideon v. Wainwright (1963)', 'right to a lawyer in criminal cases'], ['Tinker v. Des Moines (1969)', 'students keep free speech at school']]},
   {s:'soc', t:'Economics terms', a:'Term', b:'Meaning', p:[['supply', 'how much producers offer'], ['demand', 'how much buyers want'], ['inflation', 'rising general prices'], ['GDP', 'value of all goods and services produced'], ['opportunity cost', 'the next best choice given up'], ['scarcity', 'limited resources, unlimited wants']]}]
];
