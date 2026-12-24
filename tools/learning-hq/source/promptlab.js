/* ===================== Prompt Lab (promptlab.js) =====================
   #promptlab: hands-on practice for the prompting course. Six stations that run on this device and send nothing anywhere:
   Watch it grow (the avatar teacher adds one part at a time and the picture changes), Build it, Fix it, Trim it, Safe or not,
   and the Library (prompt-library.txt: a study prompt, a real-life prompt and a caution for every course).
   It also puts "Use AI with this course" on every course page and "Practice in the Prompt Lab" on each prompting lesson. */
const PL_LIB = Object.fromEntries(PL_TEXT.split('\n').filter(l => l && l[0] !== '#').map(l => { const p = l.split('|'); return [p[0], p.slice(1)]; }));
const PL_KEY = 'mclearn_prompts_v1'; let PLD = {parts:{}, saved:[]}; try { PLD = Object.assign(PLD, JSON.parse(localStorage.getItem(PL_KEY) || '{}')); } catch (_) {}
const plSave = () => { try { localStorage.setItem(PL_KEY, JSON.stringify(PLD)); } catch (_) {} };
const plTok = t => { const w = (String(t).match(/\S+/g) || []).length; return [w, Math.round(w / 3 * 4)]; };
I.promptlab = '<path d="M4 5h16v10H10l-5 4v-4H4z"/><path d="M8 9h8M8 12h5"/>';
NAV.push(['promptlab', 'Prompt Lab']);
const PL_ST = [['watch', 'Watch it grow', '🎬'], ['build', 'Build it', '🧱'], ['fix', 'Fix it', '🔧'], ['trim', 'Trim it', '✂️'], ['safe', 'Safe or not?', '🔒'], ['library', 'Prompt library', '📚']];
const PLB = {st:'watch', step:0, play:0, fix:0, fixPick:null, trim:0, cut:{}, safe:0, safePick:null, safeRight:0, q:'', lib:''};

