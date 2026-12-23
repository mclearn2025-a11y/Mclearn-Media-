/* ===================== Help: how-to guide, questions and answers, Ask AI =====================
   Everything here is part of the page, so it works offline. Ask AI hands the learner's question to a
   free tool of their choosing in their own browser or apps; nothing is sent until they choose one. */
I.help = '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6"/><circle cx="12" cy="17" r=".6" fill="currentColor"/>';
NAV.splice(NAV.findIndex(n => n[0] === 'preferences'), 0, ['help', 'Help and how-to']);

const GUIDE = [
  ['Start here', 'Find your way around', [
    'The app has five areas: Home, Learn, Practice, My progress and My account. On a phone they are the tabs at the bottom of the screen; the menu button (☰) at the top left lists everything in each area. On a tablet or computer, the menu is on the left. Teachers and course authors will find their tools under Instructor workspace at the bottom of the menu.',
    'Home is your dashboard. It shows your next step, your progress and the three learning divisions: Academic and exam prep, McLearn originals, and Financial literacy.',
    'Add your name in Settings if you want the app to greet you. You do not need an account. Without one, everything you do stays on this device. The one exception is the optional cloud tutor (ages 13 and up), which you switch on yourself: it sends your question and the related lesson text to McLearn\'s server and Cloudflare Workers AI to write an answer. See the Privacy notice.']],
  ['Discover and choose', 'Find a course', [
    'Open Explore to see every course. Type in the search box, or filter by division, level or topic.',
    'Pick the topics you care about on the Home page, and Explore will list matching courses first.',
    'Open a course to see what it covers, how long it takes, its lessons and, for exam courses, how it maps to the real test.']],
  ['Learn', 'Study a lesson', [
    'Each lesson starts with a learning objective, then teaches the idea, shows a worked example and lists key terms.',
    'The lesson videos use pictures that move with the words: watch them appear as the teacher talks. In math, press Show me on an example to see it worked out.',
    'Choose how you want to learn at the top of any lesson. Animated teacher talks you through moving slides. Text opens the lesson for reading. Switch any time; the app remembers your choice.',
    'Press Listen to this lesson to hear it in the recorded McLearn Voice. If a part is not recorded yet, your device\'s voice reads it. Your device\'s volume buttons, mute switch and headphones control the sound. Pause or stop at any time, and change the speed beside the button.',
    'Answer the quick check questions to see an explanation for each one.',
    'Write in My notes to keep your own notes. They save on this device as you type.',
    'When you finish, press Mark lesson complete. Then use Next lesson to keep going.']],
  ['Practice', 'Practice and take timed exams', [
    'Open the Practice lab to answer questions from any course, or choose Mixed review to practice across courses.',
    'After each answer you see whether it was right and why. On a keyboard, press A, B, C or D to answer.',
    'Exam courses have a full-length timed practice exam with the same number of questions and sections as the real test and no feedback until you submit. There is also a half-length version, clearly labeled as shorter than the real test. Where the real test gives one shared time block for everything, the course page says how the practice splits that time. The clock keeps running if you leave the page. On a keyboard, use the left and right arrow keys to move between questions.',
    'After any practice set, choose Practice the ones you missed to review your weak spots.']],
  ['Apply', 'Build your portfolio', [
    'Most lessons end with an Apply it task. Write your work there and press Save to my portfolio.',
    'My portfolio collects your finished courses, projects, goals and practice results. Use Print or save PDF to keep or share a copy.']],
  ['Print', 'Print a manual', [
    'Open a course and choose Student and instructor manuals, or open Print a manual in the menu.',
    'The student manual has every lesson with room to write. The instructor manual has a plan for each lesson and all the answers.',
    'Print the whole course or one unit. To keep a file, choose Save as PDF in the Print window.']],
  ['Track', 'Track your progress', [
    'My learning shows your courses in progress, study time and activity for the week.',
    'On an exam course, the readiness panel estimates how ready you are, based on your latest answers and weighted like the real test. The study plan breaks the course into weeks you can tick off.']],
  ['Continue', 'Set goals and plan what comes next', [
    'My pathway lets you choose a learning path, set goals with due dates, log study time and plan for a credential in your state or country.',
    'Home always shows your next step, so you can pick up where you left off.']],
  ['Keep it safe', 'Back up and move to a new device', [
    'Your progress lives in this browser on this device. In Settings, press Download backup file every so often, and always before you switch devices or clear your browser.',
    'On the new device, open Settings, choose the backup file under Restore from a backup, and confirm.']],
  ['Your device', 'Use it on any phone, tablet or computer', [
    'The app follows your device\'s light or dark mode, text size, zoom, reduced motion and contrast settings. Settings, This device lets you make the text larger, choose a reading voice and speed, and keep the screen on during exams.',
    'Install it as an app for its own icon and window. Settings, This device shows the exact steps for your phone, tablet or computer.',
    'After your first visit, the whole app works without the internet, including these help pages.']],
  ['Get help', 'Find answers and ask AI', [
    'Search this page for any word, such as backup, timer or listen. Search works offline.',
    'When you are online, use Ask AI to send a question to a free AI assistant or search engine of your choice. It opens in your own browser or app. Ask AI is also on every lesson and after every practice answer.']]
];

