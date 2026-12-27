"""Preview the clean-up + lyric layer on single frames (no render). Usage: preview_frames.py OUT.png t1 t2 ... (v5 clock)"""
import sys, json, subprocess, numpy as np, cv2
sys.path.insert(0, '/home/claude/cu_work'); import ch1_scene_lyric_rebuild as R
from PIL import Image
cues = json.load(open('/home/claude/rb/ch1_cues_1m20-2m30_PROVISIONAL.json'))['cues']
def src_time(t):
    for n, s, e, ds, de in R.SEG:
        if ds <= t < de: return s + (t - ds) * (e - s) / (de - ds) - R.OFF
def frame(t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{src_time(t):.3f}', '-i', R.ANIM, '-frames:v', '1', '-vf', 'scale=1080:1920',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3).copy()
def main():
    tiles = []
    for t in map(float, sys.argv[2:]):
        fr = frame(t); orig = fr.copy(); k = int((t - 80) * 30)
        chorus = R.CHORUS_DST[0] <= t < R.CHORUS_DST[1]; tit = R.title_on(fr)
        if not tit: R.clean_band(fr, R.VERSE['band'], R.verse_mask, k)
        if tit or chorus: R.clean_band(fr, R.CHORUS['band'], R.chorus_mask, k)
        y0, y1 = (230, 620) if not tit else (780, 1060)
        tiles.append(np.vstack([orig[y0:y1], fr[y0:y1]]))
    w = max(x.shape[0] for x in tiles); tiles = [np.pad(x, ((0, w - x.shape[0]), (0, 0), (0, 0))) for x in tiles]
    Image.fromarray(np.hstack(tiles)).resize((540 * len(tiles), w // 2)).save(sys.argv[1])

if __name__ == '__main__':
    main()