/* ---------- Watch it grow ---------- */
const PL_GROW = [
  ['The start', 'Make a party invite.', 'Here is a weak prompt. Make a party invite. The AI has to guess, so we get a plain gray card.'],
  ['Goal', 'I want an invite that gets my son\'s friends to come to his birthday party.', 'First, add the goal. Now the AI knows it is a birthday party, and that we want friends to come.'],
  ['Facts', 'Leo turns 7. Saturday, May 9, at 2:00. Pine Park.', 'Next, add the facts that only you know. His name, his age, the day, the time and the place.'],
  ['Reader', 'The kids are 6 and 7. Make it fun to read out loud.', 'Now name the reader. The guests are six and seven, so the words get short and the card gets bright.'],
  ['Shape', 'Four short lines. Put the day and the place on lines of their own.', 'Give it a shape. Four short lines are easy to read on a refrigerator.'],
  ['Limits', 'No gifts, please. Do not use hard words.', 'Set a limit. We do not want gifts, so the card says so.'],
  ['Finish line', 'A parent should see when and where in five seconds.', 'Last, the finish line. A parent should find the time and the place in five seconds. Now we have a card we can use.']
];
function plCard(n){
  const T = (y, s, z, o = '') => `<text x="150" y="${y}" text-anchor="middle" font-size="${z}" font-weight="800" fill="${n >= 3 ? '#14304a' : '#444'}" ${o}>${s}</text>`;
  const bal = (x, y, c, d) => `<g class="pl-float" style="--d:${d}s"><path d="M${x} ${y + 18}q6 20-2 42" fill="none" stroke="#888" stroke-width="1.5"/><ellipse cx="${x}" cy="${y}" rx="15" ry="19" fill="${c}"/><ellipse cx="${x - 5}" cy="${y - 6}" rx="3" ry="5" fill="#fff" opacity=".6"/></g>`;
  return `<svg viewBox="0 0 300 250" class="pl-card" role="img" aria-label="${esc(n < 1 ? 'A plain gray card that says Party' : `A birthday card with ${PL_GROW.slice(1, n + 1).map(x => x[0].toLowerCase()).join(', ')} added`)}">
    <rect x="22" y="14" width="256" height="222" rx="${n >= 3 ? 20 : 4}" fill="${n >= 3 ? '#fff6d8' : n >= 1 ? '#fff' : '#d9d9d9'}" stroke="${n >= 3 ? '#e8543f' : '#999'}" stroke-width="${n >= 3 ? 5 : 2}"/>
    ${n >= 3 ? bal(48, 58, '#e8543f', 0) + bal(254, 54, '#2f6fd0', .5) + bal(232, 78, '#1f9d6b', 1) : ''}
    ${n === 0 ? T(130, 'PARTY', 26) + T(156, 'You are invited.', 13) : ''}
    ${n === 1 ? T(118, 'BIRTHDAY PARTY', 22) + T(146, 'Please come!', 16) : ''}
    ${n === 2 ? T(84, 'Birthday party for Leo, who will be', 11) + T(102, '7, on Saturday, May 9, at 2:00', 11) + T(120, 'in the afternoon at Pine Park.', 11) + T(138, 'We hope that you can attend.', 11) : ''}
    ${n === 3 ? T(94, 'Leo is 7!', 26) + T(124, 'Come and play on Saturday,', 13) + T(142, 'May 9, at 2:00 at Pine Park!', 13) : ''}
    ${n >= 4 ? T(76, 'Leo is 7!', 32) + T(108, 'Come and play!', 18) + (n >= 6 ? '<rect x="58" y="120" width="184" height="62" rx="12" fill="#14304a" class="pl-pop"/>' : '') + T(145, 'Saturday, May 9, 2:00', 16, n >= 6 ? 'style="fill:#ffd36e"' : '') + T(170, 'Pine Park', 18, n >= 6 ? 'style="fill:#fff"' : '') : ''}
    ${n >= 5 ? T(210, 'No gifts, please. Just you!', 14) : ''}
  </svg>`;
}
const plAv = say => { const [nm, svg] = typeof rmAvatar === 'function' ? rmAvatar('teacher') : ['Your teacher', '']; return `<div class="rm-tch pl-tch"><div>${svg}</div><p class="pl-bub"><b>${esc(nm)}:</b> <span id="plsay">${esc(say)}</span></p></div>`; };
function plWatch(){ const n = PLB.step;
  return `<p class="muted">Press play. Your teacher adds one part at a time, and the card changes.</p>${plAv(PL_GROW[n][2])}
  <div class="pl-two"><div class="pl-stage">${plCard(n)}</div><ol class="pl-lines" start="0">${PL_GROW.map((g, i) => `<li class="${i > n ? 'off' : i === n ? 'on' : ''}">${i <= n ? `<b>${esc(g[0])}</b> ${esc(g[1])}` : `<b>${esc(g[0])}</b>`}</li>`).join('')}</ol></div>
  <div class="row"><button class="btn" data-act="plPlay">${PLB.play ? '⏸ Pause' : '▶ Play'}</button><button class="btn quiet" data-act="plStep" data-d="-1" ${n ? '' : 'disabled'}>Back</button><button class="btn quiet" data-act="plStep" data-d="1" ${n < 6 ? '' : 'disabled'}>Next part</button><span class="small muted">${n} of 6 parts</span></div>`; }

