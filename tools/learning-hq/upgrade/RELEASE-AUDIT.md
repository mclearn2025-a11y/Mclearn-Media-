# Mclearn Media Learning HQ v7.0 — accuracy, voice and visual classroom
Date: December 18, 2026. Private testing release, not a production approval.

## Inventory and scope
- 82 courses/course foundations: 40 extended courses and 42 six-lesson career foundations. 1,533 lessons and 15,429 bank questions. No catalog, lesson, question or stored course version identifier removed or renumbered.
- 82 searchable course video playlists. The compiled media inventory test builds all 1,533 lesson presentations, totaling 20,990 nonempty slides (7–18 slides each) including a reflection pause. These are generated, animated HTML presentations with browser/device speech, not prerecorded MP4s, human lectures or independently reviewed clinical demonstrations.
- Every lesson has one generated presentation. The scope is proportional to its curriculum; the short foundations have six presentations, while extended courses have more. All remain Preview pending independent subject/exam review.

## Four distinct accuracy checks
1. **Primary-source spot check (selected facts):** current ETS Study Companions and test pages for 5358, 5412, 5362, 5355; MDE November 2026 educator licensure guidelines (151/146/149/139 respectively, Mississippi 5017 elementary pathway rather than automatically assuming 5001); ACT English/Math/Reading and optional Science format; College Board SAT format; NCSBN 2026 test plans (RN/LPN are orientation only); selected IRS 2026 federal tax and retirement figures. Added clearly limited course About source-check panels. No independent review or full syllabus certification.
2. **Recalculation and explanation review:** 74 rationale occurrences revised in six course files, independently working out selected ACT/SAT arithmetic and algebra, rounding, pronunciation/reading examples and selected IRS figures. The change ledger stores each exact original and revised explanation and navigation path. Every changed JSON file can be reconstructed semantically to exact v6 content (other than documented explanations). Question keys, choice order and identifiers unchanged. Heuristic warnings decreased from 189 to 113; warnings are not automatically errors and are NOT all resolved. Six crosswalk warnings and remaining item flags are in content-v7.txt for further review.
3. **Automated integrity and structural check:** content linter across 88 course files: 0 errors; 40/40 extended course structural gates; 42/42 primer structural gates; answer balance OK; existing storage keys and course identifiers preserved; old-prefix preservation with reversibility of corrected explanations; 0 build errors; public-output and HTTP checks pass. These checks do not establish semantic correctness of all course materials.
4. **Runtime/media and user-path verification:** compiled VM tests for 82 course loads, 1533 presentations, chapter slide content, language-specific voice selection and full-course loading by tutor. Service worker mock checks pass. Desktop Chrome private local preview: searchable playlists, Gifted course playlist (34 presentations), lesson launch, chapter select, 1.25× speed, mute toggle, pause, captions off/on, close all observed working; catalog and title-slide screenshots visually inspected. Browser environment did not support a local headless Chromium launch, so no verified multi-viewport browser pass or real-device audio/microphone checks this release. Actual human instructor availability and Cloudflare API/DB behavior not tested in static preview.

## Engineering and UX improvements
- New video classroom catalog, learner dashboard shortcut, global More navigation entry and course-header video playlist link. Deep teal classroom visuals, clearer typography and responsive layout rules, 44px player targets, transcript and caption controls, chapter jump, speed, mute, stop and fullscreen fallback, reduced motion.
- No automatic graded answer/choices slide copied from quick checks, replacing it with an ungraded reflection. Video does not replace reading and assessments.
- Language-matched device speech, preference for available local voices, voice selection/tempo shared across read-aloud, tutor, reading room and language practice. Browser support and voice availability vary. Microphone input now puts transcription in the input box for confirmation rather than submitting immediately.
- Course help desk awaits full selected course data and does not answer from the prototype fallback on load error. For an unanswered bank practice question, tutor and professor use hint-only offline responses instead of passing the answer bank into a generative engine. Not a certification of all tutoring paths or AI answers. Real humans require enrollment and an operational backend.
- Correctly labels foundation vs extended course and lesson position vs percentage completed. Removed misleading free-launch trial countdown on dashboard during unlocked mode; no paid feature or charge added.
- Source snapshot dates no longer look like a full independent review.

## Primary sources consulted
- ETS: https://praxis.ets.org/test/5358.html and corresponding Study Companions / official test pages.
- MDE: https://www.mdek12.org/wp-content/uploads/sites/17/2026/11/Guidelines_for_Mississippi_Educator_Licensure_K-12_November_2026.pdf
- ACT: https://www.act.org/content/act/en/products-and-services/the-act/test-preparation/free-act-test-prep.html
- College Board: https://satsuite.collegeboard.org/sat/whats-on-the-test
- NCSBN: https://www.ncsbn.org/exams/exam-resources/test-plan.page
- IRS 2026 Publication 505: https://www.irs.gov/publications/p505
- IRS EITC: https://www.irs.gov/credits-deductions/individuals/earned-income-tax-credit/earned-income-and-earned-income-tax-credit-eitc-tables
- IRS employee deferral limits: https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-401k-and-profit-sharing-plan-contribution-limits
- IRS SIMPLE: https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-simple-ira-contribution-limits
- IRS 1099-NEC: https://www.irs.gov/instructions/i1099mec

## A+ release gates still open
Meaningful upgrades completed. A+ across the board is not certified. Remaining: full subject-by-subject human/editorial review, remaining warnings, professional video/animation review and recorded instructor media if desired, physical iPhone/iPad/Chromebook, screen-reader and keyboard, microphone and audio, browser offline and PWA installation, authorized backend integration, human instructional staffing and privacy/security review of production. 42 career foundation courses need full curriculum development before they can be considered extended professional courses. No production deployment, charges or secrets changes.
