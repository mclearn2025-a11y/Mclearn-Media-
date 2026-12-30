# The Weight of Truth: Order 031 final completion (Claude)
Branch `feature/cinematic-music-universe` · folder `cinematic-universe/order031_final/` · 2026-12-30
**PUBLIC RELEASE: HOLD.** Private production only. No paid services, no deployment. No originals overwritten: every output is a new file.
Media isn't committed to git, per ACTIVE_MASTER_POLICY. Videos are in the shared Drive archive, folder "Order 031 — Claude Final Completion (2026-12-30)", and delivered in the Claude chat.

## Deliverables (all PASS: full decode, 0 errors)
| Chapter | Files | Notes |
|---|---|---|
| 1 Who Got Your Back? | `MP_Ch1_Opening_24s_{BEFORE_original,AFTER_dewhistled,AFTER_dewhistled_with_bed}.mp4`, dialogue stem, bed stem, `MP_Ch1_Opening_Speakers_OFFICIAL.srt` | Opening 24 s only. See BLOCKED. |
| 2 Who Am I? | `MP_Ch2_Who_Am_I_Lyric_{16x9,9x16}_v2.mp4`, iPhone 720p copies, `MP_Ch2_to_Ch3_Transition_{16x9,9x16}.mp4` | Newest masters, unchanged; timed facial reveal preserved |
| 3 I Can't Tell | `MP_Ch3_I_Cant_Tell_71shot_OFFICIAL_LYRICS_16x9_1080p.mp4`, `..._9x16_1080x1920_v3.mp4`, `..._71shot_CLEAN_16x9_1080p.mp4`, mobile 720p / 720x1280_v3 | ChatGPT's 71-shot edition rebuilt at native 1080p with the official lyric timing; soundtrack stream bit-identical (SHA256=f9b0506f…) |
| 4 Words Don't Weigh | `MP_Ch4_Words_Dont_Weigh_OFFICIAL_LYRICS_{16x9,9x16}.mp4`, mobile copies | Version A master (SHA-256 2c245bbc…), official lyric layer |
| Connected | `MP_Weight_of_Truth_Ch2-Ch4_Connected_{16x9,9x16}_v3.mp4` | Ch2 → transition → Ch3 → Ch4, 11:09, audio trimmed per segment (v2 drifted +35/+45 ms, fixed in v3) |
| Screening Room | `screening_room/` (chapters.json order-031-c) | Core tests 20/20, browser tests 26/26 on real media |

## Measured results
- **Lyric sync.** Ch3 is 83 official lines on the film clock (+12 s prelude). The film's Remastered x2 soundtrack matches the aligned mix within ±5 ms across all 20 windows. Ch4 is 34 official lines, with 2 PROPOSED lines in a separate file pending a listen. Lines the vocal doesn't support are never shown.
- **Audio vs master** (`verify_order031.py`): 0 ms offset at 4 points in every Ch3 and Ch4 deliverable. Waveform match is 0.97–1.00 for Ch4. Ch3 scores 0.69–0.89 because it carries the Remastered x2 mix, not the MP3.
- **Ch1 whistle:** the whistle band (4.5–11 kHz) is −4.4 dB in the dialogue region; speech band −0.1 dB; music after 15.7 s unchanged. Partial reduction, listening approval required.
- **Ch1 speakers**, labeled from the existing review's on-screen cards and timed from speech onsets: MP 0.66–3.95 s, MICHAEL 4.40–11.24 s, THE LISTENER 12.92–15.10 s.
- **Faces.** The 71 Ch3 shots were checked against the owner reference photos (`MP_Michael_OWNER_REFERENCE.jpeg`, `MP_Michael_APPROVED_STUDIO_REFERENCE.png`). They do **not** consistently match: 0:47, 1:15, 1:24, 2:12 and 3:19 show visibly different, younger men. Claude cannot replace faces in existing artwork. FAIL until regenerated plates arrive.

## BLOCKED, with the exact files needed
1. **Full Chapter One master.** Needs `Who_Got_Your_Back_Restaurant.mp4` (141,806,397 bytes, SHA-256 552f4e92…). It exists only as a ChatGPT library link, which Claude can't open. Upload it to Drive in parts of 6.4 MB or less (as Order 028 did), or attach it in chat. The newer Screening Story v5 masters (`MP_WGYB_Ch1_Screening_Room_v5_16x9.mp4`, `MP_WGYB_Ch1_Screening_Story_v5_9x16.mp4`) were not found in Drive either.
2. **Face integration.** Needs regenerated Ch3/Ch4 plates made from the owner reference, natively 1920×1080 and 1080×1920 (Gemini). Then `build_1080_official.py` rebuilds Ch3 with no other changes.
3. **Ch4 2:24.4 and 2:37.9 hook lines.** Owner listening approval, then switch to `*_WITH_PROPOSED_*.srt`.
4. **Four-chapter connected film.** Ready to add Ch1 as soon as item 1 arrives (`connect_movie_031.sh` takes one more input).

## Commands (all free, CPU only)
```bash
# deps: ffmpeg 6+ with libx264, libass, libfreetype; python3 + numpy + pillow; faster-whisper (CPU); node 18+; playwright (browser tests)
python3 code/get_word_timings.py song.mp3 words.json                      # word timings
python3 code/align_global.py lyrics.txt words.json chX                     # official lyric alignment
python3 code/finalize_captions.py                                          # SRT/VTT + timing report
python3 code/official_ass.py captions.srt 16x9 out.ass --titles old.ass    # lyric layer
python3 code/build_1080_official.py --reference-video Ch3_effects_exact.mp4  # Ch3 71-shot @1080p, official lyrics
python3 code/build_1080_clean.py    --reference-video Ch3_effects_exact.mp4  # Ch3 clean master
bash code/ch3_vertical_v3.sh                                               # Ch3 vertical (needs vertical-source build)
bash code/render_queue.sh                                                  # Ch4 + phone copies
python3 code/ch1_dewhistle.py mix.wav bed.wav out_prefix                   # Ch1 restoration
bash code/connect_movie_031.sh 16x9 ; bash code/connect_movie_031.sh 9x16  # connected movie (audio-trimmed joins)
python3 code/verify_order031.py out_dir report.json                        # decode + SHA-256 + sync report
node screening_room/tests/core.test.js ; python3 screening_room/tests/browser.test.py
```
Scripts use the absolute paths of the Claude workspace (`/home/claude/...`). Edit the path variables at the top of each script before running elsewhere.
