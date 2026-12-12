# McLearn Media complete-course standard

Confirmed 2026-12-07: every course must be a complete, full-length course, not a short starter course. Brand spelling is **McLearn**.

## Every course has
- 6 to 8 units, about 30 to 40 lessons in total
- Each lesson includes:
  - **Teach me**: 600 to 1,000 words with a clear objective
  - **Show me**: a worked example
  - **Quick check**: 3 questions with explanations
  - **Apply it**: a task or reflection
- A unit review at the end of each unit, and a final project or full-length practice test
- A question bank: 150 or more reviewed questions for exam-prep courses (matched to the official content categories and weights), 60 or more for McLearn originals
- Sources and official links, a last-reviewed date, a review status, and a plain statement of what completion means

## Exam-prep rules
- Build the course against the official test outline (ETS, Pearson, ACT, College Board). Record which outline was used and the date it was checked.
- Label the course as independent study prep, not an official product, and not affiliated with the test maker.
- Practice results are informal and are never presented as official scores.
- A subject expert reviews the course before it is advertised as complete.

## Build order
One course at a time. The first finished course becomes the template for the rest.

## App change needed
Complete courses are too large for one HTML file, so each course becomes its own JSON file in `courses/`, loaded only when a learner opens it.

## Content quality standard (adopted 2026-12-09)
Every McLearn course, exam prep and originals alike, is written and checked to these rules.

### Tone
- Constructive, encouraging, professional and empowering. Explanations point to what to do next, never to what the learner "should have known".
- No negative, degrading, sexually explicit, abusive or discouraging language, in lessons, questions, feedback or study aids.
- Focus on measurable improvement, mastery and accurate knowledge.

### Accuracy and sources
- Exam courses follow the official test outline (ETS for Praxis, Pearson for Foundations of Reading, ACT, College Board, ACT WorkKeys). They align with it; they never copy official questions.
- Facts, figures, legal citations and blueprint percentages come from official or peer-reviewed sources. Never invent a figure. If an official number cannot be confirmed, leave it out or say plainly that it is unconfirmed.
- Never imply official status, certification, credit, endorsement or a guaranteed score. Never name a reviewer or credential that has not been supplied.

### Questions
- Each question has one defensible correct answer, matches a content category of the official outline, and fits the official cognitive level (recall, application, scenario analysis).
- Every question explains why the right answer is right, and (as each bank is completed) why each wrong choice is wrong (why*.py files).
- Distractors are plausible errors a real learner might make, not jokes or obvious throwaways.

### Per-unit study aids (src<tag>/aids.py)
Every unit carries three study aids, shown in the course outline and at the end of each lesson in that unit:
- **Quick-reference table**: the unit's key models, terms, rules or formulas on one screen.
- **Memory anchors**: short cues (mnemonics, phrases) that are accurate to the lesson content. A memory anchor is a McLearn study device, never presented as an official term.
- **Video topics to search**: search phrases, not links to specific videos. They open a YouTube search, and the page reminds learners to check that videos are accurate and to preview them before sharing with children.

### How quality is checked
Quality is checked by automated tests on every update (tests/check_content.py, check_build.py, item_report.py), not by an AI reviewing its own work. merge.py refuses a build when a study aid table is ragged, a video entry is a link, a why-not rationale is missing for a wrong choice, or an outline topic has no lesson.

## Lesson goals, hints, mastery checks and feedback (added 2026-12-10, source/mastery.js)
- **Lesson goals.** Every lesson opens with "By the end of this lesson, you will be able to…", built from the lesson's own objective, its key terms and its Apply it task, plus "How you will know" (all quick-check questions right without looking back). Objectives start with a measurable verb (describe, explain, identify, apply, solve…), never "understand" or "know". Spanish lessons show the same in Spanish.
- **Hints.** Untimed practice questions offer up to two hints: the first worked step when the question has one, then ruling out a wrong choice with its why-not reason. A hint never names the right answer, never uses a reason that mentions it, and always leaves at least two choices. No hints in timed exams, the diagnostic or unit mastery checks.
- **Unit mastery checks.** Each unit has a 10-question check (the unit's quick checks mixed with practice questions on the same topics); 80% masters it. A later unit recommends passing the earlier unit's check first, with "Continue with this unit anyway". It is a recommendation, never a lock.
- **Was this lesson clear?** Yes / Partly / No after every lesson, saved on the device. A confusing lesson can be sent through Report a problem (saved in the learner's reports and opened in their own email app). Read these reports when revising a lesson.

## Teaching layer: talk, think, apply (added 2026-12-12, src<tag>/teach*.py, source/teach.js)
Lessons must teach the way a good teacher talks, not read like a handbook. Every original course lesson carries:
- **Let's talk**: a warm, second-person opener before Teach me. Why this matters to you, an everyday comparison, and the lesson's main jargon explained in plain words.
- **Jargon helper**: the first use of each key term in Teach me is a tap-to-see plain definition (automatic from the lesson's key terms).
- **Another real-life example**: a second, everyday example after Show me. People in examples are made-up composites; never invent real businesses, figures or quotes.
- **Think it through**: two open "what do you think, and why?" questions with a private answer box and "What a strong answer includes", plus one **What would you do?** situation with three or four plausible choices (the best choice may not be the longest; merge.py checks this and rotates choice order).
- **Apply it** adds a **You're done when** checklist (2+ criteria) and a **Reflect** question.
- **Watch it done**: one YouTube search phrase per lesson (never a link to one video), with the check-accuracy note.
- The narrated slide video talks through the opener, the second example, a pause-and-think question and the Apply task.
