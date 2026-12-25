#!/usr/bin/env python3
"""Join the three REAL caption files into one full-timeline SRT. Never edits or invents words.
Each file's clock must be stated, so captions that were already shifted cannot be shifted twice.

  python3 make_captions.py --prelude P.srt --song S.srt --song-clock own --teaser T.srt --teaser-clock own --out ALL.srt

own  = the file starts at 0:00 of its own section (song +12.00s, teaser +233.88s)
full = the file is already timed on the finished 4:03.76 video (no shift)
"""
import argparse, pathlib, re
SONG_START, SONG_END, END = 12.0, 233.88, 243.76
STAMP = r'(\d+):(\d\d):(\d\d)[,.](\d{3})'

def read_srt(path):
    text = path.read_text(encoding='utf-8-sig').replace('\r\n', '\n')
    marks = list(re.finditer(STAMP + r'[ \t]*-->[ \t]*' + STAMP + r'[^\n]*\n?', text)); cues = []
    if not marks: raise SystemExit(f'no captions found in {path}')
    for i, m in enumerate(marks):
        v = list(map(int, m.groups()))
        a, b = (v[k]*3600 + v[k+1]*60 + v[k+2] + v[k+3]/1000 for k in (0, 4))
        body = text[m.end(): marks[i+1].start() if i+1 < len(marks) else len(text)]
        if i+1 < len(marks): body = re.sub(r'\n?\d+[ \t]*\n?$', '', body)   # next cue's number
        if not body.strip(): raise SystemExit(f'empty caption at {a:.3f}s in {path}')
        cues.append((a, b, body.strip()))
    return cues

def check_cues(cues, lo, hi, name):
    prev = lo
    for a, b, _ in cues:
        if b <= a: raise SystemExit(f'{name}: caption at {a:.3f}s ends before it starts')
        if a < lo - .001 or b > hi + .001: raise SystemExit(f'{name}: caption {a:.3f}-{b:.3f}s is outside {lo:.2f}-{hi:.2f}s; check the clock setting')
        if a < prev - .001: raise SystemExit(f'{name}: caption at {a:.3f}s overlaps the one before it')
        prev = b

def stamp(t):
    ms = round(t*1000); return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for n in ('prelude', 'song', 'teaser'): ap.add_argument('--'+n, type=pathlib.Path)
    for n in ('song', 'teaser'): ap.add_argument(f'--{n}-clock', choices=['own', 'full'])
    ap.add_argument('--out', type=pathlib.Path, required=True); a = ap.parse_args()
    if a.out.exists(): raise SystemExit(f'output exists: {a.out}; choose a new filename')
    out = []
    for n, start, lo, hi in (('prelude', 0, 0, SONG_START), ('song', SONG_START, SONG_START, SONG_END), ('teaser', SONG_END, SONG_END, END)):
        f = getattr(a, n)
        if not f: print(f'NOTE: no {n} captions supplied'); continue
        clock = getattr(a, n+'_clock', 'full')
        if n != 'prelude' and not clock: raise SystemExit(f'say how {f} is timed: --{n}-clock own or --{n}-clock full')
        d = start if clock == 'own' else 0
        cues = [(x+d, y+d, t) for x, y, t in read_srt(f)]; check_cues(cues, lo, hi, n); out += cues
    if not out: raise SystemExit('no caption files supplied')
    a.out.write_text('\n'.join(f'{i}\n{stamp(x)} --> {stamp(y)}\n{t}\n' for i, (x, y, t) in enumerate(out, 1)), encoding='utf-8')
    print(f'wrote {a.out}: {len(out)} captions. Check every line against the vocal before release.')
if __name__ == '__main__': main()
