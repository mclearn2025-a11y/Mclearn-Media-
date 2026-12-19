# Mclearn Media A+ review — v4.0 release candidate
December 17, 2026 • based on GitHub tree 537ae5ce826e385f725004c83ccedbeb85a721d7

## What changed across five meaningful passes
1. **Preservation + source recovery:** recovered the latest 40-course Learning HQ, not the earlier tiny prototype; verified all 46 original course/overlay JSON and 9 language JSON files against Git blob hashes. Preserved the localStorage key, existing lesson indexes, course versions, optional account API and other screen routes.
2. **Design and structure:** new editorial navy, teal and neutral palette, revised typography and responsive dashboard, four useful metrics, quick catalog/career/offline actions, direct school grid, visible course-review status, accessible controls, enhanced catalog with course type and clear-filter actions, landing-page styling and accurate generated counts. Existing tools remain available. Design not independently visual-graded because the execution image lacked a working Chromium binary.
3. **Career expansion:** 42 new original short foundation courses integrated with existing store, lessons, formative practice, projects, pathway suggestions, educator/career discovery links, and offline download. The courses have an explicit separate scope and independent-education status. Nurse aide and medical terminology remain unchanged; nursing, healthcare technology, rehabilitation, regulatory awareness, IT, trades and project management now have distinct introductory courses. No accreditation, official exam eligibility, clinical competency, compliance credential or career guarantee is asserted.
4. **Reliability:** removed origin-wide cache deletion; only Learning HQ-owned scoped caches are migrated; other-app and mixed-scope caches are retained, including failed migrations. API, authorization headers and token query URLs are not cached. Course/language resources refresh online and fall back offline. Offline save checks cached responses before reporting success; size is computed from real content. Fixed delayed course loading overwriting a different route. No backend or production configuration change.
5. **Validation and repair:** reworked giveaway-by-length items, detected and corrected incompatible study-aid schema in compiled-runtime tests, corrected catalog labels/counts, added separate primer structural gate without relaxing full-course requirements. Compiled view tests exercise all 82 course loads/views and all new lesson views, career links, catalog filters, state version preservation and practice sessions; mocked worker tests cover isolation, migration, quota failure, refreshed data and offline error.

## Verified results
- Original 46 course/translation JSON and all 9 language files unchanged.
- 40 existing extended courses: 1,188 lessons, 14,898 bank items.
- 42 new career foundations: 126 lessons, 126 bank items. Total catalog: 82 entries, 1,314 lessons, 15,024 bank items.
- Every bank item, existing and new, contains explanations for each wrong choice by structural count; explanatory accuracy still requires human review.
- Build checks: 0 errors; answer balance: pass (82); content schema: 88 course files checked, 0 errors, 189 pre-existing heuristic review flags; original full standard: 24/40 meet every automated rule, 16 recorded gaps, no regression; all 42 short courses pass their separate scoped structural gate. Public staging check: no exposed internal items.
- Compiled VM runtime smoke test and mocked service-worker test: pass. JavaScript syntax checks: pass. No claim of live deployment, real browser/device testing, penetration testing, WCAG conformance or official exam alignment.

## Remaining full-course gaps (not waived)
15 existing courses have 24 rather than 30 lessons under the established course standard: AI, autism, college pay, credit and debt, entrepreneurship, filmmaking, financial literacy, investing basics, leadership, management, money basics, music, publishing, small business money and taxes. NBPTS gifted has 27 rather than 30. Complete the additional meaningful lessons with at least 600 teaching words, worked examples, authentic practice, source links, and appropriate expert review. Do not pad existing lessons merely to meet a count. Existing lesson content and indexes must remain intact. 189 heuristic item flags should be adjudicated by a qualified reviewer (they are not automatically confirmed errors). All courses remain Preview until documented evidence supports stronger statuses.
The 42 new career foundations are genuinely functional short introductions, not 30-lesson full courses and not full NCLEX, clinical/technical or other official credential exam prep. Promoting each to extended-course scope requires substantially more original content, questions, curricula and qualified review; no title or short practice score may be interpreted as a license or credential. New regulated-profession materials are conceptual, not procedural or medical advice. Sources are starting points for official program verification, not a claim every sentence was independently reviewed.
Only the shipped Learning HQ runtime and build source are contained here; the original repository remains the authoritative location of historical authoring scripts and other apps.

## A+ target scorecard — evidence, not aspirational grades
| Category | Release-candidate finding |
|---|---|
| Accuracy / reliability | Structural checks pass; external expert review and 189 flags pending. No A+ |
| Visual design / branding | Substantial redesign implemented; real viewport review pending. Not graded A+ |
| UX and organization | Compiled views and routes pass; hands-on usability/keyboard testing pending |
| Functionality / performance | Build and VM smoke tests pass; real-device and network performance measurements pending |
| Completeness | 40 extended courses, 42 short foundations; 16 existing standard gaps and advanced course expansion pending |
| Accessibility | Semantic and focus features added/preserved; full keyboard/screen-reader/WCAG checks pending |
| Security | Scoped worker tests pass; unchanged backend needs real preview/security assessment |
| Commercial potential | Free-first, clear scope and career discovery; market/learner evaluation pending |
| Production readiness | Local release candidate only: deployment and real-browser acceptance required |
A+ is the objective, not an unsupported grade. No production changes were made.

## Required device acceptance before release
- iPhone/iPad Safari and Chromebook Chrome: fresh entry, landscape/portrait, 200% text size, dark mode and no horizontal page scrolling.
- Browse/search/filter and find a career; open each academy; start/continue a course and finish a quiz without premature answer exposure.
- Existing real user data: export backup, open old course, verify lesson and progress preserved; import a synthetic backup in a test profile.
- Offline: install, open/download materials, airplane mode, reopen and resume, then reconnect and verify updated version. Confirm other Mclearn app caches remain.
- Cloud preview: existing test account sign-in/out, authorization/permission and existing sync, report flow; no live personal information in test fixtures.
- Lighthouse/accessibility audit on preview, keyboard and screen-reader review, and fix issues. Confirm hosted cache headers and no source exposure.
- Obtain owner approval before existing-project deployment, preserve rollback deployment and original data.
