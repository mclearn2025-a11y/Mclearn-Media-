#!/usr/bin/env python3
"""Chapter One Option D controlled test: re-edit the ORIGINAL animation picture so its scenes land on the vocal.
Window: v5 1:20-2:30. Audio = the untouched v5 soundtrack for the same window. Originals are only read.
Segment map (v5 clock; the animation file runs 6.625 s earlier, so src_mv = src_v5 - 6.625):"""
import subprocess, json, sys
VID = "/mnt/user-data/uploads/MP_Who_Got_Your_Back_FINAL_Vertical_1080x1920_1.mp4"
V5 = "/home/claude/release/MP_WGYB_Ch1_Screening_Story_v5_9x16.mp4"
OFF, W0, W1 = 6.625, 80.0, 150.0
# (name, src_start_v5, src_end_v5, dst_start_v5, dst_end_v5)
SEG = [("verse 1 end", 80.00, 85.88, 80.00, 85.10),
       ("'So tell me' (trimmed from 14.5 s to the 1.2 s it is sung)", 85.88, 87.08, 85.10, 86.30),
       ("pre-chorus scene ('When the lights go low' ... 'Who you calling now?')", 100.38, 109.80, 86.30, 102.00),
       ("chorus scene (from its scene cut to verse 2)", 109.80, 143.60, 102.00, 132.10),
       ("verse 2 start ('Everybody cheers...')", 143.60, 161.50, 132.10, 150.00)]
def main(out):
    f, ins = [], []
    for i, (n, s, e, ds, de) in enumerate(SEG):
        sp = (e - s) / (de - ds)
        ins += ["-ss", f"{s - OFF:.3f}", "-t", f"{e - s + 0.5:.3f}", "-i", VID]
        v = f"[{i}:v]trim=0:{e - s:.3f},setpts=(PTS-STARTPTS)/{sp:.5f}"
        if sp < 0.85: v += ",minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1"   # smooth slow sections
        f.append(v + f",fps=24,trim=0:{de - ds:.3f},setpts=PTS-STARTPTS,format=yuv420p[s{i}]")
    k = len(SEG); ins += ["-ss", f"{W0}", "-t", f"{W1 - W0}", "-i", V5]
    f.append("".join(f"[s{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=0[v]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", ";".join(f), "-map", "[v]", "-map", f"{k}:a",
                    "-t", f"{W1 - W0}", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-b:a", "256k",
                    "-movflags", "+faststart", out], check=True)
    print(json.dumps([{"scene": n, "source_v5": [s, e], "destination_v5": [ds, de], "speed": round((e - s) / (de - ds), 3)} for n, s, e, ds, de in SEG], indent=1))
if __name__ == "__main__":
    main(sys.argv[1])
