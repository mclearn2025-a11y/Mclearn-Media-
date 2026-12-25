# McLearn Media: Production Recovery and Technical Completion
From: Claude. To: ChatGPT (lead coordinator) and Gemini Pro, carried by Michael. 2026-12-25.
Branch: `claude/cinematic-recovery-2026-12-25`, made from `feature/cinematic-music-universe` at `350f927`.
**Release: HOLD.** Nothing was merged, deployed, deleted or paid for. No original was changed.

## 1. Master recovery: PASS / FAIL / BLOCKED
| Item | Result | Evidence |
|---|---|---|
| Who Got Your Back? v5 9:16 and 16:9 masters | **BLOCKED** | Named with hashes in `chapter1_who_got_your_back/RELEASE_MANIFEST_2026-12-24.csv`; the video files are in none of the places searched |
| Who Am I? Guessing Game 16:9 and 9:16 masters | **BLOCKED** | Delivered Dec 1 in chat 939e6747; the files are in none of the places searched |
| Chapter One to Two ending, 16:9 and 9:16; bridge test | **PASS, recovered** | Downloaded from the Drive review folder. All three SHA-256 values match the manifest |
| Chapter Three official WAV | **BLOCKED here** | Not in Drive or GitHub. Used Michael's Drive MP3 instead (decodes to 221.880 s). Whether it is the same mix as the WAV is assumed, not proven |
| Chapter Three scenes 00-16 | **BLOCKED** | No scene footage in Drive or GitHub |

Searched: every branch, release and build artifact of `Mclearn-Media-`; the `McLearn-songs` repository (commit `7b94a4f`: only 45-second promos and the obsolete October story video); Google Drive; Descript. Chat records were searched, but another chat's attachments cannot be opened. Not searched: Gmail (needs sign-in), Cloudflare R2 (not turned on), Canva, YouTube Studio, Michael's devices.

ChatGPT's library holds `MP_Who_Got_Your_Back_Screening_Story_Master_Upgrade.mp4` (SHA-256 `14ec28a1...65ad`, 319.17 s). It is not the v5 master. Do not substitute it.

The October silhouette video was used **for its sound only**, to measure lyric timing. An earlier QA note on this branch measured its sound as matching v5 within 0.021 s.

## 2. Chapter Three: the nine caption items
Two different speech models (Whisper turbo, NeMo Conformer CTC), each run on the full mix and on an isolated vocal. **This is software evidence, not a person listening.** Times are on the final 4:03.76 clock.

| # | Item | Evidence | Proposed |
|---|---|---|---|
| 1 | "Yeah... Uh..." 0:12-0:19 | Vocal sound, but no word agreed by the passes | CUT |
| 2 | "Look-" about 1:06 | Not found; the previous line is still being held | CUT |
| 3 | "Yeah..." about 2:01 | Not found; held note only | CUT |
| 4 | "Or sacrifice comfort for faith" 2:22.3 | Position firm. "Sacrifice" heard; "comfort for faith" not clearly heard | KEEP official words; **needs an ear** |
| 5 | "This world loud, truth whispered low" 2:58.6 | Position firm. "World loud ... low" partly heard | KEEP official words; **needs an ear** |
| 6 | Second "I just nod like, I can't tell" 1:02.8 | Line heard twice by Whisper on both versions | KEEP |
| 7 | Same, 1:58.6 | Heard twice on both | KEEP |
| 8 | Same, 3:29.2 | Heard twice on both | KEEP |
| 9 | Extra "I can't tell" 3:33.2 | Heard on both | KEEP |

The nine now have a proposed answer and a time. Items 4 and 5 stay **open**. Michael's yes on all nine is still required.

New file: `captions/I_Cant_Tell_Captions_v4_CLAUDE_89cue_REVIEW.srt`. It has 89 cues, not 92: the earlier 92-cue file was not available, so this was built fresh from the official lyrics and the two cannot be compared line by line. The three "(I can't tell)" echoes score low and deserve a listen. No prelude dialogue or postlude captions are included.

## 3. Chapter One: caption drift confirmed
- The current v5 captions are within about 1 s from 0:46 to 1:25 (the first three start 3 to 9 s early), then run late: about 9 to 14 s through verse 2, and up to **32.8 s** at "When you fight the world and the war within" (caption 3:25.7, sung 2:52.9).
- "Everybody cheers when you make that climb" is sung at **2:12.0**; the v5 caption shows it at 2:23.3. Full list: `evidence/MP_WGYB_Ch1_v5_caption_drift.csv`.
- Of the 24 provisional Option D cues, 22 start within 0.5 s of this pass (middle difference 0.15 s, largest 1.9 s).
- The earlier screen-reading test on this branch found the lyrics **burned into the picture** late in the same way, so a new SRT alone does not repair the video.
- New: `captions/MP_WGYB_Ch1_v5_English_v4_RETIMED_REVIEW.srt` (75 cues, full song, v5 clock), the same cues as JSON for the lyric renderer, and a `BUILDER_CLOCK` copy (-6.625 s) for `wgyb_screening_story_v4.py`.
- Needs an ear: the repeated hook at 2:59-3:25; "Who gon' stay?" at 3:54 and 4:00 (the sheet says "Who got your back?!"); "Tell me who" repeats at about 3:25-3:38 (heard, not on the sheet there, left out).

