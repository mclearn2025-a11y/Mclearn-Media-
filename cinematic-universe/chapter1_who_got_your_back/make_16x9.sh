#!/bin/sh
# Widescreen (16:9) release from the 9:16 master: full vertical frame, centred and never cropped
# or stretched, over a blurred, darkened copy of itself. Usage: make_16x9.sh IN_9x16.mp4 OUT_16x9.mp4
set -e
[ "$1" = "$2" ] && { echo "refusing to overwrite input"; exit 1; }
[ -e "$2" ] && { echo "refusing to overwrite: $2"; exit 1; }
ffmpeg -n -nostdin -v error -stats -i "$1" -filter_complex \
 "[0:v]split[a][b];[a]scale=480:-2,crop=480:270,boxblur=18:2,eq=brightness=-0.12:saturation=0.85,scale=1920:1080,setsar=1[bg];[b]scale=-2:1080,setsar=1[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p[v]" \
 -map "[v]" -map 0:a -c:a copy -c:v libx264 -preset medium -crf 18 -maxrate 10M -bufsize 20M \
 -movflags +faststart "$2"
