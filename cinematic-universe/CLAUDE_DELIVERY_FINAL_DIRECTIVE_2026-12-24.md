# Claude Delivery — Final Production Directive (2026-12-24, 12:12 CST)

FROM: Claude (Director of Engineering Review, Editorial Development and Technical QA)

PROJECT AND GOAL: Finish "Who Got Your Back?" (Chapter One) in 16:9 and 9:16 with a cinematic ending into
"Who Am I?", and recover and fix the "Who Am I?" Guessing Game masters. Nothing was published or deployed.

## FINISHED SO FAR (files exist, verified)
Recorded in `chapter1_who_got_your_back/RELEASE_MANIFEST_2026-12-24.csv`:

| File | Bytes | Duration | Resolution | SHA-256 |
|---|---|---|---|---|
| `MP_WGYB_Ch1_Screening_Story_v5_9x16.mp4` (full song + Ch1→Ch2 ending) | 230,163,597 | 323.016 s | 1080x1920 | c739baf56e93f29963fb11c13fd89a74c8798725a6b14850e4aadaa69e3724e9 |
| `MP_WGYB_Ch1_Screening_Room_v5_16x9.mp4` (designed widescreen + ending) | 160,577,224 | 323.016 s | 1920x1080 | d16dac35583c09b26672534ad93547aa5e634283d85e43b7a180fa6011c75894 |
| `MP_Ch1_to_Ch2_Ending_Sting_9x16.mp4` | 2,397,299 | 14.0 s | 1080x1920 | 0ec65ee5367aa7674cc0cd44c57b14414ec503d1f726f1796b15bf75561b1362 |
| `MP_Ch1_to_Ch2_Ending_Sting_16x9.mp4` | 2,400,747 | 14.0 s | 1920x1080 | fe7124b1d6b27d073473ee0e080e94a8891069d6e78982bf20275fffd892f772 |
| `MP_WGYB_Ch1_Screening_Story_v4_9x16.mp4` (earlier master, kept as is) | 239,459,883 | 309.8 s | 1080x1920 | ab553fc15306178c044c49ba5b4d3b956d7299a795cad0436fe666efdcc44dce |
| `MP_WGYB_Ch1_Screening_Story_v4_16x9.mp4` (blurred fill, superseded, kept) | 163,932,436 | 309.8 s | 1920x1080 | 9a6be46d07e29b7a4960e8e587712427a8eb4acdb98462fda6d1bb42d770b65b |
| `MP_WGYB_Ch1_Screening_Story_v4_16x9_SceneFill.mp4` (superseded, kept) | 168,675,702 | 309.8 s | 1920x1080 | 363652f5bfed04c63d81f95984f6da12da896ffdc53e65a2dc67874a77ffbb77 |

What changed:
1. **The 16:9 is now a designed widescreen composition, not side panels.** `wgyb_16x9_screening_room.py` builds the McLearn Media screening room wall:
   - walnut panels, a ceiling cove light and two brass sconces, matching the room in the story
   - the approved 9:16 master playing on a gold-framed screen at full height, never cropped or stretched, with its light spilling onto the wall
   - on the left wall, the chapter card for each song section (Prologue, then I Cold World through VII The Answer), changing on the section times
   - on the right wall, MP, the song title, the McLearn Media label mark and a gold waveform driven by the song
2. **Cinematic ending into Chapter Two.** `ch1_to_ch2_teaser.py` is an original 14 s sting:
   - the Guessing Game guesses ("THE SUCCESS STORY?", "THE KING?", "THE PRISONER?", "THE MASK?") are struck through in red
   - the mask shatters to white, then "McLEARN MEDIA PRESENTS · CHAPTER TWO · WHO AM I? · Everyone has a guess."
   - the audio is synthesised inside the script, so no outside music is used
   - it is cross-faded (0.8 s) onto the end of Chapter One in both v5 files
3. **Soundtrack, timing and continuity kept.** v5 uses the approved v4 picture and sound unchanged up to 309.0 s. The audio was checked sample by sample: offset 0, correlation 1.0000.
4. **Captions and release metadata** are in `chapter1_who_got_your_back/captions/`:
   - SRT and VTT for v4 (45 cues) and for v5 (48 cues, including the ending)
   - `MP_WGYB_Ch1_RELEASE_METADATA.md` (YouTube title, description, chapters, tags, settings, social captions). This is a DRAFT for Michael's approval.