/* ---------- Build it ---------- */
const PL_PARTS = [['goal', 'Goal', 'What do you want, and why?', 'Write a thank-you note to my son\'s coach', '🎯'], ['facts', 'Facts', 'What does the AI need to know that only you know?', 'Coach Dee drove him to every game this year', '📋'], ['reader', 'Reader and voice', 'Who is it for? How should it sound?', 'It is for her. Warm and simple, like I talk', '👤'], ['shape', 'Shape', 'How long? What layout?', 'Five short sentences', '📐'], ['limits', 'Limits', 'What must it do or not do?', 'No fancy words. Do not make up details', '🚧'], ['finish', 'Finish line', 'How will you know it is good?', 'She should be able to tell a parent wrote it', '🏁']];
const plText = () => PL_PARTS.map(([k, n]) => [n, (PLD.parts[k] || '').trim()]).filter(x => x[1]).map(([n, t], i) => (i ? n + ': ' : '') + t.replace(/([^.!?])$/, '$1.')).join('\n');
const PL_PRIV = [[/\b\d{3}-\d{2}-\d{4}\b/, 'a Social Security number'], [/\b(?:\d[ -]?){13,16}\b/, 'a card number'], [/\b\d{3}[-. )]+\d{3}[-. ]\d{4}\b/, 'a phone number'], [/[\w.+-]+@[\w-]+\.\w+/, 'an email address'], [/\bpass(word|code)\s*(is|:)/i, 'a password']];
function plOut(){ const t = plText(), [w, k] = plTok(t), n = PL_PARTS.filter(([x]) => (PLD.parts[x] || '').trim()).length, miss = PL_PARTS.filter(([x]) => !(PLD.parts[x] || '').trim()).map(x => x[1]), pv = PL_PRIV.filter(p => p[0].test(t)).map(p => p[1]);
  return `<div class="pl-meter" role="img" aria-label="${n} of 6 parts filled in">${PL_PARTS.map(([x, nm, , , e]) => `<span class="${(PLD.parts[x] || '').trim() ? 'on' : ''}"><i>${e}</i>${esc(nm.split(' ')[0])}</span>`).join('')}</div>
    ${pv.length ? `<p class="pl-warn"><b>Stop and look.</b> This seems to hold ${esc(pv.join(' and '))}. Take it out before you use the prompt.</p>` : ''}
    ${t ? `<pre class="pl-pre" id="plpre">${esc(t)}</pre><p class="small muted">${w} words, about ${k} tokens.${miss.length ? ` Still empty: ${esc(miss.join(', '))}. You may not need every part.` : ' All six parts are here.'}</p>` : '<p class="muted">Your prompt will show here as you type.</p>'}`; }
function plBuild(){ return `<p class="muted">Fill in the boxes. Your prompt comes together below. Leave a box empty if that part would not change the answer.</p>
  <form id="plform" onsubmit="return false">${PL_PARTS.map(([k, n, q, ex, e]) => `<label class="pl-f"><b>${e} ${esc(n)}</b><span>${esc(q)}</span><textarea name="${k}" rows="2" maxlength="600" placeholder="${esc('Example: ' + ex)}">${esc(PLD.parts[k] || '')}</textarea></label>`).join('')}</form>
  <section class="band"><h3 class="h4">Your prompt</h3><div id="plout" aria-live="polite">${plOut()}</div><div class="row"><button class="btn" data-act="plCopy">Copy it</button><button class="btn quiet" data-act="plKeep">Save to my prompts</button><button class="btn ghost" data-act="plClear">Clear the boxes</button></div><p class="tiny muted">The lab does not send your words to any AI. Copy your prompt into the tool you use.</p></section>
  ${PLD.saved.length ? `<section class="band"><h3 class="h4">My saved prompts (${PLD.saved.length})</h3>${PLD.saved.map((t, i) => `<div class="pl-saved"><pre class="pl-pre">${esc(t)}</pre><div class="row"><button class="btn sm quiet" data-act="plCopyT" data-i="${i}">Copy</button><button class="btn sm ghost" data-act="plDrop" data-i="${i}">Delete</button></div></div>`).join('')}</section>` : ''}`; }

