"""Builds learn/steps/<id>.plain.json from plain/<id>.txt (@lesson title, then the plain-words text). The course file is never changed."""
import glob, json, os, re
H = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(H, '..', '..', '..', 'learn', 'courses')
for p in sorted(glob.glob(os.path.join(H, 'plain', '*.txt'))):
    cid = os.path.basename(p)[:-4]; d = json.load(open(f'{C}/{cid}.json')); by = {l['title']: l for u in d['units'] for l in u['lessons']}; out = {}
    for b in re.split(r'^@', open(p, encoding='utf-8').read(), flags=re.M)[1:]:
        t, x = b.split('\n', 1); t = t.strip(); assert t in by, 'unknown lesson: ' + t
        l = by[t]; miss = [n for n in set(re.findall(r'\b(?:19|20)\d\d\b|\b\d{2,}\b', l['content'])) if n not in x]; print(cid, t[:40], len(l['content'].split()), '->', len(x.split()), 'words; numbers left out:', miss); out[t] = x.strip()
    json.dump({'id': cid, 'status': 'draft for review', 'lessons': out}, open(f'{H}/../../../learn/steps/{cid}.plain.json', 'w'), ensure_ascii=False, separators=(',', ':'))
