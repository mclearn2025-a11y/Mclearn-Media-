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
Quality is checked by automated tests on every update (tests/check_content.py, check_build.py, item_report.py), not by an AI reviewing its own work.

**tests/check_standard.py** (added 2026-12-13) measures every course against this standard on every push and prints a per-course scorecard: at least 6 units and 30 lessons; every lesson with a measurable objective, at least 600 words of Teach me (lesson text plus Go deeper), a worked example, 3 explained quick-check questions, an Apply it task and sources; study aids on every unit; a bank of 150+ (exam prep) or 60+ (originals) questions with a why-not reason for every wrong choice; the teaching layer on every original lesson; a crosswalk for every exam course with an official blueprint; refs, last-reviewed date, review status and final test; and, for exam prep, a plain "independent, not affiliated or endorsed" statement. A new course must pass every rule before it goes live. Older courses with recorded gaps (tests/standard_baseline.json) may only improve: lower the number when a gap is fixed, never raise it. check_balance.py separately keeps answer-length giveaways under 25%, scenario share from falling and absolute-word cues at their recorded level. merge.py refuses a build when a study aid table is ragged, a video entry is a link, a why-not rationale is missing for a wrong choice, or an outline topic has no lesson.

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

## Multimedia and instructional support standard (adopted 2026-12-13, source/classroom.js)
McLearn is one digital learning environment, not a catalog of pages. Five systems work together: the Academic System (courses, lessons, verified knowledge), the Assessment System (quizzes, exams, mastery), the Multimedia System (graphics, video, diagrams, simulations), the Instructional Support System (teachers, instructors, professors, counselors) and the AI Learning System (tutoring, explanations, practice, guidance). Visuals must teach something, not decorate the page.

### The McLearn Virtual Classroom
Every lesson in every course opens in the same classroom. It is built once, so a new course gets all of it automatically.
- **Six steps with big buttons**: Watch, Learn, See it, Check, Apply, Notes. A step with nothing in it is left out. "Show the whole lesson on one page" shows every step in one scroll; printing always shows everything.
- **Watch**: the narrated slide video (captions on, full transcript, keyboard controls, no autoplay), the lesson goals, the 60-second preview and Listen to this lesson. Official free videos and McLearn recordings (learn/media.json, with captions and a transcript) appear here.
- **Ask your tutor** beside every lesson: the subject tutor for the course, answering from the lesson on screen.
- **Learner support** beside every lesson: My teacher (a real person, through a class), the study and career counselor assistants (AI), and **Get help** (#gethelp).

### Multimedia checklist (every course)
| Component | Standard |
|---|---|
| Graphics | Professional and educationally relevant; every drawing has alt text and works in dark mode and high contrast |
| Animation | Explains processes and difficult concepts; respects "reduce motion"; built in the app (no paid animation service) |
| Graphs | Accurate, labeled and sourced; figures come from the lesson's own sources |
| Videos | Clear, instructional and accessible: captions, transcript, keyboard controls, no autoplay. Original McLearn recordings, properly licensed media, or verified free official videos (linked, never copied) |
| Instructor materials | Complete and structured: objective, Teach me, Show me, quick check, Apply it, study aids |
| AI tutoring | Grounded in verified course content (the lesson passages); says when it is unsure; labeled AI; never claims to be a person, professor, licensed counselor, nurse or doctor; hints only during practice; off during timed exams |
| Human support | Qualified and clearly identified. Roles (counselor, teacher, instructor, professor or subject-matter expert) are shown as roles only until a real person and their qualifications are named (STAFF in classroom.js) |
| Accessibility | Captions, transcripts, readable visuals, keyboard access, big touch targets, Spanish interface |

Not every lesson needs a professor on video or a 3D animation, but every course has the resources it needs to teach its subject thoroughly. Check a course with `tests/media_report.js` (prints a per-course Markdown report of diagrams, worked examples, quick checks, teaching layer, official videos and McLearn recordings, with the gaps).

### Subject tutors (AI)
The Tutor takes the specialty of the course, and in mixed test-prep courses (ACT, SAT, Praxis 5752 and 5001) of the lesson: Academic, Mathematics, Reading and Literacy, Teaching and Education, Language and ESOL, Business and Money, Creative Arts, AI and Technology, History, and the Autism course tutor. Only subjects McLearn teaches get a tutor (no nursing or ministry tutor until those courses exist). Add one in three places: SPEC and COURSE_SPEC in helpdesk.js, SPECIALTIES in functions/api/[[path]].js. Every specialty uses the same course passages and safety rules.

### A learner is never left without help
- The AI helpers answer at any hour and are always labeled AI.
- Human teachers answer through classes when they are online; live tutoring is by request and never promised.
- **Referral**: anything outside learning (crisis, medical, mental health, disability, abuse, basic needs) goes to Get help (#gethelp): 911, 988 (Spanish and veterans options), Crisis Text Line, Childhelp, the National Domestic Violence Hotline, Poison Help, SAMHSA, NAMI, HRSA health centers, 211, school 504 and disability offices, the ADA National Network, JAN and Parent Centers. Recheck every number each year (GH_DATE in classroom.js). The tutor's safety filter answers self-harm messages with 988 and 911 before any AI runs.

## Career foundation short-course format (Excellence release)

The full-course rule above is unchanged. The new `format: "career-primer"` materials are a
separate introductory product with four focused lessons (including one applied case), application tasks, source links,
one original formative check per lesson, choice explanations, explicit Preview status,
and a clearly labeled four-item recap (not an independent exam). They do not satisfy
the full-course standard, qualify anyone for a credential, or replace professional education.
The standard check reports the two scopes separately; answer-balance checks apply to both.
No reviewer or official blueprint is invented. Upgrade each foundation to a full course
only after it meets all full-course rules and relevant independent content review.
