/* ===================== Rewards: reasons to come back =====================
   Points and levels from the learner's own saved work; a daily gift (bonus points that grow with a gift streak,
   plus a study tip or a bonus challenge question); a welcome-back gift after 3 or more days away; streak shields
   (one earned per 7-day streak, up to 2 held) that save a streak after one missed day; bonus lessons, some of
   them surprises that unlock as lessons are finished; reward badges; printable rewards; and app colors to unlock.
   Everything is computed and kept on the device (S.bonusPts, S.gifts, S.giftToday, S.bonusRead, S.shieldDays,
   S.shieldsUsed, S.accent, S.lastSeen), so it works offline and costs nothing. */
I.rewards = '<rect x="3" y="8" width="18" height="13" rx="2"/><path d="M3 12h18M12 8v13M12 8c-2-4-6-4-6-1s4 1 6 1c2 0 6 2 6-1s-4-3-6 1"/>';
NAV.push(['rewards', 'Rewards and bonuses']);
['gifts', 'bonusRead', 'shieldDays'].forEach(k => { if (!Array.isArray(S[k])) S[k] = []; });
S.bonusPts = Number.isFinite(+S.bonusPts) ? +S.bonusPts : 0; S.shieldsUsed = Number.isFinite(+S.shieldsUsed) ? +S.shieldsUsed : 0;

/* ---------- Points and levels ---------- */
const LEVELS = [[0, 'Starter'], [100, 'Explorer'], [300, 'Achiever'], [700, 'Scholar'], [1500, 'Expert'], [3000, 'Master'], [6000, 'Legend']];
let RW_IN = false;
function points(){
  if (RW_IN) return 0; RW_IN = true;
  try {
    const wrong = Math.max(0, S.questionAttempts - S.correctAnswers), days = typeof activeDays === 'function' ? activeDays().size : 0;
    const badges = typeof earnedBadges === 'function' ? earnedBadges().filter(b => !/^level-/.test(b.id)).length : 0;
    return S.completedLessons.length * 10 + S.correctAnswers * 2 + wrong + S.practiceHistory.length * 5 + S.examHistory.filter(h => !h.half).length * 40
      + days * 10 + badges * 25 + S.bonusRead.length * 15 + S.bonusPts;
  } finally { RW_IN = false; }
}
const levelOf = p => { let k = 0; LEVELS.forEach((l, i) => { if (p >= l[0]) k = i; }); return k; };
const ptsBreakdown = () => [['Lessons finished', S.completedLessons.length, 10], ['Correct answers', S.correctAnswers, 2], ['Other answers', Math.max(0, S.questionAttempts - S.correctAnswers), 1], ['Practice sets', S.practiceHistory.length, 5],
  ['Full practice exams', S.examHistory.filter(h => !h.half).length, 40], ['Study days', typeof activeDays === 'function' ? activeDays().size : 0, 10], ['Badges', typeof earnedBadges === 'function' ? earnedBadges().filter(b => !/^level-/.test(b.id)).length : 0, 25], ['Bonus lessons read', S.bonusRead.length, 15]];

/* ---------- Streak shields ---------- */
const shieldsEarned = () => Math.floor((typeof bestStreak === 'function' ? bestStreak() : 0) / 7);
const shieldsHeld = () => Math.max(0, Math.min(2, shieldsEarned() - S.shieldsUsed));
(function useShield(){
  const days = new Set([...S.activity.map(a => localDay(a.date)), ...(S.reviewDays || []), ...S.shieldDays]);
  const d1 = new Date(); d1.setDate(d1.getDate() - 1); const d2 = new Date(); d2.setDate(d2.getDate() - 2);
  if (days.has(localDay()) || days.has(localDay(d1)) || !days.has(localDay(d2)) || !shieldsHeld()) return;
  S.shieldDays.push(localDay(d1)); S.shieldsUsed++; S.shieldSaved = (S.shieldSaved || 0) + 1; save();
  setTimeout(() => toast('A streak shield saved your streak while you were away. Study today to keep it going.'), 900);
})();

