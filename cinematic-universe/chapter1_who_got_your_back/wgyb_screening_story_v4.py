#!/usr/bin/env python3
"""
MP - "WHO GOT YOUR BACK?"  |  THE SCREENING STORY  v4  |  A McLearn Media Production
Complete builder for the final 1080x1920 vertical video (5:09.8, 30 fps).

WHAT THIS SCRIPT DOES (one pass, every layer, in this order)
  1. Base:        The Screening Story footage (theater room + the song audio, copied untouched).
  2. Screen:      Michael's music video plays inside the gold frame of the theater screen,
                  scaled to its true 9:16 shape (never stretched), timed to the song.
  3. Opening:     0:00-0:09 - faceless table photo (contract, screenplay, pen, money) with a slow
                  push-in, above the original MP / Michael / The Listener caption boxes.
  4. Row patch:   4:54-5:03 - the handshake strip is covered by the theater audience row.
  5. Push-ins:    each theater section eases slowly in toward the screen.
  6. Stills:      five story cutaways (MP's back, Michael's back, McLearn Media fronts, the table,
                  the signing) with Ken Burns motion and MP's lyrics burned in.
  7. Main shot:   Michael's music video full screen; the theater (three men watching) only
                  shows as cutaways - at the song start and on the beat of every
                  "Who got your back?" hit, 4 beats each.

INPUTS (put next to this script, or pass with flags)
  MP_Who_Got_Your_Back_The_Screening_Story.mp4        theater footage + song   (--story)
  MP_Who_Got_Your_Back_FINAL_Vertical_1080x1920_1.mp4 Michael's music video    (--main)
  MP_Who_Got_Your_Back_English.srt                    lyric timings (song timeline)
  images/  table.png mp_back.png michael_back.png front.png signing.png

REQUIREMENTS: Python 3.9+, Pillow (pip install pillow), ffmpeg built with libx264 + libass.

RUN
  python wgyb_screening_story_v4.py                 # full video
  python wgyb_screening_story_v4.py --test 40       # first 40 seconds only, for a quick check
"""
import argparse, os, re, subprocess
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, DUR = 1080, 1920, 30, 309.8

# ---- TIMING --------------------------------------------------------------------------------
# The song starts 9.0 s into The Screening Story. Michael's music video (and the SRT) begin
# with a 2.375 s cold open, so they run 6.625 s behind the story's clock.
OFF = 6.625
OPEN_END = 9.0
PHOTO_H = 1440                      # opening photo height; the caption boxes sit below it

# ---- THEATER GEOMETRY (measured from the footage) -----------------------------------------
SCR = (134, 119, 811, 1270)         # x, y, width, height inside the gold screen frame
SCX, SCY, ZMAX = 540, 740, 0.09     # push-in centre (screen) and amount per section
ROW_Y, ROW_FIX = 1400, (294.0, 303.0)
ROW_SAMPLE_T = 291.0                # clean frame of the audience row used for the patch

# ---- STORY STILL CUTAWAYS (story clock) -----------------------------------------------------
CUTS = [("mp_back", 37.225, 39.025), ("michael_back", 97.525, 99.325),
        ("front", 142.525, 144.325), ("table", 197.425, 199.225),
        ("signing", 300.625, 303.025)]

# ---- THEATER CUTAWAYS: snapped to the measured beat grid ------------------------------------
# Each chorus: (first beat on the song clock, beat length in seconds). Song clock + 9.0 = story.
HOOKS = [(18.114, 0.462), (100.866, 0.462), (196.822, 0.4585), (264.998, 0.456)]
HITS = [(0, 0), (1, 0), (1, 32), (2, 0), (2, 29), (3, 0)]   # (chorus, beats in) = "Who got your back?"

def theater_cutaways():
    out = [(OPEN_END, 12.0)]                                  # song start: men watch it begin
    for h, k in HITS:
        b0, p = HOOKS[h]; s = b0 + k * p + 9.0
        out.append((round(s, 3), round(s + 4 * p, 3)))        # 4 beats long
    return out

