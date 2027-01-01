# McLearn Media University: Mental Health, Wellness & Neurodiversity Academy
## Scope
An applied academy with mental health literacy, autism and neurodiversity support, and substance use/recovery. It complements the existing Health & Wellness academic starter, Understanding and Living with Autism course, and Behavioral and Mental Health Technician Foundations. It does not replace their IDs, course data, progress or assessments.
This is independent health education, not diagnosis, therapy, professional training, treatment instructions, accreditation, or certification. The classes are designed for teens/adults and caregivers/educators; adults should preview and guide younger learners. A qualified clinical educator and autistic/AAC-informed review panel should independently review before production release. Any uncertain claims are held, not silently certified.
## Architecture
- `learn/wellness.html`: reproducible self-contained page, educational content and source links; no external asset loading, no analytics, no account sync.
- `mental.json`, `autism.json`, `substance.json`: editable written class content with evidence links, visual models, application scenarios, 5-item tests and per-choice explanations.
- `ui/`: source template, CSS and JavaScript. Instructor plans, manual/optional animated visual walkthrough (no autoplay, no external audio), scenario decision lab, extended private fictional case discussion and objective mastery test, optional mixed 10-question review per pathway. Installed local voice if available. Open safety resources always outside assessments. 80% in general classes and 100% in safety-focused classes are education-only mastery thresholds, not diagnosis. Retake without penalty. Opt-in local-only learning records; no health entries recorded.
- Source integration in campus and structure: Home, navigation, Schools index, Health, Education, Humanities, Family and Homeschool, universal search route, and the academic starter. Old bundle retained; service worker updated only in isolated candidate.
## Reproduce
From repository root:
```sh
python3 tools/learning-hq/wellness/build_academy.py --output learn/wellness.html
python3 tools/learning-hq/wellness/build_academy.py --output learn/wellness.html --check
cd tools/learning-hq/source
python3 buildpage.py ../../../learn/index.html
cd ../../..
python3 tools/learning-hq/academy/build.py --check
python3 tools/learning-hq/tests/check_build.py
node tools/learning-hq/wellness/qa/wellness-independent-dom.cjs tools/learning-hq/wellness/ui/app.js learn/wellness.html
```
When re-running the existing HQ builder, archive the prior hashed bundle; it normally removes previous generated bundles.
## Approval and safeguards
Keep production unchanged pending full-browser accessibility/offline/playback check, clinical and educator review, and owner approval. Course tests verify learning of the material; no guarantees or credential claims. Crisis information must not be gated or gamified. Never add a symptom journal or clinical screening score, automatic external requests, account data transfer or referrals on the user's behalf. Review primary links at each release and update outdated claims. Clinical information can change; exact-source evidence and reviewer decisions should be recorded and deficiencies corrected before approval.
McLearn Media LLC | Mclearn2025@gmail.com | 601-808-9559

## Co-occurring disorders companion course — added January 1, 2027 UTC
Registry `cod_dual_diagnosis`, Preview, 5 full instructional classes (cod-01 through cod-05), direct bookmark `learn/wellness.html#cod_dual_diagnosis`. The five classes integrate mental-illness and substance-use literacy, recognition without diagnosis, coordinated care, everyday coping and supportive conversations/referrals. Includes a two-way interaction explorer, observation/inference sorter, care-setting comparison, printable fixed-fictional coping plan (never stored), branching conversation, 25 explained questions and a fourth 10-question review that rotates across all 25 items. Two additional high-stakes classes require 5/5. No personal symptom collection, detox instructions, diagnosis or credential.
All earlier 48 emitted class objects and all 240 prior key/rationale mappings are exactly preserved. Course registry evidence.reviews is empty until qualified named review; source checks are not professional sign-off. Direct route and simulated labs passed independent QA; real browser/device/print/voice acceptance remains pending.
