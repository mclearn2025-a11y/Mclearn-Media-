#!/usr/bin/env python3
"""
MP - "Who Got Your Back?" | Chapter One | 16:9 "Screening Room" edition | McLearn Media

A widescreen composition designed for 16:9, made from the approved 9:16 master. It replaces the
blurred and scene-filled side panels.
  - The whole frame is the wall of the McLearn Media screening room: dark walnut panels, a warm
    ceiling cove light, and two brass sconces beside the screen (the same room as the story).
  - The approved 9:16 master plays on the room's gold-framed screen, full height, never cropped or
    stretched. Its light spills onto the walls around it as it changes.
  - Left wall: the chapter title card for the current section of the song
    (Prologue, I Cold World ... VII The Answer), which fades in on every section change.
  - Right wall: MP / song title / McLearn Media label mark, plus a thin gold waveform that moves
    with the music.
  - End: the Chapter One -> Chapter Two ending sting (ch1_to_ch2_teaser.py) cross-fades in.
Soundtrack: the master's audio is kept as is (AAC re-encoded only where the ending is joined).

Usage: python wgyb_16x9_screening_room.py MASTER_9x16.mp4 STING_16x9.mp4 OUT.mp4 [--test SECONDS]
       excerpt of a re-edited cut: add --offset V5_START and --remap "OLD=NEW,..." to move section starts
       (e.g. --test 70 --offset 80 --remap "99.6=92.6,144.6=132.1" for the Option D 1:20-2:30 test)
Requires Python 3.9+, Pillow, numpy, ffmpeg (libx264).
"""
import os, sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 30
PIC = (676, 35, 568, 1010)              # x, y, w, h of the picture on the screen (9:16 exact)
MASTER_DUR = 309.8
XF = 0.8                                # cross-fade into the ending sting
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
INTER_SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
GOLD, WHITE, DIM = (232, 192, 96), (240, 238, 234), (168, 158, 146)
# Song sections on the story clock (song chapters + 6.625 s; Prologue is the table opening)
SECTIONS = [(0.0, "PROLOGUE", "THE TABLE"), (9.0, "I", "COLD WORLD"), (39.6, "II", "THE CROWD"),
            (99.6, "III", "THE QUESTION"), (144.6, "IV", "THE SPOTLIGHT"), (199.6, "V", "THE WALL"),
            (235.6, "VI", "THE ASK"), (271.6, "VII", "THE ANSWER")]

def font(p, s): return ImageFont.truetype(p, s)

def spaced(d, xy, text, f, fill, sp, anchor_center=None):
    """Draw letter-spaced text; if anchor_center is given, centre on that x."""
    widths = [d.textlength(c, font=f) for c in text]
    total = sum(widths) + sp * (len(text) - 1)
    x = (anchor_center - total / 2) if anchor_center is not None else xy[0]
    for c, w in zip(text, widths):
        d.text((x, xy[1]), c, font=f, fill=fill); x += w + sp
    return total

def make_wall(path):
    rng = np.random.default_rng(3)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.zeros((H, W, 3), np.float32)
    wood = np.array([34, 22, 15], np.float32)
    vert = 0.55 + 0.45 * np.clip(1 - np.abs(y - 430) / 900, 0, 1)                    # brighter mid-wall
    grain = 1 + 0.06 * np.sin(x / 3.1 + np.sin(y / 57.0) * 2.2) + 0.04 * np.sin(x / 11.7 + y / 230.0)
    base[:] = wood * (vert * grain)[..., None]
    for sx in range(0, W, 240):                                                        # panel seams
        base[:, max(0, sx - 2):sx + 2] *= 0.55
        base[:, sx + 2:sx + 5] *= 1.18
    cove = np.exp(-((y - 6) / 26.0) ** 2) * 1.0                                        # ceiling cove light
    base += np.array([190, 128, 62], np.float32) * cove[..., None] * 0.55
    for cx in (600, 1320):                                                             # sconces
        r = np.sqrt(((x - cx) / 120.0) ** 2 + ((y - 330) / 230.0) ** 2)
        base += np.array([210, 140, 66], np.float32) * (np.exp(-r * r) * 0.62)[..., None]
    floor = np.clip((y - 880) / 200.0, 0, 1)
    base *= (1 - 0.55 * floor)[..., None]
    vig = np.sqrt(((x - W / 2) / (W * 0.62)) ** 2 + ((y - H * 0.45) / (H * 0.78)) ** 2)
    base *= np.clip(1.15 - 0.55 * vig, 0.35, 1)[..., None]
    base += rng.normal(0, 1.6, base.shape)
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    for cx in (600, 1320):                                                             # brass fittings
        d.rectangle([cx - 13, 256, cx + 13, 264], fill=(120, 86, 42))                  # brass cap
        d.rounded_rectangle([cx - 10, 264, cx + 10, 384], 7, fill=(255, 208, 146))      # glowing shade
        d.rectangle([cx - 13, 384, cx + 13, 392], fill=(120, 86, 42))                  # brass cap
    im.save(path)

