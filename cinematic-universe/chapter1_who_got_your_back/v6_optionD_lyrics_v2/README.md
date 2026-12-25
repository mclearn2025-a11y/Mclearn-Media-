# Chapter One: corrected test v2 (v5 1:20–2:30)
Made by Claude on 2026-12-25 for McLearn Media. Internal candidate. PUBLIC RELEASE: HOLD.

**Start here:**
1. `video/MP_WGYB_Ch1_D_plus_Lyrics_v2_SideBySide_1m20-2m30.mp4`: original v5 next to the corrected test, with the v5 timecode and the provisional sung line underneath.
2. `captions/CUE_TIMING_TABLE_for_listening_check.md` (or `.csv`): listen and mark any cue that's early or late.
3. `qa/QA_REPORT.md`: what passed, what was measured, what is still open.

**Videos (test candidates):**
- `video/MP_WGYB_Ch1_D_plus_Lyrics_TEST_v2_1m20-2m30.mp4`: 9:16, 1080×1920, 30 fps, v5 audio.
- `video/MP_WGYB_Ch1_D_plus_Lyrics_TEST_v2_16x9_1m20-2m30.mp4`: 16:9 Screening Room edition, 1920×1080, 30 fps.

**Source:**
- `source/ch1_scene_lyric_rebuild.py`: scene re-edit → old-lyric removal (rain refilled from the footage) → lyric layer from the cue file → 30 fps.
  `python ch1_scene_lyric_rebuild.py --cues captions/ch1_cues_1m20-2m30_PROVISIONAL.json --out OUT.mp4`
  Needs `MP_Who_Got_Your_Back_FINAL_Vertical_1080x1920_1.mp4` and the v5 9:16 master; set the paths at the top.
- `source/wgyb_16x9_screening_room.py`: 16:9 builder.
  `python wgyb_16x9_screening_room.py OUT_9x16.mp4 STING_16x9.mp4 OUT_16x9.mp4 --test 70 --offset 80 --remap "99.6=92.6,144.6=132.1"`
- `source/preview_frames.py`: preview single frames without rendering.
- `source/qa_rain_match.py` + `source/rain_stats.py`: rain measurement.

**Lyrics:** `captions/ch1_cues_1m20-2m30_PROVISIONAL.json` is the editable cue file. SRTs on the v5 clock and on the test-file clock are included. All timing is PROVISIONAL.

**Audio:** see `audio/AUDIO_SOURCE.md`.

**Checksums:** `manifest.json` (every file: size, SHA-256, status).
