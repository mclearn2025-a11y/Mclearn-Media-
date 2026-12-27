#!/usr/bin/env python3
"""
MP - "Who Got Your Back?" | Chapter One | Option D + rebuilt lyric layer (controlled test window)
A McLearn Media production tool. Originals are only read; every output is a new file.

Pipeline (one window of the song, v5 clock):
  1. SCENE RE-EDIT (Option D): the original animation's scenes are re-placed so each scene lands where its
     part of the song is sung. Speeds stay between 1.00x and 1.16x: no slow motion.
  2. OLD LYRICS OUT: the lyric text burned into the animation is removed in its two places, without covering
     whole areas:
       - verse lines (cream italic, upper band y 296-540; skipped while the big chorus title is on screen)
       - chorus sublines (gold italic under "WHO GOT YOUR BACK?", y 850-952)
     Only the letters and their shadow are replaced (mask widened by a few px). The fill is rebuilt from the
     surrounding real pixels by push-pull interpolation, so the spotlight, sky gradient and rings continue.
     Rain is restored inside the filled pixels with falling streaks. Hearts, badges, emoji, the street lamp
     and the chorus title are protected and never touched.
  3. NEW LYRICS IN: an editable cue file (JSON) is drawn as its own layer at 30 fps, in the animation's own
     styles: verse = cream Lora Italic in the upper band; chorus = gold Lora Italic under the title.
  4. 30 fps output with the untouched v5 soundtrack for the same window.

Usage:
  python ch1_scene_lyric_rebuild.py --cues cues.json --out OUT.mp4 [--start 80 --end 150]
Requires Python 3.9+, numpy, OpenCV, Pillow, ffmpeg (libx264).
"""
import argparse, json, os, subprocess, tempfile
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ANIM = "/mnt/user-data/uploads/MP_Who_Got_Your_Back_FINAL_Vertical_1080x1920_1.mp4"   # original animation
V5 = "/home/claude/release/MP_WGYB_Ch1_Screening_Story_v5_9x16.mp4"                  # original v5 (audio only)
OFF = 6.625                       # animation clock = v5 clock - 6.625 s
W, H, FPS = 1080, 1920, 30
FONT = "/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf"
VERSE = dict(band=(30, 296, 1050, 540), draw=(30, 296, 1050, 540), size=62, col=(240, 232, 214), lh=80, maxw=820, cy=0.45)
CHORUS = dict(band=(110, 846, 970, 956), draw=(110, 846, 970, 996), size=50, col=(234, 200, 138), lh=58, maxw=820, cy=0.36)
FADE = 0.12                       # lyric fade in/out (s)

# Scene re-edit map (v5 clock). Revised from commit 1899f03d: the 0.60x pre-chorus is gone. The "So tell me"
# scene now carries on for 7.5 s (its burned text is removed and the sung pre-chorus lines are drawn in), and
# the pre-chorus scene plays at normal speed.
SEG = [("verse 1 end",                         80.00,  85.88,  80.00,  85.10),
       ("verse-1 'So tell me' scene, continued", 85.88,  93.38,  85.10,  92.60),
       ("pre-chorus scene ('III - The Question')", 100.38, 109.80,  92.60, 102.00),
       ("chorus scene",                          109.80, 143.60, 102.00, 132.10),
       ("verse 2",                               143.60, 161.50, 132.10, 150.00)]
CHORUS_DST = (102.00, 132.10)
CHORUS_WINDOWS = [CHORUS_DST]          # chorus sections (gold sublines under the title); a cut list can give several

def reedit(tmpdir, w0, w1):
    """Step 1: write the re-edited picture (24 fps source, near-lossless) for the window."""
    out = os.path.join(tmpdir, "reedit.mkv"); ins, f, k = [], [], 0
    for n, s, e, ds, de in SEG:
        a, b = max(ds, w0), min(de, w1)
        if b <= a: continue
        sp = (e - s) / (de - ds); ss = s + (a - ds) * sp
        ins += ["-ss", f"{ss - OFF:.4f}", "-t", f"{(b - a) * sp + 0.5:.4f}", "-i", ANIM]
        f.append(f"[{k}:v]trim=0:{(b - a) * sp:.4f},setpts=(PTS-STARTPTS)/{sp:.6f},fps={FPS},"
                 f"trim=0:{b - a:.4f},setpts=PTS-STARTPTS,format=yuv444p[s{k}]"); k += 1
    f.append("".join(f"[s{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=0[v]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", ";".join(f), "-map", "[v]",
                    "-c:v", "libx264", "-preset", "veryfast", "-qp", "0", "-pix_fmt", "yuv444p", out], check=True)
    return out

