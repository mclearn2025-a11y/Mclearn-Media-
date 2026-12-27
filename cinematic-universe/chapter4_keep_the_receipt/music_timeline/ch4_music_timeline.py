"""Music-locked timeline for a recording: tempo, beat and bar grid, energy curve, likely section changes.
Pure numpy/scipy (no librosa). Usage: python ch4_music_timeline.py SONG.mp3 OUT_PREFIX
Writes OUT_PREFIX_timeline.json, OUT_PREFIX_beats.csv, OUT_PREFIX_sections.csv and OUT_PREFIX_energy.png.
Beat and section times are measured from the audio; they are a cutting grid, not lyric timing."""
import sys, json, csv, subprocess, numpy as np
from scipy.signal import find_peaks, medfilt
from scipy.ndimage import gaussian_filter1d
SR, HOP, NFFT = 22050, 512, 2048
f, out = sys.argv[1], sys.argv[2]
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
dur = len(x) / SR
win = np.hanning(NFFT).astype(np.float32)
nfr = 1 + (len(x) - NFFT) // HOP
S = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x, NFFT)[::HOP][:nfr] * win, axis=1)).astype(np.float32)
fps = SR / HOP; t = (np.arange(nfr) * HOP + NFFT / 2) / SR          # frame time = window centre
# mel-ish log bands
freqs = np.fft.rfftfreq(NFFT, 1 / SR); edges = np.geomspace(40, 11000, 41)
B = np.stack([S[:, (freqs >= edges[i]) & (freqs < edges[i + 1])].sum(1) for i in range(40)], 1)
L = np.log1p(B * 10)
flux = np.maximum(np.diff(L, axis=0, prepend=L[:1]), 0).sum(1); flux = flux - gaussian_filter1d(flux, fps * 0.5); flux = np.maximum(flux, 0)
# tempo by autocorrelation of onset strength, 70-180 BPM, prefer 90-140
ac = np.correlate(flux, flux, 'full')[len(flux) - 1:]
lags = np.arange(len(ac)) / fps; bpm_axis = 60 / np.maximum(lags, 1e-9)
cand = (bpm_axis > 70) & (bpm_axis < 180)
w = np.exp(-0.5 * ((np.log2(bpm_axis / 115)) / 0.6) ** 2)
k = np.argmax(np.where(cand, ac * w, 0)); period = lags[k]
# refine period with parabolic peak
if 1 <= k < len(ac) - 1:
    a, b, c = ac[k - 1], ac[k], ac[k + 1]; period = (k + 0.5 * (a - c) / (a - 2 * b + c + 1e-9)) / fps
bpm = 60 / period
# beat phase: dynamic programming beat tracker (Ellis 2007 style)
tight = 100; P = int(round(period * fps)); score = flux.copy(); back = np.full(len(flux), -1)
for i in range(len(flux)):
    lo, hi = i - 2 * P, i - P // 2
    if hi <= 0: continue
    j = np.arange(max(lo, 0), hi); pen = -tight * (np.log((i - j) / P)) ** 2
    m = np.argmax(score[j] + pen); score[i] = flux[i] + score[j][m] + pen[m]; back[i] = j[m]