/* ---------- Fix it: [weak, missing part, reason, repaired] ---------- */
const PL_FIX = [
  ['Write about my dog.', 'goal', 'The AI does not know what the writing is for. A poem? A lost dog sign?', 'Write a lost dog sign for my street. Brown beagle, red collar, named Biscuit. Missing since Monday. End with "Call the number below."'],
  ['Plan a dinner for my family tonight.', 'facts', 'It does not know how many people there are, what you have or who cannot eat what.', 'Plan a dinner for five from chicken, rice and carrots. One child cannot have milk. I have 30 minutes and one pan.'],
  ['Explain how a bill becomes a law.', 'reader', 'A second grader and a law student need very different answers.', 'Explain how a bill becomes a law to a fourth grader. Use short sentences and one example about a school rule.'],
  ['Compare these two phone plans for my mother: [plan A] [plan B].', 'shape', 'You will likely get long paragraphs. You want to see them side by side.', 'Compare these two phone plans for my mother in a table: Cost each month, Data, Fees, One worry. [plan A] [plan B]'],
  ['Write a post about our church yard sale on Saturday at 8:00.', 'limits', 'Nothing stops it from making up prices, items or a phone number.', 'Write a post about our church yard sale on Saturday at 8:00. Under 50 words. Use only the facts I gave you. Leave a blank for the address.'],
  ['Make my cover letter better. Here it is: [letter]. The job is bank teller. Keep it to one page.', 'finish', '"Better" is not clear. How will either of you know when it is done?', 'Edit my cover letter for a bank teller job. Keep it to one page. It is done when each paragraph gives one real example of being careful with money or kind to a customer. [letter]'],
  ['Tell me about exercise.', 'goal', 'Exercise for what? Is this a plan, a report or a quiz?', 'Give me a ten-minute stretch break I can do beside my desk at 3:00. No floor moves.'],
  ['Help me ask my landlord to fix the heat.', 'facts', 'It needs the dates, what you have tried and what you want.', 'Write a short, polite letter to my landlord. The heat has been out since Tuesday. I called on Wednesday and Thursday. Ask for a repair by Friday at 5:00.'],
  ['Write a talk on saving money. Five minutes.', 'reader', 'Is it for teens, parents or people about to retire?', 'Write a five-minute talk on saving money for teens with a first job. Friendly, with one story about a first paycheck.'],
  ['Give me ideas for a science project on plants for sixth grade.', 'shape', 'How many ideas? How much detail in each?', 'Give me five ideas for a sixth grade science project on plants. One line for each: the question, what I need and how many days it takes.'],
  ['Sum up this article for my class report: [article].', 'limits', 'It may add things that are not in the article.', 'Sum up this article in five sentences. Use only what is in it. If something is not clear, say so. [article]'],
  ['Write ten quiz questions on fractions for fifth grade, with answers.', 'finish', 'You did not say what a good quiz must do.', 'Write ten quiz questions on adding fractions for fifth grade, with answers. Start easy and get harder. It is good if a student who can do number ten is ready for the unit test. Show the steps so I can check each answer.']
];
function plFix(){ const i = PLB.fix % PL_FIX.length, [w, k, why, fixed] = PL_FIX[i], p = PLB.fixPick, ok = p === k;
  return `<p class="muted">Read the weak prompt. Which part does it need the most?</p><p class="small muted">Prompt ${i + 1} of ${PL_FIX.length}</p><div class="pl-weak"><span aria-hidden="true">😕</span><p>${esc(w)}</p></div>
  <div class="pl-pick" role="group" aria-label="What is missing?">${PL_PARTS.map(([x, n, , , e]) => `<button class="btn quiet${p && x === k ? ' right' : p === x ? ' wrong' : ''}" data-act="plFixPick" data-k="${x}" ${p ? 'disabled' : ''}>${e} ${esc(n)}</button>`).join('')}</div>
  <div aria-live="polite">${p ? `<p><b>${ok ? 'Yes!' : `Not quite. The best answer is ${esc(PL_PARTS.find(x => x[0] === k)[1])}.`}</b> ${esc(why)}</p><div class="pl-good"><span aria-hidden="true">😀</span><p><b>Fixed:</b> ${esc(fixed)}</p></div><button class="btn" data-act="plFixNext">${i + 1 < PL_FIX.length ? 'Next prompt' : 'Start again'}</button>` : ''}</div>`; }

