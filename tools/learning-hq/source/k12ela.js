/* ===================== K-12 Practice Center: reading and English skills, K to grade 5 (k12ela.js) =====================
   Same skill format as k12math.js. Two kinds of question sources:
   - gen(): builds a question from a word table (rhymes, sight words, plurals...), so practice varies.
   - bank: [[question, right answer, [wrong answers], why], ...]; the engine draws up to 10 without repeats.
   - read: [{title, text, qs:[[question, right, [wrong], why], ...]}]: reading passages; the engine shows the
     passage above each of its questions. All passages are original McLearn writing.
   An item with hear:'word' hides the word and reads it aloud (sight words), with a "show the word" fallback.
   Codes are Common Core English Language Arts standards (RF = foundational skills, L = language,
   RL = reading literature, RI = reading informational text). Sight word lists are the public-domain Dolch lists. */
const K12E = {};
const kQ = (q, right, wrong, why, extra) => Object.assign({q, ch:[right].concat(KSH(wrong).filter(w => w !== right)).slice(0, 4), why, hint:extra && extra.hint || ''}, extra || {});
const kB = s => `<b class="k12-w">${s}</b>`;

/* ---------- Word tables ---------- */
const KE_SOUNDS = {b:['ball', 'bat', 'bus', 'bee', 'bear', 'book'], d:['dog', 'duck', 'door', 'doll'], f:['fish', 'fox', 'fan', 'frog'], h:['hat', 'horse', 'house', 'hen'], l:['lion', 'leaf', 'lamp', 'lemon'],
  m:['moon', 'mouse', 'milk', 'map'], n:['nest', 'nose', 'nut', 'net'], p:['pig', 'pen', 'pear', 'pizza'], r:['rabbit', 'ring', 'rain', 'rose'], s:['sun', 'sock', 'seal', 'soap'], t:['tiger', 'tent', 'toe', 'top'],
  w:['web', 'worm', 'window', 'wagon'], z:['zebra', 'zipper', 'zoo'], k:['cat', 'cake', 'kite', 'key', 'car']};
const KE_RHYME = [['cat', 'hat', 'bat', 'mat', 'rat', 'sat'], ['dog', 'log', 'frog', 'jog'], ['bug', 'rug', 'hug', 'mug'], ['hen', 'pen', 'ten', 'men'], ['pig', 'wig', 'dig', 'big'], ['top', 'hop', 'mop', 'pop'],
  ['sun', 'run', 'fun', 'bun'], ['cake', 'lake', 'bake', 'rake'], ['ring', 'sing', 'king', 'wing'], ['bell', 'shell', 'well', 'tell'], ['star', 'car', 'jar', 'far'], ['bee', 'tree', 'see', 'three'], ['goat', 'boat', 'coat', 'float']];
const KE_DOLCH_PP = ['a', 'and', 'away', 'big', 'blue', 'can', 'come', 'down', 'find', 'for', 'funny', 'go', 'help', 'here', 'I', 'in', 'is', 'it', 'jump', 'little', 'look', 'make', 'me', 'my', 'not', 'one', 'play', 'red', 'run', 'said', 'see', 'the', 'three', 'to', 'two', 'up', 'we', 'where', 'yellow', 'you'];
const KE_DOLCH_1 = ['after', 'again', 'an', 'any', 'as', 'ask', 'by', 'could', 'every', 'fly', 'from', 'give', 'going', 'had', 'has', 'her', 'him', 'his', 'how', 'just', 'know', 'let', 'live', 'may', 'of', 'old', 'once', 'open', 'over', 'put', 'round', 'some', 'stop', 'take', 'thank', 'them', 'then', 'think', 'walk', 'were', 'when'];
const KE_SYL = [['cat', 1], ['dog', 1], ['sun', 1], ['fish', 1], ['ball', 1], ['tree', 1], ['apple', 2], ['tiger', 2], ['rabbit', 2], ['pencil', 2], ['window', 2], ['table', 2], ['monkey', 2], ['pizza', 2],
  ['banana', 3], ['butterfly', 3], ['elephant', 3], ['dinosaur', 3], ['umbrella', 3], ['kangaroo', 3], ['computer', 3], ['tomato', 3], ['watermelon', 4], ['caterpillar', 4], ['alligator', 4], ['helicopter', 4]];
const KE_CVC = [['🐱', 'cat', 'cot', 'cut'], ['🐶', 'dog', 'dig', 'dug'], ['🐷', 'pig', 'peg', 'pug'], ['☀️', 'sun', 'sin', 'son'], ['🛏️', 'bed', 'bad', 'bud'], ['🐛', 'bug', 'bag', 'big'], ['🦊', 'fox', 'fix', 'fax'],
  ['🎩', 'hat', 'hit', 'hut'], ['🗺️', 'map', 'mop', 'mup'], ['🧢', 'cap', 'cup', 'cop'], ['🖊️', 'pen', 'pan', 'pin'], ['🐀', 'rat', 'rot', 'rut'], ['🚌', 'bus', 'bas', 'bis'], ['🔟', 'ten', 'tin', 'tan'], ['🕸️', 'web', 'wab', 'wib'], ['🦇', 'bat', 'bit', 'but']];
const KE_CONFUSE = {b:'dpq', d:'bpq', p:'qbd', q:'pgd', m:'nwu', n:'mhu', u:'nvw', i:'ljt', l:'itj', a:'eoc', e:'aoc', g:'qjy', h:'nkb', t:'fil', f:'tkl', r:'nvm', y:'gvj', w:'mvu', s:'zcx', c:'eoa', o:'aec', k:'hxl', v:'uwy', j:'igy', x:'kzv', z:'sxn'};

/* ===== Kindergarten ===== */
K12E.K = [
  {id:'ek_letters', t:'Uppercase and lowercase letters', std:'RF.K.1d',
    learn:'Every letter has two forms: an uppercase (capital) letter and a lowercase letter. Some look alike (C and c, S and s). Some look very different (A and a, G and g). Watch out for b, d, p and q: they face different ways.',
    ex:'The lowercase form of B is b. The uppercase form of g is G.',
    gen(){ const L = KP(Object.keys(KE_CONFUSE)), up = Math.random() < .6;
      return up ? kQ(`Which is the lowercase form of the letter ${kB(L.toUpperCase())}?`, L, KE_CONFUSE[L].split(''), `The lowercase form of ${L.toUpperCase()} is ${L}.`, {hint:'Picture the alphabet chart. Which small letter goes with this big letter?', say:`Which is the lowercase form of the letter ${L.toUpperCase()}?`})
        : kQ(`Which is the uppercase form of the letter ${kB(L)}?`, L.toUpperCase(), KE_CONFUSE[L].toUpperCase().split(''), `The uppercase form of ${L} is ${L.toUpperCase()}.`, {hint:'The uppercase letter is the big, capital letter.', say:`Which is the uppercase form of the letter ${L}?`}); }},
  {id:'ek_begin', t:'Beginning sounds', std:'RF.K.2d',
    learn:'Every word starts with a sound. Say the word slowly and listen to the very first sound. "Ball" starts with /b/, like "bat" and "bus".',
    ex:'Sun and sock start with the same sound: /s/.',
    gen(){ const ks = Object.keys(KE_SOUNDS), k = KP(ks), [w, r] = KSH(KE_SOUNDS[k]), others = KSH(ks.filter(x => x !== k)).slice(0, 3).map(x => KP(KE_SOUNDS[x]));
      return kQ(`Which word starts with the same sound as ${kB(w)}?`, r, others, `${w[0].toUpperCase() + w.slice(1)} and ${r} both start with the same first sound.`, {hint:'Say each word slowly. Listen only to the very first sound.', say:`Which word starts with the same sound as ${w}? ${[r].concat(others).join(', ')}`}); }},
  {id:'ek_rhyme', t:'Rhyming words', std:'RF.K.2a',
    learn:'Words rhyme when their ending sounds match: cat, hat, bat. The beginning sound changes, but the end stays the same.',
    ex:'Bug rhymes with rug and hug. Bug does not rhyme with bag.',
    gen(){ const f = KP(KE_RHYME), [w, r] = KSH(f), others = KSH(KE_RHYME.filter(x => x !== f)).slice(0, 3).map(x => KP(x));
      return kQ(`Which word rhymes with ${kB(w)}?`, r, others, `${w} and ${r} have the same ending sound, so they rhyme.`, {hint:'Say the words. Do the ends sound the same?', say:`Which word rhymes with ${w}?`}); }},
  {id:'ek_sight', t:'Sight words (pre-primer)', std:'RF.K.3c',
    learn:'Sight words are words we see all the time, like "the", "and" and "said". Many cannot be sounded out easily, so we learn to know them on sight. Listen to the word, then find it.',
    ex:'"The dog can run." The sight words are the and can.',
    gen(){ const [w, ...o] = KSH(KE_DOLCH_PP); return kQ('Listen, then tap the word you hear.', w, o.slice(0, 3), `The word was "${w}".`, {hear:w, hint:'Tap Hear the word again. Look at the first letter of each choice.'}); }},
  {id:'ek_syll', t:'Count syllables', std:'RF.K.2b',
    learn:'A syllable is a beat in a word. Clap as you say the word: "ti-ger" has 2 claps, so it has 2 syllables. "Ba-na-na" has 3.',
    ex:'Clap "el-e-phant": 3 syllables.',
    gen(){ const [w, n] = KP(KE_SYL); return kQ(`How many syllables (claps) are in ${kB(w)}?`, String(n), ['1', '2', '3', '4'].filter(x => x !== String(n)), `Clap it out: ${w} has ${n} syllable${n > 1 ? 's' : ''}.`, {keep:true, hint:'Say the word and clap for each beat.', say:`How many syllables are in ${w}?`}); }},
  {id:'ek_cvc', t:'Read short words', std:'RF.K.3b',
    learn:'Many short words have a consonant, a vowel and a consonant: c-a-t. Say each sound, then blend them: /c/ /a/ /t/, cat. The middle vowel changes the word: cat, cot, cut.',
    ex:'/p/ /i/ /g/ blends to pig.',
    gen(){ const [e, r, ...w] = KP(KE_CVC); return kQ('Which word names the picture?', r, w.concat([KP(KE_CVC.filter(x => x[1] !== r))[1]]), `The picture shows a ${r}: ${r.split('').join('-')}.`, {hint:'Say the sound of each letter, then blend them.', pic:`<div class="k12-pic big" role="img" aria-label="A picture of a ${r}"><span class="k12-em">${e}</span></div>`}); }},
  {id:'ek_listen', t:'Listen to a story', std:'RL.K.1',
    learn:'When you hear a story, think about who is in it, where it happens and what happens first, next and last. Asking questions helps you remember.',
    ex:'Who is in the story? Where are they? What happened?',
    read:[{title:'The Lost Mitten', text:'Mia had red mittens.\nOne day she lost a mitten in the snow.\nHer dog, Pip, sniffed and sniffed.\nPip dug in the snow and found the red mitten.\nMia gave Pip a big hug.', qs:[
      ['Who lost a mitten?', 'Mia', ['Pip', 'Mom', 'a cat'], 'The story says, "Mia had red mittens... she lost a mitten."'],
      ['What color were the mittens?', 'red', ['blue', 'green', 'yellow'], 'Mia had red mittens.'],
      ['Who found the mitten?', 'Pip the dog', ['Mia', 'a bird', 'Dad'], 'Pip dug in the snow and found it.'],
      ['What did Mia do at the end?', 'She hugged Pip.', ['She lost her hat.', 'She went to sleep.', 'She made a snowman.'], 'At the end, Mia gave Pip a big hug.']]},
     {title:'Ben Plants a Seed', text:'Ben put a seed in a cup of dirt.\nHe gave it water every day.\nThe sun shone on the cup.\nSoon a little green sprout came up.\nBen smiled. His plant was growing!', qs:[
      ['What did Ben put in the cup?', 'a seed', ['a rock', 'a toy', 'a bug'], 'Ben put a seed in a cup of dirt.'],
      ['What did Ben give the seed every day?', 'water', ['milk', 'juice', 'candy'], 'He gave it water every day.'],
      ['What came up out of the dirt?', 'a green sprout', ['a red flower', 'a worm', 'a tree'], 'A little green sprout came up.'],
      ['How did Ben feel at the end?', 'happy', ['sad', 'mad', 'scared'], 'Ben smiled, so he felt happy.']]}]}
];