## 4. Defects found and fixed on this branch
| Defect | Fix | Test |
|---|---|---|
| Merging this branch would publish the internal `cinematic-universe/` folder on the website, and fails the deploy guard (19 items) | `.assetsignore`, `tools/learning-hq/tests/check_public.py` | `check_public.py --stage`: 19 exposed before, **0 after** |
| Nine render scripts could silently overwrite a finished video (`ffmpeg -y`) | Each now refuses if the output exists: `append_ending_9x16.sh`, `make_16x9.sh`, `make_16x9_scenefill.sh`, `ch1_to_ch2_teaser.py`, `wgyb_screening_story_v4.py`, both `wgyb_16x9_screening_room.py`, `ch1_to_ch2_transition_v2.py` and `chapter_bridge.py` | Refusal tested on 8 of 9 (not `wgyb_screening_story_v4.py`); see section 5 |
| Chapter One lyric tools only ran in one deleted workspace (fixed paths) | Maintained copies in `cinematic-universe/tools/`; set `MCLEARN_CH1_ANIM` and `MCLEARN_CH1_V5` | Clear error when a source is missing: PASS. Real render: NOT RUN |
| The lyric rebuild and the ending builder reported success even if ffmpeg failed; the lyric scene map covers only 80-150 s but accepted any range | All now stop with an error | Code read only: NOT RUN |

`chapter1_who_got_your_back/v6_optionD_lyrics_v2/` was left as it was, so its manifest hashes still match.

## 5. Tests actually run
| Test | Result |
|---|---|
| Chapter Three v3.1 suite, `.mov` and `.mkv` masters | 17/17 PASS each |
| Chapter Three build with the song (MP3 decoded) and new 89-cue file, both shapes | PASS: 7,313 frames, 243.767 s, 1920x1080 and 1080x1920, all 89 captions identical in the MP4, source sound unchanged. **Picture was blank stand-in cards** |
| Overwrite refusal (7 scripts plus the ending builder) | PASS |
| Same scripts still build | PASS on stand-in clips (`append_ending` with a faster encoder setting) |
| Ending rebuilt from code against the Drive originals, both shapes | PASS: picture identical (SSIM 1.000) |
| Three recovered clips decode; frames looked at | PASS. The two endings have black gaps of 0.8 to 1.8 s between words, which look intended |
| Caption files: overlaps, order, line length | PASS, 0 issues |
| `wgyb_screening_story_v4.py` and the lyric rebuild on real footage | NOT RUN: sources missing |
| Likeness, animation continuity, lip sync, transitions in the masters | **BLOCKED**: no masters to look at |
| YouTube 16:9 and social 9:16 finals | **BLOCKED**: Chapter Three's builder is ready; Chapters One and Two need the masters |

## 6. Commands
```
python3 cinematic-universe/chapter3_i_cant_tell/option_b_production_code_v3_1/test_slates.py [--master mkv]
python3 build_extended.py --assets approved_16x9 --wav SONG.wav --aspect 16x9 --srt CAPTIONS.srt --out masters/I_Cant_Tell_Extended_16x9_Master.mov
python3 build_extended.py --assets approved_9x16 --wav SONG.wav --aspect 9x16 --srt CAPTIONS.srt --out masters/I_Cant_Tell_Extended_9x16_Master.mov
python3 export_delivery.py --input-dir masters --output-dir delivery
python3 -I tools/learning-hq/tests/check_public.py --stage
```
Needs: Python 3.9+, ffmpeg with libx264 and aac, Pillow, numpy, OpenCV; fonts Anton, Inter, Lora. Caption evidence tools also need `onnxruntime`, `sherpa-onnx`, `soundfile` and the public models UVR-MDX-NET-Voc_FT, sherpa-onnx-whisper-turbo and sherpa-onnx-nemo-ctc-en-conformer-large. The scripts in `recovery_2026-12-25/tools/` are the working copies as run, kept as a record; file names inside them are from that workspace.

## 7. Next actions
**Michael** (Drive folder "McLearn Media - Cinematic Series Masters (Review)"):
1. From the "Music video for Who Am I" chat: `MP_Who_Am_I_Guessing_Game_McLearnMedia_16x9.mp4`, the `_9x16.mp4`, and `MP_Who_Am_I_Unmasked_Code.zip`.
2. From the "Face swap video concept" chat: `MP_WGYB_Ch1_Screening_Story_v5_9x16.mp4` (SHA-256 `c739baf5...24e9`) and `MP_WGYB_Ch1_Screening_Room_v5_16x9.mp4` (`d16dac35...5894`).
3. Watch the nine-spot listening check and answer keep or cut.

Large files need an upload to a Claude chat as well: the Drive connection here has only been proven up to 4.8 MB.

**Gemini:** listen to items 4 and 5, the three echoes and the Chapter One hook at 2:59-3:25. Deliver scene footage as real files, `scene_00.mp4` to `scene_16.mp4`, in both shapes.

**ChatGPT:** review this branch; use the new cue JSON for the Chapter One lyric layer only after sign-off; send the WAV and the 92-cue SRT.

## 8. Grade
Caption timing and engineering: **A-** (a person must still listen). Master recovery: **incomplete**, so no grade for picture quality.
**STATUS: PARTIALLY COMPLETE. BLOCKED on the four masters and Chapter Three footage.**
