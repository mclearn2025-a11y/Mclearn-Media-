#!/usr/bin/env python3
"""Rejoin a file split into parts, choosing each part by its SHA-256 (part names are not trusted).
Usage: rejoin_by_hash.py manifest.json parts_dir out_file
manifest.json: {"original"|"file":..., "bytes":N, "sha256":..., "parts":[{"sha256":..., "index":optional},...]}
(parts are joined in "index" order if given, else in listed order — matches ChatGPT's restaurant_source_manifest.json)
Refuses to overwrite out_file. Exit 0 only if the whole-file size and SHA-256 match."""
import hashlib,json,pathlib,sys
m=json.loads(pathlib.Path(sys.argv[1]).read_text());d=pathlib.Path(sys.argv[2]);out=pathlib.Path(sys.argv[3])
if out.exists(): sys.exit(f"REFUSED: {out} exists")
h=lambda b:hashlib.sha256(b).hexdigest()
pool={h(p.read_bytes()):p for p in d.iterdir() if p.is_file()}
whole=hashlib.sha256();n=0
with open(out,'xb') as f:
    for _,part in sorted(enumerate(m['parts']),key=lambda x:x[1].get('index',x[0])):
        p=pool.get(part['sha256'])
        if not p: out.unlink(); sys.exit(f"MISSING part {part.get('index',part.get('name'))} sha {part['sha256'][:12]}")
        b=p.read_bytes(); f.write(b); whole.update(b); n+=len(b)
ok=(n==m['bytes'] and whole.hexdigest()==m['sha256'])
print(('PASS' if ok else 'FAIL'),n,whole.hexdigest()); sys.exit(0 if ok else 1)
