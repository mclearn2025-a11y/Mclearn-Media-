# Lee's Learning HQ v7.0 acceptance checklist

Test locally first: extract the ZIP and run `python3 -m http.server 8765` from its root. Open http://localhost:8765/learn/index.html#home on the same device. For phone/tablet testing use an authorized HTTPS preview or local network preview (service workers require a secure context, except localhost). Do not upload the ZIP over the existing production site. For integration use the installer in dry-run mode first.

Record device, browser, date, steps to reproduce, screenshot (no private data), expected and actual result for any failure.

- [ ] Home opens, menus and dashboard work; catalog count = 82.
- [ ] Filter 40 extended courses and 42 foundations separately; search finds nursing, IT, trades and education.
- [ ] Career finder results link to the correct courses.
- [ ] Open a newly expanded extended course (AI, Entrepreneurship, NBPTS Gifted); navigate directly into the new applied mastery unit. Confirm teaching, reading, checks, notes, completion and next lesson.
- [ ] Open RN and cybersecurity; each has six lessons and six formative checks. Confirm labels say career foundation, not licensure training.
- [ ] Start a practice set: correct answers are not marked before submission; select, submit, review explanation, advance and see result.
- [ ] Test timed exams and scoring with official-length labels distinguished from practice.
- [ ] Confirm existing completed lesson markers, notes, bookmarks and practice history persist on upgrade; percentage may decrease when new lessons are appended.
- [ ] Export learning backup and restore only to a controlled test account/device; verify the data.
- [ ] Switch to Spanish; translated prefix stays translated, new English lessons declared clearly, answers remain matched.
- [ ] Try online after first launch, then offline using downloaded courses, refresh and reopen; restore connection and verify cache upgrade without losing progress.
- [ ] Test phone portrait/landscape, iPad and Chromebook, keyboard navigation, visibly focused elements, zoom, text contrast, reduced motion, accessibility names and screen-reader reading order.
- [ ] With the existing authorized Cloudflare preview configuration: test login, logout, profile, sync, groups and account recovery using test accounts. Local Python server cannot provide account API.
- [ ] Review the 189 flagged legacy items; verify current official exam and professional sources and consult qualified reviewers.
- [ ] Compare performance with the existing site and record browser errors. Do not call the release A+ until substantive issues are resolved.
- [ ] Approve production only after the above checks, appropriate content review, and verified rollback backup.

No payment, new hosting project, secrets change, destructive action or production deployment required.

## New media and accuracy release checks
- [ ] From Home, open Video classroom, search, and open a playlist.
- [ ] Check animated slides, voice, caption toggle, chapter jump, speed, mute, transcript, fullscreen and reflection pause on each physical device.
- [ ] Confirm videos do not reveal graded answer keys, and practice gives real-time correction after submission.
- [ ] Ask the tutor about a newly selected course before opening it, then about an unanswered practice question. Check that it offers hints, not answers.
- [ ] Review the 113 remaining heuristic-review flags and obtain independent subject reviews before a Verified or A+ claim.

## Voice and sound v7.1 — physical-device acceptance
- [ ] On a fresh browser: header says Sound off. Open tutor, reading room, lesson and voice quiz without any app audio.
- [ ] In Settings → This device, select McLearn Standard, Device default, and each desired browser-exposed installed voice. Test aloud only after turning sound on.
- [ ] Start a lesson presentation, read-aloud, tutor response or voice quiz; turn sound off during speech. Confirm quiet immediately and captions/text remain usable.
- [ ] Reload after changing sound, voice and speed; compare saved choices. Restore a progress backup and confirm current-device audio preferences stay unchanged.
- [ ] Use a World Languages course, select a matching practice voice, and check pronunciation on the actual device.
- [ ] Test with Wi-Fi disabled and a locally installed voice, then with Bluetooth headphones and device volume controls, on iPhone, iPad and Chromebook. Some offered voices need internet.
- [ ] With a permitted test account, sync progress from a second device with audio enabled; check that this device stays muted.
- [ ] No unintended sound when launching or navigating. External media opened in other tabs is outside the app control.
