/* ===================== K-12 spelling word lists (k12spell.js) =====================
   Grade-level spelling lists used by the Spelling Bee and Word Builder games and the spelling practice.
   Each entry is 'word|sentence'. The sentence must contain the word exactly once: games read it aloud
   ("word. sentence. word.") and show it with the word blanked out. Lists follow the usual order of
   phonics and spelling patterns taught in each grade (short vowels, then silent e, digraphs, vowel teams,
   endings, prefixes and suffixes, then academic and commonly misspelled words). Original McLearn sentences.
   'HS' is the high school list of commonly misspelled words. Emojis give K-1 picture clues. */
const K12_SPELL = {
  K:['cat|The cat sat on the mat.|🐱', 'dog|My dog can run fast.|🐶', 'sun|The sun is hot today.|☀️', 'hat|I put on my red hat.|🎩', 'bed|I go to bed at night.|🛏️',
    'pig|The pig rolls in the mud.|🐷', 'red|A stop sign is red.|🛑', 'big|An elephant is big.|🐘', 'cup|Fill the cup with milk.|🥛', 'map|We used a map to find the park.|🗺️',
    'run|I like to run and jump.|🏃', 'bug|A bug is on the leaf.|🐛', 'hen|The hen sat on her eggs.|🐔', 'box|The toys are in the box.|📦', 'fan|The fan keeps us cool.|🌀',
    'ten|I can count to ten.|🔟', 'bus|We ride the bus to school.|🚌', 'fox|The fox has a bushy tail.|🦊', 'van|Dad drives a blue van.|🚐', 'net|The fish swam into the net.|🥅',
    'the|The bird can sing.|', 'and|I have a cat and a dog.|', 'see|I can see the moon.|🌙', 'is|The sky is blue.|', 'can|I can hop on one foot.|'],
  '1':['cake|We ate cake at the party.|🎂', 'bike|I ride my bike after school.|🚲', 'home|We walked home from the park.|🏠', 'rope|Hold on to the rope.|🪢', 'cute|The puppy is cute.|🐶',
    'ship|The ship sailed on the sea.|🚢', 'fish|A fish swims in the pond.|🐟', 'chin|He has paint on his chin.|', 'that|Is that your coat?|', 'when|When will we eat lunch?|',
    'frog|The frog jumped into the pond.|🐸', 'stop|Stop at the red light.|🛑', 'clap|Clap your hands to the beat.|👏', 'nest|The bird built a nest.|🪺', 'jump|Can you jump over the rope?|',
    'tree|An apple grew on the tree.|🌳', 'rain|Rain falls from the clouds.|🌧️', 'boat|We rowed the boat across the lake.|🛶', 'play|Let us play a game.|', 'green|Grass is green.|',
    'said|Mom said it was time for bed.|', 'were|We were at the zoo all day.|', 'they|They like to read books.|', 'what|What is your name?|', 'come|Come to my house after school.|'],
  '2':['night|The stars shine at night.', 'light|Turn on the light, please.', 'snow|White snow covered the yard.', 'grow|Plants need water to grow.', 'about|The book is about a brave girl.',
    'around|We walked around the lake.', 'because|I wore a coat because it was cold.', 'friend|My friend sits next to me.', 'jumped|The cat jumped onto the table.', 'playing|The children are playing outside.',
    'wanted|She wanted to win the race.', 'happy|The baby is happy when she smiles.', 'funny|The clown told a funny joke.', 'start|The race will start at noon.', 'world|We looked at a map of the world.',
    'first|I was first in line for lunch.', 'bird|A bird sang in the tree.', 'turn|It is your turn to roll the dice.', 'school|We learn to read at school.', 'book|I read a book about sharks.',
    'mouse|A mouse ran under the door.', 'cloud|A gray cloud covered the sun.', 'toy|My favorite toy is a truck.', 'coin|I found a coin on the sidewalk.', 'again|Please read the story again.'],
  '3':['before|Wash your hands before you eat.', 'often|We often walk to the library.', 'beautiful|The sunset was beautiful.', 'answer|Raise your hand to answer.', 'question|May I ask a question?',
    'different|Every snowflake is different.', 'thought|I thought the test was easy.', 'through|The train went through a tunnel.', 'enough|Do we have enough chairs?', 'together|We built the fort together.',
    'stopped|The bus stopped at the corner.', 'hoping|I am hoping for a sunny day.', 'babies|The babies are asleep.', 'knife|Use a knife to cut the bread.', 'write|Please write your name at the top.',
    'animal|A whale is a large animal.', 'surprise|We planned a surprise party for Dad.', 'birthday|My birthday is in June.', 'afternoon|We play soccer in the afternoon.', 'everyone|Everyone clapped at the end of the show.',
    'unhappy|The lost puppy looked unhappy.', 'careful|Be careful on the icy steps.', 'sentence|Begin each sentence with a capital letter.', 'favorite|Blue is my favorite color.', 'February|February is the shortest month.'],
  '4':['their|The students put their bags away.', 'there|Put the box over there.', 'they\'re|They\'re going to the game tonight.', 'weather|The weather turned cold and windy.', 'whether|I am not sure whether it will rain.',
    'piece|May I have a piece of pie?', 'peace|The two countries signed a peace treaty.', 'believe|I believe you can do it.', 'receive|Did you receive my letter?', 'necessary|Water is necessary for life.',
    'library|I borrowed three books from the library.', 'probably|We will probably arrive at noon.', 'government|The government collects taxes.', 'experiment|Our science experiment used baking soda.', 'temperature|The temperature dropped below freezing.',
    'already|I already finished my homework.', 'especially|I love fruit, especially peaches.', 'interesting|The museum had an interesting dinosaur display.', 'calendar|Mark the date on the calendar.', 'tomorrow|We will finish the project tomorrow.',
    'neighbor|Our neighbor waters our plants.', 'straight|Draw a straight line with a ruler.', 'caught|The goalie caught the ball.', 'island|The island was covered with palm trees.', 'machine|The machine sorts the mail.'],
  '5':['disagree|It is okay to disagree politely.', 'misspell|Try not to misspell your own name.', 'preview|Watch a preview of the movie.', 'impossible|Nothing is impossible if you keep trying.', 'unusual|It is unusual to see snow in May.',
    'careless|A careless mistake cost us a point.', 'kindness|Her kindness made everyone smile.', 'movement|The dancer\'s movement was smooth.', 'comfortable|This chair is very comfortable.', 'responsible|You are responsible for your own choices.',
    'mysterious|A mysterious box sat on the porch.', 'courageous|The courageous firefighter ran into the building.', 'description|Write a description of your bedroom.', 'decision|Choosing a book was a hard decision.', 'explanation|The teacher gave a clear explanation.',
    'environment|We must protect the environment.', 'restaurant|We ate dinner at a Mexican restaurant.', 'separate|Separate the whites from the colors.', 'definitely|I will definitely be at the game.', 'business|Her family runs a small business.',
    'convenient|The store has convenient hours.', 'committee|The committee voted on the plan.', 'opportunity|This trip is a great opportunity to learn.', 'disappear|The magician made the coin disappear.', 'recommend|I recommend this book to everyone.'],
  '6':['ancient|We studied ancient Egypt in class.', 'civilization|The Maya built a great civilization.', 'hypothesis|Write a hypothesis before the experiment.', 'ratio|The ratio of boys to girls is 1 to 1.', 'equation|Solve the equation for x.',
    'paragraph|Indent the first line of each paragraph.', 'argument|She made a strong argument for recess.', 'evidence|Use evidence from the text.', 'conclusion|State your conclusion at the end.', 'summary|Write a short summary of the chapter.',
    'atmosphere|Earth\'s atmosphere protects us from the sun.', 'organism|A bacterium is a tiny organism.', 'geography|Geography is the study of places.', 'continent|Africa is a large continent.', 'volume|Find the volume of the box.',
    'achievement|Finishing the marathon was a big achievement.', 'acquire|Babies acquire language by listening.', 'apparent|It was apparent that she was tired.', 'immediately|Call me immediately if you need help.', 'occasion|A wedding is a special occasion.',
    'rhythm|Clap to the rhythm of the song.', 'schedule|Check the schedule for the next bus.', 'vacuum|Please vacuum the living room.', 'guarantee|The store gives a one-year guarantee.', 'cemetery|Old trees shade the cemetery.'],
  '7':['analyze|Analyze the data in the table.', 'characteristic|Fur is a characteristic of mammals.', 'democracy|In a democracy, citizens vote.', 'photosynthesis|Plants make food through photosynthesis.', 'proportional|The two amounts are proportional.',
    'perspective|The story is told from a dog\'s perspective.', 'significant|Rain had a significant effect on the crops.', 'consequence|Every choice has a consequence.', 'exaggerate|Do not exaggerate the size of the fish.', 'occurrence|Snow in April is a rare occurrence.',
    'accommodate|The hotel can accommodate fifty guests.', 'embarrass|Please do not embarrass me in front of my friends.', 'conscience|Her conscience told her to return the wallet.', 'conscious|The patient was conscious after surgery.', 'privilege|Voting is both a right and a privilege.',
    'pronunciation|Check the pronunciation in a dictionary.', 'maintenance|The car needs regular maintenance.', 'independence|The colonies declared independence in 1776.', 'existence|Scientists debate the existence of life on Mars.', 'occasionally|We occasionally eat out on Fridays.',
    'temperament|The horse has a calm temperament.', 'parallel|Railroad tracks are parallel lines.', 'thorough|The doctor gave a thorough exam.', 'license|You need a license to drive.', 'medieval|Knights lived in medieval times.'],
  '8':['constitution|The Constitution sets up our government.', 'amendment|The First Amendment protects free speech.', 'legislature|The legislature passes state laws.', 'exponent|In 2 to the third power, 3 is the exponent.', 'function|Each input of a function has one output.',
    'acceleration|A car\'s acceleration increases as you press the gas.', 'molecule|A water molecule has three atoms.', 'irrelevant|Leave out irrelevant details.', 'persuasive|Write a persuasive letter to the mayor.', 'allusion|The poem makes an allusion to a fairy tale.',
    'bureaucracy|The bureaucracy slowed down the permit.', 'colleague|My mom asked a colleague for advice.', 'questionnaire|Please fill out the questionnaire.', 'miscellaneous|The drawer is full of miscellaneous items.', 'mischievous|The mischievous puppy hid my shoe.',
    'perseverance|Perseverance helped her finish the climb.', 'reminiscent|The smell was reminiscent of grandma\'s kitchen.', 'surveillance|The bank uses video surveillance.', 'unanimous|The vote was unanimous.', 'vengeance|The villain swore vengeance.',
    'deceive|Do not try to deceive your friends.', 'foreign|She speaks a foreign language.', 'height|Measure the height of the plant.', 'leisure|Read a book in your leisure time.', 'sufficient|We have sufficient food for the trip.'],
  HS:['accommodate|The new gym can accommodate the whole school.', 'acknowledge|Acknowledge your sources in a bibliography.', 'bibliography|List every source in the bibliography.', 'conscientious|A conscientious student checks her work.', 'connoisseur|He is a connoisseur of jazz.',
    'entrepreneur|The young entrepreneur opened a bakery.', 'hierarchy|The army has a strict hierarchy.', 'idiosyncrasy|Humming while he works is his idiosyncrasy.', 'liaison|She served as liaison between the two teams.', 'millennium|The year 2000 began a new millennium.',
    'occurred|The accident occurred at noon.', 'parliament|The prime minister spoke to parliament.', 'phenomenon|A rainbow is a natural phenomenon.', 'precede|A short speech will precede the concert.', 'proceed|Proceed to the next question.',
    'rhetoric|The speech was full of powerful rhetoric.', 'silhouette|We saw a silhouette against the window.', 'supersede|The new rule will supersede the old one.', 'threshold|He paused at the threshold of the door.', 'tyranny|The colonists protested against tyranny.',
    'vacuum|Sound cannot travel through a vacuum.', 'withhold|Do not withhold important information.', 'questionnaire|Return the questionnaire by Friday.', 'harass|It is wrong to harass anyone online.', 'definitely|I will definitely study for the final.']
};
const k12SpellKey = g => K12_SPELL[g] ? g : (+g >= 9 ? 'HS' : 'K');
const k12SpellList = g => K12_SPELL[k12SpellKey(g)].map(s => { const [w, sen, emo] = s.split('|'); return {w, sen, emo:emo || ''}; });
const k12Blank = (sen, w) => { const i = sen.toLowerCase().indexOf(w.toLowerCase()); return i < 0 ? sen : sen.slice(0, i) + '_'.repeat(Math.max(3, Math.min(w.length, 10))) + sen.slice(i + w.length); };

