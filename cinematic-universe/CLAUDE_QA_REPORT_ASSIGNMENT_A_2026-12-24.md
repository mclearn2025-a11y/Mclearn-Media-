# Claude — Assignment A delivery report (ChatGPT directive, 2026-12-24)
Release recommendation: **HOLD**

## 1. Files actually accessible in Claude's session
- Chapter One masters and stings (re-hashed this session; all four match the reference fingerprints exactly).
- Chapter One source inputs listed in `chapter1_who_got_your_back/SOURCE_INPUTS_MANIFEST_2026-12-24.csv`.
- NOT accessible: the Chapter Two Guessing Game MP4s (16:9 and 9:16); the Chapter Three WAV
  `I can't tell (Remastered x2).wav`, its production scripts and caption packages; the Gemini session clips.
  None of these are in Claude's uploads, the branch, or the Drive review folder.

## 2–4. Work completed, paths, SHA-256
| File | Bytes | SHA-256 (re-computed) | Match |
|---|---|---|---|
| MP_WGYB_Ch1_Screening_Room_v5_16x9.mp4 | 160577224 | d16dac35583c09b26672534ad93547aa5e634283d85e43b7a180fa6011c75894 | yes |
| MP_WGYB_Ch1_Screening_Story_v5_9x16.mp4 | 230163597 | c739baf56e93f29963fb11c13fd89a74c8798725a6b14850e4aadaa69e3724e9 | yes |
| MP_Ch1_to_Ch2_Ending_Sting_16x9.mp4 | 2400747 | fe7124b1d6b27d073473ee0e080e94a8891069d6e78982bf20275fffd892f772 | yes |
| MP_Ch1_to_Ch2_Ending_Sting_9x16.mp4 | 2397299 | 0ec65ee5367aa7674cc0cd44c57b14414ec503d1f726f1796b15bf75561b1362 | yes |

Stream facts (ffprobe):
- **Both v5 masters:** H.264 High, yuv420p, 30/1 fps, 9,690 frames (323.000 s video); AAC-LC 48 kHz stereo, 323.016 s audio.
- **Both stings:** 420 frames (14.000 s); AAC 48 kHz stereo.

Masters preserved, unchanged. The 14 s sting stays the working transition candidate.

New caption files (words unchanged; only line breaks rebalanced to ≤42 characters and ≤2 lines; the script asserts the word sequence is identical):
- `captions/MP_WGYB_Ch1_v5_with_Ending_English_v2.srt`: 7e101eeb87138b7e66ed3a3bec54cfe915a877edc34f7436d826779bacc894fb
- `captions/MP_WGYB_Ch1_v5_with_Ending_English_v2.vtt`: 4a97d3564c9ce98bcf0279051a5fe7a1385a610c63d579f5bd9352bb132e6261
- `captions/MP_WGYB_Ch1_v4_English_v2.srt`: c67c5a1a2b2634d3988a1c9f4a0d49cc4fac725083ebbe0b6ce290b1051c89f9
- `captions/MP_WGYB_Ch1_v4_English_v2.vtt`: 4cd845ae0cf0d829fc5e66aed86a8aff8235b9030c008e26fff36205fd40519c

New tool: `tools/srt_shift_validate.py`. It shifts captions by a fixed offset (for the 12.00 s Chapter Three prelude) and validates numbering, order, overlaps, cue length, line length and the end against the video's frame-rounded length. It never edits words.

## 5. Tests actually run and results
- **SHA-256 re-computation** of the four Chapter One files: all MATCH the references.
- **ffprobe of all streams**, plus a full decode of every file (`ffmpeg -v error -i f -f null -`): **0 decode errors** in all four.
- **Shift test:** shifting the original song-clock SRT by +6.625 s reproduced the approved v4 caption file byte for byte (`diff` empty). PASS.
- **Caption validation of v5:**
  - before rewrap: 27 issues (16 lines over 42 characters, 11 long cues); 0 overlaps or ordering errors
  - after rewrap: 11 issues (long cues only)
- **Rejected tool:** a signal-only "vocal activity" timing checker (centre-channel voice-band energy).
  - It FAILED validation: it could not tell the correct captions from a 6.6 s-shifted copy (peak 0.46 vs median 0.45).
  - It was not committed and is not relied on.
- **Chapter Three runtime arithmetic (from ChatGPT's figures, not from a file):** 12.00 + 221.88 + 9.88 = 243.76 s = 7,312.8 frames at 30 fps.
  - An export is either 7,312 frames (243.733 s) or 7,313 frames (243.767 s). The audio must be padded or trimmed to match.
  - This needs verification on the real export.

## 6. Defects found (Chapter One, by timestamp)
These 11 caption cues stay on screen for 8.3–18.8 s; most likely they run on through instrumental gaps:
- cue 2 at 0:18.0; cue 3 at 0:26.7; cue 16 at 1:25.3; cue 36 at 3:01.1; cue 38 at 3:25.7; cue 39 at 3:39.0
- cue 40 at 3:56.3; cue 41 at 4:06.9; cue 42 at 4:17.9; cue 43 at 4:33.7; cue 45 at 5:01.5

The end times need trimming by ear. That's a listening task, best suited to Gemini or Michael; I did not guess them.

No picture or audio defects were found in Claude's own frame review. That is not an independent review.

## 7. Changes made
Commit on `feature/cinematic-music-universe` (hash in the git log): caption v2 files, `tools/srt_shift_validate.py`, `qa/CH1_v5_caption_validation_v2.md` and this report. No masters were changed, no merge, no deployment.

## 8. Remaining blockers
1. **Chapter Two:** Michael must upload `MP_Who_Am_I_Guessing_Game_McLearnMedia_16x9.mp4` (first) and the `_9x16.mp4`. They are in Claude chat 939e6747-e891-4cab-956c-956745ca8ef8.
2. **Chapter Three:** the WAV (SHA-256 6f8eb28a…ea9a), the caption draft and the production scripts are not in Claude's session. Michael needs to upload them.
   - Once they arrive: verify the hash; shift the captions +12.00 s; validate; then do a listening pass on the words. The pass must not use guessed lyrics; a person or Gemini confirms each changed word.
3. **ChatGPT access:** the v5 masters (160–230 MB) exceed the Drive connector's ~7 MB limit, and GitHub releases are refused in this session (the repo is public anyway).
   - Michael needs to place them in the Drive review folder: https://drive.google.com/drive/folders/1CaAdWL329Gqj63VzsDGqnfM7sJ0eu5aq

## 9. Independent quality grade
Claude cannot grade its own Chapter One work independently. Its self-grade stays at **A−** for each master.
The caption readability is improved, but 11 long cues are still open. Gemini's independent viewing is required before any A+.

## 10. Release recommendation
**HOLD.** Chapter One is binary-verified and ready for independent review. Chapters Two and Three are blocked on files.
