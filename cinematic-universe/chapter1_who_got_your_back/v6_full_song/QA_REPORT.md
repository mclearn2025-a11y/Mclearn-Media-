# Chapter One v6: full-song lyric reconstruction (Order 019), Claude, 2026-12-27
Internal candidates. PUBLIC RELEASE: HOLD. v5 masters untouched.

## The two candidates (sent as separate files)
| File | Size | SHA-256 | Format |
|---|---|---|---|
| MP_WGYB_Ch1_v6_FULL_9x16_CANDIDATE.mp4 | 248586160 bytes | 0da4116cb6e196813b9876dacf13622eda83514d234e0b84a30f688116d54390 | 1080×1920, 30 fps, 9,690 frames, 5:23.0, AAC 320k |
| MP_WGYB_Ch1_v6_FULL_16x9_CANDIDATE.mp4 | 163649242 bytes | 0d9e50292be8ef4b308af3f27a459e3264ab592b3bb26b1a33f9f6388ff68b70 | 1920×1080, 30 fps, 9,690 frames, 5:23.0, Screening Room edition |

Same length, structure and ending as v5: opening card, song, then the 14-second Chapter 1→2 ending.

## Method (same as the approved 1:20–2:30 test, extended)
1. **Measured** where every lyric scene sits in the source animation: text recognition every 0.5 s (`source/anim_runs.json`) plus a title scan.
   - 0:00–1:23 was already on time.
   - After that the animation runs late: about 11 s in verse 2, about 33 s in pre-chorus 2, about 36 s in chorus 2.
2. **Cut list** (`source/ch1_full_cutlist.json`): each lyric's scene is placed where the line is sung.
   - Speeds are 1.00–1.15× only. Long scenes are trimmed, never slowed.
   - Chorus 2 and the hooks reuse chorus-title footage where the original ran short.
   - The 1:20–2:30 test map is kept unchanged.
3. **Old burned-in lyrics removed; new editable lyric layer drawn** from `captions/ch1_cues_FULL_SONG_PROVISIONAL.json` (80 lines from the timestamped lyric sheet), in the same typography.
4. Assembled on exact frame counts with v5's own soundtrack. Endings and 16:9 made by the same scripts as v5. Section cards moved to the new scene positions.

## Tests actually run
| Check | Result |
|---|---|
| Frames, rate, size, length match v5 (9,690 frames, 30 fps, 5:23.0); zero decode errors in both | PASS |
| Soundtrack = v5: correlation 0.9999 in every section of the song. The ending is the same sound offset by 0.0027 s (one extra encode, inaudible) | PASS |
| Speeds 1.00–1.15× (no slow motion) | PASS |
| On-screen lyric check at 2 fps, 0:06.7–5:00: expected line read in 249 of 280 frames (89%). Every miss was checked by eye: the right line is on screen; the text tool fails over the bright spotlight, the brick wall and the title glow | PASS |
| Title misfires and lyric dropouts in the frame logs: parts 1–4, 0 isolated misfires, 0 one-frame dropouts (after fixes below) | PASS |
| Playback in the Screening Room (Chrome, desktop 1440×900 and phone 390×844): plays, seeks, right edition per screen, no errors | PASS |
| Contact sheet of 28 moments across the song | PASS (Claude's review) |
| Lyric timing to the vocal within ±2 frames | **NOT VERIFIED.** The times come from software measurement; nobody has listened. Use `captions/CH1_FULL_CUE_TIMING_TABLE_for_listening_check.csv` with the side-by-side |

## Defects found and fixed during this build
1. Lyric blinking in the intro (rain and lamp briefly read as the title): the title check is now debounced, 3 of 5 frames.
2. Brick-wall scene (2:48–2:52): the brick texture was read as old text and blurred, and the old line showed through. That stretch is now marked "strokes only, no title" in the cut list. Bricks are intact and the new line shows on all 96 frames.
3. "War within" and "name ain't safe" (2:52–2:59) were placed under the early chorus-2 title, which would have hidden them. They now use title-free footage from the prayers scene.
4. The first assembly used v4's soundtrack, which is 10 ms off v5. It was caught by the soundtrack check and rebuilt with v5's own audio.

## Known, not fixed
- Verse-2 imagery runs about 2.5 s ahead of its lines from 2:30 to 2:43. The lyric layer is on time; the scenes have no line-specific text, and fixing them would need slow motion.
- 4:24–4:28: the tail of the "If you vanished" scene shows during two "Who got your back?" hooks. This is v5's own timing; the lyric shows as a normal line.
- The second "Remember who stayed…" (lyric sheet 5:00.8) falls where v5's soundtrack fades out. v5's own ending is kept from 5:00. **Listen there.**
- Dark ghost blocks behind "So tell me" (1:25–1:37) are baked into the source and also in v5.
- Small soft patches where old letters crossed bricks (2:48–2:52), mostly under the new line.

## Grade
**A− candidate.** It becomes A after a listening pass on the cue table.