# ---- LYRICS (SRT -> ASS, shifted to the story clock) ----------------------------------------
ASS_HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: MP,Inter,54,&H00FFFFFF,&H00FFFFFF,&H00140E0A,&H40140E0A,1,0,0,0,100,100,0,0,3,14,0,2,90,90,330,1
Style: Tag,Inter,30,&H0064C8E6,&H0064C8E6,&H00140E0A,&H40140E0A,1,0,0,0,100,100,3,0,3,8,0,2,90,90,470,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def _t(s):
    h, m, rest = s.split(":"); sec, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000

def _a(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"

def make_ass(srt, out):
    blocks = re.split(r"\n\s*\n", open(srt, encoding="utf-8-sig").read().strip())
    lines = [ASS_HEAD]
    for b in blocks:
        rows = b.strip().splitlines()
        if len(rows) < 3 or "-->" not in rows[1]:
            continue
        a, b2 = [x.strip() for x in rows[1].split("-->")]
        s, e = _t(a) + OFF, _t(b2) + OFF
        text = r"\N".join(r.strip() for r in rows[2:])
        lines.append(f"Dialogue: 1,{_a(s)},{_a(e)},Tag,,0,0,0,,{{\\fad(80,120)}}DR. MP")
        lines.append(f"Dialogue: 0,{_a(s)},{_a(e)},MP,,0,0,0,,{{\\fad(80,120)}}{text}")
    open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")

# ---- IMAGE PREP -----------------------------------------------------------------------------
def fill(src, w, h, dst, cy=0.5):
    """Scale to cover w x h without stretching, then crop (cy = vertical focus 0..1)."""
    im = Image.open(src).convert("RGB")
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l = (im.width - w) // 2; t = int((im.height - h) * cy)
    im.crop((l, t, l + w, t + h)).save(dst)
    return dst

def kb(w, h, a, d, amt):
    """Ken Burns: grow from 100% to 100%+amt over d seconds starting at a."""
    return (f"scale=w='2*trunc({w}*(1+{amt}*(t-{a})/{d})/2)':h='2*trunc({h}*(1+{amt}*(t-{a})/{d})/2)'"
            f":eval=frame,crop={w}:{h}")

# ---- BUILD ----------------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--story", default=os.path.join(HERE, "MP_Who_Got_Your_Back_The_Screening_Story.mp4"))
    ap.add_argument("--main", default=os.path.join(HERE, "MP_Who_Got_Your_Back_FINAL_Vertical_1080x1920_1.mp4"))
    ap.add_argument("--srt", default=os.path.join(HERE, "MP_Who_Got_Your_Back_English.srt"))
    ap.add_argument("--images", default=os.path.join(HERE, "images"))
    ap.add_argument("--out", default=os.path.join(HERE, "MP_Who_Got_Your_Back_The_Screening_Story_v4.mp4"))
    ap.add_argument("--test", type=float, default=0, help="render only the first N seconds")
    a = ap.parse_args()
    if os.path.exists(a.out): raise SystemExit(f"refusing to overwrite: {a.out}")
    dur = a.test or DUR
    tmp = os.path.join(HERE, "_build"); os.makedirs(tmp, exist_ok=True)

    ass = os.path.join(tmp, "lyrics_story_clock.ass"); make_ass(a.srt, ass)
    opening = fill(os.path.join(a.images, "table.png"), W, PHOTO_H, os.path.join(tmp, "opening.png"), cy=0.55)
    stills = {n: fill(os.path.join(a.images, n + ".png"), W, H, os.path.join(tmp, n + ".png")) for n, _, _ in CUTS}
    row = os.path.join(tmp, "row_patch.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ROW_SAMPLE_T), "-i", a.story, "-frames:v", "1",
                    "-vf", f"crop={W}:{H - ROW_Y}:0:{ROW_Y}", row], check=True)

    loop = lambda t: ["-loop", "1", "-framerate", str(FPS), "-t", f"{t:.3f}"]
    inputs = ["-i", a.story,                                               # 0 theater + song
              "-itsoffset", str(OFF), "-i", a.main,                        # 1 screen copy
              *loop(OPEN_END), "-i", opening,                              # 2 opening photo
              *loop(ROW_FIX[1] - ROW_FIX[0]), "-itsoffset", str(ROW_FIX[0]), "-i", row]  # 3 row patch
    x, y, sw, sh = SCR
    ass_f = ass.replace("\\", "/").replace(":", "\\:")
    f = [f"[0:v]fps={FPS},format=yuv420p,setsar=1[src]",
         # 2. Michael's video on the theater screen
         f"[1:v]fps={FPS},scale=-2:{sh},pad={sw}:{sh}:(ow-iw)/2:0:black,format=yuv420p,setsar=1[scr]",
         f"[src][scr]overlay={x}:{y}:eof_action=pass[s1]",
         # 3. opening table photo
         f"[2:v]format=yuv420p,{kb(W, PHOTO_H, 0, OPEN_END, 0.05)},setsar=1[op]",
         "[s1][op]overlay=0:0:eof_action=pass[s2]",
         # 4. audience-row patch over the handshake strip
         f"[3:v]format=rgba,fade=t=in:st={ROW_FIX[0]}:d=0.3:alpha=1,fade=t=out:st={ROW_FIX[1] - 0.3}:d=0.3:alpha=1[row]",
         f"[s2][row]overlay=0:{ROW_Y}:eof_action=pass[s3]"]
    # 5. push-in toward the screen, restarting each section
    bounds = [OPEN_END] + [t for _, s, e in CUTS for t in (s, e)] + [DUR]
    z = "1"
    for s, e in reversed([(bounds[i], bounds[i + 1]) for i in range(0, len(bounds) - 1, 2)]):
        z = f"if(between(on/{FPS},{s},{e}),1+{ZMAX}*(on/{FPS}-{s})/{e - s},{z})"
    f.append(f"[s3]zoompan=z='{z}':x='clip({SCX}-iw/zoom/2,0,iw-iw/zoom)':y='clip({SCY}-ih/zoom/2,0,ih-ih/zoom)'"
             f":d=1:s={W}x{H}:fps={FPS},setsar=1[v0]")
    # 6. story stills with lyrics
    prev = "v0"
    for i, (n, s, e) in enumerate(CUTS):
        k = 4 + i
        inputs += [*loop(e - s), "-itsoffset", f"{s:.3f}", "-i", stills[n]]
        f.append(f"[{k}:v]format=yuv420p,{kb(W, H, s, e - s, 0.06)},setsar=1,ass=filename='{ass_f}'[c{i}]")
        f.append(f"[{prev}][c{i}]overlay=0:0:eof_action=pass:enable='between(t,{s},{e})'[v{i + 1}]")
        prev = f"v{i + 1}"
    # 7. Michael's video as the main shot; theater, opening and stills are the cutaways
    km = 4 + len(CUTS)
    inputs += ["-itsoffset", str(OFF), "-i", a.main]
    away = [(0.0, OPEN_END)] + [(s, e) for _, s, e in CUTS] + theater_cutaways()
    cond = "+".join(f"between(t,{s},{e - 0.001})" for s, e in away)
    f.append(f"[{km}:v]fps={FPS},format=yuv420p,setsar=1[m]")
    f.append(f"[{prev}][m]overlay=0:0:eof_action=pass:enable='not({cond})',format=yuv420p[vout]")

    cmd = ["ffmpeg", "-n", "-v", "error", "-stats"] + inputs + [
        "-filter_complex", ";".join(f), "-map", "[vout]", "-map", "0:a", "-c:a", "copy", "-t", str(dur),
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "10M", "-bufsize", "20M",
        "-profile:v", "high", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-colorspace", "bt709", "-movflags", "+faststart", a.out]
    print("Theater cutaways:", theater_cutaways())
    subprocess.run(cmd, check=True)
    print("done:", a.out)

if __name__ == "__main__":
    main()
