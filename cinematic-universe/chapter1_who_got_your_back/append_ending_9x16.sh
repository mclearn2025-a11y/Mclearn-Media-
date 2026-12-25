#!/bin/sh
# Chapter One 9:16 with the Chapter One -> Two ending: the approved v4 master, then a 0.8 s cross-fade
# into the ending sting (ch1_to_ch2_teaser.py 9x16). The master's picture and sound are unchanged up to 309.0 s.
# Usage: append_ending_9x16.sh MASTER_v4_9x16.mp4 STING_9x16.mp4 OUT.mp4
set -e
[ "$1" = "$3" ] || [ "$2" = "$3" ] && { echo "refusing to overwrite an input"; exit 1; }
[ -e "$3" ] && { echo "refusing to overwrite: $3"; exit 1; }
ffmpeg -n -nostdin -v error -stats -i "$1" -i "$2" -filter_complex \
"[0:v]fps=30,setsar=1,format=yuv420p,trim=0:309.8,setpts=PTS-STARTPTS[a];[1:v]fps=30,setsar=1,format=yuv420p[b];\
[a][b]xfade=transition=fade:duration=0.8:offset=309.0[v];\
[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur=309.8[x];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[y];\
[x][y]acrossfade=d=0.8[au]" -map "[v]" -map "[au]" -c:v libx264 -preset medium -crf 18 -maxrate 8M -bufsize 16M \
-pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart "$3"