/* ===== Grade 1 ===== */
const KE_SILENTE = [['cap', 'cape'], ['kit', 'kite'], ['hop', 'hope'], ['cub', 'cube'], ['tap', 'tape'], ['pin', 'pine'], ['not', 'note'], ['cut', 'cute'], ['man', 'mane'], ['rid', 'ride'], ['mad', 'made'], ['rob', 'robe'], ['tub', 'tube'], ['slid', 'slide'], ['hat', 'hate'], ['fin', 'fine'], ['can', 'cane']];
const KE_DIG = {sh:['ship', 'shoe', 'shell', 'sheep', 'shark'], ch:['chair', 'cheese', 'chick', 'chin', 'chip'], th:['thumb', 'three', 'think', 'thorn'], wh:['whale', 'wheel', 'whistle', 'white']};
const KE_NOUN = ['dog', 'ball', 'tree', 'mom', 'school', 'apple', 'car', 'book', 'bird', 'park', 'teacher', 'cup', 'house', 'baby'];
const KE_VERB = ['run', 'jump', 'eat', 'sing', 'swim', 'read', 'play', 'write', 'sleep', 'throw', 'climb', 'kick', 'dance', 'laugh'];
const KE_PLURAL = [['cat', 'cats'], ['box', 'boxes'], ['dish', 'dishes'], ['bus', 'buses'], ['fox', 'foxes'], ['dog', 'dogs'], ['wish', 'wishes'], ['bench', 'benches'], ['cup', 'cups'], ['glass', 'glasses'], ['hat', 'hats'], ['brush', 'brushes'], ['lunch', 'lunches'], ['bike', 'bikes']];
K12E['1'] = [
  {id:'e1_silente', t:'Short and long vowels (silent e)', std:'RF.1.3c',
    learn:'A short vowel sounds like the a in "cap". Add a silent e to the end and the vowel says its name: "cap" becomes "cape". The e makes no sound of its own.',
    ex:'kit + e = kite. hop + e = hope.',
    gen(){ const [s, l] = KP(KE_SILENTE), o = KSH(KE_SILENTE.filter(x => x[0] !== s));
      return Math.random() < .5 ? kQ(`Add a silent e to ${kB(s)}. What new word do you make?`, l, [s, o[0][1], s + s.slice(-1) + 'e'], `${s} + e = ${l}. The vowel now says its name.`, {hint:'The silent e makes the vowel say its own name.', say:`Add a silent e to ${s}. What new word do you make?`})
        : kQ('Which word has a LONG vowel sound (the vowel says its name)?', l, [s, o[0][0], o[1][0]], `${l} has a silent e, so the vowel says its name. The others have short vowels.`, {hint:'Look for the silent e at the end.'}); }},
  {id:'e1_digraph', t:'Letter teams: sh, ch, th, wh', std:'RF.1.3a',
    learn:'Some letter pairs make ONE new sound together. sh as in ship, ch as in chair, th as in thumb, wh as in whale.',
    ex:'"cheese" starts with ch. "shell" starts with sh.',
    gen(){ const ks = Object.keys(KE_DIG), k = KP(ks), w = KP(KE_DIG[k]);
      return Math.random() < .5 ? kQ(`Which word begins with ${kB(k)}?`, w, ks.filter(x => x !== k).map(x => KP(KE_DIG[x])), `${w} begins with ${k}.`, {hint:`Say the ${k} sound. Which word starts that way?`, say:`Which word begins with the sound ${k}?`})
        : kQ(`Which letters make the first sound in ${kB(w)}?`, k, ks.filter(x => x !== k), `${w} begins with ${k}.`, {keep:true, hint:'Say the word slowly. Listen to the first sound.', say:`Which letters make the first sound in ${w}?`}); }},
  {id:'e1_sight', t:'Sight words (first grade)', std:'RF.1.3g',
    learn:'These first-grade sight words appear in almost every book: could, were, when, once, know. Practice until you can read each one without sounding it out.',
    ex:'"Once upon a time" begins many stories.',
    gen(){ const [w, ...o] = KSH(KE_DOLCH_1); return kQ('Listen, then tap the word you hear.', w, o.slice(0, 3), `The word was "${w}".`, {hear:w, hint:'Tap Hear the word again. Look at the first and last letters.'}); }},
  {id:'e1_nounverb', t:'Nouns and verbs', std:'L.1.1',
    learn:'A noun names a person, place or thing: girl, park, ball. A verb is an action word: run, eat, jump. Ask: can you DO it? Then it is probably a verb.',
    ex:'In "The bird sings," bird is a noun and sings is a verb.',
    gen(){ const v = Math.random() < .5, [r] = KSH(v ? KE_VERB : KE_NOUN), w = KSH(v ? KE_NOUN : KE_VERB).slice(0, 3);
      return kQ(v ? 'Which word is a VERB (an action word)?' : 'Which word is a NOUN (a person, place or thing)?', r, w, v ? `${r} is something you can do, so it is a verb.` : `${r} names a person, place or thing, so it is a noun.`, {hint:v ? 'Can you do it? Try "I can ___."' : 'Can you see or touch it? Try "the ___."'}); }},
  {id:'e1_caps', t:'Capital letters and end marks', std:'L.1.2',
    learn:'Start every sentence with a capital letter. Capitalize the word I, names of people and places, and days of the week. End a telling sentence with a period (.), a question with a question mark (?) and a strong feeling with an exclamation point (!).',
    ex:'On Monday, Sam and I went to the zoo.',
    bank:[['Which sentence is written correctly?', 'My dog likes to run.', ['my dog likes to run.', 'My dog likes to run', 'my dog likes to run'], 'It starts with a capital letter and ends with a period.'],
      ['Which sentence is written correctly?', 'Where is my hat?', ['Where is my hat.', 'where is my hat?', 'Where is my hat'], 'A question ends with a question mark and starts with a capital.'],
      ['Which sentence is written correctly?', 'I saw Sam at the park.', ['i saw Sam at the park.', 'I saw sam at the park.', 'i saw sam at the park.'], 'I and names like Sam always get capital letters.'],
      ['Which sentence is written correctly?', 'We swim on Monday.', ['We swim on monday.', 'we swim on Monday.', 'We swim on monday'], 'Days of the week start with a capital letter.'],
      ['Which end mark goes here: "Look out, a bee"', '!', ['?', '.', ','], 'It shows a strong feeling, so it gets an exclamation point.'],
      ['Which end mark goes here: "Do you like apples"', '?', ['!', '.', ','], 'It asks something, so it ends with a question mark.'],
      ['Which end mark goes here: "The cat is on the bed"', '.', ['?', '!', ','], 'It tells something, so it ends with a period.'],
      ['Which word needs a capital letter? "my friend ana has a cat."', 'my and ana', ['friend and cat', 'has and a', 'only cat'], 'The first word of a sentence and a name both need capitals: My, Ana.'],
      ['Which sentence is written correctly?', 'We live in Texas.', ['We live in texas.', 'we live in texas.', 'We Live In texas.'], 'Names of places, like Texas, start with a capital letter.'],
      ['Which sentence is written correctly?', 'Can Mom and I go too?', ['Can mom and i go too?', 'can Mom and I go too.', 'Can Mom and i go too?'], 'I is always a capital, and the question ends with a question mark. (Mom is capitalized when used as a name.)'],
      ['Which sentence is written correctly?', 'The party is in July.', ['The party is in july.', 'the party is in July.', 'The Party is in july.'], 'Months, like July, start with a capital letter.'],
      ['Which end mark goes here: "What a big cake"', '!', ['?', '.', ','], 'It shows surprise, so it gets an exclamation point.']]},
  {id:'e1_plural', t:'Plurals with -s and -es', std:'L.1.1c',
    learn:'Plural means more than one. Most words add -s: cat → cats. Words that end in s, x, z, sh or ch add -es: box → boxes, dish → dishes, lunch → lunches.',
    ex:'one fox, two foxes. one cup, two cups.',
    gen(){ const [s, p] = KP(KE_PLURAL), es = p.endsWith('es') && !s.endsWith('e'); return kQ(`One ${s}, two ___.`, p, es ? [s + 's', s + 'ies', s] : [s + 'es', s + 'ses', s], es ? `${s} ends in ${s.slice(-2).match(/sh|ch/) ? s.slice(-2) : s.slice(-1)}, so add -es: ${p}.` : `Just add -s: ${p}.`, {hint:'Does the word end in s, x, z, sh or ch? Then add -es.'}); }},
  {id:'e1_read', t:'Read and answer', std:'RL.1.1',
    learn:'Read carefully. Look back at the story to find the answer: the words in the story prove your answer.',
    ex:'Question: Where did they go? Look for a place word in the story.',
    read:[{title:'A Day at the Pond', text:'Kai and his grandpa walked to the pond.\nThey saw a frog sitting on a log.\nThe frog jumped into the water with a splash!\nGrandpa laughed. "That frog is a good swimmer," he said.\nThen they fed the ducks some seeds and walked home.', qs:[
      ['Who went to the pond with Kai?', 'his grandpa', ['his sister', 'his teacher', 'a frog'], '"Kai and his grandpa walked to the pond."'],
      ['Where was the frog sitting?', 'on a log', ['on a rock', 'in a tree', 'on a duck'], 'They saw a frog sitting on a log.'],
      ['What did the frog do?', 'It jumped into the water.', ['It ate the seeds.', 'It went to sleep.', 'It sang a song.'], 'The frog jumped into the water with a splash.'],
      ['What did they feed the ducks?', 'seeds', ['bread', 'bugs', 'grass'], 'They fed the ducks some seeds.']]},
     {title:'How Bees Help', text:'Bees fly from flower to flower.\nThey drink a sweet juice called nectar.\nBees use nectar to make honey.\nWhen a bee visits a flower, yellow dust called pollen sticks to it.\nThe bee carries the pollen to other flowers. This helps new seeds and fruit grow.', qs:[
      ['What sweet juice do bees drink?', 'nectar', ['milk', 'water', 'pollen'], 'They drink a sweet juice called nectar.'],
      ['What do bees make from nectar?', 'honey', ['jam', 'wax paper', 'seeds'], 'Bees use nectar to make honey.'],
      ['What is pollen?', 'yellow dust from flowers', ['a kind of honey', 'a baby bee', 'a sweet juice'], 'Yellow dust called pollen sticks to the bee.'],
      ['How do bees help plants?', 'They carry pollen so seeds and fruit can grow.', ['They water the flowers when it is dry.', 'They pick the fruit and carry it home.', 'They dig holes and plant the seeds in dirt.'], 'Carrying pollen to other flowers helps new seeds and fruit grow.']]}]}
];

