# Chapter One v6 — Option A visual test (Claude, 2026-12-25)
Decision being tested: cover the late lyric line baked into the animated music video and redraw it at the right time.

## Test run (actually run)
- Source: `MP_Who_Got_Your_Back_FINAL_Vertical_1080x1920_1.mp4` (read only), 157–172 s on its own clock
  (v5 2:43.6–2:58.6). 360 frames, all cleaned, audio copied.
- Test lyric timing: "And your prayers echo down empty halls…" at 2:39.675–2:43.375 on the music-video clock
  (= v5 2:46.3–2:50.0). This timing comes from the other Claude chat's speech-recognition report and is used
  **for this visual test only**. It is NOT an approved retime.
- Outputs (not masters):
  - `MP_WGYB_Ch1_OptionA_TEST_mv157-172s.mp4`: 14,975,438 B, SHA-256 77fec774…b177
  - `MP_WGYB_Ch1_OptionA_SideBySide_TEST.mp4`: 5,217,092 B, SHA-256 62cac32e…e32a (original | fixed)
- Script: `lyricfix_optionA.py`, SHA-256 b1bf8366…4eda

## Method (after six iterations)
1. Two passes. Pass 1 finds the old lyric line's box on every frame (bright, colour-neutral letter strokes in
   the verse band y 296–500). The box is held 0.5 s either side, so fade-ins and fade-outs are covered too.
2. The box is rebuilt column by column from clean rows above and below it, so the spotlight cone runs straight through.
   - Narrow objects under the box (raised hands, hearts) are replaced by a wide sideways median.
   - The edges are feathered.
3. Persistent falling rain streaks are added inside the patch so it doesn't read as a rain-free band.
4. The protected zones are the cheers badge, the avatar and emoji row, and frames where the big chorus title fills
   the band. The corrected line is drawn in Lora Italic, centred, with a soft shadow and 0.25 s fades.

## Result (Claude's frame review, not independent)
- The old text is fully removed, including its dark shadow, with no ghosting.
- The spotlight cone is continuous, there are no box edges at phone size, and the new line reads in matching style.
- Remaining flaws, visible at full resolution:
  - a faint lighter rectangle above raised hands
  - the synthetic rain is a little denser than the real rain
  - hearts that float through the box during a lyric are erased
- Grade for the test: **B+**. Not yet seamless enough for A; needs Michael's or Gemini's viewing.

## Not covered yet / NOT RUN
- **Chorus scenes:** the gold subline under "WHO GOT YOUR BACK?" (y ≈ 880–920) and the lower lyric/ad-lib boxes (y ≈ 1490) are a different layout. This script leaves them untouched, so a second band rule is needed.
- **Full-length run:** needs the approved retimed SRT from the other Claude chat, shifted to the music-video clock (−6.625 s from v5 time).
- Then rebuild v6 with `wgyb_screening_story_v4.py --main <FINAL_Vertical_LYRICFIX.mp4> --srt <approved song-clock SRT>`, the ending append, and the 16:9 room.