/* ---------- Welcome back and daily gift ---------- */
const RW_AWAY = S.lastSeen ? Math.round((+new Date(localDay() + 'T12:00') - +new Date(S.lastSeen + 'T12:00')) / 864e5) : 0;
if (RW_AWAY >= 3) S.welcomeBack = true;
S.lastSeen = localDay(); save();
const giftStreak = () => { const g = new Set(S.gifts); let n = 0; const d = new Date(); if (!g.has(localDay(d))) d.setDate(d.getDate() - 1); while (g.has(localDay(d))) { n++; d.setDate(d.getDate() - 1); } return n; };
const giftReady = () => !S.gifts.includes(localDay());
const TIPS = [
  'Close the book and write down everything you remember. Then check. Pulling ideas out of memory makes them stick far better than rereading.',
  'Study a topic again tomorrow and again in a few days. Short sessions spread out beat one long session.',
  'Mix problem types in one practice set. It feels harder, and that is why it works: you learn to choose the right method.',
  'Before you read, turn the heading into a question. Then read to answer it.',
  'Explain today\'s lesson out loud to an imaginary student. The spots where you stumble are what to study next.',
  'Put your phone in another room while you study. Even a silent phone nearby pulls at your attention.',
  'Make an if-then plan: "If it is 7 p.m., then I open one lesson." Plans tied to a time and place get done.',
  'Sleep is when the brain files away what you learned. A good night before a test beats a late cram.',
  'After every missed question, write one sentence on why the right answer is right. Patterns in your mistakes show what to fix.',
  'On a multiple-choice question, cross out the answers you know are wrong first. Your odds go up with each one.',
  'Start with the easiest five minutes. Getting started is the hardest part, and momentum carries you.',
  'Draw it. A quick sketch, chart or timeline gives your memory a second path to the idea.',
  'Set a 25-minute timer, study until it rings, then take a 5-minute break. Repeat. Small sprints keep focus fresh.',
  'Write the three ideas from today you most want to remember on a sticky note, and read it tomorrow morning.'
];
function newGift(){
  const started = courses.filter(c => c.full && prog(c.id).started && c.questions.some(q => !q.p)), r = Math.random();
  if (started.length && r < 0.5) { const c = started[Math.floor(Math.random() * started.length)], pool = c.questions.map((q, i) => i).filter(i => !c.questions[i].p);
    return {kind:'q', c:c.id, qi:pool[Math.floor(Math.random() * pool.length)], picked:null}; }
  return {kind:'tip', t:Math.floor(Math.random() * TIPS.length)};
}
function giftCard(){
  const g = S.giftToday && S.giftToday.day === localDay() ? S.giftToday : null, gs = giftStreak();
  if (giftReady()) return `<section class="sec band gift"><h2>🎁 Your daily gift is ready</h2><p>Open it for ${10 + Math.min(20, gs * 2)} bonus points${gs ? ` (your gift streak is ${gs} day${gs === 1 ? '' : 's'}: the bonus grows by 2 each day in a row, up to +20)` : ''}${S.welcomeBack ? ', plus a 25-point welcome-back bonus' : ''}. Inside: a study tip or a bonus challenge question.</p><button class="btn" data-act="giftOpen">Open today's gift</button></section>`;
  if (!g) return '';
  if (g.kind === 'tip') return `<section class="sec band gift"><h2>Today's gift: a study tip</h2><p>${esc(TIPS[g.t] || TIPS[0])}</p><p class="tiny muted">Come back tomorrow for another gift. Gift streak: ${gs} day${gs === 1 ? '' : 's'}.</p></section>`;
  const c = byId(g.c), q = c && c.questions[g.qi];
  if (!q) return '';
  return `<section class="sec band gift"><h2>Today's gift: a bonus challenge</h2><p class="small muted">From ${esc(c.title)}. Get it right for 5 more points.</p><p><b>${esc(q.q)}</b></p>
    <div class="opts">${q.choices.map((ch, k) => `<button class="opt ${g.picked !== null ? (k === q.answer ? 'right' : k === g.picked ? 'wrong' : '') : ''}" data-act="giftAnswer" data-k="${k}" ${g.picked !== null ? 'disabled' : ''}><span class="k">${'ABCDEFGH'[k]}</span><span>${esc(ch)}</span></button>`).join('')}</div>
    ${g.picked !== null ? `<p class="${g.picked === q.answer ? 'ok' : ''}">${g.picked === q.answer ? 'Correct! +5 points.' : 'Not this time.'} ${esc(q.explanation || '')}</p>` : ''}<p class="tiny muted">Come back tomorrow for another gift.</p></section>`;
}

