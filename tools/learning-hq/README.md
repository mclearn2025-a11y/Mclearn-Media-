# McLearn Media Learning Headquarters

A free, offline-capable learning app from McLearn Media. It has complete exam-prep and original courses, timed practice exams in the real test format, readiness estimates, study plans, a portfolio and progress tracking. Everything runs in the browser, and progress is saved on the learner's device. It has no server, no accounts and no paid services.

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
| `source/exam.js` | Real exam formats: question counts, time limits, sections, scoring and passing notes. Update this when a testing company changes its format. |
| `tests/` | Headless browser checks used before each release. |

## Adding or updating content

1. **Edit a lesson or question.** Open the course's file in `source/src<test>/`, change the text, and keep the same structure.
2. **Rebuild that course.** From `source/`, run `python3 -I merge.py 5412` (use the test number). This writes `learn/courses/<id>.json`.
3. **Add a brand-new course.** Copy a `src<test>` folder as a template. Then add one line for it to the `FULL` list in `source/app.js`. For an exam course, also add its format to `EXAMS` in `source/exam.js`. Bank question categories must match the names used there.
4. **Rebuild the page.** From `source/`, run `python3 -I buildpage.py ../../../learn/index.html`.
5. **Release.** Add the new course file to `CORE` in `learn/sw.js` and change its `VERSION` text, so returning learners get the update. Then push to `main`.

Changing a course's `version` number in the `FULL` list resets learners' saved progress for that course only. Do this only for a major rewrite.

Long term, the Instructor Studio (Phase 3) will provide a screen for all of this.
