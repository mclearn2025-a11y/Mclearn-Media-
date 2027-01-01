#!/usr/bin/env python3
"""The Weight of Truth - closing credits (editable). Builds 16x9 1920x1080 and 9x16 1080x1920, 30 fps, H.264,
silent AAC 48 kHz stereo track (ChatGPT lays the Ch4 outro / bed under it), faststart.
Background: procedural night rain + drifting gold dust + slow anchor-chain motif line (no stock, no faces).
Edit CREDITS below; every line is plain text. Refuses to overwrite.
Usage: build_closing_credits.py OUT_DIR [--seconds 40]"""
import argparse, pathlib, subprocess as sp, sys

CREDITS = [  # (style, text); style: T=title, S=section head, N=name line, G=gap
    ('T', 'THE WEIGHT OF TRUTH'), ('N', 'A McLearn Media cinematic series'), ('G', ''),
    ('S', 'CHAPTER ONE'), ('N', 'Who Got Your Back?'),
    ('S', 'CHAPTER TWO'), ('N', 'Who Am I?'),
    ('S', 'CHAPTER THREE'), ('N', "I Can't Tell"),
    ('S', 'CHAPTER FOUR'), ('N', "Words Don't Weigh What Actions Owe"), ('G', ''),
    ('S', 'PERFORMED BY'), ('N', 'MP'),
    ('S', 'WRITTEN AND PRODUCED BY'), ('N', 'Michael Shun McLaurin'),
    ('S', 'MUSIC PUBLISHED BY'), ('N', 'McLearn Media (BMI)'),
    ('S', 'FAMILY PHOTOGRAPHS'), ('N', 'Courtesy of the McLaurin family'),
    ('S', 'PRODUCTION'), ('N', 'Visuals, music and engineering'), ('N', 'created with AI-assisted tools'),
    ('N', 'under the direction of'), ('N', 'Michael Shun McLaurin'), ('G', ''),
    ('S', 'RECORD LABEL'), ('N', 'McLearn Media LLC'), ('N', 'Brandon, Mississippi'), ('G', ''),
    ('N', '© 2026 McLearn Media LLC. All rights reserved.'),
]
END_CARD = ['McLEARN MEDIA', 'Hear the full songs', 'mclearn-songs.mclearn2025.workers.dev/mp']

def ass(W, H, secs):
    vertical = H > W
    sT, sS, sN = (86, 30, 44) if not vertical else (112, 42, 60)   # v3: larger type for phones
    size = {'T': sT, 'S': sS, 'N': sN, 'G': sN}
    y, lines, prev = 0.0, [], None
    for st, tx in CREDITS:
        if st == 'G': y += sN * 1.2; prev = st; continue
        if st == 'S' and prev not in (None, 'G'): y += sN * 0.9      # breathing room above each heading
        if st == 'N' and prev == 'T': y += sT * 0.25
        lines.append((st, tx, y))
        y += size[st] * (1.55 if st != 'T' else 1.25)
        prev = st
    total = y
    roll_end = secs - 8.0               # last 8 s = end card
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: T,Anton,{sT},&H0063B9E6,&H0063B9E6,&H00000000,&H64000000,0,0,0,0,100,100,6,0,1,0,3,8,60,60,0,1
Style: S,Inter SemiBold,{sS},&H0063B9E6,&H0063B9E6,&H00000000,&H64000000,0,0,0,0,100,100,8,0,1,0,2,8,60,60,0,1
Style: N,Lora,{sN},&H00F2EEE8,&H00F2EEE8,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,0,2,8,60,60,0,1
Style: E,Anton,{int(sT*1.15)},&H0063B9E6,&H0063B9E6,&H00000000,&H64000000,0,0,0,0,100,100,10,0,1,0,3,5,60,60,0,1
Style: F,Inter SemiBold,{sS+4},&H00F2EEE8,&H00F2EEE8,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,0,2,5,60,60,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    def t(s): return f"{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}"
    ev, fade_in = [], 1.0
    start_off = H + 20                      # first line enters from below
    end_off = int(H * 0.42) - total         # last line sits at 42% height when the roll ends
    for st, tx, ly in lines:
        if st == 'G': continue
        y0, y1 = int(start_off + ly), int(end_off + ly)
        ev.append(f"Dialogue: 1,{t(0)},{t(roll_end)},{st},,0,0,0,,{{\\move({W//2},{y0},{W//2},{y1})\\fad(0,700)}}{tx}")
    cy = H // 2
    e0 = roll_end
    ev.append(f"Dialogue: 2,{t(e0)},{t(secs)},E,,0,0,0,,{{\\pos({W//2},{cy - int(sT*0.55)})\\fad(900,900)}}{END_CARD[0]}")
    ev.append(f"Dialogue: 2,{t(e0+0.8)},{t(secs)},F,,0,0,0,,{{\\pos({W//2},{cy + int(sT*0.45)})\\fad(700,900)}}{END_CARD[1]}")
    ev.append(f"Dialogue: 2,{t(e0+1.2)},{t(secs)},F,,0,0,0,,{{\\pos({W//2},{cy + int(sT*1.0)})\\fad(700,900)\\c&H0063B9E6&}}{END_CARD[2]}")
    return hdr + '\n'.join(ev) + '\n'

