// Multimedia standard report: for every course, what the Virtual Classroom gives each lesson and where the gaps are.
// Prints Markdown. See COURSE-STANDARD.md, "Multimedia and instructional support standard".
// Serve learn/ on :8765 first: node tools/learning-hq/tests/serve-learn.mjs
// Run: PW=<playwright-core> node tools/learning-hq/tests/media_report.js > media-report.md
const PW = process.env.PW || 'playwright';
const { chromium } = require(PW);
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const p = await (await b.newContext({ serviceWorkers: 'block' })).newPage();
  await p.goto('http://127.0.0.1:8765/index.html#explore'); await p.waitForTimeout(1500);
  const rows = await p.evaluate(() => window.vcMediaAudit());
  await b.close();
  const pc = (a, n) => `${a}/${n}`;
  const L = [];
  L.push('# McLearn multimedia standard: per-course report', '', `Generated ${new Date().toISOString().slice(0, 10)} by tools/learning-hq/tests/media_report.js.`, '',
    'Every lesson in every course already has, from the Virtual Classroom: a narrated slide video with captions and a full transcript (device voice, keyboard controls, no autoplay), Listen to this lesson, a key-ideas map, the unit study aids, the subject AI tutor grounded in the lesson, Learner support and Get help. The table shows what varies by course.', '',
    '| Course | Lessons | Lessons with a teaching diagram | Worked example | Quick check | Talk/think layer | Official free videos | McLearn-recorded videos | AI tutor |',
    '|---|---|---|---|---|---|---|---|---|');
  rows.forEach(r => L.push(`| ${r.title} | ${r.n} | ${pc(r.withPic, r.n)} | ${pc(r.example, r.n)} | ${pc(r.quiz, r.n)} | ${pc(r.teach, r.n)} | ${r.official ? r.official + ' links' : 'none'} | ${r.own || 0} | ${r.spec} |`));
  L.push('', '## Gaps by course', '');
  rows.forEach(r => {
    const g = [];
    if (r.withPic < r.n * 0.5) g.push(`teaching diagrams in only ${r.withPic} of ${r.n} lessons`);
    if (r.example < r.n) g.push(`${r.n - r.example} lessons without a worked example`);
    if (r.quiz < r.n) g.push(`${r.n - r.quiz} lessons without a lesson quick check (they use the course bank instead)`);
    if (r.teach < r.n) g.push(r.teach ? `${r.n - r.teach} lessons without the talk/think teaching layer` : 'no talk/think teaching layer (Let\'s talk, Think it through, What would you do?)');
    if (!r.official) g.push('no verified free official video library linked');
    if (!r.own) g.push('no instructor-recorded video yet');
    L.push(`- **${r.title}**: ${g.length ? g.join('; ') : 'meets the current checklist'}.`);
  });
  L.push('', '## Gaps for every course', '', '- **Animation and simulations**: no animated explainers or interactive simulations yet. Free route: animated SVG/CSS diagrams built into the app (no paid service).',
    '- **Instructor video**: the narrated slide videos are made from the lesson text with the device voice. Real instructor lectures and demonstrations need McLearn recordings (add them in learn/media.json with captions and a transcript).',
    '- **Human support**: teachers answer through classes only. Counselors, instructors, professors and subject-matter experts are planned roles, not staffed; they are shown as roles only until real, qualified people are named.');
  console.log(L.join('\n'));
})();
