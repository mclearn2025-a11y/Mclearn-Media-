#!/usr/bin/env bash
# Adds the recorded lesson voice to the site folder: bash fetch.sh <public/learn/voice>. Needs GH_TOKEN.
# The recordings live in the "voice-v1" release, not in the code. If they cannot be downloaded the site still
# publishes, and lessons are read by the device's own voice until the next publish.
out="$1"; mkdir -p "$out"; tmp=$(mktemp -d)
for n in 1 2 3; do gh release download voice-v1 --repo "$GITHUB_REPOSITORY" --pattern '*.zip' --dir "$tmp" --skip-existing && break; echo "try $n failed"; sleep 10; done
for z in "$tmp"/*.zip; do [ -f "$z" ] && { python3 -I - "$z" "$out" <<'PY' || echo "::warning::Skipped a damaged recording: $z"; }; rm -f "$z"; done
import sys, zipfile, re, json
z = zipfile.ZipFile(sys.argv[1]); assert z.testzip() is None
idx = [n for n in z.namelist() if n.endswith('.json')]; assert len(idx) == 1
names = {x['f'] for x in json.loads(z.read(idx[0]))['lessons'].values()} | set(idx)
for n in names:
    assert re.fullmatch(r'[\w.-]+\.(mp3|json)', n); z.extract(n, sys.argv[2])
PY
python3 -I - "$out" <<'PY'
import sys, os, json, hashlib
d = sys.argv[1]; J = sorted(f for f in os.listdir(d) if f.endswith('.json') and f != 'index.json')
v = hashlib.sha1(b''.join(open(f'{d}/{f}', 'rb').read() for f in J)).hexdigest()[:10]
json.dump({'v': v, 'courses': [f[:-5] for f in J]}, open(f'{d}/index.json', 'w'))
print('Recorded voice:', len(J), 'courses,', len([f for f in os.listdir(d) if f.endswith('.mp3')]), 'lessons')
PY