/* ---------- Trim it: ~ marks words that can go ---------- */
const PL_TRIM = [
  '~Hi there! I hope you are having a great day.|Write a thank-you text to my neighbor|~, if that is not too much trouble,|for feeding my cat.|~Thank you so very much in advance!',
  '~I was just wondering if you could possibly|list five|~really good and super fun|indoor games for ages 6 to 8|~that kids would like|. No screens.',
  '~So basically what I need is for you to|explain photosynthesis|~, which is a science word that I heard in class,|in three sentences for a fifth grader|~who is in the fifth grade|.',
  '~Please, if you can,|turn these notes into|~a list, and I mean like a list with|bullets, one line each.|~Make sure that it is a list.|Keep the dates.',
  '~As an amazing world-class genius expert,|check this budget for math mistakes.|~I am so bad at math, ha ha.|Show each mistake and the right number.|~Do your very best work ever.',
  '~Okay, so this is kind of a long story, but|my flight was canceled on May 3. Write a short letter asking the airline for a refund of $212.|~I was really tired that day.|Polite and firm.|~I hope they are nice about it.'
];
function plTrim(){ const i = PLB.trim % PL_TRIM.length, segs = PL_TRIM[i].split('|').map(s => [s.replace(/^~/, ''), s[0] === '~']), full = segs.map(s => s[0]).join(' '), left = segs.filter((_, j) => !PLB.cut[j]).map(s => s[0]).join(' ').replace(/ ([.,])/g, '$1'), [w0] = plTok(full), [w1, k1] = plTok(left), hurt = segs.some((s, j) => PLB.cut[j] && !s[1]), more = segs.some((s, j) => !PLB.cut[j] && s[1]), pct = Math.round(100 * w1 / w0);
  return `<p class="muted">Tap the parts that do no work. Tap again to put one back. Keep every fact that changes the answer.</p><p class="small muted">Prompt ${i + 1} of ${PL_TRIM.length}</p>
  <div class="pl-segs">${segs.map((s, j) => `<button class="${PLB.cut[j] ? 'cut' : ''}" data-act="plCut" data-j="${j}" aria-pressed="${!!PLB.cut[j]}">${esc(s[0].replace(/^[,.]\s*/, '') || s[0])}</button>`).join(' ')}</div>
  <div class="pl-bar" role="img" aria-label="${w1} of ${w0} words left"><i style="width:${pct}%"></i></div><p aria-live="polite"><b>${w1} words, about ${k1} tokens</b> (it started at ${w0} words). ${hurt ? '<span class="pl-no">You cut something the AI needs. Tap it to put it back.</span>' : more ? 'There is still some filler.' : `<span class="pl-yes">That is it! You cut ${100 - pct}% and kept every fact.</span>`}</p>
  <div class="row"><button class="btn" data-act="plTrimNext">Next prompt</button></div>`; }

/* ---------- Safe or not ---------- */
const PL_SAFE = [
  ['A made-up patient with a made-up illness', 1, 'No real person is in it. This is a great way to study.'],
  ['Your boss\'s full name and home address', 0, 'That is private, and it is not yours to share.'],
  ['The words of a public sign you want in Spanish', 1, 'Anyone can read the sign already.'],
  ['A photo of your driver\'s license, to check the spelling', 0, 'It shows your ID number, birth date and address.'],
  ['A paragraph you wrote about your summer', 1, 'It is your own writing. Leave out your address.'],
  ['A student\'s grades with his name at the top', 0, 'School records are private. Take out the name and check your school\'s rules.'],
  ['"My friend," with no name, and the problem you want advice on', 1, 'No one can tell who it is, as long as you leave out the small clues.'],
  ['The password to your bank, so AI can "check if it is strong"', 0, 'Never. Ask what makes a password strong. Do not type yours.'],
  ['A chart of last year\'s rainfall from a weather site', 1, 'It is public information.'],
  ['Your company\'s plan for a product no one knows about', 0, 'It is a work secret. Use only tools your job has approved.'],
  ['An error message with the customer\'s name taken out', 1, 'The error helps, and the person is safe.'],
  ['A text your sister sent you about her health', 0, 'She trusted you with it. Ask your question in your own words without her in it.'],
  ['A wound photo with no name on it', 0, 'A tattoo, a room or the wound itself can show who it is.'],
  ['A list of what is in your refrigerator', 1, 'Ask away. Dinner is waiting.']
];
function plSafe(){ const n = PL_SAFE.length; if (PLB.safe >= n) return `<div class="pl-good"><span aria-hidden="true">${PLB.safeRight > 11 ? '🏆' : '👍'}</span><p><b>${PLB.safeRight} of ${n} right.</b> ${PLB.safeRight > 11 ? 'You know what to keep private.' : 'Read the lesson "Keep private things private," then try again.'}</p></div><button class="btn" data-act="plSafeAgain">Play again</button>`;
  const [t, ok, why] = PL_SAFE[PLB.safe], p = PLB.safePick;
  return `<p class="muted">Is it safe to put this into a public AI tool?</p><p class="small muted">Card ${PLB.safe + 1} of ${n} · ${PLB.safeRight} right</p><div class="pl-scard ${p == null ? '' : ok ? 'go' : 'stop'}"><p>${esc(t)}</p></div>
  <div class="pl-pick two"><button class="btn quiet${p != null && ok ? ' right' : p === 1 ? ' wrong' : ''}" data-act="plSafePick" data-v="1" ${p == null ? '' : 'disabled'}>✅ Safe</button><button class="btn quiet${p != null && !ok ? ' right' : p === 0 ? ' wrong' : ''}" data-act="plSafePick" data-v="0" ${p == null ? '' : 'disabled'}>🔒 Keep it out</button></div>
  <div aria-live="polite">${p == null ? '' : `<p><b>${p === ok ? 'Right!' : 'Not this one.'}</b> ${esc(why)}</p><button class="btn" data-act="plSafeNext">${PLB.safe + 1 < n ? 'Next card' : 'See my score'}</button>`}</div>`; }

