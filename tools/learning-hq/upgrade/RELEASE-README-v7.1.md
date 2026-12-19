# Mclearn Media Learning Headquarters — Excellence voice and sound release v7.1
**Built December 18, 2026 • release candidate • production unchanged**

This is the integrated Learning Headquarters runtime and reproducible web-app source, based on the current GitHub main tree observed for `mclearn2025-a11y/Mclearn-Media-` (tree 537ae5ce826e385f725004c83ccedbeb85a721d7). It does not replace the rest of the Mclearn Media website.

## Start here
- **Preview:** Extract the ZIP, open a terminal in its root, run `python3 -m http.server 8765 --bind 127.0.0.1`, then visit http://127.0.0.1:8765/learn/index.html#home. For offline use, open the site once and reload after service-worker registration. Open individual courses or use Settings → Use courses offline. This local server does not implement the Cloudflare account API; local learning works without it.
- **Landing page:** http://127.0.0.1:8765/learn/welcome.html.
- **Source:** `tools/learning-hq/source/` contains the web-app modules, stylesheet layers, app shell, prototype catalog, reading data and build system. `learn/courses/` and `learn/languages/` contain actual JSON learning materials, not placeholders.
- **Backend:** `functions/api/[[path]].js` is the original unchanged API source for reference. The existing site's Cloudflare D1 and optional AI bindings, accounts, permissions and production configuration must be preserved. No setup code, real secret or production binding ID is included. The optional configuration example is under tools.
- **Content:** 82 catalog entries, 1,533 lessons, 15,429 practice-bank questions. The 40 extended courses contain 1,281 lessons and 15,177 bank items; every extended course passes the automated structural gate. The 42 career foundations contain six focused lessons and six formative checks each (252 lessons and 252 questions total). All V5 existing units and question positions are preserved. The 87 new extended case labs contain original scenarios, applied tasks and 261 original checks, combined with clearly labeled selected prerequisite reading; they are reinforcement, not 600 new words of original instruction each. The 84 new foundation applications are short, original fictional exercises. The six existing Spanish overlays remain intact and are labeled as partial where English-language lessons were appended. All courses remain Preview; 113 heuristic review flags remain after documented rationale improvements. No independent subject review, clinical authorization, accreditation or A+ grade is claimed.
- **Source scope:** All files needed to serve the Learning HQ and rebuild the shipped app/landing page are here. The repository contains additional historical Python course-authoring generators and unrelated applications; these are retained in your original repository, not duplicated in this handoff. The published JSON files are included in full.

## New in v7.1 — Voice and sound

A new or upgraded device starts with sound OFF until the learner explicitly enables it. The header speaker control, Settings, and lesson presentations share one saved setting. Muting stops queued speech, voice quizzes, and playing native audio, mutes native video, and unloads embedded YouTube players. Silent animated presentations retain captions and slide timing. Voice preference, speed and sound are kept for this browser when cloud progress or a backup is restored. McLearn Standard is a language-matched browser/device voice profile (normal pitch, normal default rate), not a bundled identical voice on every device. All browser-exposed voices appear under Settings; Device default and a per-language practice voice are also available. Voice availability and audio output depend on the OS and browser, and some voices require internet. Microphone permissions remain separate; the app cannot mute external sites opened in another tab or change device system volume. Course content is byte-identical to v7.0. See the regression test and release audit.

## New in v7
The fully searchable Video classroom has 82 playlists and 1,533 lesson-specific generated animated presentations with narration, chapters, captions, transcript, playback speed and mute. These are not prerecorded videos. The release includes 74 documented rationale improvements, selected current official-source checks, tutor loading and hint-only guards, and cleaner course scope/progress/free-launch labels. The source check and media tests are included; no independent subject review is implied. All courses remain Preview.

## Safest way to integrate into the current existing Git repository
1. Download a fresh copy/checkout of the existing website repository, then make a separate backup. Do not create a new Cloudflare project or upload the ZIP root as a fresh replacement.
2. From this extracted package, run:
   ```bash
   python3 tools/learning-hq/upgrade/install_into_existing.py /path/to/existing/repository
   ```
   This is a dry run. It detects newer/different source or course content, missing baseline files and new course collisions. It leaves other apps, root site files, server data, credentials and production unchanged.
3. If the dry run reports no conflict and you approve the local merge:
   ```bash
   python3 tools/learning-hq/upgrade/install_into_existing.py /path/to/existing/repository --apply
   ```
   It creates and checks a pre-merge ZIP outside the target repository before writing, verifies per-file integrity, and leaves the earlier hashed app script in place. No files are deleted; it does not commit, push or deploy. Review git diff. The merger accepts the exact pinned baseline or recognized exact v4.0, v5.0, v6.0 and v7.0 file hashes; if the repository has other changes, stop and reconcile them.
4. Run the tests below in the merged checkout, then test the preview in Chrome/Chromebook, Safari on iPhone/iPad and with keyboard/screen reader. Verify existing sign-in, optional cloud sync and account-specific functionality on a non-production preview with authorized test accounts. Export a progress backup before any deployment.
5. Only after preview acceptance and explicit deployment authorization, commit and deploy to the **existing** Cloudflare Pages project using its existing workflow/config. Do not replace the current root website, DB bindings, secret values, API, or production settings. Do not upload `tools/`, docs, config or backend source as static assets. There is no paid service or new service requirement.

## Build (offline tools only)
From the package or merged repository:
```bash
cd tools/learning-hq/source
python3 -I buildpage.py ../../../learn/index.html
cd ../../..
```
The script compiles app modules, generates course counts/status, names the JS file by its content hash, updates the worker precache reference, and rebuilds the landing page. In an existing repo the original builder removes obsolete app-hash copies; this is a local build action. Keep an old deployment/backup for rollback.
For this release, new authored material is in `capstone-cases.txt` and `career-labs.txt` under tools/learning-hq/upgrade. The generators `build_capstones.py` and `build_career_labs.py` append those materials exactly once to a clean v5.0 baseline. Do not rerun them on v6.0 or v7.0 data. Older historical generators are retained; they are not v7 update commands. Keep course and question positions stable and rebuild after edits.

## Release checks from repository root
```bash
python3 -I tools/learning-hq/tests/check_build.py
python3 -I tools/learning-hq/tests/check_content.py
python3 -I tools/learning-hq/tests/check_standard.py
python3 -I tools/learning-hq/tests/check_balance.py
python3 -I tools/learning-hq/tests/check_public.py --stage
python3 -I tools/learning-hq/tests/check_append_only.py
python3 -I tools/learning-hq/tests/check_http.py
node tools/learning-hq/tests/accuracy-media.test.cjs
node tools/learning-hq/tests/voice-controls.test.cjs
node tools/learning-hq/tests/excellence-runtime.test.cjs
node tools/learning-hq/tests/excellence-sw.test.cjs
node --check learn/sw.js
```
Run `node --check learn/app-*.js` in the single-bundle extracted package. In a repository with previous bundles, check the app file referenced by index.html. The first VM test invokes compiled view functions with a DOM stub; the second tests service-worker logic against mocked caches. They are not real-browser tests. Existing Playwright tests are retained where available; real browser testing is a release gate, not represented as complete.

See `tools/learning-hq/upgrade/RELEASE-AUDIT.md` for the four accuracy checks, known gaps and acceptance checklist.
