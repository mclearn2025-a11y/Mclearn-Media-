# McLearn Media — Chapter Three Option B: Cinematic Extended Edition

**Approved structure:** 12-second Lexus SUV prelude; full 221.88-second official song; 9.88-second postlude. Conceptual duration **243.76 seconds (4:03.76)**. Video runs 243.7667 seconds at 30 fps to cover the full soundtrack without premature video cutoff.

## Contents
- `I_Cant_Tell_Option_B_Manifest.json`: frame-based provisional 17-scene manifest. It derives from the Gemini timing table pasted into ChatGPT, **not** from the missing original Gemini JSON.
- `build_extended.py`: non-destructive assembly tool. Requires 17 **approved, real** MP4 clips, named `scene_00.mp4` ... `scene_16.mp4`, per aspect ratio.
- `README.md`: instructions and outstanding QA.

## Input layout
```
project/
  audio/I can’t tell (Remastered x2).wav
  approved_16x9/scene_00.mp4 ... scene_16.mp4
  approved_9x16/scene_00.mp4 ... scene_16.mp4
  optional_audio/lexus_dialogue.wav
  optional_audio/teaser.wav
```

## Prerequisites
Python 3.9+, FFmpeg with `libx264`, `aac`, and `ffprobe`. No paid APIs or Python packages.

## Validate inputs, then render (both aspect ratios)
```
python3 build_extended.py --assets ./approved_16x9 --wav './audio/I can’t tell (Remastered x2).wav' --aspect 16x9 --out ./approved_masters/I_Cant_Tell_Extended_16x9_Master.mov --dry-run
python3 build_extended.py --assets ./approved_16x9 --wav './audio/I can’t tell (Remastered x2).wav' --aspect 16x9 --out ./approved_masters/I_Cant_Tell_Extended_16x9_Master.mov --prelude-audio ./optional_audio/lexus_dialogue.wav --teaser-audio ./optional_audio/teaser.wav
python3 build_extended.py --assets ./approved_9x16 --wav './audio/I can’t tell (Remastered x2).wav' --aspect 9x16 --out ./approved_masters/I_Cant_Tell_Extended_9x16_Master.mov --prelude-audio ./optional_audio/lexus_dialogue.wav --teaser-audio ./optional_audio/teaser.wav
```
If separate prelude/teaser audio does not exist, omit those flags; the script generates silence for those sections. The original WAV is read only and not edited. MP4 output uses AAC (encoded from the WAV) for wide playback compatibility; `-c:a copy` of PCM into MP4 is not a reliable universal delivery format. A separate archival PCM-in-MOV version can be produced if required.

## Important QA gates
1. No scene files are supplied in this package. The assembly script **fails** if any required footage is missing. The six Gemini session IDs are motion references, not downloadable approved clips.
2. Song scene durations are **proportionally stretched from Gemini's original 200-second scene 1–15 plan** to fill the 221.88-second soundtrack. These are **provisional**; do not call them lyric-synchronized until checked against the official recording.
3. Gemini's original SRT is not attached. Its 0–221.88 timestamps must **not** be blindly shifted: prelude cues belong in 0–12s, song cues need +12s, and teaser cues belong after the song. Verify every cue against audio before publication.
4. Final character footage must use approved no-glasses reference photos and be reviewed for continuity and visual quality.
5. Verify final output with `ffprobe` and `sha256sum`; independently watch/listen before approval. Never overwrite existing masters or deploy without authorization.
6. Prelude audio is a separate dialogue/ambient file; teaser audio is separate. If supplied audio is longer than its slot, it will be trimmed. **Song audio is never trimmed or time-stretched**.

## Status
Tested end to end with stand-in clips and a stand-in 221.88 s WAV (see v3 changes). NOT tested with real footage or the official WAV. No production deployment or GitHub push.

## Distribution export (added after Gemini Option B handoff)
`export_delivery.py` checks that both source masters exist, are **already natively framed** at 1080×1920 and 1920×1080, and run approximately 243.76 seconds. It refuses to overwrite existing outputs. The script then makes compatible H.264/AAC MP4 delivery copies and writes a two-entry checksum ledger plus JSON ffprobe report.

```
python3 export_delivery.py --input-dir ./approved_masters --output-dir ./delivery --dry-run
python3 export_delivery.py --input-dir ./approved_masters --output-dir ./delivery
```

Expected source filenames: `I_Cant_Tell_Extended_9x16_Master.mov` and `I_Cant_Tell_Extended_16x9_Master.mov` (`.mkv` also works). **Do not** substitute a cropped widescreen master for the native vertical version. This export tool carries over any caption track in the master; it does not retime captions or assemble scenes. Source master audio must already contain the separate prelude, full song, and postlude. No final master files were available at the time of writing; the script was tested on stand-in masters, not on final video.

## Captions (v3)
```
python3 make_captions.py --prelude P.srt --song S.srt --song-clock own --teaser T.srt --teaser-clock own --out captions_full.srt
```
Use `own` for a file that starts at 0:00 of its section, `full` for one already on the 4:03.76 timeline (such as `..._Song_Shifted_12s.srt`). Then add `--srt captions_full.srt` to the build. The builder also saves a matching .srt beside the video. Captions are a switchable track, not burned in.

## Test it yourself
`python3 test_slates.py` runs the whole workflow on stand-in clips. To test another version: `python3 test_slates.py --scripts FOLDER --master mkv`.

## v3 changes (Claude engineering review, 2026-12-24), by audit requirement
1. WAV: SHA-256 checked before and after each build. A .mov master holds the 16-bit/48 kHz song sample for sample.
2. Song boundary: already correct in v2, now proven by test. The song ends at 233.880s, uncut; the scene cut lands 13 ms earlier, under half a frame. A 6,657th song frame is NOT needed and would add a frame to the total.
3. Captions: `make_captions.py` joins real files, blocks double shifting and overlaps; `--srt` now puts them in the video.
4. Native footage: wrong-shaped clips are refused and nothing is cropped. Small clips give a warning. Code cannot tell whether a correctly shaped clip was cropped earlier; that needs a signed-off visual review.
5. No overwriting: outputs, caption copies, checksum list and probe report are all protected. The exporter refuses masters without captions unless `--no-captions` is passed.
6. Also fixed: a clip one frame short used to slide every later scene; the builder's .mp4 did not fit the exporter's .mkv; the picture was compressed twice.
The manifest is unchanged from v2. It is derived from Gemini's scene table, not Gemini's original JSON.
