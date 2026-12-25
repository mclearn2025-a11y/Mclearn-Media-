#!/usr/bin/env python3
"""
McLearn Media Cinematic Series - non-destructive chapter bridge.

Builds a NEW short bridge clip that links the end of one chapter to the start of the next:
    [last TAIL s of chapter A] -> fade -> [chapter title card] -> fade -> [first HEAD s of chapter B]
Original masters are only read, never modified. Output goes to a new file.

Chapter order: 1 Who Got Your Back?  ->  2 Who Am I?  ->  3 I Can't Tell

Usage
  python chapter_bridge.py --prev WGYB_v4.mp4 --next WhoAmI_9x16.mp4 \
      --number TWO --title "WHO AM I?" --line "Everyone has a guess." --out bridge_1_to_2_9x16.mp4
  # Without --next (chapter B not recovered yet) it renders A's ending + the title card only.

Options: --size 1080x1920 (9:16) or 1920x1080 (16:9); --tail 4 --card 4 --head 4 --fade 0.8
Requires: Python 3.9+, Pillow, ffmpeg (libx264, aac).
"""
import argparse, os, subprocess, tempfile, json
from PIL import Image, ImageDraw, ImageFont

FONTS = {
    "title": ["/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf",
              "/usr/share/fonts/opentype/inter/Inter-Bold.otf"],
    "small": ["/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", "/usr/share/fonts/opentype/inter/Inter-Bold.otf"],
    "italic": ["/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf",
               "/usr/share/fonts/opentype/inter/Inter-Italic.otf"],
}
GOLD, WHITE, DIM = (232, 192, 96), (240, 240, 244), (150, 150, 160)

def font(kind, size):
    for p in FONTS[kind]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", path],
                         capture_output=True, text=True, check=True).stdout
    return float(json.loads(out)["format"]["duration"])

def card(path, w, h, number, title, line):
    im = Image.new("RGB", (w, h), (8, 8, 12)); d = ImageDraw.Draw(im)
    u = min(w, h) / 1080
    def centre(y, text, f, fill):
        tw = d.textlength(text, font=f); d.text(((w - tw) / 2, y), text, font=f, fill=fill)
    cy = h * 0.40
    centre(cy - 150 * u, "McLEARN MEDIA PRESENTS", font("small", int(30 * u)), DIM)
    centre(cy - 90 * u, f"CHAPTER {number}", font("small", int(44 * u)), GOLD)
    d.line([(w / 2 - 160 * u, cy - 20 * u), (w / 2 + 160 * u, cy - 20 * u)], fill=GOLD, width=max(2, int(3 * u)))
    centre(cy + 10 * u, title, font("title", int(130 * u)), WHITE)
    if line:
        centre(cy + 190 * u, line, font("italic", int(40 * u)), DIM)
    centre(h - 120 * u, "MP  ·  A McLearn Media Cinematic Series", font("small", int(26 * u)), DIM)
    im.save(path)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prev", required=True); ap.add_argument("--next")
    ap.add_argument("--number", required=True); ap.add_argument("--title", required=True)
    ap.add_argument("--line", default=""); ap.add_argument("--out", required=True)
    ap.add_argument("--size", default="1080x1920"); ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--tail", type=float, default=4); ap.add_argument("--card", type=float, default=4)
    ap.add_argument("--head", type=float, default=4); ap.add_argument("--fade", type=float, default=0.8)
    a = ap.parse_args()
    for p in [a.prev, a.next]:
        if p and os.path.abspath(p) == os.path.abspath(a.out):
            raise SystemExit("refusing to overwrite an input master")
    if os.path.exists(a.out): raise SystemExit(f"refusing to overwrite: {a.out}")
    w, h = map(int, a.size.split("x")); F = a.fade
    tmp = tempfile.mkdtemp(); png = os.path.join(tmp, "card.png"); card(png, w, h, a.number, a.title, a.line)
    fit = f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:black,setsar=1,fps={a.fps},format=yuv420p"
    ss = max(0.0, duration(a.prev) - a.tail)
    inputs = ["-ss", f"{ss:.3f}", "-t", str(a.tail), "-i", a.prev,
              "-loop", "1", "-framerate", str(a.fps), "-t", str(a.card), "-i", png]
    f = [f"[0:v]{fit}[a0]", f"[1:v]setsar=1,format=yuv420p[c0]",
         f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=out:st={a.tail - F}:d={F}[aa]",
         f"[a0][c0]xfade=transition=fade:duration={F}:offset={a.tail - F}[v1]"]
    sil = a.card - (2 * F if a.next else F)
    card_audio = f"anullsrc=r=48000:cl=stereo,atrim=duration={sil:.3f}[sil]"
    f.append(card_audio)
    if a.next:
        inputs += ["-t", str(a.head), "-i", a.next]
        off2 = a.tail + a.card - 2 * F
        f += [f"[2:v]{fit}[b0]", f"[v1][b0]xfade=transition=fade:duration={F}:offset={off2}[v]",
              f"[2:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:st=0:d={F}[ba]",
              "[aa][sil][ba]concat=n=3:v=0:a=1[a]"]
    else:
        f += [f"[v1]fade=t=out:st={a.tail + a.card - F - 0.6}:d=0.6[v]", "[aa][sil]concat=n=2:v=0:a=1[a]"]
    subprocess.run(["ffmpeg", "-n", "-v", "error", *inputs, "-filter_complex", ";".join(f),
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", a.out], check=True)
    print("done:", a.out)

if __name__ == "__main__":
    main()