/* ---------- Bonus lessons ---------- */
const BONUS = [
  {id:'retrieval', title:'The test that teaches: retrieval practice', unlock:'Welcome gift', test:() => true,
    text:`Most people study by rereading and highlighting. It feels productive because the page looks familiar. But familiar is not the same as remembered.\n\nRetrieval practice means pulling information out of your memory on purpose: answering questions, writing what you remember with the book closed, or explaining an idea without notes. Each time you retrieve something, you strengthen the path back to it. In a well-known experiment, students who read a passage once and then practiced recalling it remembered much more a week later than students who reread it several times, even though the rereaders felt more confident.\n\nA major review of ten common study techniques rated practice testing as one of only two with high usefulness across many ages, subjects and tests.\n\nHow to use it:\n- After each lesson, close it and write the three most important ideas from memory.\n- Use the quick checks, flashcards and practice sets before you feel ready. Struggling to remember is part of how it works.\n- Check your answers right away, and fix what you missed.`,
    task:'Close this lesson. On paper, write everything you remember from your last McLearn lesson. Then open it and circle what you missed.',
    src:[['Roediger and Karpicke (2006), Test-enhanced learning, Psychological Science', 'https://doi.org/10.1111/j.1467-9280.2006.01693.x'], ['Dunlosky and others (2013), Improving students\' learning with effective learning techniques', 'https://doi.org/10.1177/1529100612453266']]},
  {id:'spacing', title:'Study less, remember more: spacing', unlock:'Reach the Explorer level (100 points)', test:p => p >= 100,
    text:`Cramming can get you through tomorrow's quiz, but most of it fades within days. Spacing means studying the same material in several shorter sessions spread over time instead of one long session.\n\nA large review of hundreds of experiments found that spreading practice out improves long-term memory, and that the best gap grows with how long you need to remember: for a test a week away, review after a day or two; for a test months away, gaps of a week or more work well.\n\nSpacing works partly because a little forgetting between sessions makes the next retrieval harder, and harder retrieval builds stronger memory.\n\nHow to use it:\n- Plan to touch each topic at least three times: the day you learn it, a few days later and a week or two after that.\n- Use the app's spaced review. It schedules the gaps for you.\n- Keep sessions short. Twenty focused minutes on several days beats two hours once.`,
    task:'Open your calendar and block three short review sessions for your current unit: tomorrow, in three days and in ten days.',
    src:[['Cepeda and others (2006), Distributed practice in verbal recall tasks, Psychological Bulletin', 'https://doi.org/10.1037/0033-2909.132.3.354'], ['Dunlosky and others (2013), effective learning techniques', 'https://doi.org/10.1177/1529100612453266']]},
  {id:'cornell', title:'Notes that study for you: the Cornell method', unlock:'Surprise: finish 5 lessons', surprise:5, test:() => S.completedLessons.length >= 5,
    text:`The Cornell note-taking system, developed at Cornell University, turns a page of notes into a self-quiz.\n\nDivide the page into three parts: a narrow cue column on the left, a wide notes column on the right and a summary strip across the bottom.\n\n1. During the lesson, write notes in the right column. Use short phrases, not full sentences.\n2. Soon after, write questions or key words in the left column that the notes answer.\n3. At the bottom, summarize the page in two or three sentences.\n4. To study, cover the right column and answer the questions in the left column out loud. That is retrieval practice built into your notes.\n\nThe McLearn guided notes handouts follow the same idea: fill in the key ideas, then write a summary in your own words.`,
    task:'Make a Cornell page for your next lesson. Afterward, cover the notes column and answer your own cue questions.',
    src:[['Cornell University Learning Strategies Center, The Cornell note-taking system', 'https://lsc.cornell.edu/how-to-study/taking-notes/cornell-note-taking-system/']]},
  {id:'nerves', title:'Calm test nerves', unlock:'Study 3 days in a row', test:() => typeof bestStreak === 'function' && bestStreak() >= 3,
    text:`Some nervousness before a test is normal, and a little can even sharpen focus. Trouble starts when worry crowds out the working memory you need for the questions.\n\nTwo simple, research-tested moves help:\n\n1. Write it out. In one study, students who spent 10 minutes before an exam writing freely about their worries scored higher than students who sat quietly. Putting the worry on paper seems to free up mental space.\n2. Rename the feeling. A racing heart is your body getting ready to perform. In another study, students told that this arousal can help them performed better on a practice math test.\n\nAlso: take a slow breath in through your nose and a longer breath out before you start; read every question fully; skip a hard one and come back; and remember that one test does not define you.\n\nIf worry is affecting your daily life, talk with a counselor or doctor. Support helps.`,
    task:'Before your next practice exam, write for five minutes about anything worrying you, then tear up the page and begin.',
    src:[['Ramirez and Beilock (2011), Writing about testing worries boosts exam performance, Science', 'https://doi.org/10.1126/science.1199427'], ['Jamieson and others (2010), Turning the knots in your stomach into bows, Journal of Experimental Social Psychology', 'https://doi.org/10.1016/j.jesp.2009.08.016']]},
  {id:'interleave', title:'Mix it up: interleaving', unlock:'Surprise: finish 10 lessons', surprise:10, test:() => S.completedLessons.length >= 10,
    text:`Most textbooks practice one kind of problem at a time: ten of type A, then ten of type B. That is called blocked practice. Interleaving mixes types together: A, C, B, A, B, C.\n\nBlocked practice feels smooth, because you already know which method to use. But a real test is mixed, so the hard part is choosing the method. Interleaving trains exactly that.\n\nIn a math study, students who practiced mixed problem types scored far higher on a test a week later than students who practiced in blocks, even though they made more mistakes during practice.\n\nHow to use it:\n- Once you have learned two or more topics, practice them mixed. Use the interleaved set or a full practice exam.\n- Before you solve, say which kind of problem it is and why.\n- Expect it to feel harder. That effort is the learning.`,
    task:'Take a mixed practice set. For each question, write the topic before you answer.',
    src:[['Rohrer and Taylor (2007), The shuffling of mathematics problems improves learning, Instructional Science', 'https://doi.org/10.1007/s11251-007-9015-8']]},
  {id:'ifthen', title:'If-then plans that get done', unlock:'Study 7 days in a row', test:() => typeof bestStreak === 'function' && bestStreak() >= 7,
    text:`"I will study more" rarely happens. "If it is 7 p.m. on a weekday, then I open one McLearn lesson at the kitchen table" usually does.\n\nThis kind of plan is called an implementation intention. It links a specific situation (the if) to a specific action (the then). A review of nearly 100 studies found that people who made if-then plans reached their goals more often than people who only set the goal.\n\nIf-then plans also handle obstacles: "If I feel too tired to study, then I do just one quick check." Small and specific beats big and vague.\n\nHow to use it:\n- Pick a time and place you already pass through every day.\n- Make the action small enough to start in under a minute.\n- Write the plan down and put it where you will see it.`,
    task:'Write two if-then plans: one for when you will study, and one for your most common excuse.',
    src:[['Gollwitzer (1999), Implementation intentions, American Psychologist', 'https://doi.org/10.1037/0003-066X.54.7.493'], ['Gollwitzer and Sheeran (2006), Implementation intentions and goal achievement: a meta-analysis', 'https://doi.org/10.1016/S0065-2601(06)38002-1']]},
  {id:'elaborate', title:'Ask why and how', unlock:'Surprise: finish 20 lessons', surprise:20, test:() => S.completedLessons.length >= 20,
    text:`Facts stick better when they connect to things you already know. Elaboration means asking "Why is this true?" and "How does this connect to something I know?" as you study.\n\nFor example, instead of memorizing that spaced study works, ask why. (Because a little forgetting makes the next recall harder, and harder recall builds memory.) Now the fact has a reason attached, and reasons are easier to remember than bare facts.\n\nA review of study techniques rated this kind of why-questioning as moderately useful, especially when you already know something about the topic.\n\nHow to use it:\n- For each key term, write one example from your own life or work.\n- Compare two ideas: how are they alike, and how are they different?\n- When you get a question right, ask yourself why each wrong choice is wrong.`,
    task:'Pick three key terms from your current unit. For each, write why it matters and one real example.',
    src:[['Dunlosky and others (2013), effective learning techniques', 'https://doi.org/10.1177/1529100612453266']]},
  {id:'guess', title:'Smart moves on multiple-choice tests', unlock:'Reach the Achiever level (300 points)', test:p => p >= 300,
    text:`Knowing the content comes first. These habits help you show what you know.\n\n1. Read the question before the choices, and predict the answer. Then look for the choice that matches.\n2. Watch the key words: not, except, best, first, most likely.\n3. Cross out choices you know are wrong. Each one you remove raises your odds.\n4. Two choices that say opposite things often mean one of them is right.\n5. Do not change an answer just from nerves. Change it when you find a clear reason.\n6. Keep moving. Mark a hard question, answer it with your best guess, and come back if time allows.\n7. Never leave a question blank unless your test's rules say wrong answers cost points. Check the official rules for your test; many common tests, such as the ACT, the SAT and Praxis tests, score only correct answers.`,
    task:'On your next practice set, cross out at least one wrong choice on every question before you answer.',
    src:[['ACT, Test-taking tips', 'https://www.act.org/content/act/en/products-and-services/the-act/test-preparation.html'], ['College Board, SAT Suite', 'https://satsuite.collegeboard.org/sat'], ['ETS, Praxis', 'https://www.ets.org/praxis.html']]},
  {id:'sleep', title:'Sleep: the study session you don\'t see', unlock:'Surprise: finish 30 lessons', surprise:30, test:() => S.completedLessons.length >= 30,
    text:`Sleep is not time off from learning. While you sleep, the brain replays and organizes what you practiced during the day, which helps move it into long-term memory.\n\nAdults need 7 or more hours a night, and teens need more. Pulling an all-nighter before a test trades memory and focus for a few extra hours of tired reading, which is a bad deal.\n\nHow to use it:\n- Study the hardest material earlier in the day or evening, then sleep on it.\n- Keep a steady bedtime the week before a big test, not just the night before.\n- Put screens away 30 minutes before bed.\n- A short nap of 20 minutes or so can help you recharge without grogginess.`,
    task:'For the next three nights, write your bedtime and wake time. Is your sleep giving your learning a chance?',
    src:[['CDC, About sleep', 'https://www.cdc.gov/sleep/about/index.html'], ['NIH NINDS, Brain basics: understanding sleep', 'https://www.ninds.nih.gov/health-information/public-education/brain-basics/brain-basics-understanding-sleep']]},
  {id:'teach', title:'Teach it to learn it', unlock:'Reach the Scholar level (700 points)', test:p => p >= 700,
    text:`Teachers often say they learned their subject best when they had to teach it. Research agrees: explaining material to someone else, or even preparing to, helps the explainer understand and remember it.\n\nIn one set of studies, students who studied a lesson and then explained it on video to an imagined audience understood it better than students who only restudied it.\n\nTeaching forces you to organize ideas, find gaps and put things in your own words.\n\nHow to use it:\n- After each unit, teach it in five minutes to a friend, a family member or your phone's camera.\n- Use the app's "Explain it back" box after each lesson.\n- Join or start a study group and take turns teaching a lesson.\n- When you get stuck while explaining, mark that spot. That is exactly what to study next.`,
    task:'Record a two-minute explanation of your last lesson as if teaching a new student. Watch it, and note one gap.',
    src:[['Fiorella and Mayer (2013), The relative benefits of learning by teaching, Contemporary Educational Psychology', 'https://doi.org/10.1016/j.cedpsych.2013.06.001']]}
];
const bonusOpen = b => { try { return b.test(points()); } catch (e) { return false; } };
/* Surprise: tell the learner the moment a surprise bonus lesson opens. */
AFTER.push(() => {
  const open = BONUS.filter(bonusOpen).map(b => b.id);
  if (!Array.isArray(S.bonusSeen)) { S.bonusSeen = open; save(); return; }
  const fresh = open.filter(id => !S.bonusSeen.includes(id)); if (!fresh.length) return;
  S.bonusSeen = [...S.bonusSeen, ...fresh]; save();
  const b = BONUS.find(x => x.id === fresh[0]); log('Unlocked a bonus lesson: ' + b.title);
  setTimeout(() => toast(`${b.surprise ? 'Surprise! ' : ''}You unlocked a bonus lesson: ${b.title}. Find it in Rewards.`), 400);
});
PV.bonus = id => { const b = BONUS.find(x => x.id === id);
  if (!b) return `<div class="band"><h1 tabindex="-1">Bonus lesson not found</h1><a class="btn quiet" href="#rewards">Back to rewards</a></div>`;
  if (!bonusOpen(b)) return `<p class="small"><a href="#rewards">Rewards and bonuses</a></p><div class="band"><h1 tabindex="-1">${b.surprise ? 'A surprise is waiting' : esc(b.title)}</h1><p>This bonus lesson is still locked. To unlock it: ${esc(b.unlock.replace(/^Surprise: /, ''))}.</p><a class="btn" href="#rewards">See all rewards</a></div>`;
  const read = S.bonusRead.includes(b.id);
  return `<p class="small"><a href="#rewards">Rewards and bonuses</a></p><span class="tag">Bonus lesson</span><h1 tabindex="-1">${esc(b.title)}</h1><div class="reading">${paras(b.text)}</div>
  <section class="band"><h2>Try it</h2><p>${esc(b.task)}</p></section>
  <section class="band"><h2>Sources</h2><ul class="small">${b.src.map(s => `<li>${esc(s[0])}: <a href="${esc(s[1])}" target="_blank" rel="noopener">${esc(s[1])}</a></li>`).join('')}</ul></section>
  <div class="row">${read ? '<span class="ok">✓ Read. +15 points earned.</span>' : `<button class="btn" data-act="bonusDone" data-id="${b.id}">I read it: collect 15 points</button>`}<a class="btn quiet" href="#rewards">Back to rewards</a></div>`; };

