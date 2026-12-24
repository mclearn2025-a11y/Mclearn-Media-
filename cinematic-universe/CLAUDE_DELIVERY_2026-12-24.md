# Claude Delivery — Chapter One recovery and render (2026-12-24)

FROM: Claude (Director of Engineering Review, Editorial Development and Technical QA)

PROJECT AND GOAL:
MP cinematic series, Chapter One "Who Got Your Back?". The goal was to recover the upgraded Screening Story
from real binaries (not the October silhouette edition), render the release masters, and prepare the
chapter-ending bridge into Chapter Two "Who Am I?". Nothing was deployed.

FINISHED SO FAR (verified):
1. Recovered the original upgraded inputs as real binaries. Each was hashed and probed with
   `tools/audit_media.py`; see `chapter1_who_got_your_back/SOURCE_INPUTS_MANIFEST_2026-12-24.csv`.
   Key sources:
   - `MP_Who_Got_Your_Back_FINAL_Vertical_1080x1920_1.mp4`: 330,557,358 B, 303.175 s, 1080x1920, SHA-256 afb9769e…ba97
   - `MP_Who_Got_Your_Back_The_Screening_Story.mp4`: 165,315,239 B, 309.800 s, 1080x1920, SHA-256 3b4de138…8270.
     This is the theater footage made by another builder. Its on-screen silhouette video is replaced in v4.
   - Signing Edition production kit zip: 11,783,099 B, SHA-256 45c3bd3b…e6b4 (the story stills)
   - Song MP3: 300.84 s, SHA-256 980aba69…9130
   - `mp-who-got-your-back-story-full.mp4` (October silhouette edition): hashed for the record only.
     It is OBSOLETE and is not used in any output.
   No original was modified. Builds read them and write new files only.
2. Rendered NEW masters with the reproducible builder `chapter1_who_got_your_back/wgyb_screening_story_v4.py`:
   - `MP_WGYB_Ch1_Screening_Story_v4_9x16.mp4`: 239,459,883 B, 309.800 s, 1080x1920 h264/aac 48 kHz,
     SHA-256 ab553fc15306178c044c49ba5b4d3b956d7299a795cad0436fe666efdcc44dce
   - `MP_WGYB_Ch1_Screening_Story_v4_16x9.mp4`: 163,932,436 B, 309.800 s, 1920x1080,
     SHA-256 9a6be46d07e29b7a4960e8e587712427a8eb4acdb98462fda6d1bb42d770b65b
     (made with `make_16x9.sh`: full vertical frame centred over a blurred fill, no crop and no stretch)
3. Built and tested the chapter bridge tool, `tools/chapter_bridge.py`.
   Test render: `MP_Bridge_Ch1_to_Ch2_9x16_v1_TEST.mp4`, 2,075,728 B, 7.2 s,
   SHA-256 1b5ae00a6de69c833cb78f9c4253d5673506120db056a7643d516192ca4dd6c0.
   It is Chapter One's end card fading into a "CHAPTER TWO / WHO AM I?" title card.
   The Who Am I? opening is not attached yet (blocked, see below).

STILL TO DO (priority order):
1. Recover the Who Am I? Guessing Game masters. They were delivered in Claude chat 939e6747-e891-4cab-956c-956745ca8ef8
   as `MP_Who_Am_I_Guessing_Game_McLearnMedia_16x9.mp4` and `MP_Who_Am_I_Guessing_Game_McLearnMedia_9x16.mp4`.
   Files sent in another chat cannot be opened from this one, and that chat's workspace files are gone.
   BLOCKED until Michael downloads both from that chat and uploads them here or to shared storage.
   Once they arrive: run `chapter_bridge.py --next <WhoAmI file>` for 9:16 and 16:9, and record their checksums.
2. Run the same steps for the I Can't Tell footage once Gemini delivers it (Chapter 2 → 3 bridge).
3. Independent review of both Chapter One masters by ChatGPT or Gemini. Until then they are NOT INDEPENDENTLY REVIEWED.
4. Optional: re-render the Signing Edition with the kit's `wgyb_signing_edit.py` if it is still wanted (it is not required for Chapter One).

