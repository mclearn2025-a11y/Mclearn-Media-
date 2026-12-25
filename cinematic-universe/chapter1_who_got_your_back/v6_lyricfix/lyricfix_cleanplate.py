#!/usr/bin/env python3
"""
Chapter One v6, Option A (clean-background version): remove the late verse lyric baked into the animated music
video and redraw it at the corrected time, using the scene's OWN background instead of a painted fill.

How
  1. In the verse-lyric band, find the old lyric's letter strokes on every frame (bright, colour-neutral strokes),
     and widen that mask by 9 px so the text's soft dark shadow is included.
  2. Split the clip into scenes (picture cuts).
  3. For each scene build a clean plate: for every pixel, the median of that pixel over the frames of the scene where
     no lyric covers it. Lyric lines move and change, so almost every pixel is uncovered at some point. The
     static background (sky, spotlight cone, walls) comes back exactly as drawn.
  4. Only the pixels under the old letters and their shadow are replaced, feathered by 3 px. Everything else
     (rain, floating hearts, MP's hands, badges) is the untouched original frame.
  5. Pixels that are never uncovered in a scene fall back to a column fill from the rows above and below.
  6. The corrected lyric is drawn in Lora Italic, centred in the band, with 0.25 s fades.
Test-grade: loads the requested segment plus 6 s of context each side into memory (fine for clips up to ~60 s).

Usage: python lyricfix_cleanplate.py --video FINAL_Vertical.mp4 --srt lyrics_music_video_clock.srt --out OUT.mp4 --start S --dur D
Requires Python 3.9+, numpy, OpenCV, Pillow, ffmpeg.
"""
import argparse, json, os, re, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 24
BAND = (30, 296, 1050, 500)
FONT = "/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf"
COL, FADE, CTX = (240, 232, 214), 0.25, 6.0

def srt(path):
    t = lambda s: sum(float(x) * m for x, m in zip(s.replace(",", ".").split(":"), (3600, 60, 1)))
    out = []
    for b in re.split(r"\n\s*\n", open(path, encoding="utf-8-sig").read().strip()):
        r = b.strip().splitlines(); i = 1 if "-->" not in r[0] else 0
        if len(r) > i and "-->" in r[i]:
            a, e = r[i].split("-->"); out.append((t(a.strip()), t(e.strip()), " ".join(r[i + 1:]).strip()))
    return out

def read(video, start, dur, vf, w, h):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-i", video, "-t", f"{dur:.3f}", "-vf", vf,
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)

def letters(band, x0, y0):
    g = cv2.cvtColor(band, cv2.COLOR_RGB2GRAY); diff = g.astype(np.int16) - cv2.medianBlur(g, 41)
    s = cv2.cvtColor(band, cv2.COLOR_RGB2HSV)[..., 1]
    m = ((diff > 24) & (s < 90)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8); keep = np.zeros_like(m)
    for c in range(1, n):
        x, y, w_, h_, a = st[c]; gx, by = x + x0, y + y0 + h_
        if (gx < 300 and by < 322) or (gx + w_ > 760 and by < 300) or h_ > 95 or a < 6: continue
        keep[lab == c] = 1
    return keep

def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w_ in text.split():
        tr = (cur + " " + w_).strip()
        if d.textlength(tr, font=f) > maxw and cur: lines.append(cur); cur = w_
        else: cur = tr
    return lines + ([cur] if cur else [])

_cache = {}
def text_layer(text, bw, bh):
    if text not in _cache:
        f = ImageFont.truetype(FONT, 62); im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        ls = wrap(d, text, f, 820)[:3]; lh = 80; y0 = (bh - lh * len(ls)) // 2
        for k, ln in enumerate(ls):
            x = (bw - d.textlength(ln, font=f)) / 2
            d.text((x + 2, y0 + k * lh + 3), ln, font=f, fill=(0, 0, 0, 150)); d.text((x, y0 + k * lh), ln, font=f, fill=COL + (255,))
        _cache[text] = np.asarray(im).astype(np.float32) / 255.0
    return _cache[text]

