#!/usr/bin/env python3
"""
Chapter One v6, Option A: remove the late lyric line baked into the animated music video
(MP_Who_Got_Your_Back_FINAL_Vertical_1080x1920_1.mp4) and draw the line again at the corrected time.
Non-destructive: reads the original, writes a new file.

How
  - Inside the lyric band (top of frame, where verse lines are drawn), bright text pixels are found
    against the local background, dilated, and painted out with OpenCV inpainting (Telea) on every frame.
  - The corrected lyric for each moment (from an SRT on the MUSIC-VIDEO clock) is drawn in the same place
    and style (Lora serif, warm white, centred, soft shadow), fading in and out over 0.25 s.
  - Frames where the big "WHO GOT YOUR BACK?" chorus title fills the band are left untouched, so the
    chorus title is never painted over (detected by the share of bright pixels in the band).

Usage
  python lyricfix_optionA.py --video FINAL_Vertical.mp4 --srt corrected_lyrics_music_video_clock.srt \
      --out FINAL_Vertical_LYRICFIX.mp4 [--start S --dur D]   (start/dur for short visual tests)
  Clock: music-video clock = v5 clock - 6.625 s (shift the SRT with tools/srt_shift_validate.py).
Requires Python 3.9+, numpy, OpenCV (cv2), Pillow, ffmpeg.
"""
import argparse, os, re, subprocess, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 24
BAND = (30, 296, 1050, 500)          # x0, y0, x1, y1 of the verse-lyric band (measured from OCR boxes)
FONT = "/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf"
COL = (240, 232, 214)
FADE = 0.25

def srt(path):
    out = []
    t = lambda s: sum(float(x) * m for x, m in zip(s.replace(",", ".").split(":"), (3600, 60, 1)))
    for b in re.split(r"\n\s*\n", open(path, encoding="utf-8-sig").read().strip()):
        r = b.strip().splitlines(); i = 1 if "-->" not in r[0] else 0
        if len(r) > i and "-->" in r[i]:
            a, e = r[i].split("-->"); out.append((t(a.strip()), t(e.strip()), " ".join(r[i + 1:]).strip()))
    return out

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if d.textlength(trial, font=f) > maxw and cur: lines.append(cur); cur = w_
        else: cur = trial
    return lines + ([cur] if cur else [])

