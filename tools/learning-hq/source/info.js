/* ===================== Test-day toolkit, Request a class, Terms of Use, Privacy =====================
   Plain text that McLearn Media can edit here. REQUEST_EMAIL: put the address class requests should go to
   between the quotes. While it is empty, requests are saved on the learner's device and can be copied or shared. */
const REQUEST_EMAIL = 'mclearn2025@gmail.com';
const LEGAL_DATE = 'December 10, 2026';
I.testday = '<rect x="4" y="4" width="16" height="17" rx="2"/><path d="M8 2v4M16 2v4M4 10h16M9 15l2 2 4-4"/>';
I.request = '<path d="M4 4h16v12H8l-4 4z"/><path d="M12 7v6M9 10h6"/>';
I.legal = '<path d="M7 3h8l4 4v14H7z"/><path d="M15 3v4h4M10 12h6M10 16h6"/>';
NAV.push(['testday', 'Test-day toolkit'], ['request', 'Request a class'], ['terms', 'Terms of Use'], ['privacy', 'Privacy']);

/* ---------- Test-day toolkit ---------- */
const STRATEGIES = [
  ['Answer every question', 'Praxis, the ACT and the SAT count only right answers. A wrong answer costs nothing extra, so never leave a question blank. Guess, flag it, and come back if time allows.'],
  ['Read the last line of the question first', 'Long scenario questions bury the actual question at the end. Read it first so you know what to look for, then read the scenario.'],
  ['Predict, then look', 'Before you read the choices, say what the answer should be. Then pick the choice closest to your prediction. This stops tempting wrong answers from steering you.'],
  ['Eliminate', 'Cross out choices that are clearly wrong. Watch for absolute words like always and never, for choices that are true but don\'t answer this question, and for two choices that say the same thing (both are usually wrong).'],
  ['Look for the first or best step', 'Many educator questions ask what to do first or what is most appropriate. Several choices may be good ideas; pick the one that should happen first, follows the law, or centers the student.'],
  ['Keep moving', 'If a question takes more than about twice your per-question time, choose your best guess, flag it and move on. One hard question is worth the same as an easy one.'],
  ['Change an answer only for a reason', 'Change it when you find evidence you misread or misremembered, not because of a vague feeling.'],
  ['Use your checkpoints', 'Know where you should be at each quarter of the time (see the pacing calculator). If you are behind, speed up on long passages, not on short questions.']
];
const CALM = [
  ['Box breathing', 'Breathe in for 4 counts, hold for 4, out for 4, hold for 4. Repeat four times. Slow breathing calms the body\'s stress response within a minute.'],
  ['Write your worries down', 'Before the test, spend about 10 minutes writing what you are worried about. Studies of students before exams found this freed up attention and improved scores for anxious test takers.'],
  ['Call it excitement', 'A racing heart is your body getting ready to perform. Telling yourself "I\'m excited" works better than "calm down" for many people.'],
  ['Reset in the room', 'If your mind goes blank, put the pencil down, take three slow breaths, flag the question and go to the next one. Memory often returns once you settle.'],
  ['Practice under pressure', 'Taking timed full-length practice exams makes the real one feel familiar, which lowers anxiety on the day.']
];
const TESTDAY_CHECK = [
  'One week before: confirm your test date, time and location (or online testing setup) in your official account.',
  'One week before: check the ID rules on the official site. The name on your ID must match your registration exactly.',
  'Two nights before: get a full night of sleep. Sleep two nights out matters as much as the night before.',
  'The day before: light review only. Pack ID, admission ticket if required, approved calculator if allowed, water and a snack for the break.',
  'Online test: run the official equipment check, clear your desk and close other apps.',
  'Test morning: eat a normal breakfast and arrive 30 minutes early, or log in early for online testing.',
  'After the test: write down the topics that felt hardest while they are fresh, in case you retest.'
];
V.testday = () => {
  const ex = courses.filter(c => EXAMS[c.id]), cur = byId(TD.cid) || ex.find(c => prog(c.id).started) || ex[0], E = EXAMS[cur.id];
  const secs = E.sections.filter(s => !s.optional);
  return `<h1 tabindex="-1">Test-day toolkit</h1><p class="muted reading">Strategy, pacing and calm. Knowing the content is most of the work; these habits make sure the score shows it.</p>
  <section class="band"><h2>Pacing calculator</h2><label for="tdc">My test</label><select id="tdc" data-act="tdPick" style="max-width:420px">${ex.map(c => opt(c.id, cur.id, EXAMS[c.id].name)).join('')}</select>
    <table class="stack" style="margin-top:12px"><thead><tr><th>Section</th><th class="num">Questions</th><th class="num">Time</th><th class="num">Per question</th><th>Checkpoints</th></tr></thead><tbody>
    ${secs.map(s => { const per = s.minutes * 60 / s.count; return `<tr><td>${esc(s.name)}</td><td class="num" data-l="Questions">${s.count}</td><td class="num" data-l="Time">${s.minutes} min</td><td class="num" data-l="Per question">${per >= 60 ? Math.floor(per / 60) + ' min ' + Math.round(per % 60) + ' s' : Math.round(per) + ' s'}</td>
      <td data-l="Checkpoints">${[0.25, 0.5, 0.75].map(f => `question ${Math.round(s.count * f)} by ${Math.round(s.minutes * f)} min`).join('; ')}</td></tr>`; }).join('')}</tbody></table>
    <p class="tiny muted">From the official format summaries used for this program's timed exams. Confirm the current format with ${esc(cur.publisher || 'the test publisher')}.</p></section>
  <section class="sec band"><h2>Question strategies</h2>${STRATEGIES.map(([t, d]) => `<details><summary>${esc(t)}</summary><p style="margin-top:10px">${esc(d)}</p></details>`).join('')}</section>
  <section class="sec band"><h2>Calm under pressure</h2>${CALM.map(([t, d]) => `<details><summary>${esc(t)}</summary><p style="margin-top:10px">${esc(d)}</p></details>`).join('')}</section>
  <section class="sec band"><h2>Test-week checklist</h2>${TESTDAY_CHECK.map((t, k) => `<label class="check"><input type="checkbox" data-act="tdCheck" data-k="${k}" ${S.tdChecked[k] ? 'checked' : ''}><span>${esc(t)}</span></label>`).join('')}</section>`;
};
const TD = {cid:null};
Object.assign(A, { tdPick(t){ TD.cid = t.value; redraw(); }, tdCheck(t){ S.tdChecked[t.dataset.k] = t.checked; save(); } });