/* ===== Grade 2 ===== */
const KE_VTEAM = [['long a (ai, ay)', ['rain', 'play', 'train', 'day', 'snail', 'tray']], ['long e (ee, ea)', ['tree', 'sea', 'feet', 'leaf', 'bee', 'read']], ['long o (oa, ow)', ['boat', 'snow', 'road', 'grow', 'coat', 'slow']], ['long i (igh, ie)', ['night', 'light', 'pie', 'high', 'tie', 'bright']]];
const KE_COMP = [['sun', 'flower'], ['rain', 'bow'], ['foot', 'ball'], ['cup', 'cake'], ['star', 'fish'], ['snow', 'man'], ['butter', 'fly'], ['back', 'pack'], ['bed', 'room'], ['tooth', 'brush'], ['pop', 'corn'], ['play', 'ground'], ['gold', 'fish'], ['air', 'plane'], ['sail', 'boat'], ['note', 'book'], ['sand', 'box']];
const KE_NOTCOMP = ['happy', 'table', 'garden', 'pencil', 'yellow', 'window', 'tiger', 'rabbit', 'monkey', 'basket'];
const KE_SYN = [['big', 'large', 'small'], ['happy', 'glad', 'sad'], ['fast', 'quick', 'slow'], ['start', 'begin', 'finish'], ['shout', 'yell', 'whisper'], ['little', 'tiny', 'huge'], ['easy', 'simple', 'hard'], ['close', 'shut', 'open'], ['angry', 'mad', 'calm'], ['cold', 'chilly', 'hot'], ['quiet', 'silent', 'loud'], ['rich', 'wealthy', 'poor'], ['scared', 'afraid', 'brave'], ['look', 'see', 'ignore'], ['jump', 'leap', 'sit']];
const KE_IRRPL = [['child', 'children'], ['man', 'men'], ['woman', 'women'], ['tooth', 'teeth'], ['foot', 'feet'], ['mouse', 'mice'], ['goose', 'geese'], ['person', 'people'], ['sheep', 'sheep'], ['leaf', 'leaves'], ['knife', 'knives'], ['wolf', 'wolves'], ['deer', 'deer']];
const KE_PAST = [['go', 'went'], ['see', 'saw'], ['eat', 'ate'], ['run', 'ran'], ['sit', 'sat'], ['give', 'gave'], ['take', 'took'], ['write', 'wrote'], ['tell', 'told'], ['come', 'came'], ['find', 'found'], ['sing', 'sang'], ['swim', 'swam'], ['think', 'thought'], ['bring', 'brought'], ['catch', 'caught'], ['sleep', 'slept'], ['buy', 'bought'], ['make', 'made'], ['fly', 'flew']];
const KE_CONTR = [['do not', "don't"], ['is not', "isn't"], ['I am', "I'm"], ['you are', "you're"], ['they are', "they're"], ['we will', "we'll"], ['cannot', "can't"], ['it is', "it's"], ['she is', "she's"], ['let us', "let's"], ['I have', "I've"], ['would not', "wouldn't"], ['did not', "didn't"], ['he will', "he'll"], ['are not', "aren't"]];
K12E['2'] = [
  {id:'e2_vteam', t:'Vowel teams', std:'RF.2.3b',
    learn:'Two vowels together often make one long vowel sound. "When two vowels go walking, the first one often does the talking" works for many words: ai and ay say long a (rain, play), ee and ea say long e (tree, sea), oa and ow say long o (boat, snow). igh and ie can say long i (night, pie).',
    ex:'rain and play both have the long a sound.',
    gen(){ const g = KP(KE_VTEAM), [w, r] = KSH(g[1]), o = KSH(KE_VTEAM.filter(x => x !== g)).map(x => KP(x[1]));
      return kQ(`Which word has the same vowel sound as ${kB(w)}?`, r, o, `${w} and ${r} both have the ${g[0]} sound.`, {hint:'Say the words. Listen to the middle vowel sound.', say:`Which word has the same vowel sound as ${w}?`}); }},
  {id:'e2_compound', t:'Compound words', std:'L.2.4d',
    learn:'A compound word is two smaller words joined to make a new word: sun + flower = sunflower. Knowing the two parts helps you figure out the meaning.',
    ex:'tooth + brush = toothbrush, a brush for your teeth.',
    gen(){ const [a, b] = KP(KE_COMP), w = a + b, o = KSH(KE_COMP.filter(x => x[0] !== a));
      return Math.random() < .5 ? kQ(`Put the words together: ${a} + ${b} = ?`, w, [o[0][0] + b, a + o[1][1], b + a], `${a} + ${b} makes the compound word ${w}.`, {hint:'Write the first word, then the second word right after it.'})
        : kQ('Which word is a compound word?', w, KSH(KE_NOTCOMP).slice(0, 3), `${w} is made of two words: ${a} + ${b}.`, {hint:'Can you split it into two real words?'}); }},
  {id:'e2_synant', t:'Synonyms and antonyms', std:'L.2.5',
    learn:'Synonyms are words that mean almost the same thing: big and large. Antonyms are words with opposite meanings: big and small.',
    ex:'happy: a synonym is glad, an antonym is sad.',
    gen(){ const [w, s, a] = KP(KE_SYN), other = KSH(['table', 'river', 'pencil', 'window', 'garden', 'cloud', 'spoon', 'orange']).slice(0, 2);
      return Math.random() < .5 ? kQ(`Which word means almost the SAME as ${kB(w)}?`, s, [a].concat(other), `${s} is a synonym of ${w}. (${a} is the opposite.)`, {hint:'Synonyms mean the same thing.', say:`Which word means almost the same as ${w}?`})
        : kQ(`Which word means the OPPOSITE of ${kB(w)}?`, a, [s].concat(other), `${a} is an antonym of ${w}. (${s} means about the same.)`, {hint:'Antonyms are opposites.', say:`Which word means the opposite of ${w}?`}); }},
  {id:'e2_irrpl', t:'Irregular plurals', std:'L.2.1b',
    learn:'Some nouns do not add -s to mean more than one. They change: child → children, tooth → teeth, mouse → mice. Some stay the same: one sheep, two sheep. Words ending in f or fe often change to -ves: leaf → leaves.',
    ex:'one man, three men. one goose, five geese.',
    gen(){ const [s, p] = KP(KE_IRRPL); const w = [s + 's', s + 'es', p === s ? s + 'ies' : p + 's'].filter(x => x !== p); return kQ(`One ${s}, two ___.`, p, w, `The plural of ${s} is ${p}.`, {hint:'This word does not follow the usual -s rule.'}); }},
  {id:'e2_past', t:'Irregular past-tense verbs', std:'L.2.1d',
    learn:'Most verbs add -ed for the past: jump → jumped. Irregular verbs change in a special way: go → went, see → saw, eat → ate. These must be learned one by one.',
    ex:'Today I sing. Yesterday I sang.',
    gen(){ const [v, p] = KP(KE_PAST), n = kName(); return kQ(`Yesterday ${n} ___ . (${v})`, p, [v + 'ed', v + 's', v.endsWith('e') ? v + 'd' : v + 'ing'].filter(x => x !== p), `The past tense of ${v} is ${p}.`, {hint:'This verb is irregular. It does not use -ed.', say:`Yesterday ${n} blank. Use the word ${v}.`}); }},
  {id:'e2_contr', t:'Contractions', std:'L.2.2c',
    learn:'A contraction squeezes two words into one. An apostrophe (\') takes the place of the missing letters: do not → don\'t (the o is gone). Cannot → can\'t.',
    ex:'I am → I\'m. they are → they\'re.',
    gen(){ const [a, c] = KP(KE_CONTR), o = KSH(KE_CONTR.filter(x => x[1] !== c)).slice(0, 2).map(x => x[1]); const bad = c.replace("'", '').length > 3 ? c.replace("'", '') : c + "'";
      return Math.random() < .5 ? kQ(`Which is the contraction for "${a}"?`, c, o.concat([bad]), `${a} → ${c}. The apostrophe shows where letters were left out.`, {hint:'Find the word that keeps the first word and drops a letter or two from the second.'})
        : kQ(`What two words make "${c}"?`, a, KSH(KE_CONTR.filter(x => x[1] !== c)).slice(0, 3).map(x => x[0]), `${c} is short for ${a}.`, {hint:'Put the missing letters back.'}); }},
  {id:'e2_read', t:'Main idea and details', std:'RI.2.2',
    learn:'The main idea is what the whole text is mostly about. Details are the facts that tell more about the main idea. Ask: what is this mostly about?',
    ex:'If every sentence tells about how penguins stay warm, the main idea is "how penguins stay warm".',
    read:[{title:'Animals in Winter', text:'Winter is hard for many animals because food is hard to find.\nSome animals, like bears, sleep through much of the winter. Their bodies slow down so they need less food.\nOther animals, like many birds, fly to warmer places where there is more food. This trip is called migration.\nSquirrels stay awake. In the fall they bury nuts, and in winter they dig them up to eat.\nEach animal has its own way to get through the cold months.', qs:[
      ['What is this text mostly about?', 'how different animals get through winter', ['why bears are bigger than squirrels', 'how squirrels choose which nuts to bury', 'what birds like to eat in the summer'], 'Every part tells a different way animals get through winter.'],
      ['Why is winter hard for animals?', 'Food is hard to find.', ['The days are too long.', 'There is too much rain.', 'The animals are too hot.'], 'The first sentence says food is hard to find.'],
      ['What is migration?', 'a trip to a warmer place', ['a long winter sleep', 'a pile of nuts', 'a kind of bird'], 'Flying to warmer places is called migration.'],
      ['What do squirrels do to get ready for winter?', 'They bury nuts in the fall.', ['They fly south.', 'They sleep all winter.', 'They grow thick shells.'], 'In the fall they bury nuts to dig up later.']]},
     {title:'The Class Garden', text:'Room 12 wanted to grow a garden, but the school yard was hard and rocky.\nThe students did not give up. They asked parents for old wooden boxes and filled them with soil.\nEvery morning, two helpers watered the plants. Everyone pulled weeds on Fridays.\nBy spring, the boxes were full of peas, lettuce and bright orange carrots.\n"We grew it ourselves!" said Nia, holding up a carrot.', qs:[
      ['What problem did Room 12 have at first?', 'The yard was hard and rocky.', ['They had no students.', 'It was too sunny.', 'They did not like plants.'], 'The school yard was hard and rocky.'],
      ['How did they solve the problem?', 'They filled wooden boxes with soil.', ['They moved to a new school.', 'They bought vegetables at a store.', 'They planted in the rocks anyway.'], 'They asked for old wooden boxes and filled them with soil.'],
      ['What did everyone do on Fridays?', 'pulled weeds', ['picked carrots', 'watered the plants', 'painted the boxes'], 'Everyone pulled weeds on Fridays.'],
      ['Which word best describes the students?', 'hard-working', ['lazy', 'silly', 'afraid'], 'They did not give up and cared for the garden every day.']]}]}
];