FILES / LINKS / VERSIONS:
- Code and docs (this branch): `cinematic-universe/chapter1_who_got_your_back/`
  (`wgyb_screening_story_v4.py`, `make_16x9.sh`, the SRT, `README.md`, and both manifests)
  and `cinematic-universe/tools/chapter_bridge.py`.
- Video binaries are NOT in Git. Per the directive, they were delivered to Michael as direct downloads in the Claude chat
  "Who Got Your Back" on 2026-12-24 under the exact filenames above. They still need an approved shared storage
  location (Drive, R2 or similar); Claude did not pick a paid or new storage service.

TESTS ACTUALLY RUN AND RESULTS:
- ffprobe on all outputs: durations, resolutions and codecs as listed. PASS.
- SHA-256 and byte counts via `tools/audit_media.py`. PASS.
- Audio integrity: the 9:16 master's audio was compared byte for byte with the Screening Story source audio
  (stream copy) and is identical for its whole length. It ends 13 ms before the source audio, at the 309.8 s cut. PASS. The audio is not re-encoded, so sync is inherited.
  The song ends at 300.8 s, and the final ~9 s are the silent end card, the same as the source.
- Loudness (ebur128): -15.7 LUFS integrated. No black segments of 0.5 s or more (blackdetect). PASS.
- Visual check: a 15-frame contact sheet across the 9:16 master, and 3 frames of the 16:9.
  The opening shows no wrong faces, all 7 theater cutaways land on "Who got your back?",
  the 5 story stills carry lyrics, and the end card is intact. PASS (reviewed by Claude only).
- Builder test: a 45-second test render matched the frames of the v4 previously approved by Michael. PASS.
- Bridge: a 7.2 s render with correct video and audio lengths; frames inspected. PASS.
- NOT run: an independent reviewer pass, playback on real devices, or a caption-accessibility review of the burned-in lyrics.

SECURITY REVIEW:
- The scripts read local files only. They make no network calls, use no secrets, and refuse to overwrite their inputs.
  No deployment was made and no paid service was used.

QUALITY GRADE: A− for the 9:16 master.
- Deductions: the theater room is the other builder's fixed footage, so it gives only one camera angle;
  the story stills are AI images seen from behind; no independent review yet.
B+ for the 16:9: it uses a blurred fill, not a true widescreen redesign.

DECISIONS WAITING ON MICHAEL:
1. Upload the two Who Am I? Guessing Game MP4s, so Claude can finish the Chapter 1 → 2 bridge.
2. Choose the shared storage location for the video masters.
3. Accept the blurred-fill 16:9, or ask for a scene-filled widescreen redesign.

STATUS: PARTIALLY COMPLETE. Chapter One masters are done and self-verified. The Chapter 2 link is blocked on the Who Am I? files.

## Update 2026-12-24 (later): scene-filled 16:9 (approved by Michael: "Ok Do it")
- New file `MP_WGYB_Ch1_Screening_Story_v4_16x9_SceneFill.mp4`: 168,675,702 B, 309.800 s, 1920x1080 h264/aac,
  SHA-256 363652f5bfed04c63d81f95984f6da12da896ffdc53e65a2dc67874a77ffbb77.
  Built with `chapter1_who_got_your_back/make_16x9_scenefill.sh` and `wide_assets/`.
- Method: the full 9:16 picture stays centred and is never cropped or stretched. Each side extends that frame's
  own edge colours, blended with a heavily blurred mirror of the nearby scene (blurred enough that mirrored text
  can't be read), shaded toward the outer edge, and joined with a 28 px feather so there is no seam.
- Tests actually run: ffprobe; SHA-256; blackdetect (0 black segments); audio stream copied from the 9:16 master;
  frames checked at 4, 10, 28, 60, 110.5, 143, 150, 250, 300 and 301 s. Reviewed by Claude only:
  NOT INDEPENDENTLY REVIEWED.
- Grade: A− (up from B+ for the blurred fill). Deduction: the sides are an extension of the scene, not newly
  drawn widescreen scenery.
- The blurred-fill 16:9 is kept as an earlier version, not deleted.
