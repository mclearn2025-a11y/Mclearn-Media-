# McLearn Arena V9 — Southern Urban Game House · Claude Engineering Order 001/002 QA report
Status: development branch only. Production release on HOLD pending owner approval.

## Provenance
- Input: McLearn_Arena_Southern_Urban_V9_Review.zip (ChatGPT). All 18 entries in manifest_sha256.json verified, 0 mismatches.
- V9 base: branch arena-v8-grand-collection, arena/index.html blob a60be68e31c9a59149aa58b158cd2ddc50ad4582 (matches ZIP README).
- Exact Claude artifact (https://claude.ai/artifact/VAtvpAVnJtxXFjCMBMCRg3, version 1796139426-a999) = Arena v7.2 "Table Talk",
  GitHub commit 1f26381, 1,364,528 bytes, SHA-256 58217e34cdc10a30287f8e076bf6a4ac55b96e6d09cdd43be4f12c116bb67b96.
  Evidence: identical line count as the artifact reader counts it (15,154), identical opening lines, identical spot-checked line 9001.
  The artifact itself was published from this same build file.
- Lineage: v7.2 (artifact) -> main (+ Learning HQ study breaks, fc82673) -> V8 Grand Collection -> V9. Nothing in the artifact is missing from V9.
- Preserved: 37 static views and all 95 saved-data keys of the artifact build are present in V9; catalog lists 47 entries.

## Changes made by Claude on top of the V9 ZIP
1. arena/arena-v8.js — keyboard focus management. After the setup panel, a round, a result or the final screen redraws,
   focus moves to the chosen mode, the first control of the round, "Next round", or the first final action.
   Only when the player is using the keyboard (Tab/Enter/Space/arrows in the last 2 s); touch and mouse play unchanged.
   Before: every redraw dropped focus to the top of the page.
2. arena/sw.js — large artwork (arena-v8-art.webp, arena-v8-art2.webp, ~790 KB) no longer precached at install; cached on first use.
   Cache renamed mcl-arena-v9-southern-review-2. Activation deletes only older mcl-arena-* caches.
3. arena/index.html — stale shop link "Play all 34 games" -> "Play every game in the McLearn Arena".
4. .github/workflows/preview-arena.yml (new) — develop/arena-* branches: syntax, logic and real-Chrome smoke tests, then a Cloudflare Pages PREVIEW deploy (branch alias). Never production.
5. .github/workflows/deploy-cloudflare.yml — production pre-flight no longer requires the text "34 games"; it checks the hub and the V8/V9 files instead. No other production logic changed.
6. .assetsignore — tests/ is never published.
7. arena/index.html — Table Talk greeting (v7.2 code) no longer stacks when a player hops between tables quickly: it fires only if the player is still at that table and nobody spoke in the last 9 s. Verified: 1 bubble after rapid hopping (was 3).
8. arena/arena-southern.css — full "McLEARN ARENA" wordmark on phones (two short lines; was cut to "McLEAR"); the player chip shows only the level number under 380 px. Verified at 320/360/390/430 px: not clipped, no overlap, no sideways scroll.

## Tests actually run (Claude session, headless Google Chrome, local server)
| Test | Result |
|---|---|
| SHA-256 of 18 ZIP files | pass, 0 mismatches |
| node --check arena-v8.js, arena-v8-ui.js, sw.js | pass |
| tests/arena/logic.cjs (270 generated challenges, 3 difficulties x 3 games) | pass |
| tests/arena/smoke.cjs (catalog 47, Fish Fry 3 rounds = 100, Block Party 3 rounds, Porchlight shortest route 3 rounds, Court jury and modes, 6 legacy views, no page errors) | pass, real Chrome |
| All 47 catalog views open at 390x844, 768x1024, 1280x800 | pass, 0 page errors |
| Sideways scroll at 390 px | Spades (469 px) and Pluck (421 px) overflow while cards are dealt. Same in the v7.2 artifact: pre-existing, not caused by V9 |
| Keyboard-only: choose mode, reach Start (5 Tabs), focus lands in round, Fish Fry round completed by keyboard (100/100), focus on Next, focus in round 2 | pass for all three Originals (round entry and focus); full keyboard solution scripted for Fish Fry only |
| Service worker: registers, offline reload works, a non-Arena cache (simulated Learning HQ) survives | pass |
| Tap targets in the three Originals | game-bar buttons Lobby 39x31 and Rules/Games 38x44 px are under 44 px (shared, pre-existing) |

## Order 003 (Showtime layer) — see SCORECARD.md and tests/arena/showtime.py, originals.cjs

## Not tested / pending (honest limits)
- Header version tag still reads v7.0.
- Real phones (iOS Safari, VoiceOver, Android TalkBack), PWA install prompt, app update and rollback on a real device.
- Full playthrough of every legacy game to its end (only open/no-error regression for all 47 here; earlier sessions' per-game suites are not in this repo).
- Contrast measurement (WCAG AA) of the new Southern palette; screen-reader announcement of round results.
- Real multi-device play: not implemented in V9; do not advertise it.
- Fonts and Tone.js load from external CDNs; offline first load without them was not measured.

## Defects found and recommended corrections
1. LIVE production defect (not fixed in production, per HOLD): main's current arena/sw.js deletes every cache on the site except its own (`k !== C`), which can wipe offline data of Learning HQ, Speakeasy and other apps on the same domain. V9's sw.js fixes this. Recommend an approved hotfix to main ahead of the full V9 release.
2. Card games overflow sideways at 390 px during the deal (Spades, Pluck) — pre-existing; fix by clamping the hand fan width.
3. Game-bar buttons under 44 px on phones — raise to 44 px minimum.
4. "Exit to setup" uses a browser confirm() dialog — replace with an in-page confirm for consistency and screen readers.
5. Lobby artwork (arena-v8-art*.webp) shows realistic people; its source and licence are not documented in the ZIP. Confirm provenance (generated vs stock, rights) before public release.
6. Contact footer in the ZIP's order documents lists 601-732-5049; the owner's correct business number is 601-808-9559.