/* ---------- Library ---------- */
const PL_K12 = {'k12-math':'K-12 Math', 'k12-ela':'K-12 Reading and Writing', 'k12-spelling':'K-12 Spelling', 'k12-science':'K-12 Science', 'k12-social':'K-12 Social Studies', lang:'Any language course'};
const plName = id => PL_K12[id] || (byId(id) || {}).title || id;
const plSet = id => { const p = PL_LIB[id]; if (!p) return ''; return `<div class="pl-lib">${[['📖 To study', p[0]], ['🛠️ To use it in real life', p[1]]].map(([h, t], i) => `<div class="pl-item"><b>${h}</b><p>${esc(t).replace(/\[[^\]]+\]/g, m => `<mark>${m}</mark>`)}</p><button class="btn sm quiet" data-act="plCopyL" data-id="${id}" data-i="${i}">Copy</button></div>`).join('')}<p class="pl-care"><b>Check it:</b> ${esc(p[2])}</p></div>`; };
function plLib(){ const q = PLB.q.trim().toLowerCase(), ids = Object.keys(PL_LIB).filter(id => id in PL_K12 || byId(id)).sort((a, b) => plName(a).localeCompare(plName(b))).filter(id => !q || (plName(id) + ' ' + PL_LIB[id].join(' ')).toLowerCase().includes(q));
  return `<p class="muted">Two ready prompts for every course. Copy one, change the yellow parts and send it.</p><label class="pl-f"><b>Find a course or a topic</b><input type="search" id="plq" value="${esc(PLB.q)}" placeholder="Try: math, resume, nurse, song"></label><p class="small muted" aria-live="polite">${ids.length} set${ids.length === 1 ? '' : 's'} of prompts</p>
  <div id="pllist">${ids.map(id => `<details class="pl-det" ${ids.length === 1 || PLB.lib === id ? 'open' : ''}><summary>${esc(plName(id))}</summary>${plSet(id)}</details>`).join('') || '<p>Nothing matches. Try a shorter word.</p>'}</div>`; }

