#!/usr/bin/env python3
"""
McLearn Media Cinematic Series - Chapter One -> Chapter Two ending ("The Guessing Game" tease).
Renders an original 14-second ending sting, in 9:16 or 16:9:
  the guesses people make about MP appear and are struck through in red (the motif of
  "Who Am I?"), "THE MASK?" shatters to white, then
  "McLEARN MEDIA PRESENTS / CHAPTER TWO / WHO AM I?" with the line "Everyone has a guess."
Audio is synthesised here (low drone that swells, a soft hit on every strike), so no outside
music is used. Output: 30 fps, h264 + AAC 48 kHz stereo.

Usage: python ch1_to_ch2_teaser.py 9x16 out.mp4      (or 16x9)
Requires Python 3.9+, Pillow, numpy, ffmpeg.
"""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont

ORI, OUT = sys.argv[1], sys.argv[2]
W, H = (1080, 1920) if ORI == "9x16" else (1920, 1080)
FPS, DUR = 30, 14.0
U = min(W, H) / 1080
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
INTER_SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
GOLD, WHITE, RED, DIM = (232, 192, 96), (244, 244, 248), (214, 40, 46), (150, 150, 162)

# (appear, strike) times for each guess - the guesses from the Who Am I? Guessing Game
GUESSES = [(0.9, 1.8, "THE SUCCESS STORY?"), (2.5, 3.4, "THE KING?"),
           (4.1, 5.0, "THE PRISONER?"), (5.7, 6.7, "THE MASK?")]
STRIKE_D = 0.35
FLASH = 6.7                        # the mask shatters
TITLE = [(8.0, "McLEARN MEDIA PRESENTS"), (8.6, "CHAPTER TWO"), (9.2, "WHO AM I?"), (10.2, "Everyone has a guess.")]
FADE_OUT = (12.6, 14.0)

def F(path, size):
    f = ImageFont.truetype(path, int(size * U))
    if "Lora" in path:
        try: f.set_variation_by_name("Italic")
        except Exception: pass
    return f

f_guess, f_mask = F(ANTON, 100 if ORI == "9x16" else 104), F(ANTON, 170 if ORI == "9x16" else 150)
f_small, f_chap = F(INTER_SB, 30), F(INTER_SB, 46)
f_title, f_line = F(ANTON, 190 if ORI == "9x16" else 170), F(LORA, 44)

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

def text_layer(text, font, fill, alpha, scale=1.0):
    """Return (RGBA image, w, h) of text, optionally scaled."""
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    l, t, r, b = d.textbbox((0, 0), text, font=font)
    im = Image.new("RGBA", (r - l + 8, b - t + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - l, 4 - t), text, font=font, fill=fill + (int(255 * alpha),))
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    return im

def put(frame, layer, cx, cy):
    frame.alpha_composite(layer, (int(cx - layer.width / 2), int(cy - layer.height / 2)))

