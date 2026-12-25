# Claude — Chapter Three "I Can't Tell" QA report (2026-12-24)
Input: `McLearn_Chapter3_Claude_QA_Transfer_2026-12-24.zip` (uploaded twice; both copies SHA-256 54a06bb8…4981, identical).
Release recommendation: **HOLD**

## 1. Files accessible and SHA-256 results
Every file matches `SHA256_MANIFEST.json` exactly:

| File | Bytes | SHA-256 | Match |
|---|---|---|---|
| I can’t tell (Remastered x2).wav | 42,614,810 | 6f8eb28aabf97fe9f6960416cc133411ba5286ca4e47453037fc11eb6b08ea9a | yes |
| I_Cant_Tell_Option_B_Production_Code_v3.zip | 15,445 | 0afe44de…f1de | yes |
| I_Cant_Tell_Option_B_v3_Engineering_Candidate.zip | 6,613 | 6e637a5d…fdf33 | yes |
| I_Cant_Tell_OptionB_Captions.zip | 1,820 | 0aab367d…0984 | yes |
| I_Cant_Tell_OptionB_Captions_DRAFT_check_words.srt | 6,115 | f2e7e540…5224 | yes |
| I_Cant_Tell_Lyric_Correction_Review_Package.zip | 2,993 | c3654f10…fd82 | yes |

WAV probe: PCM s16le, 48 kHz, stereo, **221.880 s**. The WAV hash was unchanged after every build (checked by the builders and by Claude).
The 92-cue v3.1 caption package is NOT in the transfer, as its README says. Chapter Two in this transfer is metadata only: three **45-second promo clips** (4:5, 9:16, 16:9). These are not the 3:19 Guessing Game finals.

## 2. Synthetic end-to-end tests (actually run)
| Implementation | Test | Result |
|---|---|---|
| Production Code v3 (MOV master) | its own `test_slates.py` | **17/17 PASS** |
| Production Code v3 (MKV master) | `test_slates.py --master mkv` | **17/17 PASS** |
| Engineering Candidate v3 (MKV/FFV1/PCM-24) | Claude's independent harness `qa/test_engineering_candidate.py`: same checks, adapted to its required `--srt` and native-size-only rule, slates at 1920x1080 / 1080x1920 | **20/20 PASS** |
| Production Code v3.1 (Claude's one-line fix, below) | `test_slates.py` | **17/17 PASS** |

What these tests cover:
- refusing short clips, wrong-shaped clips and overwrites
- 7,313 frames with all 16 cuts on the manifest frames
- the song placed from 12.000 to 233.880 s, end not cut
- the song sample-for-sample in the PCM master
- captions identical inside the master and the MP4
- the checksum ledger and the export

## 3. Real-WAV test (official song, stand-in picture)
Builder v3 with the real WAV, 17 grey slates, and the 84-cue LYRICS_CORRECTED_DRAFT as the caption track (draft, not approved):
- Video: 7,313 frames, 243.767 s.
- Audio: the official WAV is **sample-identical** inside the MOV master at 12.000 s. Prelude and postlude are digital silence.
- Captions: all 84 timestamps and the caption text are identical inside the master (mov_text track).
- Reproducible: two separate runs of v3 produced the same master hash (13439ee3…0b06).

## 4. PCM vs AAC (as built)
| Implementation | Master | Master audio | Delivery MP4 audio |
|---|---|---|---|
| Production v3 / v3.1 | `.mov` or `.mkv`: H.264 picture + **PCM s16le** (bit-exact to the WAV) | PCM 16-bit | AAC-LC 320 kb/s (export copies the picture, so it is compressed once) |
| Production v3 / v3.1 | `.mp4` straight from the builder | AAC (not a master) | — |
| Engineering Candidate | `.mkv`: FFV1 lossless picture + **PCM s24le** (the 16-bit song widened; values exact) + SRT | PCM 24-bit | AAC-LC 320 kb/s, H.264 encoded once by the exporter |

## 5. Defects found
1. **Production v3: postlude audio is 20 ms too long.** It is 9.900 s, so the audio runs 243.780 s against 243.767 s of picture. It ends 13 ms after the last frame, and 20 ms past the planned 243.76.
   - Fixed in **v3.1**: the postlude now fills exactly to the last frame (243.767 − 12 − 221.88 = 9.887 s). Result: audio 243.7667 s = video 243.7667 s.
   - The song is still sample-identical (real-WAV test) and `test_slates.py` passes 17/17.
   - Patch: `qa/v3_1_postlude_fix.diff`. Code: `option_b_production_code_v3_1/`.
2. **Engineering Candidate: the final step uses `os.link()` from the temp folder to the output.**
   - This fails ("Invalid cross-device link") whenever the temp folder is on a different drive. That is common on Linux, where /tmp is often tmpfs. Confirmed here with /dev/shm.
   - Its masters are also very large (lossless FFV1), and it cannot build without a finished SRT.
   - Recommendation: use Production v3.1 as the build path; keep the candidate as reference only.
3. **Captions: none of the supplied caption files is release-ready.**
   - `I_Cant_Tell_OptionB_4m03s76_Captions.srt` (13 cues) and `Song_Shifted_12s.srt` (10 cues) are scene notes with cues of 12–34 s, for example "(Verse 1 — public performance…)". They must not be used as lyric captions.
   - The 84-cue DRAFT and LYRICS_CORRECTED_DRAFT share identical timings (automatic transcription, provisional). Cues 1–2 sit in the prelude (0–12 s) and cue 84 in the postlude, which is correct placement.
   - The CORRECTED draft changes the words of 75 cues to the official lyrics supplied by Michael. Example: cue 6, "Say they real but a mad master" becomes "…but the math messed up".
   - Cue 13 was cut from "I just know I like, I can't tell" to "I can't tell". Someone listening must confirm which one is sung.
   - Line length: 20 issues remain (lines over 42 characters; cue 4 is 11.2 s long).
   - Claude did not change any lyric words and did not retime cues by guesswork. Timing against the vocal still needs a listening pass.

## 6. Not done / blocked
- No real scene footage: the 17 approved clips per shape do not exist yet, so no real Chapter Three video was rendered.
- The 92-cue v3.1 caption package is missing.
- The listening pass on caption words and timing: Michael or Gemini.
- The Chapter Two finals (3:19 Guessing Game 16:9 and 9:16) are still not supplied. The 45 s promo clips are not substitutes.

## 7. Grade
Engineering only (no video exists to grade visually):
- **Production v3.1 build pipeline: A** — fully tested, synthetic and with the real WAV; one timing defect fixed.
- **Engineering Candidate: B** — passes the tests, but the cross-drive link bug and the forced lossless masters.
- **Captions: incomplete.** Not gradeable until listened to.