/* ===== Grade 3 ===== */
const KE_AFFIX = [['unhappy', 'not happy', 'very happy'], ['redo', 'do again', 'do before'], ['reread', 'read again', 'not read'], ['preview', 'see before', 'see again'], ['preheat', 'heat before', 'not heat'],
  ['dislike', 'not like', 'like a lot'], ['disagree', 'not agree', 'agree again'], ['misspell', 'spell wrongly', 'spell again'], ['hopeful', 'full of hope', 'without hope'], ['careless', 'without care', 'full of care'],
  ['fearless', 'without fear', 'full of fear'], ['teacher', 'a person who teaches', 'teaching again'], ['washable', 'able to be washed', 'not washed'], ['slowly', 'in a slow way', 'not slow'], ['painless', 'without pain', 'full of pain'],
  ['unsafe', 'not safe', 'safe again'], ['helpful', 'full of help, giving help', 'without help'], ['rebuild', 'build again', 'build before']];
const KE_ABC = ['apple', 'arrow', 'baby', 'bread', 'bright', 'candle', 'castle', 'chair', 'dance', 'desk', 'dragon', 'eagle', 'earth', 'fence', 'flag', 'garden', 'giant', 'grape', 'horse', 'house', 'island', 'jacket', 'kite', 'lemon', 'lion', 'map', 'melon', 'moon', 'nest', 'ocean', 'owl', 'paint', 'plum', 'queen', 'river', 'robot', 'sand', 'shell', 'snake', 'table', 'tiger', 'turtle', 'under', 'violin', 'wagon', 'whale', 'yarn', 'zebra'];
K12E['3'] = [
  {id:'e3_affix', t:'Prefixes and suffixes', std:'L.3.4b',
    learn:'A prefix goes at the beginning of a word and changes its meaning: un- and dis- mean "not", re- means "again", pre- means "before", mis- means "wrongly". A suffix goes at the end: -ful means "full of", -less means "without", -er can mean "a person who", -able means "can be", -ly means "in a ___ way".',
    ex:'un + lock = unlock (the opposite of lock). care + less = careless (without care).',
    gen(){ const [w, r, trap] = KP(KE_AFFIX), o = KSH(KE_AFFIX.filter(x => x[0] !== w)).slice(0, 2).map(x => x[1]); return kQ(`What does ${kB(w)} mean?`, r, [trap].concat(o), `${w} means "${r}".`, {hint:'Find the base word. Then think about what the prefix or suffix adds.', say:`What does ${w} mean?`}); }},
  {id:'e3_homo', t:'Homophones', std:'L.3.2e',
    learn:'Homophones sound the same but are spelled differently and mean different things. there (a place), their (belongs to them), they\'re (they are). to (toward), too (also, or very), two (2). Read the whole sentence to choose.',
    ex:'They\'re putting their coats over there.',
    bank:[['I can ___ the birds singing.', 'hear', ['here', 'heer', 'hare'], 'Hear means to listen with your ears.'],
      ['Please put the box over ___.', 'there', ['their', "they're", 'thier'], 'There names a place.'],
      ['The kids forgot ___ lunches.', 'their', ['there', "they're", 'thier'], 'Their means belonging to them.'],
      ['___ going to the game tonight.', "They're", ['There', 'Their', 'Thier'], "They're is short for they are."],
      ['I have ___ cats and one dog.', 'two', ['to', 'too', 'tow'], 'Two is the number 2.'],
      ['Can I come ___?', 'too', ['to', 'two', 'toe'], 'Too means also.'],
      ['We walked ___ the store.', 'to', ['too', 'two', 'toe'], 'To shows direction: toward the store.'],
      ['Is this ___ backpack?', 'your', ["you're", 'yore', 'youre'], 'Your means belonging to you.'],
      ['___ my best friend.', "You're", ['Your', 'Yore', 'Youre'], "You're is short for you are."],
      ['The dog wagged ___ tail.', 'its', ["it's", 'its\'', 'itz'], "Its shows belonging. It's means it is."],
      ['Please ___ your name on the line.', 'write', ['right', 'rite', 'wright'], 'Write means to put words on paper.'],
      ['I ___ the answer!', 'know', ['no', 'now', 'knew'], 'Know means to understand or have learned something.'],
      ['We ___ pizza for dinner.', 'ate', ['eight', 'eat', 'ait'], 'Ate is the past tense of eat. Eight is the number 8.'],
      ['The wind ___ my hat away.', 'blew', ['blue', 'blow', 'bloo'], 'Blew is the past tense of blow. Blue is a color.'],
      ['Mom bought a bag of ___ to bake bread.', 'flour', ['flower', 'flowr', 'floor'], 'Flour is the powder used for baking. A flower grows in a garden.']]},
  {id:'e3_adjadv', t:'Adjectives and adverbs', std:'L.3.1a',
    learn:'An adjective describes a noun: a RED ball, a TALL tree. An adverb describes a verb, telling how, when or where: ran QUICKLY, came YESTERDAY, sat HERE. Many adverbs end in -ly.',
    ex:'The happy puppy barked loudly. (happy = adjective, loudly = adverb)',
    bank:[['Which word is an ADJECTIVE? "The fluffy cat slept."', 'fluffy', ['cat', 'slept', 'the'], 'Fluffy describes the cat, a noun.'],
      ['Which word is an ADVERB? "She sang softly."', 'softly', ['she', 'sang', 'song'], 'Softly tells how she sang.'],
      ['Which word is an ADJECTIVE? "We climbed a steep hill."', 'steep', ['climbed', 'we', 'hill'], 'Steep describes the hill.'],
      ['Which word is an ADVERB? "The bus arrived early."', 'early', ['bus', 'arrived', 'the'], 'Early tells when the bus arrived.'],
      ['Which word is an ADVERB? "He carefully carried the eggs."', 'carefully', ['carried', 'eggs', 'he'], 'Carefully tells how he carried them.'],
      ['Which word is an ADJECTIVE? "I ate three cookies."', 'three', ['ate', 'cookies', 'I'], 'Three describes how many cookies. Number words can be adjectives.'],
      ['Choose the adverb to finish: "The turtle moved ___."', 'slowly', ['slow', 'slower', 'slowest'], 'An adverb tells how the turtle moved: slowly.'],
      ['Choose the adjective to finish: "It was a ___ day."', 'sunny', ['sunnily', 'sun', 'shine'], 'Sunny describes the noun day.'],
      ['Which word is an ADVERB? "Put the books here."', 'here', ['put', 'books', 'the'], 'Here tells where to put the books.'],
      ['Which word is an ADJECTIVE? "The old map was torn."', 'old', ['map', 'was', 'the'], 'Old describes the map. (Torn also describes it, but it is not a choice.)'],
      ['Which sentence uses an adverb correctly?', 'The team played well.', ['The team played good.', 'The team played goodly.', 'The team played wellly.'], 'Well is the adverb that tells how they played. Good is an adjective.'],
      ['Which is the comparing adjective? "This box is ___ than that one."', 'heavier', ['heavy', 'heaviest', 'heavily'], 'Use -er to compare two things: heavier.']]},
  {id:'e3_sva', t:'Subject-verb agreement', std:'L.3.1f',
    learn:'The verb must match the subject. One person or thing (he, she, it, the dog) usually takes a verb ending in -s: The dog runs. More than one (they, the dogs) takes a verb without -s: The dogs run. I and you also use the verb without -s: I run, you run.',
    ex:'My sister plays soccer. My sisters play soccer.',
    bank:[['The bird ___ in the tree.', 'sings', ['sing', 'singing', 'have sung'], 'One bird takes sings.'],
      ['The birds ___ in the tree.', 'sing', ['sings', 'singes', 'is singing'], 'More than one bird takes sing.'],
      ['My mom ___ to work by bus.', 'goes', ['go', 'going', 'gone'], 'One person (my mom) takes goes.'],
      ['They ___ pizza every Friday.', 'eat', ['eats', 'eating', 'is eating'], 'They takes eat.'],
      ['He ___ his homework after dinner.', 'does', ['do', 'doing', 'done'], 'He takes does.'],
      ['The children ___ on the playground.', 'are', ['is', 'was', 'be'], 'Children is plural, so use are.'],
      ['My cat ___ fish.', 'likes', ['like', 'liking', 'are liking'], 'One cat takes likes.'],
      ['I ___ a new bike.', 'have', ['has', 'haves', 'having'], 'I takes have.'],
      ['Sam and Lee ___ best friends.', 'are', ['is', 'am', 'be'], 'Two people joined by and are plural: are.'],
      ['The box of crayons ___ on the desk.', 'is', ['are', 'were', 'be'], 'The subject is box (one), not crayons. One box is on the desk.'],
      ['Everyone ___ a turn.', 'gets', ['get', 'getting', 'are getting'], 'Everyone is treated as one, so it takes gets.'],
      ['The teachers ___ lunch at noon.', 'eat', ['eats', 'is eating', 'eaten'], 'Teachers is plural, so it takes eat.']]},
  {id:'e3_abc', t:'Alphabetical order', std:'L.3.2g',
    learn:'Dictionaries and glossaries list words in ABC order. Compare the first letters. If they are the same, compare the second letters, then the third.',
    ex:'bread comes before bright: br is the same, and e comes before i.',
    gen(){ const L = KSH(KE_ABC).slice(0, 4), r = L.slice().sort()[0]; return kQ('Which word comes FIRST in alphabetical (ABC) order?', r, L.filter(x => x !== r), `In ABC order: ${L.slice().sort().join(', ')}.`, {hint:'Look at the first letter. If two match, look at the second letter.'}); }},
  {id:'e3_read', t:'Read for details and inference', std:'RL.3.1',
    learn:'Some answers are stated right in the text. Others you infer: you put clues from the text together with what you already know. Always point to the words that support your answer.',
    ex:'"Jen grabbed her umbrella and boots." You can infer that it is raining, even though it does not say so.',
    read:[{title:'The Science Fair', text:'Omar had worked on his volcano for two weeks. He had painted it brown and green and practiced the eruption three times in the backyard.\nOn the morning of the fair, he set it on the table. His hands were shaking. Rows of parents and students walked by.\nWhen the judge stopped at his table, Omar took a deep breath and poured in the vinegar. Red foam bubbled up and ran down the sides. The crowd clapped.\nThat afternoon, Omar\'s teacher handed him a blue ribbon. "All that practice paid off," she said with a smile.', qs:[
      ['How long did Omar work on his volcano?', 'two weeks', ['two days', 'one month', 'one morning'], 'The first sentence says two weeks.'],
      ['Why were Omar\'s hands shaking?', 'He was nervous.', ['He was cold.', 'He was angry.', 'He was sick.'], 'Many people were watching and the judge was coming: clues that he felt nervous.'],
      ['What did Omar pour into the volcano?', 'vinegar', ['water', 'paint', 'juice'], 'He poured in the vinegar.'],
      ['What does the blue ribbon most likely mean?', 'Omar won a prize.', ['Omar broke a rule.', 'Omar has to try again.', 'Omar forgot his project.'], 'A ribbon at a fair is a prize, and the teacher says his practice "paid off."'],
      ['What lesson does the story show?', 'Practice helps you do well.', ['Volcanoes are dangerous.', 'Science fairs are boring.', 'You should never be nervous.'], 'The teacher says, "All that practice paid off."']]},
     {title:'Sea Turtles', text:'Sea turtles have lived in the ocean for millions of years. Unlike land turtles, they cannot pull their heads into their shells. Instead, they have strong flippers that make them fast swimmers.\nA mother sea turtle crawls onto a sandy beach at night to lay her eggs. She digs a hole, lays about 100 eggs, covers them with sand and returns to the sea.\nAbout two months later, the babies hatch. They dig out and race toward the bright water. Many people help by keeping beaches dark at night, because bright lights can confuse the babies and lead them the wrong way.', qs:[
      ['How are sea turtles different from land turtles?', 'They cannot pull their heads into their shells.', ['They live in trees near the beach.', 'They have soft shells that grow each year.', 'They lay their eggs in the water.'], 'The text says they cannot pull their heads into their shells.'],
      ['When does a mother sea turtle come onto the beach?', 'at night', ['at noon', 'in the morning', 'during a storm'], 'She crawls onto the beach at night.'],
      ['About how many eggs does she lay?', 'about 100', ['about 10', 'about 2', 'about 1,000'], 'She lays about 100 eggs.'],
      ['Why do people keep beaches dark at night?', 'so baby turtles are not confused by lights', ['so the sand stays cool for the eggs', 'so people on the beach can sleep', 'so the mother turtle can find her nest'], 'Bright lights can confuse the babies and lead them the wrong way.'],
      ['What helps sea turtles swim fast?', 'strong flippers', ['long tails', 'big shells', 'sharp claws'], 'They have strong flippers that make them fast swimmers.']]}]}
];