def pushpull(img, w):
    """Fill pixels where w==0 from surrounding pixels (smooth, keeps broad light shapes)."""
    levels = [(img * w[..., None], w.copy())]
    while min(levels[-1][1].shape) > 8:
        a, b = levels[-1]; levels.append((cv2.pyrDown(a), cv2.pyrDown(b)))
    fa, fw = levels[-1]
    est = fa / np.maximum(fw[..., None], 1e-6)
    for a, b in reversed(levels[:-1]):
        up = cv2.resize(est, (b.shape[1], b.shape[0]), interpolation=cv2.INTER_LINEAR)
        known = a / np.maximum(b[..., None], 1e-6); wb = np.clip(b * 4, 0, 1)[..., None]
        est = known * wb + up * (1 - wb)
    return est

RAIN = [(int(x), int(y), int(l), int(v)) for x, y, l, v in
        zip(*np.random.default_rng(5).integers([[0], [0], [16], [22]], [[1080], [320], [30], [30]], (4, 30)))]

RAIN_SHIFTS = (157, -157, 311, -311, 463, -463, 619, -619)

def rain_layer(reg):
    """The real rain in this frame: thin bright vertical streaks (horizontal white top-hat, elongated parts only)."""
    g = cv2.cvtColor(reg.astype(np.uint8), cv2.COLOR_RGB2GRAY)
    th = cv2.morphologyEx(g, cv2.MORPH_TOPHAT, np.ones((1, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats((th > 10).astype(np.uint8), 8)
    ok = np.zeros(n, bool); ok[1:] = (st[1:, 3] >= 8) & (st[1:, 3] >= 2.5 * st[1:, 2])
    sel = ok[lab].astype(np.uint8)
    sel = (cv2.dilate(sel, np.ones((3, 3), np.uint8), iterations=2) > 0) & (th > 4)     # whole streak, faint ends included
    r8 = reg.astype(np.uint8)
    lift = r8.astype(np.float32) - cv2.morphologyEx(r8, cv2.MORPH_OPEN, np.ones((1, 9), np.uint8)).astype(np.float32)
    return np.where(sel[..., None], np.clip(lift, 0, None), 0).astype(np.float32)

def borrowed_rain(reg, m):
    """Fill the cleaned pixels with rain copied sideways from text-free pixels of the same frame and rows,
    so density, length, colour and fall speed are the footage's own."""
    rain = rain_layer(reg); free = (cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=2) == 0)
    out = np.zeros_like(rain); need = m > 0
    for dx in RAIN_SHIFTS:
        src_ok = np.roll(free, dx, axis=1); src = np.roll(rain, dx, axis=1)
        if dx > 0: src_ok[:, :dx] = False
        else: src_ok[:, dx:] = False
        take = need & src_ok
        out[take] = src[take]; need &= ~take
        if not need.any(): break
    return out

def clean_band(fr, band, mask_fn, k):
    x0, y0, x1, y1 = band
    reg = fr[y0:y1, x0:x1].astype(np.float32)
    mask_fn.prot = None
    m = mask_fn(fr[y0:y1, x0:x1], x0, y0)
    if m.sum() < 30: return 0
    m = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=5)
    if mask_fn.prot is not None: m[mask_fn.prot > 0] = 0
    hsv = cv2.cvtColor(fr[y0:y1, x0:x1], cv2.COLOR_RGB2HSV)
    redsrc = (((hsv[..., 0] < 10) | (hsv[..., 0] > 170)) & (hsv[..., 1] > 90)).astype(np.uint8)
    redsrc = cv2.dilate(redsrc, np.ones((3, 3), np.uint8), iterations=2)          # badge outline / hearts never colour the fill
    known = (1.0 - m.astype(np.float32)) * (1.0 - redsrc.astype(np.float32))
    if mask_fn.prot is not None: known[cv2.dilate(mask_fn.prot, np.ones((3, 3), np.uint8), iterations=3) > 0] = 0   # badge label never colours the fill
    fill = pushpull(reg, known)
    fill += borrowed_rain(reg, m)
    a = np.clip(cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.5) * 1.3, 0, 1)[..., None]
    fr[y0:y1, x0:x1] = np.clip(reg * (1 - a) + fill * a, 0, 255).astype(np.uint8)
    return int(m.sum())

