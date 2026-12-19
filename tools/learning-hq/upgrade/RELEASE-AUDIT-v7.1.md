# Voice and sound v7.1 • December 18, 2026

**Release candidate; no production deployment.** All 82 catalog entries, 1,533 core lesson presentations, 15,429 bank questions, language data and backend preserved. This is a narrow voice/sound release, not a new subject-matter verification or accreditation decision.

## Improvements
- A single persisted app-wide opt-in sound switch; default OFF for new and legacy state without an explicit sound setting. All app-generated narration goes through the policy guard.
- McLearn Standard uses a language-matched available device voice at normal pitch and default speed, preferring local voices when possible. Device default, exact named voice choice, refresh and test, safe missing-voice fallback, and per-language choice. The standard is not one fixed voice recording.
- Sound off cancels queues and voice quizzes and native audio, mutes inline video, and prevents embedded YouTube audio by removing the player. Scripted presentations remain playable silently. The OS, external links, and user-approved microphone permissions are not controlled by the switch.
- Current browser audio settings survive backup/cloud progress restore. No changes to API bindings, keys, or learning data.

## Verification performed
- Rebuilt HTML/script with a new hash and service worker cache revision. Build checks and Node syntax pass. VM runtime, service worker, and new voice-policy regression pass.
- All 82 core playlists and 1,533 lessons / 20,990 animated slides passed the presentation inventory check.
- 88 course files checked: zero structural errors; 113 prior heuristic human-review flags unchanged. All 97 course/language files preserved, course and language data byte-identical to v7.0. Public output check: zero internal items exposed.
- Live Chrome preview: 18 browser-exposed voice options plus Standard and Device default; selected Device default, toggled sound, reloaded, and observed correct persistence of both settings. Reset voice to Standard and opened a silent animated lesson with caption and running player controls; paused and returned to settings.
- Actual acoustic quality, Bluetooth routing, iOS Safari/Chromebook/Android speech behavior, language accent, real cloud account sync and independent accessibility certification are not verified here. Physical-device checklist included.

See reports/voice-v71.txt for output. No A+ grade awarded before those acceptance tests.
