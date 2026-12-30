# Order 032: owner reference cast in Chapter Three (2026-12-30)
Owner direction: the eight recovered "I Can't Tell" character scenes (3-01 … 3-08, from `McLearn_CH3_Recovered_Original_Characters.zip`) are the image reference for the movie.

| Ref | Scene | Status in the 71-shot cut |
|---|---|---|
| 3-01 | Michael and MP in SUV | **NEW**: replaces `cabin_new` in shots 1–2 (0:03.2–0:10.0). Michael framed for his line, MP for his |
| 3-02 | Michael, gold-mask gallery | **NEW**: replaces `A6` at 0:45.76 ("Smile for the cam with they mask up"). Removes the mismatched younger face at 0:47 |
| 3-03 | Michael, rainy street | **NEW**: replaces `A2` at 0:25.0 ("But when I really look around… / I can't tell") |
| 3-04 | MP close-up in rain | already in the cut, `A9` at 0:58.98 |
| 3-05 | Michael, quiet reflection | already in the cut, `E5` at 2:40.08 |
| 3-06 | Michael and MP in crowd | already in the cut, `F7` at 3:21.6 |
| 3-07 | Michael and MP at table | already in the cut, `F3` at 3:57.07 (Chapter Four hand-off) |
| 3-08 | MP, mirror reflection | already in the cut, `B4` at 1:12.68 |

Prep (sources are 617×414): `ffmpeg -i CH3-0N.png -vf "scale=2880:-2:flags=lanczos,unsharp=5:5:0.6:5:5:0.0" -q:v 2 plates/ref0N.jpg`
Build: `python3 build_1080_official_REFCAST.py --reference-video Ch3_effects_exact.mp4`. Only segments 001, 002, 006 and 010 re-render; the other 67 shots, all timing and the soundtrack are unchanged (7,313 frames; audio SHA256=f9b0506f…).
Vertical: `bash ch3_vertical_refcast_v2.sh` (speaker-following crop in the SUV: x=0 for Michael 3.2–6.6 s, x=840 for MP 6.6–10.0 s).
Connected: `bash connect_movie_032.sh 16x9|9x16` (audio trimmed per segment, 4 Mb/s to stay under the 400 MB delivery limit).
Faces still to regenerate from the owner reference (not in the recovered set): 1:15 (B5), 1:24 (C1), 2:12 (D3), 3:19 (F6). These are side characters, or a lead in a different style.