def frame_at(t):
    fr = Image.new("RGBA", (W, H), (6, 6, 10, 255))
    # soft warm vignette glow in the centre
    if not hasattr(frame_at, "glow"):
        y, x = np.mgrid[0:H, 0:W]
        r = np.sqrt(((x - W / 2) / (W * 0.6)) ** 2 + ((y - H / 2) / (H * 0.55)) ** 2)
        g = np.clip(1 - r, 0, 1) ** 2
        a = np.zeros((H, W, 4), np.uint8); a[..., 0], a[..., 1], a[..., 2] = 60, 38, 18
        a[..., 3] = np.clip(g * 120 + np.random.default_rng(1).uniform(-1.5, 1.5, g.shape), 0, 255).astype(np.uint8); frame_at.glow = Image.fromarray(a, "RGBA")
    fr.alpha_composite(frame_at.glow)
    cy = H * 0.46
    for i, (t0, ts, txt) in enumerate(GUESSES):
        nxt = GUESSES[i + 1][0] if i + 1 < len(GUESSES) else FLASH + 0.25
        if not (t0 <= t < nxt + 0.25):
            continue
        a_in = ease((t - t0) / 0.3); a_out = 1 - ease((t - nxt) / 0.25)
        mask = txt == "THE MASK?"
        lay = text_layer(txt, f_mask if mask else f_guess, WHITE, a_in * a_out, 1.0 + 0.04 * ease((t - t0) / 1.2))
        put(fr, lay, W / 2, cy)
        if t >= ts:                                   # red strike drawn left to right
            k = ease((t - ts) / STRIKE_D)
            x0 = W / 2 - lay.width / 2 - 14 * U; x1 = x0 + (lay.width + 28 * U) * k
            ImageDraw.Draw(fr).line([(x0, cy + 4 * U), (x1, cy - 2 * U)], fill=RED + (int(255 * a_out),),
                                    width=max(6, int(12 * U)))
    if FLASH <= t < FLASH + 0.9:                      # the shatter: white flash that falls off
        a = int(255 * (1 - ease((t - FLASH) / 0.9)) * 0.85)
        fr.alpha_composite(Image.new("RGBA", (W, H), (255, 246, 230, a)))
    ty = H * (0.40 if ORI == "9x16" else 0.36)
    pos = {"McLEARN MEDIA PRESENTS": (f_small, DIM, ty - 170 * U),
           "CHAPTER TWO": (f_chap, GOLD, ty - 100 * U),
           "WHO AM I?": (f_title, WHITE, ty + 60 * U),
           "Everyone has a guess.": (f_line, DIM, ty + 230 * U)}
    for t0, txt in TITLE:
        if t >= t0:
            font, col, y = pos[txt]
            a = ease((t - t0) / 0.6)
            sc = 1.0 + (0.03 * ease((t - t0) / 4.0) if txt == "WHO AM I?" else 0)
            put(fr, text_layer(txt, font, col, a, sc), W / 2, y)
            if txt == "CHAPTER TWO":
                hw = 170 * U * ease((t - t0) / 0.8)
                ImageDraw.Draw(fr).line([(W / 2 - hw, ty - 52 * U), (W / 2 + hw, ty - 52 * U)],
                                        fill=GOLD + (int(255 * a),), width=max(2, int(3 * U)))
    put(fr, text_layer("A McLearn Media Cinematic Series  ·  MP", f_small, DIM, 0.8), W / 2, H - 90 * U)
    if t >= FADE_OUT[0]:
        a = int(255 * ease((t - FADE_OUT[0]) / (FADE_OUT[1] - FADE_OUT[0])))
        fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, a)))
    if t < 0.6:
        fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * (1 - ease(t / 0.6))))))
    return fr.convert("RGB")

def audio(path):
    sr = 48000; n = int(sr * DUR); t = np.arange(n) / sr
    env = np.clip(t / 6.0, 0, 1) ** 1.5 * np.clip((DUR - t) / 1.6, 0, 1)
    drone = (np.sin(2 * np.pi * 55 * t) + 0.55 * np.sin(2 * np.pi * 82.41 * t) + 0.25 * np.sin(2 * np.pi * 110 * t))
    drone *= (0.85 + 0.15 * np.sin(2 * np.pi * 0.25 * t)) * env * 0.16
    hits = np.zeros(n); rng = np.random.default_rng(7)
    for _, ts, txt in GUESSES:                      # soft low hit on each strike
        i = int(ts * sr); L = int(0.9 * sr); tt = np.arange(L) / sr
        big = 1.8 if txt == "THE MASK?" else 1.0
        h = (np.sin(2 * np.pi * 48 * tt) * np.exp(-tt * 6) + 0.25 * rng.standard_normal(L) * np.exp(-tt * 30)) * 0.33 * big
        hits[i:i + L] += h[: max(0, min(L, n - i))]
    i = int(9.2 * sr); L = int(3.5 * sr); tt = np.arange(L) / sr   # title swell
    hits[i:i + L] += np.sin(2 * np.pi * 41.2 * tt) * np.exp(-tt * 1.2) * 0.30
    mono = drone + hits
    left = mono; right = np.roll(mono, 240) * 0.96            # slight width
    st = np.stack([left, right], 1); st /= max(1.0, np.abs(st).max() / 0.89)
    (st * 32767).astype("<i2").tofile(path)

def main():
    import os
    if os.path.exists(OUT): raise SystemExit(f"refusing to overwrite: {OUT}")
    wav = OUT + ".pcm"; audio(wav)
    p = subprocess.Popen(["ffmpeg", "-n", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-f", "s16le", "-ar", "48000", "-ac", "2", "-i", wav,
                          "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "320k", "-shortest", "-movflags", "+faststart", OUT],
                         stdin=subprocess.PIPE)
    for k in range(int(DUR * FPS)):
        p.stdin.write(frame_at(k / FPS).tobytes())
    p.stdin.close(); code = p.wait(); os.remove(wav)
    if code: raise SystemExit(f"ffmpeg failed ({code}); do not use {OUT}")
    print("done:", OUT)

if __name__ == "__main__":
    main()
