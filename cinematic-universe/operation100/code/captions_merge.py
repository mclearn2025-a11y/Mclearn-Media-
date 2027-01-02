#!/usr/bin/env python3
"""Build one SRT + WebVTT per edition from the chapters' own caption files, shifted to where each chapter
sits in the movie. Wording is copied exactly; no cue is invented. Chapters or slots without a verified caption
file get none (listed as exceptions). Cues must stay inside their chapter; any that would not are dropped and
listed. Usage: captions_merge.py OUT_VERSION_DIR captions_map.json   (refuses to overwrite)"""
import json, pathlib, re, sys

def parse(p):
    txt = pathlib.Path(p).read_text(encoding='utf-8-sig').replace('\r', '')
    cues = []
    for b in re.split(r'\n\s*\n', txt.strip()):
        L = b.splitlines()
        i = next((k for k, l in enumerate(L) if '-->' in l), None)
        if i is None: continue
        a, e = [x.strip().split()[0] for x in L[i].split('-->')]
        cues.append((t2s(a), t2s(e), '\n'.join(L[i + 1:]).strip()))
    return cues
def t2s(x):
    x = x.replace(',', '.'); h, m, s = (['0'] + x.split(':'))[-3:]; return int(h) * 3600 + int(m) * 60 + float(s)
def s2t(s, sep): h = int(s // 3600); m = int(s % 3600 // 60); return f"{h:02d}:{m:02d}:{s % 60:06.3f}".replace('.', sep)

out, cmap = pathlib.Path(sys.argv[1]), json.loads(pathlib.Path(sys.argv[2]).read_text())
man = json.loads((out / 'assembly_manifest.json').read_text())
report = {}
for ed, E in man['editions'].items():
    allc, exc, dropped = [], [], []
    for s in E['segments']:
        m = cmap.get(s['id'])
        if not m: exc.append(s['id']); continue
        for a, e, t in parse(m['file']):
            a2, e2 = s['start_s'] + m.get('offset_s', 0) + a, s['start_s'] + m.get('offset_s', 0) + e
            if a2 < s['start_s'] - 0.01 or e2 > s['end_s'] + 0.01: dropped.append((s['id'], round(a, 2), t[:40])); continue
            allc.append((a2, e2, t))
    allc.sort()
    stem = pathlib.Path(E['file']).stem
    for ext, sep in (('srt', ','), ('vtt', '.')):
        p = out / f'{stem}.{ext}'
        if p.exists(): sys.exit(f'REFUSED: {p} exists')
        body = ['WEBVTT', ''] if ext == 'vtt' else []
        for i, (a, e, t) in enumerate(allc, 1):
            if ext == 'srt': body.append(str(i))
            body += [f'{s2t(a, sep)} --> {s2t(e, sep)}', t, '']
        p.write_text('\n'.join(body), encoding='utf-8')
    report[ed] = {'cues': len(allc), 'chapters_captioned': [k for k in cmap if any(x['id'] == k for x in E['segments'])],
                  'no_caption_file': exc, 'dropped_outside_chapter': dropped}
(out / 'captions_report.json').write_text(json.dumps(report, indent=1, ensure_ascii=False))
print(json.dumps(report, indent=1, ensure_ascii=False)[:1500])
