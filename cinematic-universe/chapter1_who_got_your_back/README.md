# Chapter One — "Who Got Your Back?" (Screening Story v4)

This folder holds the reproducible build for the Chapter One masters. The video binaries are not kept in Git; their checksums are in `RELEASE_MANIFEST_2026-12-24.csv`.

## Inputs
Exact hashes are in `SOURCE_INPUTS_MANIFEST_2026-12-24.csv`.
- `MP_Who_Got_Your_Back_The_Screening_Story.mp4`: the theater footage and the song
- `MP_Who_Got_Your_Back_FINAL_Vertical_1080x1920_1.mp4`: the animated music video, which is the main shot
- `images/` with `table.png`, `mp_back.png`, `michael_back.png`, `front.png` and `signing.png`, taken from the
  Signing Edition production kit zip (SHA-256 45c3bd3b591fc68f72c1d46f58395558e36bc22a529b0808ff7069cb832de6b4)
- `MP_Who_Got_Your_Back_English.srt` (in this folder)

Excluded on purpose: `mp-who-got-your-back-story-full.mp4`, the October silhouette edition, which is obsolete.

## Current masters (v5)
- `MP_WGYB_Ch1_Screening_Story_v5_9x16.mp4`: `append_ending_9x16.sh v4_9x16 sting_9x16 out`
- `MP_WGYB_Ch1_Screening_Room_v5_16x9.mp4`: `python wgyb_16x9_screening_room.py v4_9x16 sting_16x9 out` (about 17 min)
- Ending stings: `python ch1_to_ch2_teaser.py 9x16|16x9 out.mp4` (about 10 s each)
- Captions and release metadata: `captions/`

## Build (v4 and earlier tools)
```
python wgyb_screening_story_v4.py                       # 9:16 master, about 11 min on 2 cores
./make_16x9_scenefill.sh MP_WGYB_Ch1_Screening_Story_v4_9x16.mp4 MP_WGYB_Ch1_Screening_Story_v4_16x9_SceneFill.mp4 wide_assets   # preferred 16:9, about 20 min
./make_16x9.sh MP_WGYB_Ch1_Screening_Story_v4_9x16.mp4 MP_WGYB_Ch1_Screening_Story_v4_16x9.mp4   # older blurred-fill 16:9, kept for the record
python ../tools/chapter_bridge.py --prev MP_WGYB_Ch1_Screening_Story_v4_9x16.mp4 \
    --next <Who_Am_I_9x16.mp4> --number TWO --title "WHO AM I?" --line "Everyone has a guess." \
    --out MP_Bridge_Ch1_to_Ch2_9x16.mp4
```
Requires Python 3.9+, Pillow, and ffmpeg with libx264 and libass.

## Shot structure (story clock)
| Time | Shot |
|---|---|
| 0:00–0:09 | Table opening (no faces) with the caption boxes |
| 0:09, 0:27, 1:50, 2:05, 3:26, 3:39, 4:34 | Theater cutaways, on the beat, at "Who got your back?" |
| 0:37, 1:37, 2:22, 3:17, 5:00 | Story stills with MP's lyrics |
| everything else | The animated music video, full frame, ending on its McLearn Media end card |