const PL_V = {watch:plWatch, build:plBuild, fix:plFix, trim:plTrim, safe:plSafe, library:plLib};
V.promptlab = () => `<p><a href="#course-prompting" class="small">The Complete Guide to Prompting</a></p><h1 tabindex="-1">Prompt Lab</h1><p class="muted reading">Practice asking AI for what you need. Pick a station and start tapping. Everything runs on your device.</p>
  <nav class="pl-tabs" aria-label="Prompt Lab stations">${PL_ST.map(([k, n, e]) => `<button data-act="plTab" data-k="${k}" aria-pressed="${PLB.st === k}"><span aria-hidden="true">${e}</span>${esc(n)}</button>`).join('')}</nav>
  <section class="band pl" id="plmain" aria-labelledby="plh"><h2 id="plh" class="h3" tabindex="-1">${esc(PL_ST.find(x => x[0] === PLB.st)[1])}</h2><div id="plbody">${PL_V[PLB.st]()}</div></section>`;
const plPaint = () => { const b = document.getElementById('plbody'); if (b) b.innerHTML = PL_V[PLB.st](); };
const plStop = () => { if (PLB.play) { PLB.play = 0; hushVoice(); } };
const plCopy = t => { if (!t) { toast('There is nothing to copy yet.'); return; } const ok = () => toast('Copied. Paste it into your AI tool.'), no = () => { const a = document.createElement('textarea'); a.value = t; document.body.appendChild(a); a.select(); let w = false; try { w = document.execCommand('copy'); } catch (_) {} a.remove(); w ? ok() : toast('Copy did not work here. Press and hold the words to copy them.'); }; navigator.clipboard && navigator.clipboard.writeText ? navigator.clipboard.writeText(t).then(ok, no) : no(); };
function plRun(g){ if (!PLB.play || g !== PLB.play || !document.getElementById('plsay')) return; plPaint(); vSay(PL_GROW[PLB.step][2], () => { if (g !== PLB.play) return; if (PLB.step >= 6) { PLB.play = 0; plPaint(); return; } setTimeout(() => { if (g !== PLB.play) return; PLB.step++; plRun(g); }, 700); }); }
let plGen = 0;
Object.assign(A, {
  plTab(b){ plStop(); PLB.st = b.dataset.k; document.querySelectorAll('.pl-tabs button').forEach(x => x.setAttribute('aria-pressed', String(x === b))); const h = document.getElementById('plh'); h.textContent = PL_ST.find(x => x[0] === PLB.st)[1]; plPaint(); h.focus({preventScroll:true}); },
  plPlay(){ if (PLB.play) { plStop(); plPaint(); return; } startVoiceChannel(); rvUnlock(); wantSound(); if (PLB.step >= 6) PLB.step = 0; PLB.play = ++plGen; const g = PLB.play; rvReady('promptlab', 0).then(() => plRun(g)); },
  plStep(b){ plStop(); PLB.step = Math.max(0, Math.min(6, PLB.step + +b.dataset.d)); plPaint(); },
  plCopy(){ plCopy(plText()); }, plCopyT(b){ plCopy(PLD.saved[+b.dataset.i]); }, plCopyL(b){ plCopy(PL_LIB[b.dataset.id][+b.dataset.i]); },
  plKeep(){ const t = plText(); if (!t) { toast('Fill in at least one box first.'); return; } if (PL_PRIV.some(p => p[0].test(t))) { toast('Take out the private details first.'); return; } if (!PLD.saved.includes(t)) PLD.saved.unshift(t); PLD.saved = PLD.saved.slice(0, 50); plSave(); plPaint(); toast('Saved on this device.'); },
  plClear(){ PLD.parts = {}; plSave(); plPaint(); }, plDrop(b){ PLD.saved.splice(+b.dataset.i, 1); plSave(); plPaint(); },
  plFixPick(b){ PLB.fixPick = b.dataset.k; plPaint(); }, plFixNext(){ PLB.fix = (PLB.fix + 1) % PL_FIX.length; PLB.fixPick = null; plPaint(); },
  plCut(b){ PLB.cut[b.dataset.j] = !PLB.cut[b.dataset.j]; plPaint(); }, plTrimNext(){ PLB.trim = (PLB.trim + 1) % PL_TRIM.length; PLB.cut = {}; plPaint(); },
  plSafePick(b){ PLB.safePick = +b.dataset.v; if (PLB.safePick === PL_SAFE[PLB.safe][1]) PLB.safeRight++; plPaint(); }, plSafeNext(){ PLB.safe++; PLB.safePick = null; plPaint(); }, plSafeAgain(){ PLB.safe = 0; PLB.safeRight = 0; PLB.safePick = null; plPaint(); },
  plOpen(b){ plStop(); PLB.st = b.dataset.k; PLB.lib = b.dataset.id || ''; PLB.q = b.dataset.id ? plName(b.dataset.id) : ''; location.hash = '#promptlab'; }
});
document.addEventListener('input', e => { if (e.target.closest && e.target.closest('#plform')) { PLD.parts[e.target.name] = e.target.value.slice(0, 600); plSave(); document.getElementById('plout').innerHTML = plOut(); }
  if (e.target.id === 'plq') { PLB.q = e.target.value; PLB.lib = ''; const d = document.createElement('div'); d.innerHTML = plLib(); document.getElementById('pllist').innerHTML = d.querySelector('#pllist').innerHTML; const c = document.querySelector('#plbody [aria-live]'); if (c) c.textContent = d.querySelector('[aria-live]').textContent; } });
