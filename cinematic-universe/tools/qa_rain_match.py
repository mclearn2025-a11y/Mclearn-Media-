"""Rain QA: streak density, length and brightness inside the cleaned (reconstructed) pixels vs the untouched sky
in the same rows, sampled through the verse scenes. Usage: qa_rain_match.py TEST.mp4 [TEST2.mp4 ...]"""
import sys, subprocess, numpy as np, cv2
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); import preview_frames as P, ch1_scene_lyric_rebuild as R
from rain_stats import streaks
TS = [t for t in np.arange(80.5, 150, 1.5) if not (R.CHORUS_DST[0] <= t < R.CHORUS_DST[1])]
def outframe(path, t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t - 80:.3f}', '-i', path, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3)
masks = {}
for t in TS:
    src = P.frame(float(t))
    if R.title_on(src): continue
    x0, y0, x1, y1 = R.VERSE['band']; m = R.verse_mask(src[y0:y1, x0:x1], x0, y0)
    if m.sum() < 500: continue
    m = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=5)
    if R.verse_mask.prot is not None: m[R.verse_mask.prot > 0] = 0
    masks[t] = m
for path in sys.argv[1:]:
    ins = [0, 0, [], []]; outs = [0, 0, [], []]
    for t, m in masks.items():
        x0, y0, x1, y1 = R.VERSE['band']; fr = outframe(path, t)[y0:y1, x0:x1]
        g = cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY)
        newtext = cv2.dilate((g > 150).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0   # skip pixels under the new lyric
        th, keep = streaks(g)
        lab = np.zeros(g.shape, np.int32)
        b = (th > 10).astype(np.uint8); n, L, st, _ = cv2.connectedComponentsWithStats(b, 8)
        for c in range(1, n):
            x, y, w, h, a = st[c]
            if h < 8 or h < 2.5 * w: continue
            cy, cx = y + h // 2, x + w // 2
            if newtext[cy, cx]: continue
            tgt = ins if m[cy, cx] else outs
            tgt[1] += 1; tgt[2].append(h); tgt[3].append(th[L == c].mean())
        ins[0] += int(((m > 0) & ~newtext).sum()); outs[0] += int(((m == 0) & ~newtext).sum())
    f = lambda d: f"{d[1] / max(d[0], 1) * 1e5:5.1f} streaks/100k px, length {np.mean(d[2]) if d[2] else 0:4.1f}, lift {np.mean(d[3]) if d[3] else 0:4.1f}"
    print(f"{path.split('/')[-1]}  ({len(masks)} frames)\n   cleaned pixels : {f(ins)}\n   untouched sky  : {f(outs)}")