/* ---------- Printable rewards ---------- */
const PRINTS = [
  ['planner', 'Weekly study planner', 'Welcome gift', () => true],
  ['bookmarks', 'Study-tip bookmarks', 'Reach the Explorer level', p => p >= 100],
  ['stickers', 'My badge sticker sheet', 'Earn your first badge', () => typeof earnedBadges === 'function' && earnedBadges().length > 0],
  ['streakaward', 'Study streak award', 'Study 7 days in a row', () => typeof bestStreak === 'function' && bestStreak() >= 7],
  ['levelaward', 'Level-up certificate', 'Reach the Achiever level', p => p >= 300],
  ['halloffame', 'Hall of fame certificate', 'Reach the Master level', p => p >= 3000]
];
function rewardDoc(id){
  const nm = esc(S.name || 'Learner'), p = points(), lv = LEVELS[levelOf(p)][1], date = esc(new Date().toLocaleDateString(undefined, {year:'numeric', month:'long', day:'numeric'}));
  const award = (t, line) => `<div class="certp"><p class="small">${esc(CONTACT.org)} · ${esc(CONTACT.unit)}</p><h1>${t}</h1><p>This is proudly presented to</p><p class="ctitle" style="font-size:2em">${nm}</p><p>${line}</p><p class="small">${date}</p><p class="tiny">A personal reward from the McLearn app. Not a certification, license or academic credit.</p></div>`;
  if (id === 'planner') return [`My weekly study planner`, `<h1>My weekly study planner</h1><p><span class="fill">Week of: <span class="u"></span></span> <span class="fill">My goal: <span class="u" style="min-width:20em"></span></span></p><table class="grid tall"><thead><tr><th>Day</th><th>When and where (if-then plan)</th><th>What I will study</th><th class="chk">Done</th></tr></thead><tbody>${['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'].map(d => `<tr><td>${d}</td><td style="height:3em"></td><td></td><td class="chk">☐</td></tr>`).join('')}</tbody></table><h2>Review schedule</h2><p class="small">Review each new topic tomorrow, in 3 days and in 10 days.</p><table class="grid tall"><thead><tr><th>Topic</th><th>+1 day</th><th>+3 days</th><th>+10 days</th></tr></thead><tbody>${'<tr><td></td><td>☐</td><td>☐</td><td>☐</td></tr>'.repeat(6)}</tbody></table><h2>My reward when I finish this week</h2><div class="lines" style="height:4em"></div>`, false];
  if (id === 'bookmarks') return ['Study-tip bookmarks', `<div class="cards" style="grid-template-columns:repeat(4,1fr)">${TIPS.slice(0, 8).map((t, k) => `<div class="wcard" style="min-height:4.6in;justify-content:space-between"><b style="font-size:1.1em">McLearn</b><span>${esc(t)}</span><span class="tiny">Tip ${k + 1} · ${esc(CONTACT.web)}</span></div>`).join('')}</div>`, true];
  if (id === 'stickers') { const bs = earnedBadges(); return ['My badge sticker sheet', `<h1>${nm}'s badges</h1><p class="small">Cut out each badge, or print on sticker paper.</p><div class="stick">${bs.map(b => `<div><b>★</b><span>${esc(b.name)}</span></div>`).join('')}</div>`, false]; }
  if (id === 'streakaward') return ['Study streak award', award('Study Streak Award', `for studying ${bestStreak()} days in a row. Small steps, every day.`), true];
  if (id === 'levelaward') return ['Level-up certificate', award(`${lv} Level`, `for earning ${p.toLocaleString()} learning points with McLearn Media`), true];
  if (id === 'halloffame') return ['Hall of fame certificate', award('McLearn Hall of Fame', `for reaching the ${lv} level with ${p.toLocaleString()} learning points, ${S.completedLessons.length} lessons and ${S.questionAttempts.toLocaleString()} practice questions`), true];
  return null;
}