/* ===== Grade 4 ===== */
const KE_ROOTS = [['tele', 'far', 'telescope'], ['photo', 'light', 'photograph'], ['graph', 'write or draw', 'autograph'], ['bio', 'life', 'biology'], ['geo', 'earth', 'geography'], ['aqua', 'water', 'aquarium'], ['port', 'carry', 'transport'],
  ['dict', 'say or speak', 'predict'], ['rupt', 'break', 'erupt'], ['struct', 'build', 'construct'], ['spect', 'look or see', 'inspect'], ['micro', 'small', 'microscope'], ['phon', 'sound', 'microphone'], ['auto', 'self', 'automatic'],
  ['therm', 'heat', 'thermometer'], ['aud', 'hear', 'audience'], ['chron', 'time', 'chronological'], ['ped', 'foot', 'pedal'], ['cycl', 'circle or wheel', 'bicycle'], ['astro', 'star', 'astronaut']];
K12E['4'] = [
  {id:'e4_roots', t:'Greek and Latin roots', std:'L.4.4b',
    learn:'Many English words are built from Greek and Latin roots. Know the root and you can often figure out a new word. tele = far, photo = light, bio = life, geo = earth, aqua = water, port = carry, struct = build, aud = hear.',
    ex:'telescope = tele (far) + scope (look at): a tool to see far away.',
    gen(){ const [r, m, w] = KP(KE_ROOTS), o = KSH(KE_ROOTS.filter(x => x[0] !== r && x[1] !== m && !x[2].includes(r) && !w.includes(x[0]))).slice(0, 3);
      return Math.random() < .5 ? kQ(`In the word ${kB(w)}, the root "${r}" means...`, m, o.map(x => x[1]), `${r} means "${m}", as in ${w}.`, {hint:'Think of other words with the same root.', say:`In the word ${w}, the root ${r} means what?`})
        : kQ(`The root "${r}" means "${m}". Which word has this root?`, w, o.map(x => x[2]), `${w} contains "${r}".`, {hint:`Look for the letters ${r} inside the word.`}); }},
  {id:'e4_figur', t:'Similes and metaphors', std:'L.4.5a',
    learn:'A simile compares two different things using "like" or "as": as busy as a bee. A metaphor compares them by saying one IS the other: the classroom was a zoo. Both help readers picture something.',
    ex:'"Her smile was as bright as the sun" is a simile. "Her smile was sunshine" is a metaphor.',
    bank:[['"The baby\'s skin was as soft as silk." This is a...', 'simile', ['metaphor', 'rhyme', 'fact'], 'It compares using "as".'],
      ['"My brother is a couch potato." This is a...', 'metaphor', ['simile', 'question', 'fact'], 'It says he IS a couch potato, without "like" or "as".'],
      ['"He ran like the wind." What does it mean?', 'He ran very fast.', ['He ran in a storm.', 'He ran slowly.', 'He felt cold.'], 'Wind moves fast, so running like the wind means running fast.'],
      ['"The snow was a white blanket on the town." What does it mean?', 'Snow covered the whole town.', ['The town needed blankets.', 'It was a warm day.', 'Someone washed a blanket.'], 'A blanket covers things, so the snow covered everything.'],
      ['Which sentence is a simile?', 'The lake was as smooth as glass.', ['The lake was very smooth.', 'The lake was glass.', 'We swam in the lake.'], 'It compares the lake to glass using "as".'],
      ['Which sentence is a metaphor?', 'Time is a thief.', ['Time is slow on Mondays.', 'Time flies like a bird.', 'What time is it?'], 'It says time IS a thief: a comparison without "like" or "as".'],
      ['"Grandpa is as wise as an owl." What does it mean?', 'Grandpa is very smart.', ['Grandpa stays up late.', 'Grandpa has feathers.', 'Grandpa likes birds.'], 'Owls stand for wisdom in many stories, so he is very wise.'],
      ['"The classroom was a zoo." What does it mean?', 'The classroom was wild and noisy.', ['The class had pets.', 'The class visited a zoo.', 'The room was very quiet.'], 'Zoos are full of noisy animals, so the class was loud and wild.'],
      ['"Her voice was like music." This is a...', 'simile', ['metaphor', 'fact', 'question'], 'It compares using "like".'],
      ['"The stars were diamonds in the sky." What is being compared?', 'stars and diamonds', ['stars and the sky', 'diamonds and rings', 'the sky and the sea'], 'The metaphor compares sparkling stars to diamonds.'],
      ['"Dad was a bear this morning." What does it mean?', 'Dad was grumpy.', ['Dad was hairy.', 'Dad went to the woods.', 'Dad ate honey.'], 'A cranky person is sometimes called a bear.']]},
  {id:'e4_comma', t:'Using commas', std:'L.4.2',
    learn:'Use commas: between items in a list (apples, pears, and plums); between a city and state (Dallas, Texas); in dates (June 4, 2025); after an introductory word (Yes, I can); before and, but or or when they join two complete sentences (I was tired, but I kept going); and before or after a quote (Mom said, "Be home soon.").',
    ex:'On May 3, 2026, we flew to Atlanta, Georgia.',
    bank:[['Which sentence uses commas correctly?', 'We bought eggs, milk, and bread.', ['We bought, eggs milk and bread.', 'We bought eggs milk, and, bread.', 'We, bought eggs milk and bread.'], 'Commas separate the items in a list.'],
      ['Which sentence uses commas correctly?', 'My aunt lives in Chicago, Illinois.', ['My aunt lives in, Chicago Illinois.', 'My aunt, lives in Chicago Illinois.', 'My aunt lives, in Chicago, Illinois.'], 'Put a comma between a city and its state.'],
      ['Which date is written correctly?', 'July 4, 1776', ['July, 4 1776', 'July 4 1776,', 'July, 4, 1776'], 'Put a comma between the day and the year.'],
      ['Which sentence uses a comma correctly?', 'Yes, I finished my homework.', ['Yes I, finished my homework.', 'Yes I finished, my homework.', 'Yes I finished my, homework.'], 'Put a comma after an introductory word like yes.'],
      ['Which sentence uses a comma correctly?', 'I wanted to play, but it started to rain.', ['I wanted, to play but it started to rain.', 'I wanted to play but, it started to rain.', 'I, wanted to play but it started to rain.'], 'Put a comma before but when it joins two complete sentences.'],
      ['Which sentence is punctuated correctly?', 'Maya said, "Let\'s go to the park."', ['Maya said "Let\'s go to the park."', 'Maya, said "Let\'s go to the park."', 'Maya said "Let\'s go, to the park."'], 'Use a comma before a quotation that follows words like "said".'],
      ['Which sentence uses commas correctly?', 'After lunch, we went to recess.', ['After, lunch we went to recess.', 'After lunch we, went to recess.', 'After lunch we went, to recess.'], 'Put a comma after an introductory phrase.'],
      ['Which sentence uses commas correctly?', 'Leo, will you help me?', ['Leo will, you help me?', 'Leo will you, help me?', 'Leo will you help, me?'], 'Use a comma after the name of the person you are talking to.'],
      ['Which sentence uses a comma correctly?', 'The dog barked, and the cat ran away.', ['The dog, barked and the cat ran away.', 'The dog barked and, the cat ran away.', 'The, dog barked and the cat ran away.'], 'A comma goes before and when it joins two complete sentences.'],
      ['Which sentence needs NO comma?', 'I like to read and draw.', ['I like apples pears and grapes.', 'No I do not want any.', 'We met on May 2 2025.'], '"Read and draw" is not a list of three and does not join two sentences, so it needs no comma. The others are missing commas.']]},
  {id:'e4_relpron', t:'Relative pronouns', std:'L.4.1a',
    learn:'Relative pronouns connect extra information to a noun. Use who for people (the girl who sings), which for things (the book, which is red), that for people or things (the bike that I ride), whose for belonging (the boy whose dog barked), and where or when for places and times.',
    ex:'The teacher who helped me is kind. The park where we play is big.',
    bank:[['The boy ___ won the race is my cousin.', 'who', ['which', 'whose', 'where'], 'Use who for a person.'],
      ['This is the town ___ my mom grew up.', 'where', ['who', 'when', 'whose'], 'Use where for a place.'],
      ['I found the book ___ I lost.', 'that', ['who', 'whose', 'where'], 'Use that (or which) for a thing.'],
      ['That is the girl ___ dog chased the ball.', 'whose', ['who', 'which', 'when'], 'Use whose to show belonging.'],
      ['I remember the day ___ we got our puppy.', 'when', ['where', 'who', 'whose'], 'Use when for a time.'],
      ['My bike, ___ is blue, has a flat tire.', 'which', ['who', 'whose', 'where'], 'Use which for a thing, especially with commas around the extra information.'],
      ['The doctor ___ helped me was very kind.', 'who', ['which', 'whose', 'where'], 'A doctor is a person, so use who.'],
      ['The tree ___ fell in the storm was old.', 'that', ['who', 'whose', 'when'], 'Use that for a thing.'],
      ['Do you know the reason ___ she left?', 'why', ['where', 'who', 'whose'], 'Use why for a reason.'],
      ['The singer ___ song we love is coming to town.', 'whose', ['who', 'which', 'that'], 'The song belongs to the singer, so use whose.']]},
  {id:'e4_theme', t:'Theme', std:'RL.4.2',
    learn:'The theme is the lesson or big message of a story. It is not just what happens; it is what the story teaches about life. Look at how the main character changes and what they learn.',
    ex:'A story where a boy lies, gets caught and loses his friend\'s trust has the theme "honesty matters".',
    bank:[['A rabbit brags it is the fastest and naps during a race. A slow tortoise keeps going and wins. What is the theme?', 'Slow and steady effort can win.', ['Rabbits are faster than tortoises.', 'Taking a nap is good for your health.', 'Races are only fun when you win.'], 'The tortoise wins by never stopping.'],
      ['Ana is afraid to try out for the play. She practices every day, tries out and gets a part. What is the theme?', 'Hard work can help you face your fears.', ['School plays are always too long.', 'It is best never to try new things.', 'Acting is easy for everyone.'], 'Ana overcomes her fear through practice.'],
      ['A boy keeps all his toys to himself and plays alone. When he starts sharing, he makes new friends. What is the theme?', 'Sharing brings friendship.', ['Toys break easily.', 'Playing alone is best.', 'Friends are hard to find.'], 'Sharing changes his life for the better.'],
      ['An ant works all summer storing food. A grasshopper plays all summer and is hungry in winter. What is the theme?', 'Plan ahead and prepare for the future.', ['Grasshoppers are lazier than ants.', 'Summer is the most fun season.', 'Ants are small but they eat a lot.'], 'The ant prepares and is ready for winter.'],
      ['Jay tells a lie to get out of trouble. The lie grows, and he loses his friend\'s trust. What is the theme?', 'Honesty is important.', ['Friends are mean.', 'Trouble is fun.', 'Lies are easy to keep.'], 'The lie causes Jay to lose something he values.'],
      ['A tiny mouse frees a lion caught in a net, after the lion had laughed at the mouse. What is the theme?', 'Even small friends can be a big help.', ['Lions are the strongest animals.', 'Nets are dangerous in the forest.', 'Mice like to play tricks on lions.'], 'The small mouse saves the big lion.'],
      ['Rosa is jealous of her friend\'s new shoes. Later she realizes her friend has troubles she never knew about. What is the theme?', 'Don\'t judge others by how things look.', ['New shoes make people happier.', 'Being jealous helps you get ahead.', 'Friends should always dress alike.'], 'Rosa learns there is more to her friend\'s life than she could see.'],
      ['A team keeps losing because each player wants to be the star. When they pass the ball, they win. What is the theme?', 'Teamwork leads to success.', ['Stars always win.', 'Losing is fun.', 'Games are too hard.'], 'They win once they work together.'],
      ['A girl gives up on a puzzle, then tries again the next day and finishes it. What is the theme?', 'Don\'t give up when things are hard.', ['Puzzles are boring.', 'Never try twice.', 'Tomorrow is better than today.'], 'She succeeds by trying again.'],
      ['A greedy dog sees its reflection holding a bone in the water, snaps at it, and drops its own bone. What is the theme?', 'Being greedy can make you lose what you have.', ['Dogs like to swim in deep water.', 'A bone is the best treat for a dog.', 'Looking at reflections can be fun.'], 'Wanting more, the dog loses its bone.']]},
  {id:'e4_read', t:'Read and explain', std:'RI.4.1',
    learn:'When you answer a question about a text, refer to details and examples from it. For "why" questions, look for cause words like because, so and since.',
    ex:'Q: Why did the town build a dam? Text: "...because spring floods kept damaging homes."',
    read:[{title:'The Wright Brothers', text:'Wilbur and Orville Wright ran a bicycle shop in Dayton, Ohio. Fixing bicycles taught them a lot about balance, light materials and machines.\nThe brothers studied birds and noticed that birds tilt their wings to turn. They used this idea to design a way to control an airplane by twisting the wings.\nThey tested gliders for several years at Kitty Hawk, North Carolina, because it had steady winds and soft sand for landings.\nOn December 17, 1903, Orville flew their engine-powered airplane for 12 seconds. It was the first controlled, powered airplane flight. They flew four times that day; Wilbur\'s last flight lasted 59 seconds.', qs:[
      ['How did fixing bicycles help the Wright brothers?', 'It taught them about balance, light materials and machines.', ['It made them rich enough to buy a plane.', 'It taught them to fly birds.', 'It showed them how to build engines for cars.'], 'The first paragraph says bicycles taught them about balance, light materials and machines.'],
      ['What idea did they get from birds?', 'Tilting the wings helps to turn.', ['Feathers make planes light.', 'Planes should flap their wings.', 'Planes should fly only at night.'], 'Birds tilt their wings to turn; the brothers twisted the wings to control the plane.'],
      ['Why did they test at Kitty Hawk?', 'It had steady winds and soft sand.', ['It was close to Dayton.', 'It had tall buildings.', 'It never rained there.'], 'The text gives steady winds and soft sand as the reasons.'],
      ['How long was the first flight on December 17, 1903?', '12 seconds', ['59 seconds', '12 minutes', '4 hours'], 'Orville flew for 12 seconds. The 59-second flight was the last of the day.'],
      ['Which is the best summary?', 'The Wright brothers used what they learned from bicycles and birds to make the first controlled, powered flight.', ['Birds can fly much better than any airplane, so the brothers gave up and fixed bicycles instead.', 'Bicycle shops were popular in Ohio, and the Wright brothers owned the biggest one.', 'Kitty Hawk has soft sand and steady winds, which makes it a good place for a beach vacation.'], 'A summary covers the main idea, not just one detail.']]},
     {title:'Grandma\'s Quilt', text:'Every square on Grandma\'s quilt told a story. The yellow square came from the dress she wore on her first day of school. The plaid square was from Grandpa\'s work shirt. The blue square with stars was from my baby blanket.\nOne winter afternoon, Grandma handed me a needle and a stack of fabric. "Your turn," she said. "Pick something that matters to you."\nI chose a patch from my old soccer jersey, number 7. My stitches were crooked, and I poked my finger twice. Grandma just smiled. "The crooked ones hold memories too," she said.\nNow when I wrap the quilt around me, I find my square right next to hers.', qs:[
      ['What makes each square of the quilt special?', 'Each one comes from something that matters to the family.', ['Each one is cut from the same yellow dress.', 'Each one was bought at a fabric store downtown.', 'Each one has a number sewn in the middle.'], 'Every square "told a story": a dress, a shirt, a baby blanket.'],
      ['What did the narrator add to the quilt?', 'a patch from a soccer jersey', ['a square from a yellow dress', 'a patch from a plaid work shirt', 'a piece of a starry baby blanket'], 'The narrator chose a patch from an old soccer jersey, number 7.'],
      ['What does Grandma mean by "The crooked ones hold memories too"?', 'A square does not have to be perfect to be meaningful.', ['Crooked stitches make a quilt stronger.', 'The narrator should take the square out and start over.', 'Grandma cannot see the stitches very well.'], 'She is telling the narrator that the meaning matters more than perfect stitches.'],
      ['What is the theme of the story?', 'Family memories connect us across generations.', ['Sewing is too dangerous for children.', 'Soccer is the best sport to remember.', 'Winter afternoons are long and boring.'], 'The narrator\'s square sits next to Grandma\'s, joining their stories.']]}]}
];

