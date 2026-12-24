# McLearn Media Learning Headquarters

A free, offline-capable learning app from McLearn Media. It has complete exam-prep and original courses, timed practice exams in the real test format, readiness estimates, study plans, a portfolio and progress tracking. Everything runs in the browser, and progress is saved on the learner's device. Optional free accounts (cloud sync, study groups, classes, shareable certificates, public portfolios) and an optional cloud tutor run on Cloudflare's free tier. Nothing needs a paid service.

Exam programs are independent study materials. They are not affiliated with or endorsed by ETS, Pearson, ACT or College Board, and practice results are not official scores.

## Folders

| Folder | What it is |
|---|---|
| `learn/` (at the repository root) | The finished app, published by Cloudflare at `/learn/` on the McLearn Media site. |
| `learn/courses/` | One file per complete course (lessons, examples, quick checks, question bank). Loaded only when a learner opens that course. |
| `source/` | Everything used to build `learn/` (at the repository root). Edit here, then rebuild. |
| `source/src<test>/` | One course's content: `meta.py` (title, objectives, sources), `unit1.py` … `unit7.py` (lessons), `bank*.py` (practice questions by category). |
| `source/device.js` | Device support: read-aloud with the device's own voices and volume, text size, screen wake during exams, install help for each platform, offline notice. Styles for device settings (dark mode, contrast, notches, touch) are at the end of `source/style.css`. |
| `source/help.js` | The Help and how-to page: the step-by-step guide (`GUIDE`), questions and answers (`FAQ`) and the Ask AI services (`AI`). Edit the text there and rebuild. Works offline. |
| `source/coach.js` | Study coach: daily spaced review, flashcards (from each lesson's key terms), diagnostic, test-date planner, focus timer, insights and category practice. |
| `source/professor.js` | Virtual professor (answers from the course's own lessons, offline) and the course counselor. Counselor goals, states and official links are lists at the top, easy to edit. |
| `source/info.js` | Test-day toolkit, Request a class, Terms of Use and Privacy notice. Put the address for class requests in `REQUEST_EMAIL` at the top. Legal text is plain text here. |
| `source/science.js` | Learning-science tools: lesson preview, explain it back, error log, confidence check, interleaved sets, unit quizzes, printable study guide and completion record. |
| `source/tutor.js` | AI tutor: chat on any course or lesson, "Explain my mistake" in practice, quiz me, and the voice quiz (reads questions aloud, answers by voice). Uses the browser's built-in AI when available, the free cloud tutor if the learner turns it on, and otherwise answers offline from the course. |
| `source/media.js` | Video and audio for every lesson, the 2-minute audio summary, and the Video studio (`#studio`) with a ready-to-record script for every lesson. Video links live in `learn/media.json` (edit on GitHub, no rebuild). |
| `source/cloud.js` | Optional free accounts and cloud sync. |
| `source/social.js` | Streaks, daily goal, badges (`BADGES` list), study groups, and classes (teachers assign lessons and see progress). |
| `source/studygroups.js` + `studygroups.css` | Study groups that share and study together: tabs at `#group/<id>/<tab>` (Overview with team weekly goal, Library of notes / flashcard decks / question sets, Challenges with a first-try scoreboard run in the normal practice flow, Sessions with RSVP, calendar file and Meet/Zoom/Teams/Jitsi links, Wall, Members and safety). Report button and leader review on every item; staff review queue at `#modqueue`. Upcoming sessions also show in My schedule and on Home. Server routes and the content filter are in `functions/api/[[path]].js` (`studyRoutes`, `modText`). Tests: `tests/api-groups.mjs` (51, in CI) and `tests/run23-groups.mjs` (56, browser, runs the API in-process). |
| `source/cert.js` | Shareable certificates (`#cert/<id>`, Add to LinkedIn) and the public portfolio (`#p/<username>`). |
| `source/guide.js` | First-time tour (`TOUR` text) and the "Next step" bar on every screen. |
| `functions/api/[[path]].js` (repository root) | The free cloud API: accounts, sync, groups, classes, certificates, portfolios and the cloud tutor (capped at 200 questions a day to stay inside the free allowance). Database: Cloudflare D1 `mclearn_learn`, set in `wrangler.toml`. |
| `source/art.js` | The visual layer: original cover art for every course (`COVERS`, keyed by course id; a new course without an entry gets a generated cover), the dashboard picture, progress rings, the readiness gauge, mastery bars and stat icons. All hand-made SVG, no image files. |
| `source/premium.css` | The look: colors, type, shadows, motion. `buildpage.py` places it just before the accessibility block in `style.css`, so accessibility rules always win. Fonts are Fraunces and Inter (SIL Open Font License), self-hosted in `learn/fonts/` so they work offline. |
| `source/exam.js` | Real exam formats: question counts, time limits, sections, scoring and passing notes. Update this when a testing company changes its format. |
| `source/rest.js` | Take a break corner (`#break`): top-bar button, box-breathing timer, quick resets, the optional link to McLearn Media's faith-based meditation app (change it in `FAITH_APP`), the 988 crisis line, and a gentle break offer after three missed answers in a row or about 45 minutes of study (never during a timed exam). |
| `source/report.js` | The readiness report: each official category ranked by the real-test questions it is likely costing the learner, with study tips, lesson links, the learner's saved state passing score, and a copy/print version at `#report-<course slug>`. Weights come from `EXAMS` or, for tests split by section (ACT, SAT), from the official ranges in each course's `crosswalk.py`. It never shows a scaled score or an invented cut score. |
| `tests/` | Headless browser checks used before each release. |

## Adding or updating content

1. **Edit a lesson or question.** Open the course's file in `source/src<test>/`, change the text, and keep the same structure.
2. **Rebuild that course.** From `source/`, run `python3 -I merge.py 5412` (use the test number). This writes `learn/courses/<id>.json`.
3. **Add a brand-new course.** Copy a `src<test>` folder as a template. Then add one line for it to `COURSE_VERSIONS` in `source/app.js` (just the id and version 1). Lesson, question and other counts are generated from the course file when the page is built, so you never type them. For an exam course, also add its format to `EXAMS` in `source/exam.js`. Bank question categories must match the names used there.
4. **Rebuild the page.** From `source/`, run `python3 -I buildpage.py ../../../learn/index.html`. This writes the page and its script, `learn/app-<hash>.js` (the name changes with every change so browsers never mix old and new), removes the old script and points `learn/sw.js` at the new one.
5. **Release.** Change the `VERSION` text in `learn/sw.js` so returning learners get the update, then push to `main`. Course files are not listed in `CORE`: each one is saved for offline use the first time a learner opens it (Settings also has Save every course for offline use), and saved courses carry over to each new version.

Changing a course's number in `COURSE_VERSIONS` resets learners' saved progress for that course only. Do this only for a major rewrite.

Long term, the Instructor Studio (Phase 3) will provide a screen for all of this.

## Adding lesson videos

Open the app at `#studio`, choose a course, and use each lesson's script to record. Upload to YouTube, paste the link next to the lesson, press **Copy media file**, and paste it into `learn/media.json` on GitHub. Videos appear within a minute; no rebuild. Optional per-lesson fields: `captions` (true when YouTube captions are edited), `mp4` + `vtt` (self-hosted video with WebVTT captions), `transcript`.

## Cloud features (free tier)

Accounts, sync, groups, classes, certificates and portfolios are served by Cloudflare Pages Functions with a D1 database, configured in `wrangler.toml` at the repository root. The tables are created automatically on first use. If the cloud part ever fails to deploy, the workflow publishes the static app anyway, and the app keeps working offline without accounts. The cloud tutor uses Workers AI (Gemma) and is capped in code at 200 questions a day for the whole site and 25 per visitor, which stays inside Cloudflare's free daily allowance.

## Automatic checks on every push

`.github/workflows/learning-hq-checks.yml` runs on every push (free on GitHub Actions). Open the **Actions** tab to see results.

- **Content** (`tests/check_content.py`): every question has a valid answer key, distinct choices, an explanation and an exam category; no question appears twice with different answers. A red check means fix it before learners see it. Items that only deserve a human look (for example, an explanation that quotes a different choice) are listed in the job summary and never fail.
- **Build** (`tests/check_build.py`): `learn/index.html` matches the sources, the app script has no syntax errors, offline files and icons exist, `COURSE_VERSIONS` names exactly the course files, and the generated catalog (counts and course status) inside the app matches the course files and `source/evidence.json`.
- **Deploy guard** (`tests/check_public.py`): stages the site with `.assetsignore` and fails if `tools/`, `plan/`, `drafts/`, function source, CI files, notes or secrets would be published. The deploy workflow runs the same check before every deploy.
- **Links** (`tests/list_links.py` + lychee): every external link in the courses and the app, also weekly on Mondays. Report only; sites that block robots are skipped.

Run them yourself from the repository root: `python3 -I tools/learning-hq/tests/check_content.py --warnings` and `python3 -I tools/learning-hq/tests/check_build.py`.

## Course status (`source/evidence.json`, `source/catalog.py`, `source/verify.js`)

Every course page shows one status, worked out from evidence when the page is built. Nobody types a status.

- **Preview:** the content exists, but no dated, documented content review that names the reviewer is on record.
- **Reviewed:** a dated, documented content review is recorded in `evidence.json`.
- **Verified Alignment** (official exam prep only): the official specification was compared line by line (`specCompared`), a subject-matter review and an assessment review are recorded with the reviewer's name and credential, every official topic maps to lessons and practice questions, and every bank question explains why each wrong choice is wrong.

To record a real review, add it to the course's `reviews` list in `source/evidence.json` (instructions at the top of that file), rebuild the page and push. `check_content.py` rejects undated, future-dated or placeholder reviews and subject or assessment reviews without a credential. Never record a review that did not happen.

## Why-not rationales (`src<test>/why*.py`)

`WHY = {exact question text: {wrong choice text: why it is wrong}}`. `merge.py` attaches them as `whyNot` and fails on an unknown question, a choice that is not a wrong choice, or a question that leaves any wrong choice unexplained. Learners see "Why the other choices are wrong" after the explanation, in practice, review and exam review. Coverage per course is in `ITEM-QUALITY.md` (`tests/item_report.py --write`) and on each course's status panel.

## Worked math solutions, glossary, printing and reports (`source/quality.js`)

- **Step-by-step solutions:** `src<test>/steps*.py` holds `STEPS = {exact question text: [step, step, ...]}`. `merge.py` attaches them to matching bank questions and quick checks.
- **Glossary** (`#glossary-<course>`) is built from each lesson's key terms; **Practice on paper** (`#printset-<course>`) prints a set with an answer key.
- **Report a problem** saves the report on the learner's device and opens an email to `REQUEST_EMAIL` (in `info.js`).

## Instructor Studio (write and publish courses without code)

Open the app at `#instructor`. Start a new course, **Edit this course** (a draft that replaces a live course when published), **Copy as a new course**, or import a course file. Drafts save on the device as you type (localStorage `mclearn_studio_v1`, separate from learner backups). Lessons take plain text: blank line = new paragraph, `- ` = bullet. Questions can be pasted in bulk:

```
Q: question text
A) choice
*B) correct choice
Why: explanation
Category: optional
```

**Review and publish** runs the COURSE-STANDARD.md checklist (red items block publishing) and publishes to the server (`functions/api/[[path]].js`, D1 table `studio`). Every visitor's app reads `GET /api/studio/courses` on start (cached for offline) and either adds the course to the catalog or loads it in place of the built-in course it updates. Unpublishing brings the built-in course back. Live banks keep question positions: fix questions in place and add new ones at the end.

Who can publish: accounts with role `owner` or `instructor`, or usernames in `STUDIO_PUBLISHERS` (wrangler.toml `[vars]`). The first owner claims the role once with the setup code whose SHA-256 is `STUDIO_SETUP_HASH`; the owner then adds instructors by username on the studio page. **Download course file** gives the same JSON as `learn/courses/<id>.json` for a permanent home in the repository. Test: `tests/run9-studio.js` (needs `wrangler pages dev` on :8788 and `STUDIO_CODE`).

## Spanish course content

Original courses can be read fully in Spanish. Translations live in `source/src<TAG>/es/` (meta.py, unit1-6.py, bank*.py; see the header of `source/es_build.py` for the format). Build the overlay with `python3 -I es_build.py <course id> <TAG>` from `source/`, which writes `learn/courses/<id>.es.json`, then add the course to `ES_COURSES` in `source/i18n.js` and rebuild the page. The overlay holds text only; answer keys always come from the English course, so a translation can never change which answer is right. Anything missing falls back to English. `tests/check_content.py` checks that every overlay lines up with its English course.

## ACT WorkKeys trainer (`source/src7000/`, course id `workkeys`)

- Units 1-7 (`unit1.py` to `unit7.py`) use the small helper in `lesson.py`: `L(title, objective, content, example, terms, apply, quiz, deeper, practice, sources)`.
- Banks: `bank1.py` Applied Math (generated, every key computed), `bank2.py` Graphic Literacy (generated chart and table sets), `bank3.py` Workplace Documents, `bank4.py` Workplace Observation trainer, `bank5.py` Applied Technology trainer. Each bank has `LEVELS = {question: 3..7}`; `difficulty.py` copies the tag into each question (`d`), and the timed exam uses it for the per-level results and the certificate estimate (`EXAMS.workkeys.levels` in `exam.js`).
- To add questions later, add a new bank file (bank6.py ...) with `LEVELS`, append the new total to `bankSegments` in `meta.py`, and rebuild the page (counts update themselves). Never reorder published items.
- Charts in any passage or lesson: a block that starts with `%chart bar`, `%chart line` or `%chart pie`, then `title: ...`, optional `y: axis label`, optional `series: A, B`, then rows like `Mon: 40, 35`. Drawn by `source/charts.js`, with a hidden data table for screen readers.
- Test: `tests/run13-workkeys.js` (serve `learn/` on :8765).

## Audit fixes (December 2026)

- **Verification stamp** (`source/verify.js`): every course page shows what the course is aligned to, how far that was confirmed, the expert reviewer (blank until a real one is named: never invent one) and the next review date (6 months, or within 30 days of an official outline change). Update `VERIFY` after each re-check.
- **Goal-first home and five areas**: Home asks what the learner wants to accomplish (`AIMS` in `source/app.js`) and shows both divisions; the menu is Home, Learn, Practice, My progress, My account, with a separate Instructor workspace (`NAVG`, `NAVX`).
- **Course Completion Records**: the word "certificate" is used only for ACT's own NCRC. Records say plainly that McLearn Media is not accredited.
- **Accounts**: 8 one-time recovery codes at sign-up (stored as hashes; `/api/recover` resets the password). Sign-up asks 13+ or under 13; under-13 accounts cannot use the cloud tutor, publish a portfolio or become teacher accounts. Support runbook: `ACCOUNT-SUPPORT.md`.
- **Cloud tutor safety** (`functions/api/[[path]].js`, see `SAFETY.md`). Test: `node tools/learning-hq/tests/tutor-safety.mjs`.
- **Security headers**: `_headers` at the repository root adds HSTS and a Content-Security-Policy for `/learn/*`. If you add a new outside service (for example a video host), add it to the policy.
- **Item quality**: `python3 -I tools/learning-hq/tests/item_report.py --write` writes `ITEM-QUALITY.md` (distractor rationales, near-duplicates, outline coverage).
- **Tests**: `node tools/learning-hq/tests/serve-learn.mjs` serves `learn/` with the real headers on :8765, then `node tools/learning-hq/tests/run17-audit.js` (set `AXE=/path/to/axe.min.js` to add an accessibility scan).
- **Account tests** (`tests/api-audit.mjs`, in CI): 38 checks against a real local D1 database through wrangler: recovery codes (one use, hashed, old sessions end, new set cancels old), under-13 rules (no cloud tutor, public portfolio or teacher role), class and school permissions, and account deletion (records, codes and flags removed, completion-record link 404s). Run: `npm i --prefix /tmp/wr wrangler@4`, then `WRANGLER=/tmp/wr/node_modules/wrangler node tools/learning-hq/tests/api-audit.mjs`.
- **Offline upgrade test** (`tests/offline-upgrade.js`): a learner on version N opens a course, a new release ships, and the course still opens with no network; a course never opened shows a clear offline message.
- **Keyboard walkthrough** (`tests/keyboard-walk.js`, needs serve-learn.mjs): tour, skip link, menu, course, lesson quick check, practice, timed exam (dialog focus trap, Escape, Next, Previous, Submit) and the account, age and recovery forms, with a visible focus ring at every stop.
- **Live headers**: the deploy workflow checks HSTS, CSP and nosniff on the live `/learn/` after each deploy and writes them to the run summary.

## Homeschool section (source/homeschool.js)

`#homeschool` hub, `#hs/<child>` per-child plan, `#homelaw` Mississippi home school rules (checked 2026-12-10, with sources), `#homecover` subjects and gaps.
Data lives in `S.home` (synced with the rest of `S`). The parent PIN is stored as a salted SHA-256 hash and only hides answer keys,
grade entry and settings on a shared device. Course-to-subject mapping is `HS_MAP`; missing subjects are `HS_GAPS`. A course JSON may carry
top-level `pacing: [{week, lessons:[flat lesson indexes], note}]`; the weekly plan uses it, otherwise lessons are spread over the chosen weeks.
Printables reuse the class kit builders (`kitBuild`) and split student copies from answer keys. Test: `tests/run19-homeschool.js`.

## McLearn's own apps

- **Made by McLearn** (on the Study help page): edit `MCLEARN_APPS` in `source/campus.js` to add, rename or relink an app.
- **"From the McLearn catalog" boxes** (`src<test>/catalog.py`): an optional `label` sets the link text. The AAC board Communara (https://communara.mclearn2025.workers.dev/) is featured in the autism, Praxis 5355 and National Board Exceptional Needs courses. Test: `tests/run24-aac.js`.

## My state (states.js, 2026-12-11)
McLearn assumes no state. The learner picks one (Home card once, Settings, Start here, #mystate); it is stored as
S.place {code, asked, at}. PLACES in states.js holds official links for 50 states, DC and 5 territories; PRAXIS_PASS
holds the passing scores ETS publishes (refresh: `cd source && python3 -I ets_scores.py`). Mississippi keeps its
detailed pages (#mississippi, #homelaw, MS aid); other states get official links, never guessed numbers.
Test: tests/run25-states.js.

## Front page and ad kit
- `learn/welcome.html` is the McLearn front page (brand, six schools, featured courses, a real practice question, what prep costs, Made by McLearn). It is built by `source/welcome.py`, which `buildpage.py` runs on every build, so its counts always match the course files. Edit the headline, featured courses and McLearn's own products at the top of `welcome.py`.
- First-time visitors (no saved McLearn data, no `#page` in the address) are sent there by the first-paint script in `shell.html`. Add `?app` to the address to skip it. Returning learners always land on their own Home.
- Social banners: `python3 -I tools/learning-hq/adkit/adkit.py /tmp/ads && node tools/learning-hq/adkit/shoot.js /tmp/ads learn/brand`. Rerun after courses or prices change.

## World languages (#languages)

Speaking-first language courses: the learner picks the language to learn and, separately, the language it is taught
in. Engine: `source/languages.js` + `languages.css`. Content: one shared curriculum in `source/languages/`
(`course.py` for titles and units, `u01.py`...`u10.py` for lessons; each phrase is written once in English and Spanish,
so it serves "Spanish taught in English" and "English taught in Spanish"). Build with
`python3 -I langs.py` from `source/` (writes `learn/languages/<id>.json`), then run `buildpage.py` and bump `learn/sw.js`.
Never reorder or delete published items or lessons (learner records use lesson id + item position); add at the end.
Levels are CEFR A1-A2 as a reference only. Test: `tests/run32-languages.js`.
To add a language (French, Mandarin, Arabic next): add its column to every item and dialog line, notes for it in each
teaching language, its entry in LG_LIST (set `ready:true`), and its code in LANGS / COURSES in langs.py.

## More room, simple home, page guides and the Writing center (December 2026)
- `source/room.js` + `room.css`: the More room button (`S.room`), the simple home (six main buttons, the rest folded; `S.homeAll` opens all), the ? guide for each screen (`GUIDES`), and two things every lesson in every course gets: the learner's avatar teacher (made at `learn/kids/#team`) and a sketch pad in Notes.
- `source/writing.js`: the Writing center (`#writing`, `#write/<id>`). Edit `WR` for guides and `WR_Q` for practice.
- Tapping a lesson step must always bring that step into view, and nothing may float over the step buttons. `tests/run36-steps.js` clicks all six steps in every lesson of every course on a phone-size screen (serve `learn/` on :8799).
- `source/manuals.js`: printable user guide, student manual (no answers) and instructor manual (plans and every answer) for every course (`#manual-<slug>`), language and K-12 subject (`#manuals/...`). Open to everyone. Check with `node tests/run37-manuals.js`.
- All 42 short courses have plain words: `*-health.txt` (30 courses) and `*-trades.txt` (12). Check reading level and answer length with `python3 -I tests/check_plain_words.py`, and the screens with `node tests/run38-plain-questions.js`.
- `source/qa-*.txt`: plain-words goal, worked example, task, sample answer, question, choices and reasons for each short lesson. Choices must stay in the course file's order (scores are kept by number); the build stops if the right answer moves.
- `source/plain-*.txt`: the main lesson text in plain words, one line per lesson (paragraphs split by ` / `), for courses listed in `primer-*.txt`. Lessons open with it; the "Original wording" button shows the untouched course text. It must cover what the quick check asks.
- `source/primer-*.txt` + `primer_layer.py`: plain openers and key words for the short career foundations (healthcare done; trades and technology next). One line per lesson. They are laid over the course when it opens, so the original course files never change.

## Lesson voice and the way to learn (v729)

- `source/clearvoice.js` plays the recorded McLearn Voice and holds the "Animated teacher or Text" choice (`S.learnMode`). `learn/kids/voice.js` does the same for the elementary lessons.
- `voice/` makes the recordings. The "Record lesson voice" GitHub workflow runs when lessons change, records only the sentences that changed (Kokoro, voice `af_heart`, Apache 2.0), keeps them in the `voice-v1` release and publishes the site again. Do not delete that release.
- A word sounds wrong? Add it to `WORDS` in `voice/say.py` and push. Only the sentences with that word are recorded again.
- Not recorded, so read by the device's voice: practice questions, tutor chat, K-12 generated practice, languages, Spanish lessons and the "Original wording" text.
- `tests/run39-voice.js` checks playback, fallback and the choice in a real browser.

## Moving pictures and full math help (v730)
- `math-help-1.txt` and `math-help-2.txt`: for each of the 128 math skills, the big idea, "Your job", the steps, two worked examples, what to watch out for and where it is used.
- `math-viz.txt` + `viz.js`: the picture for each example. `vizSVG(spec, n, label)` draws it, `vizStep(svg, k)` moves it one step (`-1` = finished). Reduced motion and print show the finished picture.
- `mathhelp.js`: the skill page, the math videos (`mhSlides`), the worked solution for each practice question (`mhSolve`) and the likely mistake (`mhWrong`).
- `story.js` + `story-words.txt`: picture cards for every other lesson video, shown as each sentence is spoken.
- `k12Script()` gives the voice recorder every K-12 sentence.
- Test: `tests/run40-visuals.js` (all math skills, moving counting video, sample lesson videos).

## Worked steps for adult math (v731)
- `learn/steps/<course>.json`: `{question text: [step, step, ...]}`. Loaded with the course and shown, open, after the question is answered. The course files stay unchanged.
- `tools/learning-hq/steps/solve.py` holds the rules that write steps for standard question types from the question's own numbers.
- `tests/check_steps.py` re-does every calculation and checks that the steps reach the marked answer (also runs before each deploy). `tests/run41-steps.js` checks it in a browser.

## Prompting course and Prompt Lab (v732)
- Course text: `source/src2012/text/` (u1–u8, `bank.txt`, `more.txt`, `longer.txt`), turned into course data by `src2012/parse.py`. Build with `python3 merge.py 2012`.
- `source/promptlab.js` / `promptlab.css`: `#promptlab`, six hands-on stations. Nothing typed there leaves the device.
- `source/prompt-library.txt`: `course id | study prompt | real-life prompt | caution`. Every course needs a line; `tests/run42-promptlab.js` fails if one is missing.

## Kids World and avatar video classes (v733)
- `source/kidworld.js` / `kidworld.css`: `#kids` (kindergarten to grade 8 math and reading). Map, Climb score with camps, Level Check, Cheer Quest, story shelf, friends and room. It reads and writes the same K-12 skill records, so stars, certificates and reports agree. Learner data: `S.k12.p[who].kw`.
- Friends are drawn by `kwFriend(seed)`; every skill has its own. No outside art or characters.
- `source/k12video.js`: the learner's avatar teacher stands at the board; "Let's check" choices can be tapped.
- `source/room.js`: counselor, professor and tutor avatars (`RM_HI`). `rmArms()` adds the pointing arm.
- Test: `tests/run43-kidworld.js`.
