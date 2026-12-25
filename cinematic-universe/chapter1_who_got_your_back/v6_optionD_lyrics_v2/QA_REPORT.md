# Chapter One: corrected test v2, v5 1:20–2:30 (Claude, 2026-12-25)
Status: **corrected internal candidate.** Not a master. PUBLIC RELEASE: HOLD. Full-song render: NOT STARTED, waiting for listening sign-off.

## Order 009 corrections
| # | Item | Result |
|---|---|---|
| 1 | Old-letter fragment near the cheers badge (~2:26) | **PASS.** Removed at 2:24–2:29 (checked at full size). The badge and its "cheers" label are now fully protected; old letters under the badge are removed; badge red and label white no longer bleed into the fill. Residue: a few 2–3 px specks where old letter tops touch the badge outline itself (around 2:21 and 2:28), not visible at phone size |
| 2 | Rain density and movement match | **PASS (measured).** The cleaned areas are now filled with the footage's own rain, copied sideways from text-free parts of the same frame and rows, so it falls at the footage's speed and angle. Over 25 sampled verse frames: cleaned pixels 3.3 streaks/100k px, brightness lift 25.7; untouched sky 3.4 streaks/100k px, lift 29.3. Streaks in cleaned areas are shorter (13.7 vs 19.8 px) because some are cut at the area edge. v1 for comparison: 10.2 vs 3.7, about 3× too dense (the v1 report wrongly called it sparser) |
| 3 | Scene alignment and all 11 new lines kept | **PASS.** Same scene map as v1 (below). On screen: "When your whole world shake…", "When your voice break…" and all 9 sung chorus lines |
| 4 | No slow motion | **PASS.** Speeds 1.000–1.153× only. Repeated frames match the normal 24→30 fps conversion |
| 5 | Cues editable and separate | **PASS.** Lyrics are drawn from `captions/ch1_cues_1m20-2m30_PROVISIONAL.json` at render time; the animation clean-up never reads the cues. Change a word or time there and re-run |
| 6 | Exact cue timing table | **PASS.** `captions/CUE_TIMING_TABLE_for_listening_check.csv` / `.md`: 24 cues with v5 time, frame number, time inside the test file, and blank columns for the listener |
| 7 | 16:9 version from the corrected project | **PASS.** `video/MP_WGYB_Ch1_D_plus_Lyrics_TEST_v2_16x9_1m20-2m30.mp4`, built by the same Screening Room builder as the approved v5 16:9 master, from the corrected 9:16. Section cards follow the re-edit ("III The Question" from 1:32.6, "IV The Spotlight" from 2:12.1). Note: this is the established 16:9 composition (picture on the room's screen). A true widescreen redraw of the animation would need new art from the visuals lead |
| 8 | Soundtrack and v5 masters preserved | **PASS.** Both v5 masters re-hashed, unchanged. Test audio = v5 audio (correlation 1.00000, 0.000 s) |
| 9 | Corrected candidates + full SHA-256 manifest | **PASS.** `manifest.json` lists every file with size and SHA-256 |
| — | Lyric timing to the vocal, ±2 frames | **NOT VERIFIED.** No way to listen in this workspace. The times come from speech recognition; this needs the listening check |

## More fixes found during QA (not in the order, but needed)
- **Chorus title smeared while it faded in (v5 ~1:41.4–1:42):** the title check missed the dim title. It now detects the giant letters while faint (tested 31 frames through the fade, plus 11 verse frames with no false hits). Probably present in v1 too.
- **Old "Everybody cheers" line visible 0.2 s early at 2:11.9:** verse clean-up was off for the whole chorus; it is now off only while the title is on screen.
- **Old "So tell me…" fading in at scene changes (e.g. 1:25):** faint letters during cross-fades are now removed (weak strokes that line up into a row of text).
- **Colour-split glitch frames (~1:22):** the red, green and blue copies of the old letters are now removed.
- **"Who you calling now?" over the fading title:** the verse line fades out 0.2 s after the title starts to appear.
- **Dark text plates of old lines** next to the new text in verse 2 are removed.

## Known, not fixed
- **Dark "ghost" blocks behind "So tell me" (v5 1:25–1:37, upper-left of the text area):** these are baked into the source animation in every frame of that stretch and are also in the approved v5 master (left side of the comparison). They were not added by this rebuild. I tried sky levelling and it made the picture worse (halo around the lamp), so I reverted it. A clean fix needs that night-sky background redrawn (visuals lead / background layer).
- Badge-edge specks (see item 1).
- All lyric timing is provisional.

## Tests actually run
- Render: 2,099 frames, 30 fps, 1080×1920 and 1920×1080; both files decode with zero errors.
- OCR at 2 fps: the expected lyric reads on screen in 97 of 104 frames. Misses: 101.5 (cue 7 deliberately faded under the title), 114.5, 137.5–138.5 and 148.0–148.5 (text over the bright spotlight, checked by eye).
- Rain measurement: `qa/qa_rain_v1_v2.txt` (tool `source/qa_rain_match.py`).
- Frame review: contact sheet of 15 moments plus full-size crops of the badge, transitions, glitch and chorus fade.

## Scene map (v5 clock), unchanged from v1
| Scene | Source | Placed at | Speed |
|---|---|---|---|
| Verse 1 end | 80.00–85.88 | 80.00–85.10 | 1.153× |
| "So tell me" scene, continued | 85.88–93.38 | 85.10–92.60 | 1.000× |
| Pre-chorus "III · The Question" | 100.38–109.80 | 92.60–102.00 | 1.002× |
| Chorus | 109.80–143.60 | 102.00–132.10 | 1.123× |
| Verse 2 | 143.60–161.50 | 132.10–150.00 | 1.000× |

## Grade
- **A− candidate** for picture.
- Before A: listening sign-off on the cue table, plus a redrawn night-sky background for the "So tell me" ghost blocks (or acceptance that they match v5).