/* ---------- App colors ---------- */
const ACCENTS = [['', 'Classic clay', 0], ['ocean', 'Ocean blue', 100], ['forest', 'Forest green', 300], ['plum', 'Plum', 700]];
const applyAccent = () => { const a = ACCENTS.find(x => x[0] === S.accent && points() >= x[2]); if (a && a[0]) document.documentElement.dataset.accent = a[0]; else delete document.documentElement.dataset.accent; };
applyAccent();

/* ---------- Reward badges ---------- */
if (typeof BADGES !== 'undefined') BADGES.push(
  ['gift-7', 'Gift collector', 'Open 7 daily gifts.', () => S.gifts.length >= 7],
  ['bonus-3', 'Bonus scholar', 'Read 3 bonus lessons.', () => S.bonusRead.length >= 3],
  ['shield', 'Saved by the shield', 'Have a streak shield save your streak.', () => (S.shieldSaved || 0) >= 1],
  ['level-3', 'Scholar level', 'Earn 700 learning points.', () => points() >= 700]
);

/* ---------- The Rewards screen ---------- */
V.rewards = () => {
  const p = points(), lv = levelOf(p), next = LEVELS[lv + 1], held = shieldsHeld(), into = next ? pct(p - LEVELS[lv][0], next[0] - LEVELS[lv][0]) : 100;
  return `<h1 tabindex="-1">Rewards and bonuses</h1><p class="muted reading">Every lesson, question and study day earns points. Points raise your level and unlock bonus lessons, printable rewards and new app colors. Come back each day for a gift.</p>
  <div class="stats"><div class="stat"><span>Learning points</span><b>${p.toLocaleString()}</b><small>${next ? `${(next[0] - p).toLocaleString()} to ${next[1]}` : 'Top level reached'}</small></div>
  <div class="stat"><span>Level</span><b>${LEVELS[lv][1]}</b><small>Level ${lv + 1} of ${LEVELS.length}</small></div>
  <div class="stat"><span>Streak shields</span><b>${held}/2</b><small>One earned for each 7-day streak</small></div>
  <div class="stat"><span>Gift streak</span><b>${giftStreak()} day${giftStreak() === 1 ? '' : 's'}</b><small>${S.gifts.length} gift${S.gifts.length === 1 ? '' : 's'} opened</small></div></div>
  ${next ? `<div style="margin-top:12px">${meter(into)}<p class="tiny muted">${into}% of the way to ${next[1]}</p></div>` : ''}
  ${giftCard()}
  <section class="sec band"><h2>Bonus lessons</h2><p class="small muted">Short, research-backed lessons on how to learn. Some unlock as surprises while you study.</p><ul class="list">${BONUS.map(b => { const o = bonusOpen(b), r = S.bonusRead.includes(b.id);
    return `<li>${o ? `<a href="#bonus/${b.id}"><b>${esc(b.title)}</b></a> ${r ? '<span class="tag">Read</span>' : '<span class="tag warn">New</span>'}` : `<b>${b.surprise ? '🎁 Surprise bonus lesson' : '🔒 ' + esc(b.title)}</b>`}<br><span class="small muted">${o ? (r ? '+15 points earned' : 'Read it for +15 points') : 'Unlock: ' + esc(b.unlock.replace(/^Surprise: /, ''))}</span></li>`; }).join('')}</ul></section>
  <section class="sec band"><h2>Printable rewards</h2><ul class="list">${PRINTS.map(([id, label, how, test]) => { const o = test(p);
    return `<li><b>${o ? '' : '🔒 '}${esc(label)}</b><br><span class="small muted">${o ? 'Unlocked' : 'Unlock: ' + esc(how)}</span>${o ? `<div class="row" style="margin-top:6px"><button class="btn sm" data-act="rwPrint" data-id="${id}">Print</button><button class="btn sm quiet" data-act="rwDl" data-id="${id}">Download</button></div>` : ''}</li>`; }).join('')}</ul></section>
  <section class="sec band"><h2>App colors</h2><p class="small muted">Unlock new colors for the whole app as you level up.</p><div class="row">${ACCENTS.map(([id, label, need]) => { const o = p >= need;
    return `<button class="chip" data-act="rwAccent" data-id="${id}" aria-pressed="${(S.accent || '') === id}" ${o ? '' : 'disabled'}>${o ? '' : '🔒 '}${esc(label)}${o ? '' : ` (${need} pts)`}</button>`; }).join('')}</div></section>
  <section class="sec band"><h2>How points work</h2><table class="stack"><thead><tr><th>For each</th><th class="num">You have</th><th class="num">Points</th></tr></thead><tbody>${ptsBreakdown().map(([a, n, w]) => `<tr><td>${a}</td><td class="num" data-l="You have">${n.toLocaleString()}</td><td class="num" data-l="Points">${(n * w).toLocaleString()} <span class="tiny muted">(${w} each)</span></td></tr>`).join('')}<tr><td>Daily gifts and challenges</td><td class="num">${S.gifts.length}</td><td class="num">${S.bonusPts.toLocaleString()}</td></tr></tbody></table>
    <p class="tiny muted">Points, levels and rewards are for motivation inside the app. They are kept on this device and are not grades, scores or credentials.</p></section>
  <p class="small"><a href="#achievements">See your streaks and badges</a> · <a href="#record">Print your study activity record</a></p>`;
};
/* Home: a small nudge when today's gift is waiting */
const _homeRw = V.home;
V.home = () => { const h = _homeRw(); if (!giftReady() || !S.activity.length) return h;
  return `<a class="giftbar noprint" href="#rewards">🎁 ${S.welcomeBack ? 'Welcome back! A bonus gift is' : 'Your daily gift is'} waiting. Open it in Rewards.</a>` + h; };