/* ---------- Request a class ---------- */
const reqText = r => `Class request for McLearn Media Learning Headquarters\n\nClass or exam: ${r.topic}\nType: ${r.kind}\nLevel: ${r.level || 'Not given'}\nDetails: ${r.why || 'None'}\n${r.name ? 'From: ' + r.name + '\n' : ''}${r.contact ? 'Contact: ' + r.contact + '\n' : ''}Date: ${fmtDate(r.date)}`;
V.request = () => `<h1 tabindex="-1">Request a class</h1><p class="muted reading">Tell McLearn Media what you want to learn next: a certification exam, a school subject, a creative skill or a career topic. Requests help decide which courses get built first.</p>
  <section class="band"><form data-form="request" class="form">
    <div style="grid-column:1/-1"><label for="rqt">What class or exam do you want?</label><input id="rqt" name="topic" maxlength="120" required placeholder="For example: Praxis 5205 Teaching Reading, or podcast production"></div>
    <div><label for="rqk">Type</label><select id="rqk" name="kind">${['Certification or exam prep', 'School or college subject', 'Creative skill', 'Career or business skill', 'Other'].map(k => opt(k, '', k)).join('')}</select></div>
    <div><label for="rql">Level</label><select id="rql" name="level">${['', 'Beginner', 'Intermediate', 'Advanced'].map(k => opt(k, '', k || 'Any level')).join('')}</select></div>
    <div style="grid-column:1/-1"><label for="rqw">Anything we should know? (optional)</label><textarea id="rqw" name="why" maxlength="1000" placeholder="Your goal, your test date, the state you're in, what other courses were missing"></textarea></div>
    <div><label for="rqn">Your name (optional)</label><input id="rqn" name="name" maxlength="60" autocomplete="name"></div>
    <div><label for="rqc">Email or phone for a reply (optional)</label><input id="rqc" name="contact" maxlength="100" autocomplete="email"></div>
    <div style="grid-column:1/-1"><button class="btn">${REQUEST_EMAIL ? 'Save and email my request' : 'Save my request'}</button></div></form>
  <p class="tiny muted" style="margin-top:10px">${REQUEST_EMAIL ? 'Your request is saved on this device and opens in your own email app, addressed to McLearn Media. Nothing is sent until you press send there.' : 'Your request is saved on this device. Use Share or Copy below to send it to McLearn Media.'} See the <a href="#privacy">privacy notice</a>.</p></section>
  ${S.requests.length ? `<section class="sec band"><h2>My requests</h2><ul class="list">${S.requests.map(r => `<li><b>${esc(r.topic)}</b> <span class="muted tiny">· ${esc(r.kind)} · ${esc(fmtDate(r.date))}</span>
    <div class="row" style="margin-top:6px">${REQUEST_EMAIL ? `<button class="btn sm quiet" data-act="reqMail" data-id="${esc(r.id)}">Email</button>` : ''}${navigator.share ? `<button class="btn sm quiet" data-act="reqShare" data-id="${esc(r.id)}">Share</button>` : ''}<button class="btn sm quiet" data-act="reqCopy" data-id="${esc(r.id)}">Copy</button><button class="btn sm ghost" data-act="reqDel" data-id="${esc(r.id)}">Delete</button></div></li>`).join('')}</ul></section>` : ''}`;