const FAQ = [
  ['Is McLearn Media Learning Headquarters free?', 'Yes. There is no subscription and no payment, and you never need to enter card details. An account is optional and free. McLearn Media Learning Headquarters is not affiliated with other similarly named services or apps.'],
  ['Where is my progress saved?', 'In this browser on this device. Without an account it is not sent anywhere. With a free account, a copy is kept in your account so it syncs between devices. If you use another device or browser, it starts empty until you restore a backup there.'],
  ['How do I move my progress to a new phone or computer?', 'On the old device, open Settings and press Download backup file (or Copy backup text). On the new device, open Settings and use Restore from a backup.'],
  ['My progress disappeared. What happened?', 'Progress is erased when browser data is cleared, in private or incognito windows, and on iPhone and iPad when a website is not visited for several weeks. Installing the app to your home screen protects it on iPhone and iPad. Restore your latest backup file from Settings.'],
  ['Does it work without the internet?', 'Yes. After your first visit while online, the app and these help pages are saved on your device, and each course is saved the first time you open it. To save every course at once, open Settings and press Save every course for offline use. Progress keeps saving offline. An Offline badge appears at the top while you are disconnected. Ask AI needs the internet.'],
  ['How do I install it as an app?', 'Open Settings and look under This device, Install as an app. It shows the steps for your device: Share then Add to Home Screen on iPhone and iPad, Install in the menu on Android, Chromebook, Windows and Linux, and File then Add to Dock in Safari on a Mac.'],
  ['The read-aloud has no sound.', 'Turn up your device\'s volume and check the mute or silent switch. On iPhone, the ring/silent switch can silence it. Check that a voice is installed in your device\'s speech or text-to-speech settings, then try Test the voice in Settings.'],
  ['Can I change the reading voice or speed?', 'Yes. In Settings, This device, choose any voice installed on your device and a speed. You can also change the speed beside the Listen button in each lesson.'],
  ['The text is too small or too large.', 'The app follows your device\'s text size and zoom. You can also choose Larger or Largest under Settings, This device.'],
  ['How do I switch between light and dark?', 'The moon button at the top switches it. In Settings, Appearance, choose Match my device to follow your device again.'],
  ['How do timed practice exams work?', 'The full-length exam has the real test\'s number of questions and sections and a matching time limit; the half-length version is labeled as shorter. A few tests (PLT, Teaching Reading 5205 and Foundations of Reading) give one shared time block on test day, so the course page says how the practice splits it. You can flag questions and move around within a section. Answers and explanations appear only after you submit. Unanswered questions count as wrong, and the clock keeps running if you leave the page. You get a warning with 5 minutes left.'],
  ['Is my practice score my real exam score?', 'No. It is a practice estimate. Real exams convert points to a scaled score that changes by test form and state.'],
  ['Are these courses official or accredited?', 'No. Exam programs are independent study materials, not affiliated with or endorsed by ETS, Pearson, ACT or College Board. Completion records are personal records, not certifications, licenses or academic credit. Always confirm requirements with the official organization.'],
  ['How do I mark a lesson complete, or undo it?', 'Press Mark lesson complete at the end of the lesson. Press it again to undo.'],
  ['What does the readiness estimate mean?', 'It uses your most recent answer to each practice question in an exam course, weighted by how much each category counts on the real test. It updates as you practice.'],
  ['What keyboard shortcuts are there?', 'A, B, C and D answer a question. In a timed exam, the left and right arrow keys move between questions. Escape closes the menu or stops read-aloud. Tab moves between buttons and links.'],
  ['What happens when I use Ask AI?', 'Nothing is sent until you choose a service. Then your question opens in that service in your browser or app, under its own terms and privacy policy. Only the text in the box is sent, and you can edit it first. AI answers can be wrong, so check important facts against your lesson and official sources.'],
  ['Can I use Ask AI during a timed exam?', 'No. It is turned off during timed exams, as it would be on the real test. Use it while you study and after you check your answers.'],
  ['I forgot my account password.', 'Open Account, press Forgot your password, and enter your username, one of the recovery codes you saved when you made the account, and a new password. Each code works once. You can make a new set of codes on the Account page at any time. Without a code, nobody can reset it, because accounts have no email: make a new account and restore a backup file.'],
  ['Can children use the cloud tutor?', 'No. The cloud tutor is for learners 13 and older, and accounts made for children under 13 cannot turn it on. The offline tutor, which answers only from the course lessons and sends nothing, works for everyone.'],
  ['How do I start over?', 'Open Settings and press Erase everything. Download a backup first if you might want your progress later.']
];

