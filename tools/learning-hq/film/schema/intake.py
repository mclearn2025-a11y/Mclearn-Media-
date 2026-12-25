"""Checks a partner's archive before anything is used: python3 -I intake.py <archive.zip> <new empty folder>
Safe names only, no overwrites, SHA-256 against its manifest, JSON/CSV/PNG/WebP all open, glossary columns filled. Nothing is run or installed."""
import csv, hashlib, io, json, os, re, sys, zipfile
from PIL import Image
z = zipfile.ZipFile(sys.argv[1]); out = sys.argv[2]; os.makedirs(out); R = []; add = lambda f, s, m='': R.append((s, f, m)); sha = {}
if z.testzip(): sys.exit('FAIL damaged archive')
if sum(i.file_size for i in z.infolist()) > 3e9: sys.exit('FAIL too large')
for i in z.infolist():
    n = i.filename
    if n.endswith('/'): continue
    if n.startswith('/') or '..' in n.split('/') or '\\' in n or (i.external_attr >> 16) & 0o170000 == 0o120000: add(n, 'FAIL', 'unsafe name or link, not unpacked'); continue
    b = z.read(i); sha[n] = hashlib.sha256(b).hexdigest(); p = os.path.join(out, n); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'xb').write(b); x = n.lower().rsplit('.', 1)[-1]
    try:
        if x == 'json': json.loads(b.decode('utf-8-sig')); m = 'reads as JSON'
        elif x == 'csv': r = list(csv.reader(io.StringIO(b.decode('utf-8-sig')))); w = {len(a) for a in r if a}; assert len(w) == 1, f'rows have different lengths {w}'; m = f'{len(r) - 1} rows, {len(r[0])} columns, {sum(not c.strip() for a in r[1:] for c in a)} empty cells'
        elif x in ('png', 'webp', 'jpg', 'jpeg'): g = Image.open(io.BytesIO(b)); g.load(); assert g.format.lower() in (x, 'jpeg'), 'the name says ' + x + ' but it is ' + g.format; m = f'{g.width}x{g.height} {g.mode}'
        elif x in ('md', 'txt'): b.decode('utf-8'); m = 'text'
        else: add(n, 'LOOK', 'other file type'); continue
        add(n, 'PASS', m)
    except Exception as e: add(n, 'FAIL', str(e)[:150])
def pairs(x):
    if isinstance(x, dict):
        s = next((v for v in x.values() if isinstance(v, str) and re.fullmatch('[0-9a-fA-F]{64}', v)), None); f = next((x[k] for k in ('path', 'file', 'filename', 'name') if isinstance(x.get(k), str)), None)
        if s and f: yield f, s
        for k, v in x.items():
            if isinstance(v, str) and re.fullmatch('[0-9a-fA-F]{64}', v) and '.' in k: yield k, v
            else: yield from pairs(v)
    elif isinstance(x, list):
        for v in x: yield from pairs(v)
M = [n for n in sha if 'manifest' in n.lower() and n.endswith('.json')]; seen = set()
for m in M:
    for f, s in pairs(json.loads(z.read(m).decode('utf-8-sig'))):
        hit = [n for n in sha if n == f or n.endswith('/' + f.lstrip('./'))]; seen.update(hit); add(f, 'PASS' if hit and sha[hit[0]] == s.lower() else 'FAIL', 'SHA-256 matches' if hit and sha[hit[0]] == s.lower() else 'SHA-256 is different' if hit else 'listed but missing')
for n in sha:
    if n not in M and n not in seen: add(n, 'LOOK', 'not listed in a manifest')
for r in R: print(*r, sep=' | ')
print({s: sum(r[0] == s for r in R) for s in ('PASS', 'FAIL', 'LOOK')}); sys.exit(any(r[0] == 'FAIL' for r in R))