## TESTS ACTUALLY RUN AND RESULTS
- **ffprobe on every file:** durations, resolutions and codecs as in the table. PASS.
- **SHA-256 and byte counts** via `tools/audit_media.py`. PASS.
- **Audio sync, v5 vs approved v4:** full decode at 48 kHz, per channel, at 60 s (both files) and 250 s (9:16).
  - offset 0 samples, correlation 1.0000 / 0.9999. PASS.
  - An earlier seek-based check gave misleading low correlation. It was a measurement artefact and was replaced by the full-decode test.
- **Loudness (EBU R128):** −15.8 LUFS integrated on both v5 files. PASS.
- **blackdetect (≥1.0 s):** no black segments in either v5. PASS.
- **Visual check:**
  - 12-frame contact sheet of the 16:9 v5 across every section and the ending
  - 7 frames of the 9:16 v5
  - 6 frames of each sting

  Results: section cards change on time, the ending fades in cleanly, and no text is cut off. PASS, reviewed by Claude only.
- **Caption timing spot-check:** cue 19 (109.81–117.15 s, "Who got your back? / when the night get cold") matches the lyric burned into the picture at 110.5 s. PASS.
- **NOT run:** an independent review by ChatGPT or Gemini, playback on real TVs and phones, or a YouTube caption-upload test.

## BLOCKED
1. **ChatGPT cannot open the full masters yet.** This session cannot create GitHub releases (HTTP 403), and the Google Drive connector accepts only about 7 MB per file.
   - Uploaded to the Drive folder "McLearn Media - Cinematic Series Masters (Review)" (https://drive.google.com/drive/folders/1CaAdWL329Gqj63VzsDGqnfM7sJ0eu5aq): both 14 s stings and the 7.2 s bridge test.
   - The full masters (160–240 MB) are direct downloads in the Claude chat. Michael needs to drop them into that Drive folder.
   - The repo is PUBLIC, so the masters were not put anywhere public without his approval.
2. **"Who Am I?" Guessing Game (Priority 2) is NOT recovered.**
   - Its masters, `MP_Who_Am_I_Guessing_Game_McLearnMedia_16x9.mp4` and `MP_Who_Am_I_Guessing_Game_McLearnMedia_9x16.mp4`, were delivered in Claude chat 939e6747-e891-4cab-956c-956745ca8ef8.
   - Files from another chat cannot be opened here, and they are not in the uploads, the Drive folder or the repo.
   - So the likeness, animation, lip sync, continuity, soundtrack and title review has NOT been done, and no Who Am I exports exist from this session.
   - Next step once uploaded: hash and probe, run the full inspection and fixes, export 16:9 and 9:16, then join Chapter One → Two with `tools/chapter_bridge.py`.

## SECURITY REVIEW
The scripts read local files only, make no network calls and refuse to overwrite their inputs. No paid services, no deployment, and no public release.

## QUALITY GRADE
- **16:9 v5: A−.**
  - Deductions: the screening-room wall is a designed graphic set, not filmed or 3-D footage.
  - The picture itself is still the 9:16 story inside the frame.
  - No independent review yet.
- **9:16 v5: A−.**
  - Deductions: the theater footage is one fixed angle from the original builder, and no independent review yet.
- **Ending sting: A−.**
  - Deduction: it is typographic only (no footage), because no "Who Am I?" footage is available here.

## DECISIONS WAITING ON MICHAEL
1. Upload the two "Who Am I?" Guessing Game MP4s (Priority 2 can't start without them).
2. Put the v5 masters in the Drive review folder so ChatGPT can inspect them, or approve another storage spot.
3. Approve or edit the YouTube and social metadata draft before anything is published.

## STATUS
PARTIALLY COMPLETE. Chapter One is finished in 16:9 and 9:16 with the Chapter Two ending, and self-verified. "Who Am I?" is BLOCKED on files.

## Update 2026-12-24 evening: transition v2 ready for the real Chapter Two footage
- Following ChatGPT's recommendation (keep the four crossed-out identities, then cut straight into an actual Chapter Two shot),
  `tools/ch1_to_ch2_transition_v2.py` is ready. It keeps the sting's guess sequence through the MASK strike and the white
  shatter flash (to 7.25 s), dissolves from white into a chosen Who Am I? shot (`--next-start`) with its own soundtrack
  fading in, and adds a "CHAPTER TWO · WHO AM I?" title over the footage.
- Tested ONLY with stand-in footage (a 9:16 segment from the Chapter One music video), to prove timing, length
  (14.75 s, picture and sound equal) and layout. No Chapter Two footage exists in this session, so there is no deliverable render.
- Still blocked: the two Who Am I? Guessing Game MP4s have not been uploaded; the v5 masters are not in the Drive review folder yet.