const reqById = id => S.requests.find(r => r.id === id);
const reqMail = r => { location.href = `mailto:${REQUEST_EMAIL}?subject=${encodeURIComponent('Class request: ' + r.topic)}&body=${encodeURIComponent(reqText(r))}`; };
Object.assign(A, {
  reqMail(b){ const r = reqById(b.dataset.id); if (r) reqMail(r); },
  reqShare(b){ const r = reqById(b.dataset.id); if (r) navigator.share({title:'Class request', text:reqText(r)}).catch(() => {}); },
  reqCopy(b){ const r = reqById(b.dataset.id); if (r) copy(reqText(r), 'Request copied.'); },
  reqDel(b){ ask('Delete this request from this device?', () => { S.requests = S.requests.filter(r => r.id !== b.dataset.id); save(); redraw(); }, 'Delete request'); }
});
document.addEventListener('submit', e => { if (e.target.dataset.form !== 'request') return; const d = Object.fromEntries(new FormData(e.target));
  const r = {id:uid(), topic:String(d.topic).trim(), kind:d.kind, level:d.level, why:String(d.why || '').trim(), name:String(d.name || '').trim(), contact:String(d.contact || '').trim(), date:new Date().toISOString()};
  if (!r.topic) return; S.requests.unshift(r); S.requests = S.requests.slice(0, 50); log('Requested a class: ' + r.topic); save(); redraw(); toast('Request saved. Thank you.'); if (REQUEST_EMAIL) reqMail(r); });

/* ---------- Terms of Use and Privacy ---------- */
const legalPage = (title, intro, items) => `<article class="band reading legal"><h1 tabindex="-1">${title}</h1><p class="muted">Effective ${LEGAL_DATE}</p><p>${intro}</p>${items.map(([h, t]) => `<h2>${h}</h2>${paras(t)}`).join('')}
  <p class="small muted" style="margin-top:20px">See also: <a href="#terms">Terms of Use</a> · <a href="#privacy">Privacy notice</a> · <a href="#request">Request a class</a></p></article>`;
