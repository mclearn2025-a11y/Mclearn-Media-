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
