#!/usr/bin/env python3
"""
McLearn Media Cinematic Series - Chapter One -> Chapter Two transition, v2 (footage version).

Keeps the approved guess sequence from the 14 s ending sting ("THE SUCCESS STORY?", "THE KING?",
"THE PRISONER?", "THE MASK?" struck through in red), then, on the mask's white shatter flash, cuts
straight into a REAL Chapter Two shot from the "Who Am I?" Guessing Game master with its own
soundtrack fading in. A "CHAPTER TWO · WHO AM I?" title rides over the footage for a few seconds.
Originals are only read; the output is a new file.

Usage
  python ch1_to_ch2_transition_v2.py --sting MP_Ch1_to_Ch2_Ending_Sting_16x9.mp4 \
      --next MP_Who_Am_I_Guessing_Game_McLearnMedia_16x9.mp4 --next-start 0 --next-len 8 \
      --out MP_Ch1_to_Ch2_Transition_v2_16x9.mp4
  (--next-start = second in the Who Am I? master where the chosen Michael/MP shot begins)

Requires Python 3.9+, Pillow, ffmpeg (libx264, aac).
"""
import argparse, json, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

SHATTER = 6.7            # white flash in the sting (see ch1_to_ch2_teaser.py)
CUT = 7.25               # leave the sting inside the shatter flash (after the MASK strike)
XF = 0.5                 # white-to-footage dissolve
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
INTER_SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"

def probe(p):
    s = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=width,height", "-of", "json", p], capture_output=True, text=True,
                                  check=True).stdout)["streams"][0]
    return s["width"], s["height"]

def title_png(path, w, h):
    u = min(w, h) / 1080
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    band_h = int(250 * u); y0 = h - band_h - int((300 if h > w else 90) * u)
    for i in range(band_h):                                   # soft dark band behind the title
        a = int(150 * (1 - abs(i - band_h / 2) / (band_h / 2)) ** 0.7)
        d.line([(0, y0 + i), (w, y0 + i)], fill=(0, 0, 0, a))
    f1, f2 = ImageFont.truetype(INTER_SB, int(34 * u)), ImageFont.truetype(ANTON, int(110 * u))
    t1, t2 = "CHAPTER TWO", "WHO AM I?"
    d.text(((w - d.textlength(t1, font=f1)) / 2, y0 + 30 * u), t1, font=f1, fill=(232, 192, 96, 255))
    d.text(((w - d.textlength(t2, font=f2)) / 2, y0 + 80 * u), t2, font=f2, fill=(244, 244, 248, 255))
    im.save(path)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sting", required=True); ap.add_argument("--next", required=True)
    ap.add_argument("--next-start", type=float, default=0.0); ap.add_argument("--next-len", type=float, default=8.0)
    ap.add_argument("--out", required=True); ap.add_argument("--fps", type=int, default=30)
    a = ap.parse_args()
    if os.path.abspath(a.out) in (os.path.abspath(a.sting), os.path.abspath(a.next)):
        raise SystemExit("refusing to overwrite an input")
    if os.path.exists(a.out): raise SystemExit(f"refusing to overwrite: {a.out}")
    w, h = probe(a.sting)
    png = os.path.join(tempfile.mkdtemp(), "title.png"); title_png(png, w, h)
    fit = f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:black,setsar=1,fps={a.fps},format=yuv420p"
    t_in, t_out = CUT - XF + 1.0, CUT - XF + 4.6           # title on the footage
    f = [f"[0:v]trim=0:{CUT},setpts=PTS-STARTPTS,fps={a.fps},format=yuv420p,setsar=1[s]",
         f"[1:v]{fit}[n]",
         f"[s][n]xfade=transition=fadewhite:duration={XF}:offset={CUT - XF}[v0]",
         f"[2:v]format=rgba,fade=t=in:st={t_in}:d=0.6:alpha=1,fade=t=out:st={t_out}:d=0.7:alpha=1[ti]",
         "[v0][ti]overlay=0:0:shortest=1,format=yuv420p[v]",
         f"[0:a]atrim=0:{CUT},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo[sa]",
         f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:st=0:d=0.8[na]",
         f"[sa][na]acrossfade=d={XF}[a]"]
    total = CUT - XF + a.next_len
    cmd = ["ffmpeg", "-n", "-v", "error", "-i", a.sting, "-ss", str(a.next_start), "-t", str(a.next_len), "-i", a.next,
           "-loop", "1", "-framerate", str(a.fps), "-t", f"{total:.3f}", "-i", png,
           "-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}",
           "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", a.out]
    subprocess.run(cmd, check=True); print("done:", a.out, f"({total:.2f} s)")

if __name__ == "__main__":
    main()
