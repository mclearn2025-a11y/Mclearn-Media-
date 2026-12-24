#!/usr/bin/env python3
"""
McLearn Media - caption shifter and validator (non-destructive). Never changes lyric text.

shift:    move every cue by a fixed number of seconds (e.g. +12.00 for the "I Can't Tell" prelude,
          when captions were timed to the WAV and the video adds 12.00 s of picture before the song)
validate: check numbering, order, overlaps, very short or very long cues, line length, and that
          every cue ends before the video ends (with 30 fps frame rounding).

Usage
  python srt_shift_validate.py shift    IN.srt OUT.srt --seconds 12.0
  python srt_shift_validate.py validate IN.srt --video-duration 243.76 [--fps 30] [--report out.md]
Requires Python 3.9+ only.

Note: whether the WORDS match the singing, and exactly when each line starts, must be checked by
listening (a person, or a model that can hear audio). A simple signal-based "vocal detector" was
tried and rejected because it could not tell a correct file from a 6.6 s-shifted one.
"""
import argparse, math, os, re, sys

def t2s(s):
    h, m, r = s.strip().replace(".", ",").split(":"); sec, ms = r.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000

def s2t(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def read(path):
    out = []
    for b in re.split(r"\n\s*\n", open(path, encoding="utf-8-sig").read().strip()):
        r = b.strip().splitlines()
        i = 1 if (r and "-->" not in r[0]) else 0
        if len(r) > i and "-->" in r[i]:
            a, e = r[i].split("-->"); out.append((r[0].strip() if i else "", t2s(a), t2s(e), r[i + 1:]))
    return out

def write(path, cues):
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n\n".join(f"{k + 1}\n{s2t(s)} --> {s2t(e)}\n" + "\n".join(t) for k, (_, s, e, t) in enumerate(cues)) + "\n")

def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("shift"); p.add_argument("inp"); p.add_argument("out"); p.add_argument("--seconds", type=float, required=True)
    v = sub.add_parser("validate"); v.add_argument("inp"); v.add_argument("--video-duration", type=float)
    v.add_argument("--fps", type=float, default=30); v.add_argument("--report")
    a = ap.parse_args()
    cues = read(a.inp)
    if a.cmd == "shift":
        if os.path.abspath(a.out) == os.path.abspath(a.inp): sys.exit("refusing to overwrite input")
        sh = [(n, s + a.seconds, e + a.seconds, t) for n, s, e, t in cues]
        if any(s < 0 for _, s, _, _ in sh): sys.exit("shift would move a cue before 0:00")
        write(a.out, sh); print(f"wrote {a.out}: {len(sh)} cues shifted {a.seconds:+.3f} s"); return
    issues = []
    end_limit = None
    if a.video_duration:
        frames = math.floor(a.video_duration * a.fps + 1e-6); end_limit = frames / a.fps
    for k, (n, s, e, t) in enumerate(cues):
        tag = f"cue {k + 1} ({s2t(s)})"
        if n and n != str(k + 1): issues.append(f"{tag}: numbered {n}")
        if e <= s: issues.append(f"{tag}: ends before it starts")
        if e - s < 0.7: issues.append(f"{tag}: very short ({e - s:.2f} s)")
        if e - s > 8.0: issues.append(f"{tag}: very long ({e - s:.2f} s)")
        if k and s < cues[k - 1][2] - 1e-3: issues.append(f"{tag}: overlaps previous cue by {cues[k - 1][2] - s:.2f} s")
        if k and s < cues[k - 1][1]: issues.append(f"{tag}: out of order")
        if any(len(line) > 42 for line in t): issues.append(f"{tag}: a line is longer than 42 characters")
        if len(t) > 2: issues.append(f"{tag}: more than 2 lines")
        if end_limit is not None and e > end_limit + 1e-3: issues.append(f"{tag}: ends after the video ({end_limit:.3f} s)")
    lines = [f"# Caption validation: {os.path.basename(a.inp)}", f"- Cues: {len(cues)}",
             f"- First cue: {s2t(cues[0][1]) if cues else '-'} · last cue ends: {s2t(cues[-1][2]) if cues else '-'}"]
    if end_limit is not None:
        lines.append(f"- Video: {a.video_duration:.3f} s at {a.fps:g} fps = {math.floor(a.video_duration * a.fps + 1e-6)} whole frames = {end_limit:.3f} s")
    lines.append(f"- Issues: {len(issues)}"); lines += [f"  - {i}" for i in issues]
    lines.append("- Not checked here: whether the words match the singing (needs listening).")
    txt = "\n".join(lines) + "\n"; print(txt)
    if a.report: open(a.report, "w").write(txt)

if __name__ == "__main__":
    main()
