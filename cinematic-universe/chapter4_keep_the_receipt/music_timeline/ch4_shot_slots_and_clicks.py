"""From a *_timeline.json: (1) a 36-shot cutting sheet with every cut on a downbeat, shared across the measured
sections in proportion to their length; (2) a click-check MP3 (song + tick on each beat, higher tick on downbeats)
so the grid can be checked by ear. Usage: python ch4_shot_slots_and_clicks.py PREFIX SONG.mp3 [N_SHOTS]"""
import sys, json, csv, subprocess, numpy as np
pre, song = sys.argv[1], sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 36
T = json.load(open(pre + "_timeline.json")); bars = np.array(T["bars_downbeats"]); dur = T["duration_s"]; secs = T["sections_measured"]
# shots per section proportional to length, at least 1, total N (largest remainder)
L = np.array([s["end"] - s["start"] for s in secs]); raw = L / L.sum() * N; n = np.maximum(1, np.floor(raw).astype(int))
while n.sum() > N: j = np.argmax(np.where(n > 1, n - raw, -9)); n[j] -= 1
while n.sum() < N: j = np.argmax(raw - n); n[j] += 1
rows = []; k = 1
for s, cnt in zip(secs, n):
    inb = bars[(bars >= s["start"] - 0.05) & (bars < s["end"] - 0.05)]
    cuts = [s["start"]] + ([float(inb[int(round(i * len(inb) / cnt))]) for i in range(1, cnt)] if len(inb) >= cnt else
                           [s["start"] + (s["end"] - s["start"]) * i / cnt for i in range(1, cnt)]) + [s["end"]]
    for a, b in zip(cuts, cuts[1:]):
        rows.append({"shot": k, "start_s": round(a, 3), "end_s": round(b, 3), "length_s": round(b - a, 2), "start_frame_30fps": int(round(a * 30)),
                     "end_frame_30fps": int(round(b * 30)), "measured_section": secs.index(s) + 1, "energy": s["energy"],
                     "gemini_shot_id": "", "lyric_reference": "", "asset_file": "", "camera_move": ""}); k += 1
with open(pre + "_36_shot_cutting_sheet.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
assert len(rows) == N and abs(rows[-1]["end_s"] - dur) < 0.01 and all(abs(r["start_s"] - p["end_s"]) < 1e-6 for p, r in zip(rows, rows[1:]))
# click check
SR = 48000
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', song, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
def tick(freq, ms=35, amp=0.35):
    tt = np.arange(int(SR * ms / 1000)) / SR; return (np.sin(2 * np.pi * freq * tt) * np.exp(-tt * 90) * amp).astype(np.float32)
lo, hi = tick(1500), tick(2600, amp=0.45); ds = set(np.round(bars, 3))
for b in T["beats"]:
    c = hi if round(b, 3) in ds else lo; i = int(b * SR)
    if i + len(c) < len(x): x[i:i + len(c)] += c[:, None]
x = np.clip(x * 0.8, -1, 1)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'libmp3lame', '-b:a', '160k', pre + "_BEAT_CLICK_CHECK.mp3"], input=x.tobytes(), check=True)
print(pre, len(rows), "shots; lengths", min(r["length_s"] for r in rows), "-", max(r["length_s"] for r in rows), "s; click file written")