def make_frame(path):
    x, y, w, h = PIC
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([x - 22, y - 18, x + w + 22, y + h + 26], fill=(0, 0, 0, 170))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im)
    d.rectangle([x - 10, y - 10, x + w + 9, y + h + 9], fill=(16, 13, 11, 255))          # mat
    d.rectangle([x - 10, y - 10, x + w + 9, y + h + 9], outline=(201, 160, 82, 255), width=3)
    d.rectangle([x - 4, y - 4, x + w + 3, y + h + 3], outline=(98, 74, 40, 255), width=1)
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(0, 0, 0, 0))                         # opening
    im.save(path)

def make_spill_mask(path):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    px, py, pw, ph = PIC
    dx = np.maximum(np.maximum(px - x, x - (px + pw)), 0); dy = np.maximum(np.maximum(py - y, y - (py + ph)), 0)
    dist = np.sqrt(dx * dx + dy * dy)
    m = np.exp(-dist / 230.0) * 0.9
    Image.fromarray((m * 255).astype(np.uint8), "L").convert("RGB").save(path)

def make_section(path, numeral, title):
    im = Image.new("RGBA", (560, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx = 280
    spaced(d, (0, 40), "CHAPTER ONE", font(INTER_SB, 22), DIM + (255,), 6, cx)
    spaced(d, (0, 74), "WHO GOT YOUR BACK?", font(INTER_SB, 22), DIM + (255,), 4, cx)
    d.line([(cx - 60, 124), (cx + 60, 124)], fill=GOLD + (255,), width=2)
    f = font(ANTON, 150 if numeral != "PROLOGUE" else 92)
    tw = d.textlength(numeral, font=f); d.text((cx - tw / 2, 150), numeral, font=f, fill=GOLD + (255,))
    spaced(d, (0, 360), title, font(INTER_B, 38), WHITE + (255,), 7, cx)
    im.save(path)

def make_right(path):
    im = Image.new("RGBA", (560, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx = 280
    f = font(ANTON, 150); tw = d.textlength("MP", font=f); d.text((cx - tw / 2, 20), "MP", font=f, fill=WHITE + (255,))
    spaced(d, (0, 236), "WHO GOT YOUR BACK?", font(INTER_B, 30), WHITE + (255,), 4, cx)
    d.line([(cx - 60, 296), (cx + 60, 296)], fill=GOLD + (255,), width=2)
    spaced(d, (0, 320), "McLEARN MEDIA", font(INTER_B, 26), GOLD + (255,), 8, cx)
    spaced(d, (0, 358), "THE RECORD LABEL", font(INTER_SB, 18), DIM + (255,), 6, cx)
    im.save(path)

def main():
    master, sting, out = sys.argv[1:4]
    test = float(sys.argv[sys.argv.index("--test") + 1]) if "--test" in sys.argv else 0
    global SECTIONS
    if "--remap" in sys.argv:
        rm = dict(tuple(map(float, x.split("="))) for x in sys.argv[sys.argv.index("--remap") + 1].split(","))
        SECTIONS = [(rm.get(t, t), n, ti) for t, n, ti in SECTIONS]
    if "--offset" in sys.argv:
        off = float(sys.argv[sys.argv.index("--offset") + 1])
        live = [i for i, (t, _, _) in enumerate(SECTIONS) if t <= off][-1]
        SECTIONS = [(max(0.0, t - off), n, ti) for i, (t, n, ti) in enumerate(SECTIONS) if i >= live]
    if os.path.abspath(out) in (os.path.abspath(master), os.path.abspath(sting)):
        raise SystemExit("refusing to overwrite an input")
    if os.path.exists(out): raise SystemExit(f"refusing to overwrite: {out}")
    A = os.path.join(os.path.dirname(os.path.abspath(out)), "_room_assets"); os.makedirs(A, exist_ok=True)
    make_wall(f"{A}/wall.png"); make_frame(f"{A}/frame.png"); make_spill_mask(f"{A}/spill.png"); make_right(f"{A}/right.png")
    for i, (_, n, t) in enumerate(SECTIONS): make_section(f"{A}/sec{i}.png", n, t)

    dur = test or MASTER_DUR
    loop = lambda p, t: ["-loop", "1", "-framerate", str(FPS), "-t", f"{t:.3f}", "-i", p]
    inp = ["-i", master] + loop(f"{A}/wall.png", dur) + loop(f"{A}/frame.png", dur) + loop(f"{A}/spill.png", dur) \
          + loop(f"{A}/right.png", dur)
    px, py, pw, ph = PIC
    f = [f"[0:v]fps={FPS},setsar=1,split=2[pv][sv]",
         f"[sv]scale=96:54,gblur=sigma=3,scale={W}:{H},format=gbrp[s1]",
         "[3:v]format=gbrp[mask]", "[s1][mask]blend=all_mode=multiply[spill]",
         "[1:v]format=gbrp[wall]", "[wall][spill]blend=all_mode=screen:all_opacity=0.75,format=yuv420p[room]",
         "[room][2:v]overlay=0:0:shortest=1[framed]",
         f"[pv]scale={pw}:{ph},setsar=1[pic]", f"[framed][pic]overlay={px}:{py}:shortest=1[c0]",
         "[4:v]format=rgba,fade=t=in:st=0.5:d=1.2:alpha=1[rt]", "[c0][rt]overlay=1330:250:shortest=1[c1]",
         f"[0:a]showwaves=s=420x70:r={FPS}:mode=cline:scale=sqrt:draw=full:colors=0xE8C060,format=rgba,"
         "colorchannelmixer=aa=0.6[wav]", "[c1][wav]overlay=1400:700:shortest=1[c2]"]
    prev = "c2"
    for i, (s, _, _) in enumerate(SECTIONS):
        e = SECTIONS[i + 1][0] if i + 1 < len(SECTIONS) else MASTER_DUR
        if s >= dur: break
        e = min(e, dur); k = 5 + i
        inp += ["-loop", "1", "-framerate", str(FPS), "-t", f"{e - s:.3f}", "-itsoffset", f"{s:.3f}", "-i", f"{A}/sec{i}.png"]
        f.append(f"[{k}:v]format=rgba,fade=t=in:st={s + 0.2:.3f}:d=0.9:alpha=1,fade=t=out:st={max(s, e - 0.7):.3f}:d=0.6:alpha=1[sec{i}]")
        f.append(f"[{prev}][sec{i}]overlay=40:250:eof_action=pass[k{i}]"); prev = f"k{i}"
    if test:
        f.append(f"[{prev}]format=yuv420p[v]"); amap = "0:a"
        tail = ["-t", str(test)]
    else:
        ks = 5 + len(SECTIONS)
        inp += ["-i", sting]
        f.append(f"[{prev}]format=yuv420p,trim=0:{MASTER_DUR},setpts=PTS-STARTPTS[mv]")
        f.append(f"[{ks}:v]fps={FPS},setsar=1,format=yuv420p[st]")
        f.append(f"[mv][st]xfade=transition=fade:duration={XF}:offset={MASTER_DUR - XF}[v]")
        f.append(f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={MASTER_DUR}[ma]")
        f.append(f"[{ks}:a]aformat=sample_rates=48000:channel_layouts=stereo[sa]")
        f.append(f"[ma][sa]acrossfade=d={XF}[a]"); amap = "[a]"; tail = []
    cmd = ["ffmpeg", "-n", "-v", "error", "-stats"] + inp + ["-filter_complex", ";".join(f), "-map", "[v]", "-map", amap] \
          + tail + ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "8M", "-bufsize", "16M",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True); print("done:", out)

if __name__ == "__main__":
    main()
