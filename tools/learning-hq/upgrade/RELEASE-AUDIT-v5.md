# Mclearn Media Learning Headquarters — A+ refinement v5.0
December 18, 2026. Local release candidate, derived from v4.0 (pinned GitHub tree 537ae5ce826e385f725004c83ccedbeb85a721d7). No production deployment or secret changes. All figures below exclude language learning files and translation overlays.

## Five meaningful refinement passes
1. **Curriculum preservation and diagnosis.** Compared the stored v4 archive, SHA-256 499cce48223115797ce815df1cb1215096c95852775b4c96446a6d362d0a1e6b, to the new release. Added an automated 97-file preservation gate requiring unchanged original lesson arrays, question bank prefixes, unchanged untouched files, and unchanged course-version table. Existing data, account API, and unrelated apps remain untouched. Existing completed lesson IDs survive append-only expansion. A previously complete course now may show a lower percentage because additional lessons are available; no old mark or question history is erased.
2. **Substantive instructional improvement.** Added an original 7th unit of six 600+ word executive cases to Advanced Management Accelerator, with worked examples, practical deliverables, three explained quick checks per lesson, choices/rationales, open reflection, decision situations distinct from the quiz and unit study aids. The original 24 lessons and 72 bank items are intact. All 42 career foundations received an original, role-specific applied case, a new formative question with full rationales, a practical task and an updated four-item recap. The regulated-field cases use fictional, conceptual or administrative examples and do not authorize practice. These are primers, not licensure curricula. No course has received independent subject review in this release.
3. **User experience and visual hierarchy.** Moved existing 'My courses' ahead of academy browsing for returning learners. Added a focused applied-learning panel, direct link to the management practicum, a career-area selector with result count, narrow-screen arrangements, clear focus treatment, direct navigation to newly added lessons and visible confirmation of earlier credited lessons. An old offline copy gets a note to reconnect and reload. Existing navy/teal theme, accessibility options, navigation, classroom, Spanish interface and local data remain. Course status is explicit and all counts continue to come from underlying data. No fake accreditations, ratings, commercial claims or unnecessary integrations.
4. **Reliability and corrective review.** Corrected a numeric answer-length cue without editing old bank items. Separated six coaching decision exercises from the quick checks to avoid prematurely exposing their answers. Bumped the worker cache version while retaining the scoped, mixed-cache and quota-failure protections from v4. Updated the old foundation generator to refuse wiping expanded content. Updated the merge installer to accept either the pinned original tree or exact v4.0 content, with hash validation, dry run, backup, protection against divergent files and no deletion.
5. **Validation.** Rebuilt app and welcome page, ran all listed structural, content, balance, staging, compiled-runtime, service-worker and append-only checks. Tested 82 course loads, the 168 foundation classroom views, six new management views, catalog and pathways, old progress and four-item practice, plus local HTTP file responses. The VM harness invokes compiled functions with a stubbed DOM, not real browser/device testing. Service-worker harness uses mocked caches, not real iOS runtime. Tests are in tools/learning-hq/tests. See reports/ for actual output.

## Catalog counts and quality gates
| Scope | v4.0 | v5.0 |
|---|---:|---:|
| Catalog entries | 82 | 82 |
| Extended courses | 40 | 40 |
| Extended lessons | 1,188 | 1,194 |
| Extended practice bank | 14,898 | 14,916 |
| Short career foundations | 42 | 42 |
| Foundation lessons | 126 | 168 |
| Foundation bank | 126 | 168 |
| Total lessons | 1,314 | 1,362 |
| Total bank questions | 15,024 | 15,084 |
| Extended courses passing full automated structural standard | 24/40 | 25/40 |
| Extended courses with remaining numeric lesson gaps | 16 | 15 |
| New full instructional lessons authored | — | 6 |
| New short applied foundation cases authored | — | 42 |
| New bank items | — | 60 |
| Separate new management decision scenarios | — | 6 |
| Pre-existing heuristic review warnings | 189 | 189 |

Full structural standard: 6+ units, 30+ lessons, 600+ teaching words per lesson, required objectives, worked examples, practice, sources, aids, bank and teaching-layer requirements. Passing structural checks is not subject accuracy verification, official exam alignment, accreditation or an A+ grade. 42 career foundations pass a distinct short-course gate only.

## Outstanding substantive work
14 extended courses still need six full new lessons each, and NBPTS gifted needs three (87 full lessons total). Keep all existing lesson indices and bank positions stable; append an integrated unit or add a separate extension if necessary. The next authored topics below are proposed, not shipped as completed lessons. Where Spanish overlays exist, update them together and verify language mapping. Source-sensitive medical, financial, exam and legal claims need current authoritative sources and qualified review.