i = int(np.argmax(score[-2 * P:]) + len(score) - 2 * P); beats = []
while i >= 0: beats.append(i); i = back[i]
beats = t[np.array(beats[::-1])]
# calibrate the grid phase against sharp drum onsets measured on a fine (3 ms) envelope
from scipy.signal import butter, sosfilt
hp = np.abs(sosfilt(butter(2, [60, 6000], 'band', fs=SR, output='sos'), x)); envf = gaussian_filter1d(hp, SR * 0.003)[::64]; ffps = SR / 64
onf = np.maximum(np.diff(envf, prepend=envf[0]), 0); pkf, _ = find_peaks(onf, height=np.percentile(onf, 95), distance=int(ffps * 0.07)); ot = pkf / ffps
offs = np.arange(-period / 2, period / 2, 0.005)
hits = [np.mean(np.min(np.abs(ot[None, :] - (beats[(beats > 5) & (beats < dur - 5)] + o)[:, None]), 1) < 0.035) for o in offs]
grid_offset = float(offs[int(np.argmax(hits))]); beats = beats + grid_offset
# downbeats: choose the bar phase (of 4) with most low-band energy
low = gaussian_filter1d(L[:, :10].sum(1), 2); bi = np.clip((beats * fps).astype(int), 0, len(low) - 1)
phase = int(np.argmax([low[bi[p::4]].mean() for p in range(4)])); bars = beats[phase::4]
# energy (loudness) curve, 0.5 s
rms = np.sqrt(gaussian_filter1d((x[:len(x) // HOP * HOP].reshape(-1, HOP) ** 2).mean(1), fps * 0.5)); db = 20 * np.log10(rms + 1e-6)
# section novelty: self-similarity on bar-averaged spectra, checkerboard kernel; snap to bars
bar_idx = (bars * fps).astype(int); feats = []
for a, b in zip(bar_idx, list(bar_idx[1:]) + [len(L)]):
    v = L[a:b].mean(0); feats.append(v / (np.linalg.norm(v) + 1e-9))
F = np.array(feats); Ssm = F @ F.T; K = 4; ker = np.kron(np.array([[1, -1], [-1, 1]]), np.ones((K, K)))
nov = np.zeros(len(F))
for i in range(K, len(F) - K): nov[i] = (Ssm[i - K:i + K, i - K:i + K] * ker).sum()
nov = np.maximum(nov, 0); pk, _ = find_peaks(nov, distance=4, height=np.percentile(nov, 60))
bounds = [0.0] + [float(bars[p]) for p in pk] + [dur]
secs = []
for a, b in zip(bounds, bounds[1:]):
    m = (t >= a) & (t < b); e = float(np.median(db[:len(t)][m[:len(db)]])) if m.any() else -60
    secs.append({"start": round(a, 2), "end": round(b, 2), "bars": int(round((b - a) / (4 * period))), "median_level_db": round(e, 1)})
lv = np.array([s["median_level_db"] for s in secs]); hi_thr = np.percentile(lv, 66); lo_thr = np.percentile(lv, 33)
for s in secs: s["energy"] = "high" if s["median_level_db"] >= hi_thr else ("low" if s["median_level_db"] <= lo_thr else "mid")
res = {"file": f, "duration_s": round(dur, 3), "tempo_bpm": round(float(bpm), 2), "beat_period_s": round(float(period), 4),
       "beats": [round(float(b), 3) for b in beats], "bars_downbeats": [round(float(b), 3) for b in bars],
       "sections_measured": secs, "frames_at_30fps": int(round(dur * 30)), "grid_phase_calibration_s": round(grid_offset, 3),
       "note": "Measured from the audio. Section labels (verse/chorus) are NOT assigned: no lyrics or speech recognition available. Energy = relative loudness."}
json.dump(res, open(out + "_timeline.json", "w"), indent=1)
with open(out + "_beats.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["beat", "time_s", "frame_30fps", "downbeat"]); ds = set(np.round(bars, 3))
    for n, b in enumerate(beats, 1): w.writerow([n, f"{b:.3f}", int(round(b * 30)), "yes" if round(float(b), 3) in ds else ""])
with open(out + "_sections.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["section", "start_s", "end_s", "start_m:ss", "bars", "energy", "median_level_db", "start_frame_30fps"])
    for n, s in enumerate(secs, 1): w.writerow([n, s["start"], s["end"], f"{int(s['start'] // 60)}:{s['start'] % 60:04.1f}", s["bars"], s["energy"], s["median_level_db"], int(round(s["start"] * 30))])
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(14, 3.2), dpi=110); ax.plot(t[:len(db)], db[:len(t)], lw=.8, color="#1f6f8b")
for s in secs: ax.axvline(s["start"], color="#d8a640", lw=1.2)
ax.set_xlim(0, dur); ax.set_xlabel("seconds"); ax.set_ylabel("level (dB)"); ax.set_title(f"{f.split('/')[-1]}: {bpm:.1f} BPM, {len(secs)} measured sections (gold lines)")
fig.tight_layout(); fig.savefig(out + "_energy.png")
print(f"{f}: {dur:.2f}s, {bpm:.2f} BPM, {len(beats)} beats, {len(bars)} bars, {len(secs)} sections")
for s in secs: print("  ", s)
