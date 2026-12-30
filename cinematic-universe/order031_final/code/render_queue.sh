#!/usr/bin/env bash
# Order 031 render queue (McLearn Media). New files only (-n); originals untouched.
set -euo pipefail
O=/home/claude/o31/out; B=/home/claude/o31/build
C3=/home/claude/o31/ch3build/delivery/MP_Ch3_I_Cant_Tell_71shot_OFFICIAL_LYRICS_16x9_1080p.mp4
A4=/home/claude/o29/align/ch4.mp3   # Version A, SHA-256 2c245bbc..., 212.52 s
P=/home/claude/o23/plates
cp -n $C3 $O/ch3/
# Ch3 vertical: full-frame cinematic fill (blurred cover background + full 16:9 picture at 1080 wide, slightly enlarged), audio copied bit-exact
ffmpeg -v error -n -i $C3 -filter_complex "[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:2,eq=brightness=-0.12:saturation=0.9[bg];[b]scale=1400:-2:flags=lanczos,crop=1080:788[fg];[bg][fg]overlay=0:(H-h)/2,format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 19 -maxrate 14M -bufsize 28M -profile:v high -level 4.1 -c:a copy -movflags +faststart -metadata title="I Can't Tell (Remastered x2) - Chapter Three 9:16" -metadata publisher="McLearn Media" $O/ch3/MP_Ch3_I_Cant_Tell_71shot_OFFICIAL_LYRICS_9x16_1080x1920.mp4
echo CH3V_DONE
for S in 16x9 9x16; do
 ffmpeg -v error -n -i $P/ch4_plate_$S.mp4 -i $A4 -map 0:v -map 1:a -vf "ass=$B/ch4_official_$S.ass" -c:v libx264 -preset veryfast $( [ $S = 16x9 ] && echo "-b:v 14M" || echo "-crf 18 -maxrate 14M -bufsize 28M" ) -profile:v high -pix_fmt yuv420p -c:a aac -b:a 320k -shortest -movflags +faststart -metadata title="Words Don't Weigh What Actions Owe - Chapter Four ($S, official lyrics)" -metadata artist="MP" -metadata publisher="McLearn Media" $O/ch4/MP_Ch4_Words_Dont_Weigh_OFFICIAL_LYRICS_${S}.mp4
 echo CH4_${S}_DONE
done
# phone copies
m(){ ffmpeg -v error -n -i "$1" -vf "scale=$3:flags=lanczos" -c:v libx264 -preset veryfast -crf 23 -maxrate 4M -bufsize 8M -profile:v high -level 4.0 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$2"; }
m $O/ch3/MP_Ch3_I_Cant_Tell_71shot_OFFICIAL_LYRICS_16x9_1080p.mp4 $O/ch3/MP_Ch3_I_Cant_Tell_16x9_mobile_720p.mp4 1280:720
m $O/ch3/MP_Ch3_I_Cant_Tell_71shot_OFFICIAL_LYRICS_9x16_1080x1920.mp4 $O/ch3/MP_Ch3_I_Cant_Tell_9x16_mobile_720x1280.mp4 720:1280
m $O/ch4/MP_Ch4_Words_Dont_Weigh_OFFICIAL_LYRICS_16x9.mp4 $O/ch4/MP_Ch4_Words_Dont_Weigh_16x9_mobile_720p.mp4 1280:720
m $O/ch4/MP_Ch4_Words_Dont_Weigh_OFFICIAL_LYRICS_9x16.mp4 $O/ch4/MP_Ch4_Words_Dont_Weigh_9x16_mobile_720x1280.mp4 720:1280
echo QUEUE_DONE
