#!/bin/bash
cd /home/claude/ch1full
M=MP_WGYB_Ch1_FULL_rebuilt_master_9x16_noending.mp4
sh /home/claude/cu_work/append_ending_9x16.sh $M /home/claude/release/ending/MP_Ch1_to_Ch2_Ending_Sting_9x16.mp4 MP_WGYB_Ch1_v6_FULL_9x16_CANDIDATE.mp4 > e916.log 2>&1; echo "916 exit $?" >> editions_status.txt
python3 /home/claude/cu_work/wgyb_16x9_screening_room.py $M /home/claude/release/ending/MP_Ch1_to_Ch2_Ending_Sting_16x9.mp4 MP_WGYB_Ch1_v6_FULL_16x9_CANDIDATE.mp4 --remap "99.6=92.6,144.6=132.1,199.6=168.5,235.6=218.5,271.6=234.6" > e169.log 2>&1; echo "169 exit $?" >> editions_status.txt
echo DONE >> editions_status.txt
