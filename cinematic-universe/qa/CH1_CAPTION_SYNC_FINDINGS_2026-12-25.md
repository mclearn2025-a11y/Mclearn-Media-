# Chapter One — caption sync findings (Claude, this session, 2026-12-25)
Status: **HOLD** — the v5 masters should not be approved until the lyrics are retimed.

## Where the 79-cue RETIMED_DRAFT came from
`MP_WGYB_Ch1_v5_English_v3_RETIMED_DRAFT.srt` and the "17 of 44 vs 70 of 79" speech-recognition test were made in a **different Claude chat** ("Video series code package", https://claude.ai/chat/d6e34795-5c56-3aa3-a736-36ef075d1ae4).
- That file is **not in this chat**, and this chat cannot open another chat's files.
- This chat also has no speech recognition (no network for model downloads), so it can't redo that test.
- Michael needs to download the SRT from that chat and attach it here, or send it to ChatGPT directly.

## What this session verified (tests actually run)
1. **Audio of v5 = audio the other chat measured.**
   - The other chat measured the song in `mp-who-got-your-back-story-full.mp4` (the obsolete edition, used for audio only).
   - Full-decode cross-correlation against `MP_WGYB_Ch1_Screening_Story_v5_9x16.mp4` at 20, 70, 132, 200 and 260 s: constant offset **+0.021 s**, correlation 0.991–0.996.
   - So that chat's sung times apply to v5 as they are (the 21 ms is codec start delay).
   - The song MP3 `701a3f1a-Who_got_your_back.use.mp3` lines up the same way: +0.021 s, corr 0.989–0.998.
2. **The lyrics burned into the v5 picture are late in the same way as the caption file.**
   - Method: OCR (tesseract) of 620 frames (2 per second) of the v5 9:16 master, matched to the official lyric sheet in Drive ("MP Lyrics — Who Got Your Back (Flow Mix · Remastered)").
   - Full timeline: `v5_burned_lyrics_OCR_timeline.csv`. Faint lines are missed, so this is partial.

   | Line | Burned into v5 picture (OCR) | Sung at, per the other chat's speech recognition | Late by |
   |---|---|---|---|
   | "So tell me" | 1:27–1:39 | 1:25.0–1:26.3 | ~2 s start, lingers ~13 s |
   | "And your prayers echo down empty halls" | 3:01–3:17 | 2:46.3–2:50.0 | ~15 s |
   | "When you fight the world and the war within" | 3:27–3:37 | 2:52.9–2:54.7 | ~34 s |
   | "You ain't asking for gold or a throne to hold" | 3:57–4:05 | 3:38.4–3:43.3 | ~19 s |
   | At 2:12 | "Who got your back when you out here alone" (faint, under the title) | "Everybody cheers when you make that climb" | — |

   This independently shows the picture and the caption file share the same timing. It does **not** independently prove where the vocals are: that still rests on speech recognition plus a human listen.
3. **The words in the main picture don't match the official sheet in places.** For example, the picture shows "On the climb, cheered in the light" at 2:29–2:35, while the sheet and the story-still caption at 2:22 say "Everybody cheers when you make that climb".

## Ten-second human check
`MP_WGYB_Ch1_v5_LISTENING_CHECK_2m00-4m20.mp4`: the v5 picture and sound with a large v5 timecode, 2:00–4:20.
Listen at **2:12**. If "Everybody cheers when you make that climb" is sung there, the drift is confirmed.

## What a fix means (render instructions, non-destructive)
There are three caption layers in v5:
1. **Sidecar captions (YouTube SRT):** replace with the approved retimed SRT. No re-render needed.
2. **Story-still captions** (5 cutaways, 1.8–2.4 s each): rebuild with `wgyb_screening_story_v4.py --srt <approved_retimed.srt> --out MP_WGYB_Ch1_Screening_Story_v6_9x16.mp4`. Then:
   - `append_ending_9x16.sh MP_WGYB_Ch1_Screening_Story_v6_9x16.mp4 <sting_9x16> MP_WGYB_Ch1_Screening_Story_v6_9x16_with_Ending.mp4`
   - `wgyb_16x9_screening_room.py MP_WGYB_Ch1_Screening_Story_v6_9x16.mp4 <sting_16x9> MP_WGYB_Ch1_Screening_Room_v6_16x9.mp4`

   Note: the builder's SRT is on the song+2.375 clock; it adds 6.625 s itself. A retimed file on the v5 clock must be shifted −6.625 s first with `tools/srt_shift_validate.py shift`.
3. **Lyrics baked into the animated music video** (`MP_Who_Got_Your_Back_FINAL_Vertical_1080x1920_1.mp4`, the main picture). This is the big one.
   - They can't be retimed by any script in this repo: the scripts that drew that animation were partly lost when an older workspace reset.
   - Options (Michael to choose):
     - (a) cover the faint lyric line under the title with a soft band and draw correctly timed lyrics on top: same look, one new render;
     - (b) rebuild the animation's lyric layer from the surviving `music_video_graphics_code` scripts plus new ones: larger job;
     - (c) remove the baked lyric line and rely on the corrected sidecar captions.

   Masters are never overwritten: every rebuild gets a new v6 name.

## Not done / NOT RUN
- The speech-recognition comparison: NOT RUN in this session (no model available).
- Comparing the 79-cue retimed draft: NOT RUN (file not in this chat).
- Identifying the "nine remaining questionable captions" from that draft: NOT RUN for the same reason. The other chat named listening points at 3:54–4:03, 4:36–4:50, 3:07 and 3:14.