window.addEventListener('hashchange', plStop);
/* On every course page, and on each lesson of the prompting course. */
const _coursePl = V.course;
V.course = c => _coursePl(c) + (PL_LIB[c.id] ? `<section class="sec band pl-course noprint"><h2 class="h3">Use AI with this course</h2><p class="muted">Copy a prompt, change the yellow parts and paste it into the AI tool you use.</p>${plSet(c.id)}<a class="btn quiet" href="#promptlab">Open the Prompt Lab</a></section>` : '');
const PL_UNIT = ['watch', 'build', 'build', 'trim', 'fix', 'safe', 'library', 'library'];
AFTER.push(() => { const m = location.hash.match(/^#lesson-prompting-(\d+)$/), c = m && byId('prompting'); if (!c || !c.units || document.querySelector('.pl-go')) return;
  const w = document.querySelector('#main #vc-watch') || document.getElementById('main'); let n = +m[1], u = 0; while (u < c.units.length - 1 && n >= c.units[u].lessons.length) { n -= c.units[u].lessons.length; u++; }
  const st = PL_ST.find(x => x[0] === PL_UNIT[u]), h = `<section class="band pl-go noprint"><h2 class="h4">${st[2]} Try it with your hands</h2><p class="small">Practice this unit in the Prompt Lab: ${esc(st[1])}.</p><button class="btn" data-act="plOpen" data-k="${st[0]}">Open the Prompt Lab</button></section>`;
  const a = document.querySelector('#main #vc-practice') || w; a.insertAdjacentHTML('beforeend', h); });
if (/[?&]k12test\b/.test(location.search)) Object.assign(window, {PLB, PL_FIX, PL_TRIM, PL_SAFE, PL_LIB, PL_GROW});
{ const k = window.k12Script; window.k12Script = () => ({...k(), people:[Object.fromEntries(Object.values(RM_HI).map(x => rvNorm(x[1])).map(t => [rvKey(t), t]))], promptlab:[Object.fromEntries(PL_GROW.map(g => rvNorm(g[2])).map(t => [rvKey(t), t]))]}); }
if (typeof GUIDES === 'object') GUIDES.promptlab = ['Prompt Lab', ['Watch it grow: press play. Your teacher adds one part at a time, and the card changes.', 'Build it: type in the boxes. Your prompt comes together below. Then copy it.', 'Fix it: read a weak prompt and tap the part it is missing.', 'Trim it: tap the words that do no work.', 'Safe or not: decide what is okay to share.', 'Prompt library: find your course and copy a prompt. Change the yellow parts first.']];
/* The course page groups its sections under tabs; the prompts belong under Tools. */
AFTER.push(() => { const e = document.querySelector('#main .pl-course'), t = document.getElementById('chp-tools'); if (!e || !t || t.contains(e)) return; const f = e.closest('details.ch-fold'); t.appendChild(e); if (f) f.remove(); if (!e.querySelector('h2')) e.insertAdjacentHTML('afterbegin', '<h2 class="h3">Use AI with this course</h2>'); });
