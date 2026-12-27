# Order 019: Chapter One v6 full-song package
- `video/MP_WGYB_Ch1_v5_vs_v6_FULL_SideBySide.mp4`: v5 on the left, v6 on the right, with the provisional sung line underneath. **Start here.**
- The two v6 candidates are sent as separate files (see QA_REPORT.md for checksums).
- `captions/`: the editable cues the renderer reads (change a time or word, re-render), the listening table, the subtitle ticker, the lyric sheet PDF.
- `source/`: renderer, full-song cut list, scene measurements, part/edition build scripts, 16:9 builder, ending script.
  Re-render a stretch: `python ch1_scene_lyric_rebuild.py --segs ch1_full_cutlist.json --cues ../captions/ch1_cues_FULL_SONG_PROVISIONAL.json --start 150 --end 225 --out part_3.mp4`
- `qa/`: lyric-check log and per-frame render logs. `images/`: contact sheet, cut-list preview, player screenshots.
- `screening_room/`: the player plus `library_v6_full_length.json` (put the two v6 files in media/ch1v6/ as ch1_wide.mp4 and ch1_vertical.mp4).