_cache = {}
RAIN = [(int(x), int(y), int(l), int(v)) for x, y, l, v in zip(*np.random.default_rng(5).integers([[0], [0], [16], [18]], [[1020], [260], [30], [28]], (4, 34)))]
def text_layer(text):
    if text in _cache: return _cache[text]
    f = ImageFont.truetype(FONT, 62)
    im = Image.new("RGBA", (W, BAND[3] - BAND[1]), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lines = wrap(d, text, f, 820)[:3]
    lh = 80; y0 = (im.height - lh * len(lines)) // 2
    for k, ln in enumerate(lines):
        x = (W - d.textlength(ln, font=f)) / 2
        d.text((x + 2, y0 + k * lh + 3), ln, font=f, fill=(0, 0, 0, 150))
        d.text((x, y0 + k * lh), ln, font=f, fill=COL + (255,))
    arr = np.asarray(im).astype(np.float32) / 255.0
    _cache[text] = arr; return arr

def detect(band, x0, y0):
    """Return (text box in band coords or None, protected-pixel mask) for one frame."""
    g = cv2.cvtColor(band, cv2.COLOR_RGB2GRAY)
    bg = cv2.medianBlur(g, 41); diff = g.astype(np.int16) - bg
    hsv = cv2.cvtColor(band, cv2.COLOR_RGB2HSV)
    mask = ((diff > 24) & (hsv[..., 1] < 90)).astype(np.uint8)          # bright, neutral letter strokes
    n, lab, st, _ = cv2.connectedComponentsWithStats(mask, 8)
    prot = np.zeros_like(mask); xs, ys = [], []
    for c in range(1, n):
        x, y, w_, h_, area = st[c]
        gx = x + x0
        if (gx < 300 and y + y0 + h_ < 322) or (gx + w_ > 760 and y + y0 + h_ < 300):   # cheers badge / avatar + emoji row
            prot[lab == c] = 1; continue
        if h_ > 95 or area < 6: continue
        xs += [x, x + w_]; ys += [y, y + h_]
    box = (min(ys), max(ys), min(xs), max(xs)) if len(xs) >= 8 else None
    return box, prot, (g > 170).mean() > 0.12

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True); ap.add_argument("--srt", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--start", type=float, default=0.0); ap.add_argument("--dur", type=float, default=0.0)
    a = ap.parse_args()
    if os.path.abspath(a.out) == os.path.abspath(a.video): raise SystemExit("refusing to overwrite the original")
    if os.path.exists(a.out): raise SystemExit(f"output exists: {a.out}")
    cues = srt(a.srt); x0, y0, x1, y1 = BAND
    rd = ["ffmpeg", "-v", "error", "-ss", str(a.start), "-i", a.video] + (["-t", str(a.dur)] if a.dur else []) + \
         ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    # pass 1: find the old lyric line's box on every frame (band only)
    boxes, titles = [], []
    p1 = subprocess.Popen(rd[:-5] + ["-vf", f"crop={x1-x0}:{y1-y0}:{x0}:{y0}"] + rd[-5:], stdout=subprocess.PIPE)
    bw, bh = x1 - x0, y1 - y0
    while True:
        buf = p1.stdout.read(bw * bh * 3)
        if len(buf) < bw * bh * 3: break
        b, _, ti = detect(np.frombuffer(buf, np.uint8).reshape(bh, bw, 3), x0, y0); boxes.append(b); titles.append(ti)
    p1.wait(); N = len(boxes); WIN = 12
    union = []
    for i in range(N):
        near = [b for b in boxes[max(0, i - WIN):i + WIN + 1] if b]
        union.append((min(b[0] for b in near), max(b[1] for b in near), min(b[2] for b in near), max(b[3] for b in near)) if near else None)
    # pass 2: paint out the whole line box (held 0.5 s either side so fades are covered), redraw corrected lyric
    src = subprocess.Popen(rd, stdout=subprocess.PIPE)
    wr = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
          "-ss", str(a.start), "-i", a.video] + (["-t", str(a.dur)] if a.dur else []) + \
         ["-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
          "-c:a", "copy", "-movflags", "+faststart", a.out]
    dst = subprocess.Popen(wr, stdin=subprocess.PIPE); k = 0; skipped = 0; cleaned = 0
    while True:
        buf = src.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: break
        fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy(); t = a.start + k / FPS
        i = min(k, N - 1); k += 1
        if titles[i]:
            skipped += 1
        else:
            band = fr[y0:y1, x0:x1]
            if union[i]:
                ra, rb, ca, cb = union[i]; P = 16
                ra, rb = max(0, ra - P), min(bh - 1, rb + P); ca, cb = max(0, ca - 40), min(bw - 1, cb + 40)
                m = np.zeros((bh, bw), np.uint8); m[ra:rb + 1, ca:cb + 1] = 255
                _, prot, _ = detect(band, x0, y0)
                # rebuild the box column by column from clean rows above and below it, so vertical light
                # (the spotlight cone) carries straight through; boundary rows are median-filtered sideways so a
                # heart or rain streak on the edge does not smear into a stripe
                src_f = band.astype(np.float32)
                above = np.median(src_f[max(0, ra - 10):max(1, ra), :], axis=0) if ra > 0 else src_f[ra]
                below = np.median(src_f[rb + 1:min(bh, rb + 11), :], axis=0) if rb + 1 < bh else src_f[rb]
                above = cv2.medianBlur(np.clip(above, 0, 255).astype(np.uint8)[None], 31)[0].astype(np.float32)
                below = cv2.medianBlur(np.clip(below, 0, 255).astype(np.uint8)[None], 31)[0].astype(np.float32)
                # narrow objects under the box (raised hands, hearts) stand out from a wide sideways median: use the median there
                wide = cv2.medianBlur(np.clip(below, 0, 255).astype(np.uint8)[None], 101)[0].astype(np.float32)
                odd = np.abs(below - wide).sum(1) > 45
                odd = cv2.dilate(odd.astype(np.uint8)[None], np.ones((1, 25), np.uint8))[0].astype(bool)
                below[odd] = wide[odd]
                above = cv2.GaussianBlur(above[None], (0, 0), sigmaX=9, sigmaY=0.1)[0]   # no hard vertical steps
                below = cv2.GaussianBlur(below[None], (0, 0), sigmaX=9, sigmaY=0.1)[0]
                wgt = np.clip((np.arange(bh) - ra) / max(1, rb - ra), 0, 1).astype(np.float32)[:, None, None]
                fill = above[None] * (1 - wgt) + below[None] * wgt
                fill = cv2.GaussianBlur(fill, (0, 0), 2)
                fill += np.random.default_rng(k).normal(0, 1.2, fill.shape).astype(np.float32)
                rain = np.zeros((bh, bw), np.float32)
                for (rx, ry0, ln, sp) in RAIN:
                    ry = int((ry0 + sp * k) % (bh + 60)) - 30
                    cv2.line(rain, (rx, ry), (rx - 2, ry + ln), 1.0, 2, cv2.LINE_AA)
                fill += rain[..., None] * np.array([70, 74, 92], np.float32)
                fe = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), 9)[..., None]
                fe = np.clip(fe * 1.4, 0, 1) * (1 - cv2.dilate(prot, np.ones((7, 7), np.uint8))[..., None].astype(np.float32))
                band = np.clip(band.astype(np.float32) * (1 - fe) + fill * fe, 0, 255).astype(np.uint8)
                fr[y0:y1, x0:x1] = band; cleaned += 1
            for s0, e0, txt in cues:
                if s0 - FADE <= t < e0 + FADE:
                    al = min(1.0, (t - (s0 - FADE)) / FADE, ((e0 + FADE) - t) / FADE)
                    lay = text_layer(txt); reg = fr[y0:y1].astype(np.float32); aa = lay[..., 3:4] * al
                    fr[y0:y1] = (reg * (1 - aa) + lay[..., :3] * 255 * aa).astype(np.uint8)
        dst.stdin.write(fr.tobytes())
    dst.stdin.close(); dst.wait(); src.wait()
    print(json.dumps({"out": a.out, "frames": k, "frames_cleaned": cleaned, "frames_left_untouched_chorus_title": skipped}))

if __name__ == "__main__":
    main()