def mask_fn_prot_guard(p):
    return p if p is not None and p.any() else None

STRICT_WINDOWS = []           # destination times where only strong letter strokes are removed (busy textures)
STRICT_NOW = False

def verse_mask(b, x0, y0):
    g = cv2.cvtColor(b, cv2.COLOR_RGB2GRAY); diff = g.astype(np.int16) - cv2.medianBlur(g, 41)
    hsv = cv2.cvtColor(b, cv2.COLOR_RGB2HSV)
    strokes = ((diff > 22) & (hsv[..., 1] < 90)).astype(np.uint8)
    fringe = (diff > 22) & (hsv[..., 1] >= 90) & (hsv[..., 0] > 35) & (hsv[..., 0] < 140)
    glitch = fringe.sum() > 5000
    if glitch:                                  # colour-split glitch frames: the letters' colour copies count too
        strokes |= (diff > 22).astype(np.uint8)
    shadow = (diff < -8).astype(np.uint8)
    # the red "cheers" pill moves between scenes: find it and protect its label underneath
    red = (((hsv[..., 0] < 8) | (hsv[..., 0] > 172)) & (hsv[..., 1] > 140) & (hsv[..., 2] > 120)).astype(np.uint8)
    pill = None
    rn, rl, rs, _ = cv2.connectedComponentsWithStats(red[:, :420], 8)          # the pill outline = widest red part
    if rn > 1:
        c = 1 + int(np.argmax(rs[1:, 2]))
        x_, y_, w0, h0, a0 = rs[c]
        if 120 < w0 <= 330 and 40 <= h0 <= 100 and 1.8 <= w0 / h0 <= 5.5 and a0 < 0.5 * w0 * h0:   # hollow badge shape
            pill = (x_ - 3, y_ - 3, x_ + w0 + 3, y_ + h0 - 2)          # bottom edge: letters sit right under it
    n, lab, st, _ = cv2.connectedComponentsWithStats(strokes, 8); keep = np.zeros_like(strokes); prot = np.zeros_like(red) if glitch else red.copy()
    if pill: prot[max(pill[1], 0):pill[3], max(pill[0], 0):pill[2]] = 1                  # cheers pill + its label, whole
    for c in range(1, n):
        x, y, w_, h_, a = st[c]; gx, by = x + x0, y + y0 + h_
        if pill and x >= pill[0] and x + w_ <= pill[2] and y >= pill[1] and y + h_ <= pill[3]: continue   # inside the pill
        if (gx + w_ > 760 and by < 300) or (pill is None and ((gx < 300 and by < 322) or (h_ <= 20 and gx < 330 and y + y0 < 318))):
            prot[lab == c] = 1; continue                                             # avatar row (or badge when not found)
        if h_ > 95 or a < 6: continue
        if a > 0.55 * w_ * h_ and a > 250: continue                                  # solid bright blob = street lamp
        keep[lab == c] = 1
    keep_strict = keep.copy()                                  # strong letter strokes only (fallback for busy textures)
    # faint letters while an old line fades in or out across a scene change: weak strokes that line up into a text row
    faint = ((diff > 8) & (hsv[..., 1] < 90)).astype(np.uint8)
    fn, fl, fs, _ = cv2.connectedComponentsWithStats(faint, 8)
    okf = np.zeros(fn, bool)
    okf[1:] = (fs[1:, 3] >= 8) & (fs[1:, 3] <= 60) & (fs[1:, 4] >= 12) & ~((fs[1:, 3] >= 2.5 * fs[1:, 2]) & (fs[1:, 2] <= 4))
    fl_ok = okf[fl].astype(np.uint8)
    rows = cv2.dilate(fl_ok, np.ones((7, 31), np.uint8))
    rn, rl, rs, _ = cv2.connectedComponentsWithStats(rows, 8)
    goodrow = np.zeros(rn, bool); goodrow[1:] = (rs[1:, 2] > 160) & (rs[1:, 2] < 900) & (rs[1:, 3] < 100)   # text rows are centred and narrower than the band; brick courses run edge to edge
    keep |= (goodrow[rl] & (fl_ok > 0)).astype(np.uint8)
    if mask_fn_prot_guard(prot) is not None: keep[prot > 0] = 0
    near = cv2.dilate(keep, np.ones((3, 3), np.uint8), iterations=10)
    # the soft dark backing plate drawn behind each old lyric line: darker than the wide-area sky around it
    wide = cv2.medianBlur(g, 151).astype(np.int16)
    plate_zone = cv2.dilate(keep, np.ones((31, 161), np.uint8)) > 0                   # plates run wide along each line
    plate = (g.astype(np.int16) < wide - 5) & plate_zone & (hsv[..., 1] < 140)
    # faint dark plates left in the footage by earlier lyric lines (no letters on them any more): soft, blocky, low contrast
    ghost = ((g.astype(np.int16) < wide - 5) & (g.astype(np.int16) > wide - 40) & (hsv[..., 1] < 140)).astype(np.uint8)
    ghost = cv2.morphologyEx(cv2.morphologyEx(ghost, cv2.MORPH_CLOSE, np.ones((5, 9), np.uint8)), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    gn, gl, gs, _ = cv2.connectedComponentsWithStats(ghost, 8)
    for c in range(1, gn):
        x_, y_, w_, h_, a_ = gs[c]
        if a_ > 1500 and w_ > 2 * h_ and h_ < 140 and a_ > 0.35 * w_ * h_: plate |= gl == c   # wide flat bars only
    # dark letter-shaped ghosts of earlier lines: dark strokes that line up into a row of text
    dk = ((diff < -8) & (hsv[..., 1] < 140)).astype(np.uint8)
    dn, dl, ds, _ = cv2.connectedComponentsWithStats(dk, 8)
    letters = np.zeros_like(dk); okc = np.zeros(dn, bool)
    okc[1:] = (ds[1:, 3] >= 8) & (ds[1:, 3] <= 60) & (ds[1:, 4] >= 15)
    letters[okc[dl]] = 1
    rows = cv2.dilate(letters, np.ones((9, 41), np.uint8))
    rn, rl, rs, _ = cv2.connectedComponentsWithStats(rows, 8)
    for c in range(1, rn):
        x_, y_, w_, h_, a_ = rs[c]
        if w_ > 220 and h_ < 110: plate |= (rl == c) & (dk > 0) | ((rl == c) & (g.astype(np.int16) < wide - 5))
    m = (keep > 0) | ((shadow > 0) & (near > 0)) | plate
    verse_mask.ratio = float(plate.sum()) / max(1.0, float(keep_strict.sum()))
    if m.mean() > 0.30 or STRICT_NOW:                                        # busy texture (e.g. brickwork) read as text: strong strokes only
        near_s = cv2.dilate(keep_strict, np.ones((3, 3), np.uint8), iterations=10)
        m = (keep_strict > 0) | ((shadow > 0) & (near_s > 0)); verse_mask.capped = True
    else: verse_mask.capped = False
    verse_mask.prot = cv2.dilate(prot, np.ones((3, 3), np.uint8), iterations=2)       # never touch protected items
    return m.astype(np.uint8)

def chorus_mask(b, x0, y0):
    hsv = cv2.cvtColor(b, cv2.COLOR_RGB2HSV)
    gold = ((hsv[..., 0] >= 12) & (hsv[..., 0] <= 32) & (hsv[..., 1] > 55) & (hsv[..., 2] > 110)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(gold, 8); keep = np.zeros_like(gold)
    for c in range(1, n):
        x, y, w_, h_, a = st[c]
        if a >= 4 and h_ < 80: keep[lab == c] = 1
    # the soft grey edge of the gold letters is not gold: take everything lighter than the local sky near the letters
    g = cv2.cvtColor(b, cv2.COLOR_RGB2GRAY); diff = g.astype(np.int16) - cv2.medianBlur(g, 41)
    near = cv2.dilate(keep, np.ones((3, 3), np.uint8), iterations=7)
    halo = (np.abs(diff) > 6) & (near > 0) & (hsv[..., 1] < 140)
    return ((keep > 0) | halo).astype(np.uint8)

def level_sky(fr, band):
    """Night-sky scenes only. Earlier lyric plates are baked into the footage as large dark blocks.
    Model the clean sky with a wide 75th-percentile filter (rain removed first) and lift only large dark blocks
    up to it (at most 30 grey levels). Rain, the lamp and small details are left as they are."""
    from scipy.ndimage import percentile_filter
    x0, y0, x1, y1 = band; reg = fr[y0:y1, x0:x1]
    g = cv2.cvtColor(reg, cv2.COLOR_RGB2GRAY)
    norain = cv2.morphologyEx(g, cv2.MORPH_OPEN, np.ones((1, 9), np.uint8))
    small = cv2.resize(norain, None, fx=0.125, fy=0.125, interpolation=cv2.INTER_AREA)
    sky = percentile_filter(small, 75, size=(31, 31), mode="nearest").astype(np.float32)
    sky = cv2.resize(cv2.GaussianBlur(sky, (0, 0), 2), (g.shape[1], g.shape[0]), interpolation=cv2.INTER_LINEAR)
    d = sky - norain.astype(np.float32)
    dark = ((d > 4) & (sky < 70)).astype(np.uint8)
    dark = cv2.morphologyEx(cv2.morphologyEx(dark, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(dark, 8)
    big = np.zeros(n, bool); big[1:] = st[1:, 4] > 2500
    sel = cv2.GaussianBlur(big[lab].astype(np.float32), (0, 0), 3)
    lift = np.clip(d, 0, 30) * sel
    gain = (g.astype(np.float32) + lift) / np.maximum(g.astype(np.float32), 1.0)
    fr[y0:y1, x0:x1] = np.clip(reg.astype(np.float32) * np.clip(gain, 1, 3)[..., None], 0, 255).astype(np.uint8)

NIGHT_SKY_END = 102.0          # verse-1 and pre-chorus night scenes; the spotlight scenes after this are not levelled

def title_on(fr):
    """The giant 'WHO GOT YOUR BACK?' chorus title is on screen, also while it fades in or out (letters over 95 px tall)."""
    g = cv2.cvtColor(fr[296:540, 30:1050], cv2.COLOR_RGB2GRAY)
    if (g > 170).mean() > 0.06: return True
    d = (g.astype(np.int16) - cv2.medianBlur(g, 61) > 12).astype(np.uint8)
    d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(d, 8)
    tall = st[1:, 3] > 95; tall &= (st[1:, 2] > 50) & (st[1:, 4] > 1500)
    return int(tall.sum()) >= 4

def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w_ in text.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) > maxw and cur: lines.append(cur); cur = w_
        else: cur = t
    return lines + ([cur] if cur else [])

_cache = {}
def layer(text, st):
    key = (text, st["size"])
    if key not in _cache:
        x0, y0, x1, y1 = st["draw"]; bw, bh = x1 - x0, y1 - y0
        f = ImageFont.truetype(FONT, st["size"]); im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        ls = wrap(d, text, f, st["maxw"])[:2]; top = int(bh * st["cy"] - st["lh"] * len(ls) / 2)
        for i, ln in enumerate(ls):
            x = (bw - d.textlength(ln, font=f)) / 2; y = top + i * st["lh"]
            d.text((x + 2, y + 3), ln, font=f, fill=(0, 0, 0, 140)); d.text((x, y), ln, font=f, fill=st["col"] + (255,))
        _cache[key] = np.asarray(im).astype(np.float32) / 255.0
    return _cache[key]

def chorus_text(line):
    t = line.strip()
    if t.lower().startswith("who got your back"):
        t = t[len("who got your back"):].lstrip(" ?!.").strip()
    return t[:1].lower() + t[1:] if t else ""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cues", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--start", type=float, default=80.0); ap.add_argument("--end", type=float, default=150.0)
    ap.add_argument("--segs", help="cut-list JSON: {segments:[[name,src0,src1,dst0,dst1],...], chorus_windows:[[t0,t1],...]}")
    a = ap.parse_args()
    global SEG, CHORUS_WINDOWS
    if a.segs:
        J = json.load(open(a.segs)); SEG = [tuple(x) for x in J["segments"]]; CHORUS_WINDOWS = [tuple(x) for x in J["chorus_windows"]]
        global STRICT_WINDOWS; STRICT_WINDOWS = [tuple(x) for x in J.get("strokes_only_windows", [])]
    if os.path.exists(a.out) or os.path.abspath(a.out) in (ANIM, V5): raise SystemExit("refusing to overwrite")
    cues = json.load(open(a.cues))["cues"]
    tmp = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(a.out)))
    src = reedit(tmp, a.start, a.end)
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-ss", f"{a.start}", "-t", f"{a.end - a.start}", "-i", V5, "-map", "0:v", "-map", "1:a",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "copy",
                           "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
    k = 0; log = []; vfade = 1.0; title_hold = 0; hist = []
    while True:
        buf = rd.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: break
        fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy(); t = a.start + k / FPS
        chorus = any(w0 <= t < w1 for w0, w1 in CHORUS_WINDOWS)
        global STRICT_NOW; STRICT_NOW = any(w0 <= t < w1 for w0, w1 in STRICT_WINDOWS)
        raw_tit = title_on(fr); hist = (hist + [raw_tit])[-5:]
        tit = sum(hist) >= 3 or (raw_tit and title_hold > 0)  # debounced: one-frame misfires (rain, lamp, brick) are ignored
        if STRICT_NOW: tit = False                              # marked no-title stretch (e.g. brick wall): texture can't fake a title
        title_hold = 10 if tit else max(0, title_hold - 1)      # steady title state for text style (no flicker at fades)
        title_vis = title_hold > 0
        n1 = 0 if tit else clean_band(fr, VERSE["band"], verse_mask, k)   # never touch the chorus title (also while it fades)
        n2 = clean_band(fr, CHORUS["band"], chorus_mask, k) if (tit or chorus) else 0
        vfade = max(0.0, vfade - 1 / 6) if (title_vis and not chorus) else min(1.0, vfade + 1 / 6)   # verse text never sits on the title
        shown = ""
        for c in cues:
            if c["start"] - FADE <= t < c["end"] + FADE:
                under_title = chorus and title_vis           # gold subline under the big title only while the title is on screen
                txt = chorus_text(c["text"]) if under_title else c["text"]
                if not txt: continue                           # the title itself already says "Who got your back?"
                st = CHORUS if under_title else VERSE
                al = min(1.0, (t - (c["start"] - FADE)) / FADE, ((c["end"] + FADE) - t) / FADE)
                if not under_title: al *= vfade
                if al <= 0: continue
                lay = layer(txt, st); x0, y0, x1, y1 = st["draw"]
                reg = fr[y0:y1, x0:x1].astype(np.float32); aa = lay[..., 3:4] * al
                fr[y0:y1, x0:x1] = (reg * (1 - aa) + lay[..., :3] * 255 * aa).astype(np.uint8); shown = txt
        log.append((round(t, 3), int(tit), n1, n2, shown))
        wr.stdin.write(fr.tobytes()); k += 1
    wr.stdin.close(); wr.wait(); rd.wait()
    json.dump({"frames": k, "fps": FPS, "segments": [{"scene": n, "source_v5": [s, e], "destination_v5": [ds, de],
               "speed": round((e - s) / (de - ds), 3)} for n, s, e, ds, de in SEG], "frame_log": log},
              open(os.path.splitext(a.out)[0] + "_log.json", "w"))
    for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)
    print(json.dumps({"out": a.out, "frames": k}))

if __name__ == "__main__":
    main()
