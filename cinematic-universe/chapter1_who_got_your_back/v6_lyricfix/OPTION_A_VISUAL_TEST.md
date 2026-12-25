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

## Clean-background reconstruction test (ChatGPT's requested experiment), 2026-12-25: FAIL
- Script: `lyricfix_cleanplate.py` (SHA-256 af2a2a60…680c). It builds a per-scene clean plate from frames where no lyric covers each pixel, and replaces only the letter and shadow pixels.
- Result on the same 15 s: the plate is full of smeared old letters ("mush"). Comparison: `MP_WGYB_Ch1_Repair_Compare_3way_TEST.mp4` (SHA-256 37b1a9c0…9679): original | patch (B+) | clean background (FAIL).
- Root cause, measured over the whole animation (7,276 frames): the verse band is free of text in only **0.1%** of frames. The median gap between one lyric line and the next is **0.04 s** (one frame). Four unbroken text stretches cover 2.4–149.9 s, 152.8–161.5 s, 161.5–174.5 s and 174.5–303.2 s.
- There is no clean background frame to borrow. The lyric box is never empty long enough, so this technique cannot reach A.

## Consequence and recommendation
- The patch method tops out around B+: any fill under the old text is invented, because the real background was never drawn without text.
- Chorus scenes: if the speech-recognition timing is right, the chorus *layout itself* is late. At v5 2:12 the picture shows the "WHO GOT YOUR BACK?" chorus card while the vocal is reportedly verse 2 ("Everybody cheers…"). A text patch would put verse-2 words under a chorus title, so a chorus-specific text rule cannot fix that.
- **Recommended, Option D:** re-edit the animation's *picture* against the approved retimed SRT.
  - Cut, hold or slightly retime the original frames section by section, at scene changes, so each baked-in lyric line and each chorus card lands on its sung moment.
  - No pixels are invented: rain, hearts, hands, light and text all stay original. The audio is untouched.
  - Needs: the approved 79-cue SRT (matched line by line to the old 44-cue timing), and Michael's OK for small speed changes or holds where sections must stretch.