| Course | Proposed six-lesson capstone-extension sequence |
|---|---|
| AI & Digital Productivity | Synthetic data quality • workflow error budget • human review protocols • evaluation set design • prompt-version experiments • documented safe automation launch |
| Autism | Strengths-based communication observation • learner choice and agency • inclusive environmental design • family-school planning case • evidence appraisal • transition resource portfolio |
| College funding | Compare total attendance scenarios • aid offer interpretation • scholarship calendar • fictional cash-timing case • completion risk planning • funding comparison portfolio |
| Credit and debt | Report discrepancy case • borrowing comparison math • debt inventory simulation • hardship communication planning • fraud documentation • recovery budget case |
| Entrepreneurship | Interview evidence • demand experiment • contribution-margin scenario • process reliability • customer retention cohort • 90-day business review |
| Filmmaking | Scene intent and coverage • location constraint storyboard • sound continuity simulation • footage organization • edit evaluation • accessible delivery package |
| Financial literacy | Cash timing • comparison shopping • borrowing math • insurance claim vocabulary • fraud reporting boundaries • fictional household resilience plan |
| Investing basics | Risk model literacy • diversification model • expense comparison math • inflation-adjusted return • source appraisal • fictional investment-policy critique |
| Leadership | Team charter • listening lab • difficult feedback case • equitable delegation • conflict mediation simulation • leadership development evidence plan |
| Money basics | Pay schedule cash calendar • flexible spending scenario • statement reconciliation • savings goal model • comparison of purchase offers • budget revision case |
| Music | Motif development • arrangement listening log • home recording plan • mix comparison • metadata validation • release readiness portfolio |
| Publishing | Manuscript scene diagnostic • revision decision log • copyediting workflow • rights verification questions • accessible format checklist • launch evaluation |
| Small business money | Unit contribution model • cash conversion calendar • invoice reconciliation • cost sensitivity • records quality • monthly financial review case |
| Taxes | Fictional document inventory • return reconciliation • withholding concepts • records classification • notice verification process • annual preparation checklist |
| NBPTS gifted (3 lessons) | Equity-focused assessment evidence case • differentiated instruction response lab • family collaboration and professional reflection |

The 42 career foundations still need full course design, suitable subject instruction and assessment, documented professional review, and regulatory boundaries before any can be marketed as extended or credential-aligned courses. The existing Spanish overlays remain intact; new management and primer content is primarily English. The old 189 heuristic question warnings must be reviewed and adjudicated. Existing question flags are not automatically confirmed errors. Existing languages remain unchanged.

## A+ evidence-based scorecard
| Category | Evidence or remaining gate |
|---|---|
| Accuracy / professional reliability | Content schema, rationales and answer-balance tests pass; qualified review plus 189 flags pending |
| Creativity / original work | New original fictional management cases and role-specific applied cases |
| Visual design / brand | Clearer hierarchy, responsive style and focus rules; real visual viewport assessment pending |
| UX / structure | Catalog filters, direct routes, classroom views and simulated progress work; actual browser/device/user testing pending |
| Completeness | 25/40 extended structural passes; 15 have 87 gaps; 42 short introductions remain partial relative to full-course standard |
| Accessibility | Semantic controls and visible focus; real keyboard, screen reader and zoom testing required; no assertion of WCAG certification |
| Functionality / performance | Deterministic build, VM and local HTTP smoke tests pass; real browser and Lighthouse measurements pending |
| Security / storage | Append-only preservation and scoped-cache mock tests pass; backend unchanged, no penetration test or live account verification |
| Commercial readiness | Clear independent education, improved career discovery, no credential promises; learner feedback and independent review pending |

No A+ or production-ready grade is awarded prematurely. The management curriculum passes the automated structural gate, not a qualified learning-outcome or content-accuracy evaluation.

## Required production acceptance
Use the existing project only. Test an isolated deployment with the current database bindings and authorized synthetic accounts; iPhone 17 Pro / iPad Safari / Chromebook Chrome, orientation, zoom, keyboard, screen-reader, dark mode, login, sync, current-course access and full practice. Test real offline installation/download, airplane mode and reconnect/refresh. Export a backup before migration. Validate browser performance and accessibility, fix deficiencies; preserve rollback and request explicit deployment authorization. No paid service, changes to credentials or destructive action are needed.

See RELEASE-AUDIT-v4.md for the previous release's detailed review.