/* Real English words that the misspelling rules below could produce from these lists (checked against a
   275,000-word English word list); they are never offered as misspellings. */
const K12_REALW = 'abies abut act agin aid ain ake amp anima anough anted as aught babes bad bag bake bard bas bat beat beg belive bes bid big bigg bis boa boak bod boet bog bok boke boko boo boot bord bos bot bota bouk bout buat bud bug buke burd buss cain calender calp came cann cap carful carless cate cep cete chi chon cion cit cite clip clod clop clou coke coma con coni cop coreless cot cote cue cuke cureless cut dag deg dig dug eight end ere es est fash fax fen fenny fiend fin finny firs fist fix fog fon frag friand fried frig frist fro frug fun gain gree grein gren grew hame han hat heigh heir heme hen here het hether hey hierarch hight hin hip hippy hit hoe hoing hom homa homme hon hopping hoppy hot hun hut hypotheses illusion impassible ish jimp lap lay laying leasure loud meuse missell moose mop mose moue moues mous mousse muse nat net nets nett nife nigh nit not now nut oat ope oping ord os pace paly pay paying peece peg photosyntheses pice ploy ploying ply plying precode pug rad rai ran rani rato ratoo raun recede redd ree reen rein ren review rid rin ripe rite rod roe roin round row rud ruin sad sadi sae sai san scedule sea sei sen separata shool shop si sin sip snaw son sop sopped sow specially stap stapped star stat step stepped stoped straught streight sturt sue suid summar summery sunn tan tarn tart tat tay tee tern the thee thir tho though three through thy tin ton top topped torn trie trough true tun ump umped unction urn us ute vin waned ward ware wat wee weer wen wero wether wha whet whin whit whither whot wire wite withheld wold wonted word wore wrate writ wrote'.split(' ');

