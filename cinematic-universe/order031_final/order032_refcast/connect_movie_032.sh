#!/usr/bin/env bash
# Connected movie, Order 031: one uniform re-encode (no stream-copy mismatches). New file only.
# Usage: connect_movie_031.sh 16x9|9x16
set -euo pipefail
S=$1; O=/home/claude/o31/out
if [ $S = 16x9 ]; then WH=1920:1080; C2=/home/claude/o20/out/ch2/MP_Ch2_Who_Am_I_Lyric_16x9_v2.mp4; C3=$O/ch3/MP_Ch3_I_Cant_Tell_71shot_REFCAST_OFFICIAL_LYRICS_16x9_1080p.mp4; C4=$O/ch4/MP_Ch4_Words_Dont_Weigh_OFFICIAL_LYRICS_16x9.mp4
else WH=1080:1920; C2=/home/claude/o20/out/ch2/MP_Ch2_Who_Am_I_Lyric_9x16_v2.mp4; C3=$O/ch3/MP_Ch3_I_Cant_Tell_71shot_REFCAST_OFFICIAL_LYRICS_9x16_1080x1920_v2.mp4; while [ ! -f $O/ch3/.refv2_done ]; do sleep 15; done; C4=$O/ch4/MP_Ch4_Words_Dont_Weigh_OFFICIAL_LYRICS_9x16.mp4; fi
T=/home/claude/o20/out/ch2/transitions/MP_Ch2_to_Ch3_Transition_$S.mp4
# Trim every segment's audio to its exact picture length (AAC end-padding otherwise accumulates across joins: measured +35/+45 ms in v2)
D=(); for f in $C2 $T $C3 $C4; do D+=($(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 $f)); done
F=""; for i in 0 1 2 3; do F="$F[$i:v]scale=$WH:flags=lanczos,setsar=1,fps=30,format=yuv420p[v$i];[$i:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:${D[$i]},apad=whole_dur=${D[$i]},asetpts=N/SR/TB[a$i];"; done
ffmpeg -v error -n -i $C2 -i $T -i $C3 -i $C4 -filter_complex "${F}[v0][a0][v1][a1][v2][a2][v3][a3]concat=n=4:v=1:a=1[v][a]" -map "[v]" -map "[a]" \
  -c:v libx264 -preset veryfast -b:v 4000k -maxrate 5500k -bufsize 11M -profile:v high -c:a aac -b:a 192k -movflags +faststart \
  -metadata title="The Weight of Truth - Chapters 2-4 connected ($S)" -metadata artist="Michael McLaurin and MP" -metadata publisher="McLearn Media" \
  $O/connected/MP_Weight_of_Truth_Ch2-Ch4_Connected_${S}_v4.mp4
echo CONNECT_${S}_DONE