/* ===== Grade 5 ===== */
const KE_IDIOM = [['break the ice', 'start a conversation in a new group'], ['a piece of cake', 'very easy'], ['hit the books', 'study hard'], ['under the weather', 'feeling sick'], ['spill the beans', 'tell a secret'],
  ['costs an arm and a leg', 'is very expensive'], ['let the cat out of the bag', 'accidentally reveal a secret'], ['once in a blue moon', 'very rarely'], ['on cloud nine', 'extremely happy'], ['bite off more than you can chew', 'take on more than you can handle'],
  ['hold your horses', 'wait and be patient'], ['in hot water', 'in trouble'], ['the ball is in your court', 'it is your turn to decide'], ['cold feet', 'nervousness before doing something'], ['actions speak louder than words', 'what you do matters more than what you say'],
  ['the early bird catches the worm', 'people who start early have an advantage'], ['don\'t count your chickens before they hatch', 'don\'t count on something before it happens']];
K12E['5'] = [
  {id:'e5_context', t:'Context clues', std:'L.5.4a',
    learn:'When you meet an unknown word, use the words around it. Look for a definition (is, means), a synonym, an antonym (but, unlike), an example (such as) or the general sense of the sentence.',
    ex:'"The arid desert gets almost no rain." The clue "almost no rain" shows arid means very dry.',
    bank:[['"The puppy was so timid that it hid under the bed when guests arrived." Timid means...', 'shy and easily scared', ['loud and bold', 'very hungry', 'sleepy'], 'Hiding from guests shows the puppy is shy.'],
      ['"After running the marathon, Jay was exhausted and slept for ten hours." Exhausted means...', 'extremely tired', ['very excited', 'very hungry', 'angry'], 'Sleeping ten hours after a marathon shows he was very tired.'],
      ['"Unlike her talkative brother, Lila was reserved and rarely spoke in class." Reserved means...', 'quiet and keeping to oneself', ['talking a lot in every class', 'saved or set aside for later', 'funny and full of jokes'], '"Unlike her talkative brother" is an antonym clue.'],
      ['"The ancient ruins were thousands of years old." Ancient means...', 'very old', ['very new', 'very large', 'broken'], '"Thousands of years old" defines ancient.'],
      ['"Mr. Diaz was elated, jumping and cheering when his team won." Elated means...', 'very happy', ['very sad', 'confused', 'bored'], 'Jumping and cheering shows great happiness.'],
      ['"The trail was treacherous, with loose rocks and steep drops." Treacherous means...', 'dangerous', ['easy', 'beautiful', 'short'], 'Loose rocks and steep drops make a trail dangerous.'],
      ['"She was frugal, saving every penny instead of spending it." Frugal means...', 'careful with money', ['wasteful', 'rich', 'generous'], 'Saving every penny shows she is careful with money.'],
      ['"Fruits such as mangoes, papayas and pineapples grow in tropical climates." Tropical means...', 'hot and humid, near the equator', ['icy and cold', 'dry and sandy', 'high in the mountains'], 'The example fruits grow in hot, humid places.'],
      ['"The instructions were so vague that no one knew what to do." Vague means...', 'unclear', ['very clear', 'very long', 'printed'], 'No one knew what to do, so the instructions were unclear.'],
      ['"The hikers were famished, so they ate every bite of their lunch." Famished means...', 'very hungry', ['full', 'lost', 'cold'], 'Eating every bite shows they were very hungry.'],
      ['"The rubber ball is flexible; it bends without breaking." Flexible means...', 'able to bend easily', ['very hard', 'colorful', 'heavy'], 'The definition clue follows the semicolon: it bends without breaking.']]},
  {id:'e5_idiom', t:'Idioms and proverbs', std:'L.5.5b',
    learn:'An idiom is a phrase whose meaning is different from its words: "It\'s raining cats and dogs" means it is raining hard. A proverb is a short saying that gives advice: "Look before you leap."',
    ex:'"That test was a piece of cake" means the test was easy.',
    gen(){ const [p, m] = KP(KE_IDIOM), o = KSH(KE_IDIOM.filter(x => x[0] !== p)).slice(0, 3).map(x => x[1]); return kQ(`What does "${p}" mean?`, m, o, `"${p}" means ${m}.`, {hint:'Do not read it word for word. Think about when people say it.'}); }},
  {id:'e5_conj', t:'Conjunctions and interjections', std:'L.5.1a',
    learn:'Conjunctions join words or ideas: and, but, or, so, because, although. Correlative conjunctions come in pairs: either/or, neither/nor, both/and, not only/but also. An interjection shows feeling: Wow! Oops! Hey!',
    ex:'Neither the bus nor the train was on time. Wow, that was close!',
    bank:[['Choose the word: "You can have either juice ___ milk."', 'or', ['nor', 'and', 'but'], 'Either goes with or.'],
      ['Choose the word: "Neither my mom ___ my dad can come."', 'nor', ['or', 'and', 'but'], 'Neither goes with nor.'],
      ['Choose the word: "Both the cat ___ the dog are asleep."', 'and', ['or', 'nor', 'but'], 'Both goes with and.'],
      ['Choose the word: "She is not only smart ___ also kind."', 'but', ['and', 'or', 'nor'], 'Not only goes with but also.'],
      ['Which word is an interjection? "Ouch! I stubbed my toe."', 'Ouch', ['stubbed', 'toe', 'I'], 'Ouch shows a sudden feeling.'],
      ['Choose the best conjunction: "I was hungry, ___ I made a sandwich."', 'so', ['but', 'or', 'nor'], 'So shows a result.'],
      ['Choose the best conjunction: "I studied hard, ___ the test was still tricky."', 'but', ['so', 'or', 'because'], 'But shows a contrast.'],
      ['Choose the best conjunction: "We stayed inside ___ it was storming."', 'because', ['but', 'or', 'so'], 'Because gives a reason.'],
      ['Choose the best conjunction: "___ it was cold, we went swimming."', 'Although', ['Because', 'So', 'And'], 'Although shows a surprising contrast.'],
      ['Which sentence uses correlative conjunctions correctly?', 'Either Sam or Leo will lead the team.', ['Either Sam nor Leo will lead the team.', 'Neither Sam or Leo will lead the team.', 'Both Sam or Leo will lead the team.'], 'Either pairs with or.']]},
  {id:'e5_tense', t:'Perfect verb tenses', std:'L.5.1b',
    learn:'Perfect tenses use a form of have plus the past participle. Present perfect (has/have walked): began in the past and connects to now. Past perfect (had walked): finished before another past event. Future perfect (will have walked): will be finished before a future time.',
    ex:'I have read that book. I had eaten before you arrived. By June, I will have finished fifth grade.',
    bank:[['By the time we got there, the movie ___ already started.', 'had', ['has', 'will have', 'have'], 'It happened before another past event (we got there): past perfect, had started.'],
      ['I ___ visited Florida three times so far.', 'have', ['had', 'will have', 'has'], 'It connects the past to now ("so far"): present perfect, have visited.'],
      ['By next June, she ___ finished fifth grade.', 'will have', ['had', 'has', 'have'], 'It will be complete before a future time: future perfect.'],
      ['Which sentence uses the past perfect?', 'They had left before the rain began.', ['They have left already.', 'They will have left by noon.', 'They leave at noon.'], 'Had + left shows an action finished before another past action.'],
      ['Which sentence uses the present perfect?', 'He has lived here since 2020.', ['He had lived there before.', 'He will have lived here ten years.', 'He lived here.'], 'Has + lived connects a past action to now.'],
      ['Which sentence uses the future perfect?', 'By 8 p.m., we will have eaten dinner.', ['We have eaten dinner already today.', 'We had eaten dinner before they came.', 'We eat dinner at 8 p.m. every night.'], 'Will have + eaten shows completion before a future time.'],
      ['Choose the correct verb: "Maria ___ never seen snow until last winter."', 'had', ['has', 'will have', 'have'], 'Until last winter points to a time before a past event: past perfect.'],
      ['Choose the correct verb: "My brothers ___ already cleaned their room."', 'have', ['has', 'will', 'having'], 'Brothers is plural, so use have (present perfect).'],
      ['Choose the correct form: "She has ___ the whole book."', 'read', ['readed', 'reading', 'reads'], 'The past participle of read is read.'],
      ['Choose the correct form: "We had ___ home before dark."', 'gone', ['went', 'go', 'goes'], 'The past participle of go is gone. "Had went" is incorrect.']]},
  {id:'e5_pov', t:'Point of view', std:'RL.5.6',
    learn:'First-person point of view uses I and we: the narrator is a character in the story. Third-person uses he, she and they: the narrator is outside the story. A third-person narrator may know only one character\'s thoughts (limited) or everyone\'s (omniscient).',
    ex:'"I opened the door slowly" is first person. "She opened the door slowly" is third person.',
    bank:[['"I couldn\'t believe my eyes when I saw the gift." What point of view is this?', 'first person', ['third person', 'second person', 'no point of view'], 'The narrator uses I.'],
      ['"Marcus wondered if he would ever finish the puzzle." What point of view is this?', 'third person', ['first person', 'second person', 'no point of view'], 'The narrator uses he and is outside the story.'],
      ['"We raced to the bus stop, laughing all the way." What point of view is this?', 'first person', ['third person', 'second person', 'no point of view'], 'The narrator uses we and is part of the action.'],
      ['A narrator tells what every character is thinking and feeling. This is...', 'third-person omniscient', ['first person', 'third-person limited', 'second person'], 'Omniscient means all-knowing.'],
      ['A narrator uses she and tells only Ella\'s thoughts. This is...', 'third-person limited', ['third-person omniscient', 'first person', 'second person'], 'Limited means the narrator knows only one character\'s mind.'],
      ['Which sentence is written in first person?', 'My hands shook as I stepped onto the stage.', ['His hands shook as he stepped onto the stage.', 'Their hands shook on stage.', 'Hands shake when people are nervous.'], 'It uses my and I.'],
      ['Which sentence is written in third person?', 'The twins hid their surprise in the closet.', ['I hid the surprise in the closet.', 'We hid our surprise in the closet.', 'My sister and I hid it.'], 'It uses the twins and their, not I or we.'],
      ['Why might an author choose first person?', 'to let readers feel close to the narrator\'s thoughts', ['to tell what every character thinks and feels', 'to make the story shorter and easier to read', 'to avoid having any narrator in the story'], 'First person shares one character\'s inside view.'],
      ['"You walk into the dark cave and hear a drip." What point of view uses you like this?', 'second person', ['first person', 'third person', 'omniscient'], 'Second person speaks to the reader as you.'],
      ['In a first-person story, what can the narrator NOT know for sure?', 'what other characters are secretly thinking', ['their own feelings and memories', 'what they see around them', 'what they hear other people say'], 'A first-person narrator only knows their own mind.']]},
  {id:'e5_read', t:'Compare and summarize', std:'RI.5.2',
    learn:'A summary tells the main ideas in your own words, briefly, without opinions. Find two or three main ideas and the most important details that support them.',
    ex:'Summary of a text about recycling: Recycling turns used materials into new products, which saves resources and reduces trash in landfills.',
    read:[{title:'Why Do Leaves Change Color?', text:'In spring and summer, leaves are green because of chlorophyll, a substance that helps plants make food from sunlight. Chlorophyll is so plentiful that it hides other colors in the leaf.\nAs fall arrives, the days grow shorter and cooler. Many trees stop making chlorophyll and get ready to rest for the winter. As the green fades, yellow and orange colors that were there all along begin to show.\nSome trees, like many maples, also make new red and purple colors in the fall. Sunny days and cool nights help make these colors brighter.\nEventually the leaves fall, and the tree rests until spring.', qs:[
      ['Why are leaves green in summer?', 'They are full of chlorophyll.', ['They are wet.', 'They are new.', 'The sky makes them green.'], 'Chlorophyll makes leaves green and hides other colors.'],
      ['Where do the yellow and orange colors come from?', 'They were in the leaf all along, hidden by the green.', ['The tree makes them from rain water in the fall.', 'Insects paint them on the leaves at night.', 'They soak up from the soil when it gets cold.'], 'The text says the colors "were there all along".'],
      ['What causes trees to stop making chlorophyll?', 'shorter, cooler days', ['too much rain', 'strong winds', 'hungry animals'], 'As fall brings shorter, cooler days, trees stop making chlorophyll.'],
      ['What helps make red colors brighter?', 'sunny days and cool nights', ['cloudy days and warm nights', 'snow', 'more chlorophyll'], 'The third paragraph gives sunny days and cool nights.'],
      ['Which is the best summary?', 'In fall, trees stop making green chlorophyll, so hidden yellows and oranges show, and some trees make new reds before the leaves drop.', ['Maple trees are always red, and other trees turn yellow because the sun burns their leaves in summer.', 'Leaves fall in winter because they get tired, and then the tree makes new green chlorophyll for spring.', 'Chlorophyll is a yellow substance that trees make more of in the fall, which changes the leaf colors.'], 'A good summary covers the main ideas from start to finish.']]},
     {title:'The Lunchroom Problem', text:'Every day, the lunch line at Pine Hill School stretched out the door. By the time the last class got their trays, they had only ten minutes to eat.\nThe student council took a survey. Most students said the problem was the single line where everyone waited for every item.\nCouncil members proposed two lines: one for hot lunch and one for sandwiches and salads. They also asked if fifth graders could help serve drinks.\nThe principal agreed to try it for two weeks. The wait dropped from 15 minutes to 6. Now every class gets at least 20 minutes to eat, and the council is planning its next project: more benches for the playground.', qs:[
      ['What was the main problem?', 'The lunch line was too long, so students had little time to eat.', ['The food was served cold to the last classes.', 'The school had no lunchroom, so students ate outside.', 'Students did not like the salads and sandwiches.'], 'The line stretched out the door, leaving ten minutes to eat.'],
      ['How did the council find out the cause?', 'They took a survey.', ['They asked the principal to guess.', 'They read a book.', 'They timed the buses.'], 'The student council took a survey.'],
      ['What was one part of the solution?', 'two separate lines', ['a longer lunch period for teachers', 'no more hot lunch', 'eating outside'], 'They proposed one line for hot lunch and one for sandwiches and salads.'],
      ['How do we know the solution worked?', 'The wait dropped from 15 minutes to 6.', ['The principal liked the food.', 'They planned more benches.', 'Fifth graders were tired.'], 'The numbers show the wait got much shorter.'],
      ['How is the text organized?', 'problem and solution', ['a list of recipes', 'a poem', 'a timeline of history'], 'It describes a problem, then how it was solved.']]}]}
];