Object.assign(A, {
  giftOpen(){ if (!giftReady()) return; const gs = giftStreak(), bonus = 10 + Math.min(20, gs * 2) + (S.welcomeBack ? 25 : 0);
    S.gifts.push(localDay()); S.gifts = S.gifts.slice(-400); S.bonusPts += bonus; S.giftToday = {day:localDay(), ...newGift()}; S.welcomeBack = false;
    log(`Opened the daily gift: +${bonus} points`); save(); redraw(); toast(`+${bonus} bonus points!`); },
  giftAnswer(b){ const g = S.giftToday; if (!g || g.picked !== null || g.day !== localDay()) return; const c = byId(g.c), q = c && c.questions[g.qi]; if (!q) return;
    g.picked = +b.dataset.k; S.questionAttempts++; if (g.picked === q.answer) { S.correctAnswers++; S.bonusPts += 5; } S.qLast[c.id + ':' + g.qi] = g.picked === q.answer ? 1 : 0; save(); redraw(); },
  bonusDone(b){ const id = b.dataset.id; if (!S.bonusRead.includes(id)) { S.bonusRead.push(id); log('Read a bonus lesson: ' + BONUS.find(x => x.id === id).title); save(); toast('+15 points!'); } redraw(); },
  rwPrint(b){ const d = rewardDoc(b.dataset.id); if (d) printHTML(kitHTML(d[0], d[1], d[2])); },
  rwDl(b){ const d = rewardDoc(b.dataset.id); if (d) { dl(`mclearn-${b.dataset.id}.html`, kitHTML(d[0], d[1], d[2]), 'text/html'); toast('Downloaded. Open the file to print it.'); } },
  rwAccent(b){ S.accent = b.dataset.id; save(); applyAccent(); redraw(); toast('App color changed.'); }
});