/* ---------- Spelling course: each grade's list split into weekly lists of five words ---------- */
const K12_SPSTD = g => g === 'K' ? 'L.K.2' : +g <= 8 ? `L.${g}.2` : +g <= 10 ? 'L.9-10.2' : 'L.11-12.2';
/* Three misspellings of a word: a dropped letter, a doubled or undoubled letter, two letters swapped, or a
   vowel swap. Real words (any spelling list word or K12_REALW) are never used as misspellings. */
function k12Miss(w){
  const all = new Set(Object.values(K12_SPELL).flat().map(s => s.split('|')[0].toLowerCase()).concat(K12_REALW)), out = new Set(), V = 'aeiou';
  const tries = [];
  for (let i = 0; i < w.length; i++) { if (w.length > 3) tries.push(w.slice(0, i) + w.slice(i + 1));
    if (/[a-z]/.test(w[i]) && !V.includes(w[i])) tries.push(w.slice(0, i + 1) + w[i] + w.slice(i + 1));
    if (i < w.length - 1 && w[i] !== w[i + 1] && /[a-z]/.test(w[i + 1])) tries.push(w.slice(0, i) + w[i + 1] + w[i] + w.slice(i + 2));
    if (V.includes(w[i])) for (const v of V) if (v !== w[i]) tries.push(w.slice(0, i) + v + w.slice(i + 1));
    if (i > 0 && w[i] === w[i - 1]) tries.push(w.slice(0, i) + w.slice(i + 1)); }
  for (const t of KSH(tries)) { if (out.size >= 3) break; if (t !== w && t.length > 1 && !all.has(t.toLowerCase()) && !/'.*'|^'/.test(t)) out.add(t); }
  return [...out];
}
const K12SP = {};
K12_GRADES.forEach(g => { const L = k12SpellList(g), sk = [];
  for (let i = 0; i < L.length; i += 5) { const ws = L.slice(i, i + 5), n = i / 5 + 1;
    sk.push({id:`sp${g}_${n}`, t:`List ${n}: ${ws.map(x => x.w).join(', ')}`, std:K12_SPSTD(g),
      learn:'Hear the word, then say it slowly and listen for every sound. Think about the spelling patterns you know. Then look at the word, cover it, write it from memory and check it. In practice you will spell each word and pick its correct spelling.',
      ex:ws.map(x => `${x.w}: ${x.sen}`).join(' '), spell:ws}); }
  K12SP[g] = sk; });