const AI = [
  ['google', 'Google', 'https://www.google.com/search?q='],
  ['perplexity', 'Perplexity', 'https://www.perplexity.ai/search?q='],
  ['chatgpt', 'ChatGPT', 'https://chatgpt.com/?q='],
  ['claude', 'Claude', 'https://claude.ai/new?q=']
];
const aiPanel = (text, id) => `<div class="aipanel"><label for="${id}">Your question</label><textarea id="${id}" class="aiq" maxlength="1500" placeholder="Type a question, for example: explain the difference between a mean and a median.">${esc(text || '')}</textarea>
  <p class="ai-offline note small">You are offline, so Ask AI is unavailable. You can still search McLearn help, or copy your question and ask it when you are back online.</p>
  <div class="row aigo-row" style="margin-top:8px">${AI.map(([k, t]) => `<button class="btn sm quiet aigo" data-act="aiGo" data-p="${k}">Ask ${t}</button>`).join('')}
  ${navigator.share ? '<button class="btn sm quiet aigo" data-act="aiShare">Send to an app on this device</button>' : ''}</div>
  <div class="row" style="margin-top:8px"><button class="btn sm ghost" data-act="aiHelp">Search McLearn help</button><button class="btn sm ghost" data-act="aiCopy">Copy question</button></div>
  <p class="tiny muted" style="margin-top:8px">Free and optional. Your question opens in the service you choose, in your own browser or app, under its terms. Nothing is sent before you choose. AI can be wrong: check important facts against your lesson and official sources.</p></div>`;
