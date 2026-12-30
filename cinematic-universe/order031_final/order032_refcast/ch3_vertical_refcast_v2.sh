#!/usr/bin/env bash
# Ch3 vertical v2: picture at full 1080 height (center 1080x1080 of the clean 16:9 master) on a blurred fill,
# official lyrics laid out for vertical below the picture. Audio copied bit-exact.
set -euo pipefail
C=/home/claude/o31/ch3vsrc_ref/delivery/MP_Ch3_VERTICAL_SOURCE_REFCAST_16x9.mp4; O=/home/claude/o31/out/ch3; A=/home/claude/o31/build/ch3_71shot_official_9x16_v3.ass
ffmpeg -v error -n -i $C -filter_complex "[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=26:2,eq=brightness=-0.16:saturation=0.85[bg];[b]crop=1080:1080:x='if(between(t,3.2,6.6),0,if(between(t,6.6,10.0),840,420))':y=0[fg];[bg][fg]overlay=0:(H-h)/2-60,ass=$A,format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 19 -maxrate 14M -bufsize 28M -profile:v high -level 4.1 -c:a copy -movflags +faststart -metadata title="I Can't Tell (Remastered x2) - Chapter Three 9:16 v4 refcast" -metadata publisher="McLearn Media" $O/MP_Ch3_I_Cant_Tell_71shot_REFCAST_OFFICIAL_LYRICS_9x16_1080x1920_v2.mp4
ffmpeg -v error -n -i $O/MP_Ch3_I_Cant_Tell_71shot_REFCAST_OFFICIAL_LYRICS_9x16_1080x1920_v2.mp4 -vf scale=720:1280:flags=lanczos -c:v libx264 -preset veryfast -crf 23 -maxrate 4M -bufsize 8M -profile:v high -level 4.0 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart $O/MP_Ch3_I_Cant_Tell_REFCAST_9x16_mobile_720x1280_v2.mp4
touch $O/.refv2_done; echo REFV2_DONE
