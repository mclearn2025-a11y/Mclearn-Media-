"""Measure rain streaks: thin bright vertical lines found with a horizontal white top-hat.
Reports streaks per 100k px, mean length, mean brightness lift, and vertical speed (px/frame) by matching frames."""
import cv2, numpy as np, sys, subprocess
def streaks(g):
    th = cv2.morphologyEx(g, cv2.MORPH_TOPHAT, np.ones((1, 9), np.uint8))
    b = (th > 10).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(b, 8)
    keep = [(st[c], th[lab == c].mean()) for c in range(1, n) if st[c][3] >= 8 and st[c][3] >= 2.5 * st[c][2]]
    return th, keep
def read(path, t, n=2):
    raw = subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',path,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(n, 1920, 1080)
