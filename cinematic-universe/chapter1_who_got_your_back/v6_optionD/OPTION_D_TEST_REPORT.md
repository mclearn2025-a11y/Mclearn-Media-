# Chapter One Option D controlled test: v5 1:20–2:30 (Claude, 2026-12-25)
Re-edit of the ORIGINAL animation picture (`MP_Who_Got_Your_Back_FINAL_Vertical_1080x1920_1.mp4`, read only).
The audio is the untouched v5 soundtrack for the same window. Nothing in v5 was changed.

## Timing sources
- **Where each line is sung:** the other Claude chat's speech-recognition alignment table (its turn 45, list `L`, v5 clock). This is **provisional**: the 79-cue SRT itself is not in this chat and nobody has listened yet.
- **Where each line is shown in the animation:** OCR of the animation at 4 fps, plus scene-cut detection (one hard cut at v5 109.8 s, the chorus).

## Timing map (v5 clock)
| Scene | Source (picture) | Destination | Speed |
|---|---|---|---|
| Verse 1 end | 80.00–85.88 | 80.00–85.10 | 1.153× |
| "So tell me" (trimmed from 14.5 s to the 1.2 s it is sung) | 85.88–87.08 | 85.10–86.30 | 1.000× |
| Pre-chorus ("When the lights go low" … "Who you calling now?") | 100.38–109.80 | 86.30–102.00 | **0.600×** (motion-interpolated) |
| Chorus scene (scene cut → verse 2) | 109.80–143.60 | 102.00–132.10 | 1.123× |
| Verse 2 start ("Everybody cheers…") | 143.60–161.50 | 132.10–150.00 | 1.000× |

Cut from the picture: 87.08–100.38, where "So tell me" lingered for 13.3 s.

## Files (test only, not masters)
| File | Bytes | SHA-256 |
|---|---|---|
| `OptionD_REEDIT_v5_1m20-2m30.mp4` (1080x1920, 24 fps, 70 s) | 79,043,323 | 7f9adf82a93ca03a177f0d3e170be089fc9767d341acdc4182842d8c8674e7f0 |
| `MP_WGYB_Ch1_OptionD_SideBySide_TEST_1m20-2m30.mp4` (original \| re-edit, v5 timecode, provisional sung line shown underneath) | 28,994,001 | b540723d8821558cceeb102f4b3973807a646090c870dfb0e347337e84e02908 |
| `optionD_test.py` | — | 3fbbb1bb4e29dce30d079f37837ff1b86c9547f6aa47571ceb3ad12b31df608b |

## QA results (tests actually run)
| Check | Result |
|---|---|
| Audio identical to v5 (re-encoded AAC from the same window; not stretched) | PASS |
| The chorus card "WHO GOT YOUR BACK?" now starts when the chorus is sung (102.0 s; was 109.8 s) | PASS |
| At 2:12, "Everybody cheers when you make that climb" now shows as it is sung (original: chorus card still up) | PASS |
| "So tell me" no longer lingers 13 s | PASS |
| Chorus speed 1.12×, verse-1 end 1.15×: no duplicate frames, motion looks natural in the frame review | PASS |
| Pre-chorus at 0.60×: only 4 of 377 frames are near-duplicates (interpolation works), but the motion runs at about one-third of normal (median frame change 1.17 vs 3.63). Rain and dance read as slow motion | **FAIL (not "modest")** |
| Line-level sync inside the pre-chorus: the animation never shows "When your whole world shake…" or "When your voice break…" (lines missing from the original lyric layer) | **FAIL, cannot be fixed by editing** |
| Line-level sync inside the chorus: the animation has 3 sublines ("when the night get cold", "when your heart feel broke", "when you out here alone") for 9 sung lines. At 1:53 it shows "heart feel broke" while "out here alone" is sung. Piecewise alignment would need 0.55×–2.7× speeds | **FAIL, cannot reach A by editing** |
| Verse 2 line pace: about one line behind by 2:20 ("Funny how love…" shown, "highlight match" sung) | PARTIAL: fixable with another anchor |
| Independent viewing (Michael / Gemini) | NOT RUN |

## Sections that cannot reach A quality without rebuilding the animation's lyric layer
1. **Pre-chorus (v5 1:26–1:42):** there isn't enough picture for the sung length (9.4 s for 15.7 s), and two sung lines were never drawn.
2. **Chorus sublines (v5 1:42–2:12):** only 3 of 9 sung lines exist in the picture.
3. **Very likely the same in the later pre-chorus, chorus and bridge sections**, since the OCR shows the same pattern. Not tested yet.

## Recommendation
- Option D works at **scene level**: chorus cards and verse starts can be put on the beat. Use it for the scene timing.
- For **line-level** lyrics, the lyric layer has to be rebuilt to match the official sheet and the verified timing. Rebuilding means drawing the lines the animation never had.
- That is a combined D + new-lyric-layer job. It must wait for the verified 79-cue SRT and a human listening pass.
