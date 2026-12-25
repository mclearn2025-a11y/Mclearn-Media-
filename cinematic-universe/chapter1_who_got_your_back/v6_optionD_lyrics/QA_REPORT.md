# Chapter One: Option D + rebuilt lyric layer, controlled test v5 1:20–2:30 (Claude, 2026-12-25)
Status: **internal candidate, not a master.** The lyric timing is PROVISIONAL (speech recognition, not yet listened to).

## Scene inventory and timing map (v5 clock)
| Scene | Source picture | Placed at | Speed | Rebuilt |
|---|---|---|---|---|
| Verse 1 end | 80.00–85.88 | 80.00–85.10 | 1.153× | lyric layer only |
| "So tell me" scene, continued (crown, lamp) | 85.88–93.38 | 85.10–92.60 | 1.000× | lyric layer: old "So tell me" removed; "When the lights go low…" and "When your whole world shake…" drawn in |
| Pre-chorus scene ("III · The Question") | 100.38–109.80 | 92.60–102.00 | 1.002× | lyric layer: "When your voice break…" and "Who you calling now?" |
| Chorus scene | 109.80–143.60 | 102.00–132.10 | 1.123× | gold sublines: all 9 sung chorus lines; the "WHO GOT YOUR BACK?" title is kept |
| Verse 2 | 143.60–161.50 | 132.10–150.00 | 1.000× | lyric layer |

- The 0.60× slow motion from commit 1899f03d is gone. The "So tell me" scene now continues for 7.5 s of real footage instead.
- Kept original, untouched: everything except lyric pixels. That includes the chorus title, rain, hearts, cheers badge, avatars, emoji, rings, spotlight, street lamp, characters and hands.

## Tests actually run
| Check | Result |
|---|---|
| Output 1080x1920, 30 fps, 2,099 frames (69.97 s); audio 70.0 s, v5 soundtrack unchanged | PASS |
| Speeds 1.00–1.15× only (no slow motion). Repeated frames match the 24→30 fps pulldown, with no extra freezes | PASS |
| OCR (2 fps): the expected lyric is read on screen in 94 of 104 frames. The 10 misses are frames where the text sits over the bright spotlight; checked by eye, the text is there and correct | PASS |
| Old lyrics removed: frame review of 14 moments plus full-resolution crops. No old lines, no gold-subline ghosts; the dark plates behind old lines are removed too | PASS (Claude's review) |
| Chorus title untouched (verse clean-up is switched off for the whole chorus) | PASS |
| Cheers badge label preserved | PASS |
| Lyric timing to the vocal (±2 frames) | **NOT VERIFIED.** The times come from the other Claude chat's speech recognition; nobody has listened yet |
| Native 16:9 composition | NOT RUN (this test is 9:16; the 16:9 screening-room build wraps the 9:16) |
| Independent review (Michael / Gemini) | NOT RUN |

## Known defects
1. Verse 2 around v5 2:26: a small leftover fragment of an old letter sits just under the cheers badge for about 1 s. The badge-protection rule keeps it.
2. Synthetic rain inside cleaned letter areas is slightly sparser than the real rain. Visible only at full size.
3. Chorus sublines that wrap to two lines come close to the top of the white rings. They don't cover MP's face or hands.
4. All lyric times are provisional. Line ends are set to the next line's start, so held words aren't modelled.

## Grade
**A− candidate for picture.**
- The scenes land on the vocal at natural speed.
- Every sung line in the window is shown, with no ghosts or patches visible at phone size.
- It is held below A until the timing is verified by ear and the badge fragment is fixed.
