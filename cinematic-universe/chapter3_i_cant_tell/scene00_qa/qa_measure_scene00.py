#!/usr/bin/env python3
"""QA for Scene 00 plates built from a grid test plate: motion smoothness vs the ideal zoom, and bubble timing.
Usage: python qa_measure_scene00.py MASTERS_DIR   (expects Scene00_Lexus_Opening_16x9.mp4 and _9x16.mp4 made from a 60 px grid plate)"""
import subprocess, sys, numpy as np
D = sys.argv[1]
def crop(f, w, h, x, y):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', f'crop={w}:{h}:{x}:{y},format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(float)
for asp, W, row, boxes in (('16x9', 1920, 330, {'MICHAEL': (116, 756, 920, 960), 'MP': (1000, 756, 1810, 960)}),
                           ('9x16', 1080, 1010, {'MICHAEL': (86, 308, 994, 538), 'MP': (86, 1402, 994, 1632)})):
    f = f'{D}/Scene00_Lexus_Opening_{asp}.mp4'
    v = crop(f, W, 2, 0, row)[:, 0]; r0 = v[0]
    x = [i for i in range(40, 300) if r0[i] > r0[i - 1] and r0[i] >= r0[i + 1] and r0[i] > np.median(r0) + 15][0]; p = []
    for fr in v:
        xs = np.arange(int(round(x)) - 8, int(round(x)) + 9); seg = fr[xs] - fr[xs].min(); k = np.argmax(seg); lo, hi = max(0, k - 3), min(17, k + 4)
        x = (seg[lo:hi] * xs[lo:hi]).sum() / seg[lo:hi].sum(); p.append(x)
    p = np.array(p); z = np.minimum(1 + np.arange(len(p)) * 0.00015, 1.055); err = p - (W / 2 + (p[0] - W / 2) * z)
    print(f'{asp}: {len(p)} frames | max error vs ideal zoom {abs(err).max():.2f} px | rms {np.sqrt((err ** 2).mean()):.2f} px | largest jerk {abs(np.diff(err)).max():.2f} px')
    for name, (x0, y0, x1, y1) in boxes.items():
        a = crop(f, x1 - x0, y1 - y0, x0, y0).reshape(len(p), -1)
        on = (a > 150).mean(1) > 0.02; tog = [i for i in range(1, len(on)) if on[i] != on[i - 1]]
        print(f'   {name} bubble on/off at s: {[round(t / 30, 3) for t in tog]}')
