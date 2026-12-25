# Chapter One — Option D + rebuilt lyric layer — controlled test (v5 1:20–2:30)
Made by Claude on 2026-12-25 for McLearn Media. It is an internal candidate, not an approved master. Release is on HOLD.

- `video/MP_WGYB_Ch1_D_plus_Lyrics_TEST_1m20-2m30.mp4`: the candidate (1080x1920, 30 fps, v5 audio).
- `video/MP_WGYB_Ch1_D_plus_Lyrics_SideBySide_1m20-2m30.mp4`: original v5 next to the candidate, with the v5 timecode and the provisional sung line shown underneath.
- `source/ch1_scene_lyric_rebuild.py`: the whole pipeline (scene re-edit → old-lyric removal → new lyric layer → 30 fps).
  Run: `python ch1_scene_lyric_rebuild.py --cues captions/ch1_cues_1m20-2m30_PROVISIONAL.json --out OUT.mp4`
  It needs the original animation `MP_Who_Got_Your_Back_FINAL_Vertical_1080x1920_1.mp4` and the v5 9:16 master; edit the paths at the top of the script.
- `source/optionD_test.py`: the earlier scene-only test (commit 1899f03d), kept for comparison.
- `captions/`: the editable lyric cue file (JSON, v5 clock) and the same cues as an SRT. Both are **provisional**.
- `qa/`: the QA report, the OCR log, and a frame log (per frame: chorus-title flag, pixels cleaned, text shown).
- `images/`: a contact sheet of 14 moments.
- `manifest.json`: sizes and SHA-256 of every file.

Change a lyric time or word by editing the cue JSON and re-running; nothing else needs to change.
