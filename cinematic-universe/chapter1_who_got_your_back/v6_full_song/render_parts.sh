#!/bin/bash
cd /home/claude/ch1full
R=/home/claude/cu_work/ch1_scene_lyric_rebuild.py
run(){ python3 $R --segs ch1_full_cutlist.json --cues ch1_cues_FULL_SONG_PROVISIONAL.json --start $1 --end $2 --out parts/part_$3.mp4 > parts/part_$3.log 2>&1; echo "part $3 exit $?" >> parts/status.txt; }
run 6.625 80 1 & run 80 150 2 & wait
run 150 225 3 & run 225 300 4 & wait
echo ALLDONE >> parts/status.txt