def safe_area_check(W, H, secs, margin=0.05):
    """Render ONLY the text layer over black, every 0.5 s, through libass itself; fail if any text pixel
    lands in the outer margin (5% each side) of the frame. This measures the real glyphs, not an estimate."""
    import tempfile, numpy as np
    with tempfile.TemporaryDirectory() as d:
        ap = pathlib.Path(d) / 'c.ass'; ap.write_text(ass(W, H, secs), encoding='utf-8')
        raw = sp.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', f'color=c=black:s={W}x{H}:r=2:d={secs}',
                      '-vf', f"ass='{ap}',format=gray", '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W)
    mx, worst = int(W * margin), []
    for i, f in enumerate(fr):
        cols = np.where(f.max(axis=0) > 40)[0]
        if len(cols) and (cols[0] < mx or cols[-1] >= W - mx):
            worst.append((i / 2, int(cols[0]), int(cols[-1])))
    if worst: sys.exit(f'SAFE-AREA FAIL {W}x{H}: text reaches the outer {margin:.0%} at {worst[:5]}')
    return len(fr)

def render(out, W, H, secs):
    name = f"MP_Weight_of_Truth_Closing_Credits_v4_{'16x9' if W > H else '9x16'}_{W}x{H}"
    mp4, ap = out / f'{name}.mp4', out / f'{name}.ass'
    for p in (mp4, ap):
        if p.exists(): sys.exit(f'REFUSED: {p} exists')
    ap.write_text(ass(W, H, secs), encoding='utf-8')
    # background: deep navy gradient, two rain layers (long thin streaks), gold dust, slow vignette breathing
    w4, h4 = W // 4, H // 4
    # particle masks are grey; they become the ALPHA of solid colours, so only the specks carry colour
    bg = (f"gradients=s={W}x{H}:c0=0x0b1220:c1=0x020306:x0=0:y0=0:x1=0:y1={H}:r=30:d={secs},format=yuv420p[base];"
          f"nullsrc=s={w4}x{h4}:r=30:d={secs},geq=lum='if(lt(random(1)\\,0.006)\\,255\\,0)':cb=128:cr=128,"
          f"scroll=v=0.06:h=0.008,scale={W}:{H}:flags=neighbor,gblur=sigma=1.2:sigmaV=14,format=gray,"
          f"lutyuv=y='min(val*2.2\\,200)'[rm];"
          f"color=c=0xbcd3ff:s={W}x{H}:r=30:d={secs},format=yuva420p[rc];[rc][rm]alphamerge[rain];"
          f"nullsrc=s={w4}x{h4}:r=30:d={secs},geq=lum='if(lt(random(1)\\,0.0012)\\,255\\,0)':cb=128:cr=128,"
          f"scroll=v=-0.002:h=0.001,scale={W}:{H}:flags=bicubic,gblur=sigma=3,format=gray,"
          f"lutyuv=y='min(val*3\\,255)'[dm];"
          f"color=c=0xe6b963:s={W}x{H}:r=30:d={secs},format=yuva420p[dc];[dc][dm]alphamerge[dust];"
          f"[base][rain]overlay[b1];[b1][dust]overlay,"
          f"vignette=angle='PI/4+0.05*sin(2*PI*t/10)'[bg];"
          f"[bg]ass='{ap}',fade=t=in:st=0:d=1,fade=t=out:st={secs-1.2}:d=1.2,format=yuv420p[v]")
    cmd = ['ffmpeg', '-v', 'error', '-n', '-filter_complex', bg, '-f', 'lavfi', '-t', str(secs), '-i',
           'anullsrc=r=48000:cl=stereo', '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'fast', '-crf', '17',
           '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-shortest',
           '-movflags', '+faststart', str(mp4)]
    sp.run(cmd, check=True)
    return mp4

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('out'); a.add_argument('--seconds', type=float, default=40)
    a = a.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    for W, H in ((1920, 1080), (1080, 1920)):
        n = safe_area_check(W, H, a.seconds)   # real libass render, BOTH aspects, before any final render
        print(f'safe-area check {W}x{H}: PASS on {n} frames')
    for W, H in ((1920, 1080), (1080, 1920)):
        print(render(out, W, H, a.seconds))