/* National Board portfolio courses: NBPTS forbids AI drafting, translating or giving feedback on submissions. */
const AI_NO_DRAFT = {nbpts_ens_portfolio:1};
const aiNoDraft = c => !!(c && AI_NO_DRAFT[c.id]);
const aiRuleNote = () => `<p class="note small hdrule"><b>${esc(tx('National Board rule:', 'Regla del National Board:'))}</b> ${esc(tx('AI may not draft, translate, edit or give feedback on your portfolio writing, forms or evidence. Never paste your drafts or student work into any AI tool, including this help chat. Asking about the requirements in this course is fine.', 'La IA no puede redactar, traducir, editar ni comentar tu portafolio, formularios o evidencia. Nunca pegues tus borradores ni trabajos de estudiantes en ninguna herramienta de IA, incluido este chat. Preguntar sobre los requisitos del curso sí está permitido.'))}</p>`;
const aiHashCourse = () => { const m = location.hash.match(/^#[a-z]+-(.+?)(?:-\d+)?$/); return m && typeof bySlug === 'function' ? bySlug(m[1]) : null; };
const aiText = b => { const t = b.closest('.aipanel') && b.closest('.aipanel').querySelector('.aiq'); return t ? t.value.trim() : ''; };
function aiOnline(){ if (navigator.onLine === false) { toast('You are offline. Ask AI works when you are back online.'); return false; } return true; }
function openAsk(text){
  const m = document.createElement('div'); m.className = 'modal';
  m.innerHTML = `<div role="dialog" aria-modal="true" aria-labelledby="aih" style="max-width:560px"><h2 id="aih">Ask AI</h2>${aiNoDraft(aiHashCourse()) ? aiRuleNote() : ''}${aiPanel(text, 'aim')}<div class="row" style="margin-top:12px"><button class="btn quiet" data-close>Close</button></div></div>`;
  const prev = document.activeElement, close = () => { m.remove(); document.removeEventListener('keydown', key); if (prev && prev.focus) prev.focus({preventScroll:true}); };
  const key = e => { if (e.key === 'Escape') close(); };
  m.addEventListener('click', e => { if (e.target === m || e.target.closest('[data-close]')) close(); if (e.target.closest('[data-act=aiHelp]')) close(); });
  document.addEventListener('keydown', key); document.body.appendChild(m);
  const t = m.querySelector('textarea'); t.focus(); t.setSelectionRange(t.value.length, t.value.length);
}
const UIH = {q:''};
const helpMatch = (text, q) => q.toLowerCase().split(/\s+/).filter(Boolean).every(w => text.toLowerCase().includes(w));
function filterHelp(){
  const q = UIH.q.trim(); let n = 0;
  document.querySelectorAll('#main [data-hs]').forEach(el => { const hit = !q || helpMatch(el.textContent, q); el.hidden = !hit; if (hit) n++; if (q && hit && el.tagName === 'DETAILS') el.open = true; });
  const c = document.getElementById('hcount'); if (c) c.textContent = q ? (n ? `${n} result${n === 1 ? '' : 's'} for "${q}"` : `No results for "${q}". Try a shorter word${navigator.onLine === false ? '' : ', or use Ask AI below'}.`) : '';
}
V.help = () => `<h1 tabindex="-1">Help and how-to</h1>
  <p class="muted">How to use McLearn Media Learning Headquarters, answers to common questions, and AI help. These pages work offline.</p>
  <div class="band" style="padding:14px 18px"><label for="hq">Search help</label><input id="hq" type="search" data-help="q" value="${esc(UIH.q)}" placeholder="For example: backup, timer, listen, install" autocomplete="off" enterkeyhint="search">
  <p id="hcount" class="small muted" role="status" style="margin:6px 0 0"></p></div>
  <nav class="chips" aria-label="Help sections" style="margin:4px 0 18px"><a class="chip" href="#help" data-jump="guide">How to use the app</a><a class="chip" href="#help" data-jump="faq">Questions and answers</a><a class="chip" href="#help" data-jump="askai">Ask AI</a></nav>
  <section class="sec" id="guide"><h2>How to use the app</h2><p class="muted">Follow the McLearn learning cycle: discover, choose, learn, practice, apply, track and continue.</p>
  <ol class="guide">${GUIDE.map(([step, title, items], i) => `<li class="band" data-hs><span class="tag ${i % 2 ? 'orig' : 'acad'}">${esc(step)}</span><h3>${esc(title)}</h3><ul>${items.map(t => `<li>${esc(t)}</li>`).join('')}</ul></li>`).join('')}</ol></section>
  <section class="sec" id="faq"><h2>Questions and answers</h2>${FAQ.map(([q, a]) => `<details data-hs><summary>${esc(q)}</summary><p style="margin-top:10px">${esc(a)}</p></details>`).join('')}</section>
  <section class="sec band" id="askai"><h2>Ask AI</h2><p>Get extra help from a free AI assistant or search engine of your choice when you are online. It opens in your own browser or app, so it uses whatever you already have on this device.</p>${aiPanel('', 'aih2')}</section>`;

Object.assign(A, {
  aiGo(b){ const t = aiText(b); if (!t) { toast('Type a question first.'); return; } if (!aiOnline()) return;
    const p = AI.find(x => x[0] === b.dataset.p); window.open(p[2] + encodeURIComponent(t), '_blank', 'noopener'); },
  aiShare(b){ const t = aiText(b); if (!t) { toast('Type a question first.'); return; } if (!aiOnline()) return; navigator.share({text:t}).catch(() => {}); },
  aiCopy(b){ const t = aiText(b); if (!t) { toast('Type a question first.'); return; } copy(t, 'Question copied.'); },
  aiHelp(b){ UIH.q = aiText(b).split(/\s+/).filter(w => w.length > 3).slice(0, 3).join(' '); if (location.hash === '#help') { const i = $('#hq'); i.value = UIH.q; filterHelp(); $('#guide').scrollIntoView(); } else location.hash = 'help'; },
  askAI(b){ if (P && P.exam && !P.done) return; openAsk(b.dataset.q || ''); }
});
document.addEventListener('input', e => { if (e.target.dataset.help === 'q') { UIH.q = e.target.value; filterHelp(); } });
document.addEventListener('click', e => { const j = e.target.closest('[data-jump]'); if (j && location.hash === '#help') { e.preventDefault(); const t = document.getElementById(j.dataset.jump); if (t) { t.scrollIntoView(); const h = t.querySelector('h2'); if (h) { h.tabIndex = -1; h.focus({preventScroll:true}); } } } });

/* Ask AI buttons on lessons and after practice answers (never during a timed exam). */
function helpAfterRender(){
  if (location.hash === '#help') filterHelp();
  const examOn = P && P.exam && !P.done;
  const art = document.querySelector('#main article.reading'), h1 = art && art.querySelector('h1');
  if (h1 && /^#lesson-/.test(location.hash) && !art.querySelector('.askai')) {
    const course = (document.querySelector('#main > p.small a') || {}).textContent || '';
    const q = `I am studying "${h1.textContent}"${course ? ' in ' + course : ''}. Explain this topic simply, with an example: `;
    (document.getElementById('speak') || h1).insertAdjacentHTML('afterend', `<button class="btn sm quiet askai noprint" data-act="askAI" data-q="${esc(q)}">Ask AI about this lesson</button>`);
  }
  const next = document.getElementById('nextq'), qt = document.querySelector('#main .qtext');
  if (!examOn && next && qt && !document.querySelector('.fb .askai')) {
    const right = document.querySelector('.opt.right'), q = `Practice question: ${qt.textContent} The correct answer is: ${right ? right.textContent.replace(/^[A-D]/, '').trim() : ''}. Explain why, and why the other choices are wrong.`;
    next.insertAdjacentHTML('afterend', ` <button class="btn quiet askai noprint" data-act="askAI" data-q="${esc(q)}">Ask AI to explain</button>`);
  }
}