def main():
    ap = argparse.ArgumentParser()
    for k in ("--video", "--srt", "--out"): ap.add_argument(k, required=True)
    ap.add_argument("--start", type=float, required=True); ap.add_argument("--dur", type=float, required=True)
    a = ap.parse_args()
    if os.path.abspath(a.out) == os.path.abspath(a.video) or os.path.exists(a.out): raise SystemExit("refusing to overwrite")
    x0, y0, x1, y1 = BAND; bw, bh = x1 - x0, y1 - y0
    cs = max(0.0, a.start - CTX); cd = a.dur + (a.start - cs) + CTX
    band = read(a.video, cs, cd, f"crop={bw}:{bh}:{x0}:{y0}", bw, bh)
    small = read(a.video, cs, cd, "scale=64:114", 64, 114).astype(np.int16)
    N = len(band)
    cut = [0] + [i for i in range(1, N) if np.abs(small[i] - small[i - 1]).mean() > 18] + [N]
    masks = np.stack([cv2.dilate(letters(band[i], x0, y0), np.ones((3, 3), np.uint8), iterations=9) for i in range(N)])
    plates, valid, scene_of = [], [], np.zeros(N, int)
    for si in range(len(cut) - 1):
        s0, s1 = cut[si], cut[si + 1]; scene_of[s0:s1] = si
        idx = np.arange(s0, s1, 2)
        plate = np.zeros((bh, bw, 3), np.float32); ok = np.zeros((bh, bw), bool)
        for c in range(3):
            stack = band[idx, :, :, c].astype(np.float32); stack[masks[idx] > 0] = np.nan
            with np.errstate(all="ignore"):
                plate[..., c] = np.nanmedian(stack, axis=0)
        cnt = (masks[idx] == 0).sum(0); ok = cnt >= 3
        plate[~ok] = 0; plates.append(plate); valid.append(ok)
    cues = srt(a.srt)
    first = int(round((a.start - cs) * FPS)); last = min(N, first + int(round(a.dur * FPS)))
    full = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{a.start:.3f}", "-i", a.video, "-t", f"{a.dur:.3f}",
                             "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out = subprocess.Popen(["ffmpeg", "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-ss", f"{a.start:.3f}", "-t", f"{a.dur:.3f}", "-i", a.video, "-map", "0:v", "-map", "1:a?",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "copy",
                            "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
    stats = {"frames": 0, "scenes": len(cut) - 1, "fallback_pixels_max": 0}
    for i in range(first, last):
        buf = full.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: break
        fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy(); t = a.start + (i - first) / FPS
        si = scene_of[i]; plate, ok = plates[si].copy(), valid[si]
        m = masks[i].astype(np.float32)
        need = (m > 0) & ~ok
        if need.any():                                   # never-uncovered pixels: column fill from rows above/below
            stats["fallback_pixels_max"] = max(stats["fallback_pixels_max"], int(need.sum()))
            src = band[i].astype(np.float32); rows = np.flatnonzero(need.any(1))
            ra, rb = max(0, rows.min() - 4), min(bh - 1, rows.max() + 4)
            wgt = np.clip((np.arange(bh) - ra) / max(1, rb - ra), 0, 1)[:, None, None]
            colfill = src[ra][None] * (1 - wgt) + src[rb][None] * wgt
            plate[need] = colfill[need]
        fe = cv2.GaussianBlur(m, (0, 0), 3)[..., None]
        b = fr[y0:y1, x0:x1].astype(np.float32)
        fr[y0:y1, x0:x1] = np.clip(b * (1 - fe) + plate * fe, 0, 255).astype(np.uint8)
        for s0, e0, txt in cues:
            if s0 - FADE <= t < e0 + FADE:
                al = min(1.0, (t - (s0 - FADE)) / FADE, ((e0 + FADE) - t) / FADE)
                lay = text_layer(txt, bw, bh); reg = fr[y0:y1, x0:x1].astype(np.float32); aa = lay[..., 3:4] * al
                fr[y0:y1, x0:x1] = (reg * (1 - aa) + lay[..., :3] * 255 * aa).astype(np.uint8)
        out.stdin.write(fr.tobytes()); stats["frames"] += 1
    out.stdin.close(); out.wait(); full.wait()
    print(json.dumps({"out": a.out, **stats}))

if __name__ == "__main__":
    main()
