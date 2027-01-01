#!/usr/bin/env python3
"""Chapter Two: scan EVERY frame before the reveal for anything a face detector sees.
A hit is not proof of an exposed face (the polygon mask itself can trigger it); every hit
segment is written out as a contact image for a human look. No hits means no detector found a face.
Usage: ch2_prereveal_face_scan.py VIDEO --last-frame N --out DIR
Writes DIR/<name>_scan.json and DIR/<name>_hits.jpg (one frame per hit segment). Refuses to overwrite."""
import argparse, json, pathlib, subprocess as sp, sys
import cv2, numpy as np

ap = argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('--last-frame', type=int, required=True)
ap.add_argument('--out', required=True); ap.add_argument('--models', default=None, help='folder with haarcascade_frontalface_default.xml and haarcascade_profileface.xml (official OpenCV files); default cv2.data'); ap.add_argument('--height', type=int, default=360)
a = ap.parse_args()
out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
stem = pathlib.Path(a.video).stem
js, jpg = out / f'{stem}_scan.json', out / f'{stem}_hits.jpg'
if js.exists() or jpg.exists(): sys.exit(f'REFUSED: {js} exists')
probe = json.loads(sp.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                           '-of', 'json', a.video], capture_output=True, text=True).stdout)['streams'][0]
W0, H0 = probe['width'], probe['height']; H = a.height; W = int(round(W0 * H / H0 / 2)) * 2
md = (a.models.rstrip('/') + '/') if a.models else cv2.data.haarcascades
front = cv2.CascadeClassifier(md + 'haarcascade_frontalface_default.xml')
prof = cv2.CascadeClassifier(md + 'haarcascade_profileface.xml')
if front.empty() or prof.empty(): sys.exit(f'face models not found in {md}')
p = sp.Popen(['ffmpeg', '-v', 'error', '-i', a.video, '-vf', f'scale={W}:{H}', '-frames:v', str(a.last_frame + 1),
              '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=sp.PIPE)
hits = []; n = 0; minsz = max(24, H // 12)
while True:
    buf = p.stdout.read(W * H)
    if len(buf) < W * H: break
    g = np.frombuffer(buf, np.uint8).reshape(H, W)
    boxes = list(front.detectMultiScale(g, 1.15, 6, minSize=(minsz, minsz))) + \
            list(prof.detectMultiScale(g, 1.15, 6, minSize=(minsz, minsz)))
    if boxes: hits.append((n, [list(map(int, b)) for b in boxes]))
    n += 1
p.wait()
segs = []
for f, b in hits:
    if segs and f - segs[-1]['end'] <= 3: segs[-1]['end'] = f; segs[-1]['count'] += 1
    else: segs.append({'start': f, 'end': f, 'count': 1, 'box': b[0]})
res = {'video': a.video, 'frames_scanned': n, 'last_frame_requested': a.last_frame, 'scan_size': [W, H],
       'frames_with_detection': len(hits), 'segments': segs}
if segs:
    tiles = []
    for s in segs[:60]:
        mid = (s['start'] + s['end']) // 2
        raw = sp.run(['ffmpeg', '-v', 'error', '-i', a.video, '-vf', f"select='eq(n\\,{mid})',scale={W}:{H}", '-vsync', '0',
                      '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
        im = np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy()
        x, y, w, h = s['box']; cv2.rectangle(im, (x, y), (x + w, y + h), (0, 0, 255), 2)
        cv2.putText(im, f"f{mid} {mid/30:.2f}s", (4, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 2)
        tiles.append(cv2.resize(im, (int(W * 200 / H), 200)))
    rows = [np.hstack(tiles[i:i + 6] + [np.zeros_like(tiles[0])] * (6 - len(tiles[i:i + 6]))) for i in range(0, len(tiles), 6)]
    cv2.imwrite(str(jpg), np.vstack(rows))
js.write_text(json.dumps(res, indent=1))
print(json.dumps({k: v for k, v in res.items() if k != 'segments'}), 'segments:', len(segs))
