"""Rebuild Order 031 videos from their Drive parts. Put every *.zip part, this script and
Order031_reassembly_manifest.json in one folder, then run: python3 reassemble_order031.py
Each part and each finished file is checked against its SHA-256; nothing is overwritten."""
from pathlib import Path
import json,zipfile,hashlib
root=Path(__file__).resolve().parent;out=root/'reassembled';out.mkdir(exist_ok=True)
for e in json.loads((root/'Order031_reassembly_manifest.json').read_text()):
    data=[]
    for p in e['parts']:
        with zipfile.ZipFile(root/p['zip']) as z:b=z.read(p['entry'])
        assert len(b)==p['bytes'] and hashlib.sha256(b).hexdigest()==p['sha256'],p['zip']
        data.append(b)
    b=b''.join(data);assert hashlib.sha256(b).hexdigest()==e['sha256']
    d=out/e['output']
    if d.exists():assert d.read_bytes()==b
    else:d.write_bytes(b)
    print('PASS',e['output'],e['sha256'])
