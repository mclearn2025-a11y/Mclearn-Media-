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
