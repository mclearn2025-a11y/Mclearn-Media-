# Learning Headquarters v7.12.0 release notes

Base: v7.11.0 (4e045a0). Published January 1, 2027 on the owner's instruction. The health courses stay labeled Preview until licensed reviewers sign the ledger.

## New
- School of Wellness and Neurodiversity (tenth school): Mental Health and Wellness (32 lessons, 72-question bank), Substance Use, Addiction and Recovery (35 lessons, 63-question bank; Unit 6 covers both at once), and Autism, moved here with progress kept.
- ChatGPT's 53-class academy (learn/wellness.html), unchanged in content, joined to the school.
- Wellness Center: nine private tools. Typed text stays in the browser; saving is off until the person turns it on.
- learn/access.js: one accessibility file for every McLearn page (18 pages carry it).
- Tour: new stop, new voice recordings, ten schools.
- Crisis, overdose and get-help lessons are never locked.

## Tests run in a desktop browser engine (Chromium)
- run59-wellness: 182 of 182. run60-access: 432 of 432 (18 pages, desktop 1280 and phone 360).
- Tour 36 of 36. Pass-to-advance 53 of 53 and 43 of 43. Build check 0 errors. Course standard 46 of 46.
- Older suites were compared with v7.11.0: no new failures. Several older suites need servers that are not available here, and failed the same way on both versions; they are NOT a pass.
- Offline upgrade check: 9 of 10, the same score as v7.11.0.
- At 200% text a few crowded pages step down to between 120% and 190% so they do not scroll sideways.

## Not done
- No licensed clinician, educator or autistic reviewer has signed anything. All reviewer fields in source-ledger.csv are blank.
- No test on a real iPhone, iPad or Chromebook, and none with real screen reader, switch or Deaf users.
- No sign-language videos. Songs and podcast episodes have no written transcripts yet.
- Academy class sources were listed by ChatGPT and were not reopened by Claude.

## Accessibility file in other apps
Copy learn/access.js into the app and add before </body>: <script src="access.js" defer></script>
Add data-bottom="90px" to the tag if the app has a bottom menu.

## Please check
- The co-occurring index entry in the Master Project Index against this package.
- Contact number: 601-808-9559 only.