V.terms = () => legalPage('Terms of Use', 'These terms apply to McLearn Media Learning Headquarters (the "app"), a free learning app from McLearn Media. By using the app you agree to them.', [
  ['Educational use', 'The app provides lessons, practice questions, flashcards, study plans and related tools for learning and test preparation. You may use it free for your own learning, and teachers, tutors, schools, districts and other organizations may use it free with their learners, including the class, group and school features and the printable class kit. You may print or save your own portfolio and notes, and teachers may print and copy the class kit for their own teaching. You may not sell, resell or charge for access to McLearn Media content, or republish it as your own.'],
  ['Not affiliated with testing organizations', 'McLearn Media is independent. The app is not affiliated with, endorsed by or sponsored by ETS, Pearson, ACT, Inc. or College Board. Praxis is a registered trademark of ETS. ACT is a registered trademark of ACT Education Corp. SAT is a registered trademark of College Board. These names are used only to describe the tests our courses help you prepare for.\n\nPractice questions are original McLearn Media questions written to match the published topics and format of each test. They are not real test questions.'],
  ['No guarantee of results', 'Practice scores, readiness estimates, diagnostics and study plans are estimates to guide your study. They are not official scores and do not predict or guarantee any result on an official exam, admission decision or license. McLearn Media does not offer a pass guarantee.'],
  ['Not a credential', 'Completing a course or earning a completion record in the app is a personal learning record. It is not a license, certification, endorsement, transcript or academic credit, and should not be presented as one.'],
  ['Check official requirements', 'Test formats, passing scores and licensing rules change and differ by state, country and institution. Always confirm requirements with the official testing organization, your state licensing office or your school. Links to outside sites are provided for convenience; McLearn Media does not control them.'],
  ['Accuracy', 'We work to keep content accurate and up to date, and we review it against official sources. Mistakes can still happen. If you find one, please tell us through Request a class. The app is provided "as is", without warranties of any kind, to the extent the law allows.'],
  ['AI tutor', 'The AI tutor is a study aid. It answers from the course\'s own lessons, either on your device or, if you turn it on, through McLearn\'s free cloud tutor. Its answers can be wrong or incomplete. Check important facts against your lessons and official sources, and do not rely on it for legal, medical or licensing decisions.'],
  ['Optional accounts', 'You can use the app without an account. If you create one, keep your password and recovery codes private. Accounts have no email, so a forgotten password can be reset only with one of your recovery codes. Each account states at sign-up whether the learner is 13 or older; accounts for children under 13 must be set up with a parent, guardian or teacher, and keep the cloud tutor and public portfolio switched off. Teachers, schools and districts are responsible for following their own rules and the laws that apply to them, including any parent consent required for students under 13. Messages in groups must be respectful and must not include personal information. McLearn Media may remove content or accounts that break these terms.'],
  ['Course Completion Records', 'A McLearn Media Course Completion Record shows that the learner completed every lesson of a McLearn Media course, as recorded in their account. It is a record of course completion only. McLearn Media is not an accredited institution, and a completion record is not a professional certification, license, endorsement, transcript or academic credit. Anyone with a record\'s link can view it.'],
  ['AI hand-off', 'Ask AI buttons open a question you typed in an outside service you choose, such as a search engine or an AI assistant. That service\'s own terms and privacy policy apply. AI answers can be wrong; check them against your lessons and official sources.'],
  ['Your content', 'Notes, projects, goals and requests you write stay yours and stay on your device unless you choose to copy, share, print or email them.'],
  ['Acceptable use', 'Please do not copy and resell the course content, try to break the app, or use it to harm others. McLearn Media content is protected by copyright.'],
  ['Young learners', 'Learners under 13 should use the app with a parent, guardian or teacher. The cloud tutor is for ages 13 and up.'],
  ['About the name', 'McLearn Media Learning Headquarters is free and never asks for payment details. It is not affiliated with other similarly named services or apps.'],
  ['Changes', 'We may update the app and these terms. The effective date above shows the latest version. Continuing to use the app after a change means you accept the updated terms.']
]);
V.privacy = () => legalPage('Privacy notice', 'Short version: without an account, your learning data stays on your device and McLearn Media never sees it. If you choose to create a free account or turn on the cloud tutor, only what is described below is stored or sent. We never sell or share it for advertising.', [
  ['What the app stores, and where', 'Your name (if you enter one), progress, practice answers, notes, projects, goals, study plans, flashcard schedule, class requests and settings are saved in your browser\'s local storage on this device. They are not sent to McLearn Media or anyone else. Course files are cached on your device so the app works offline.'],
  ['Optional account', 'If you create a free account, McLearn Media stores your username, display name, a hashed (scrambled) password, and a copy of your learning data so it can sync between your devices. It also keeps whether the account was made for a learner under 13, and your recovery codes as one-way hashes (scrambled, so nobody can read them). It does not ask for an email, phone number or payment details. Groups and classes you join show their members your display name and username; study groups also show your weekly effort, streak and badge count; a class teacher also sees your progress in their assigned courses. Course Completion Records you claim and a portfolio you publish are public to anyone with the link. Accounts for children under 13 cannot publish a portfolio. You can unpublish your portfolio, leave groups and delete your whole account at any time from the Account page, which removes this data from our database.'],
  ['AI tutor', 'The tutor works offline from the course content. If your browser has a built-in AI model, it runs on your device and nothing is sent. If you turn on the free cloud tutor (ages 13 and up; it stays off for accounts made for children under 13), your question and the related lesson text are sent to McLearn\'s server and processed by Cloudflare Workers AI to write the answer. Before anything is sent to the AI, the server removes personal details it can recognize, such as email addresses, phone numbers, street addresses and long ID numbers, and a safety filter answers clearly unsafe requests itself without calling the AI. McLearn Media does not store your questions or the answers. A daily count per network is kept for one day to stay inside the free limits. Voice answers use your browser\'s speech recognition, which in some browsers (such as Chrome) sends audio to the browser maker to turn it into text.'],
  ['Videos', 'Lesson videos are hosted on YouTube and load only when you press play, using YouTube\'s privacy-enhanced mode. YouTube\'s privacy policy applies once a video plays.'],
  ['Visit counting', 'To see how many people use the app, McLearn Media uses Cloudflare Web Analytics, a free, privacy-first visit counter from our web host. It sets no cookies, does not use local storage, does not fingerprint your device and does not follow you across other websites. It counts page views and records general information such as the page visited, the referring site, browser type, country and page load speed. McLearn Media only sees totals, never who you are, and it never sees your learning data. A browser that blocks the counter still works normally.'],
  ['What we do not do', 'The app does not use advertising, tracking cookies or advertising trackers, and it does not sell your information or collect payment information.'],
  ['Hosting', 'The app is delivered by our web host, Cloudflare. Like any website host, it processes technical information such as your IP address and browser type to deliver the pages and protect the site from attacks. See Cloudflare\'s privacy policy for details.'],
  ['When you choose to share', 'Information leaves your device only when you choose: downloading or copying a backup, printing your portfolio, sharing or emailing a class request, or opening Ask AI in an outside service. Those services handle the information under their own privacy policies.'],
  ['Your control', 'You can view and change everything you entered inside the app. To delete it from this device, use Settings, then Erase everything, or clear this site\'s data in your browser. To delete your account and its cloud copy, use Account, then Delete my account. Without an account we never receive your data and cannot recover it for you: keep a backup if it matters to you.'],
  ['Home school records', 'If you use the Homeschool section, the children\'s first names or nicknames, grade levels, plans, daily logs, grades, work samples and transcripts are saved on this device with the rest of your data, and in your account copy only if you sync. Use a first name or nickname: no birth dates, addresses or school ID numbers are needed. The parent PIN is stored only as a scrambled (hashed) value.'],
  ['Children', 'Learners under 13 should use the app with a parent, guardian or teacher, and should create an account only with their permission. Accounts collect no email or contact details. When an account is made for a child under 13, the cloud tutor and public portfolio stay switched off and the account cannot become a teacher account. A parent or teacher can delete a child\'s account at any time from the Account page, or ask us through Request a class.'],
  ['Contact and changes', 'Questions about privacy can be sent through Request a class. If this notice changes, the effective date above will change too.']
]);
