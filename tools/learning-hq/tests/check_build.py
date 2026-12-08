"""Build checks for Learning HQ, run on every push by .github/workflows/learning-hq-checks.yml.

Run from the repository root: python3 -I tools/learning-hq/tests/check_build.py
Fails when:
  - learn/index.html is not what the sources in tools/learning-hq/source build (someone edited the
    built page by hand, or forgot to run buildpage.py after changing a source file)
  - a file listed in learn/sw.js CORE, or an icon in learn/manifest.json, is missing
  - a course listed in FULL (source/app.js) has no course file in learn/courses/
Writes the page's script to /tmp/learnhq-app.js so the workflow can syntax-check it with node --check.
"""
import json, os, re, subprocess, sys, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SRC = os.path.join(ROOT, 'tools', 'learning-hq', 'source')
LEARN = os.path.join(ROOT, 'learn')
errors = []

out = os.path.join(tempfile.gettempdir(), 'learnhq-built.html')
subprocess.run([sys.executable, '-I', 'buildpage.py', out], cwd=SRC, check=True, capture_output=True)
built, live = open(out, encoding='utf-8').read(), open(os.path.join(LEARN, 'index.html'), encoding='utf-8').read()
if built != live:
    errors.append('learn/index.html does not match the sources. From tools/learning-hq/source run: python3 -I buildpage.py ../../../learn/index.html')

scripts = re.findall(r'<script>\s*"use strict";(.*?)</script>', live, re.S)
open(os.path.join(tempfile.gettempdir(), 'learnhq-app.js'), 'w', encoding='utf-8').write('"use strict";' + (scripts[0] if scripts else ''))
if not scripts: errors.append('learn/index.html has no app script')

sw = open(os.path.join(LEARN, 'sw.js'), encoding='utf-8').read()
for path in re.findall(r'"\./([^"]+)"', sw):
    if not os.path.exists(os.path.join(LEARN, path)): errors.append(f'sw.js lists {path}, which does not exist')
for icon in json.load(open(os.path.join(LEARN, 'manifest.json'), encoding='utf-8')).get('icons', []):
    if not os.path.exists(os.path.join(LEARN, icon['src'])): errors.append(f'manifest.json lists {icon["src"]}, which does not exist')

app = open(os.path.join(SRC, 'app.js'), encoding='utf-8').read()
full = re.search(r'const FULL = \{(.*?)\n\};', app, re.S)
for cid, body in re.findall(r"^\s*(\w+):\{([^}]*)\}", full.group(1) if full else '', re.M):
    f = os.path.join(LEARN, 'courses', cid + '.json')
    if not os.path.exists(f): errors.append(f'FULL lists course {cid}, but learn/courses/{cid}.json is missing'); continue
    d, n = json.load(open(f, encoding='utf-8')), re.search(r'questions:(\d+)', body)
    if n and int(n.group(1)) != len(d.get('questions', [])): errors.append(f'FULL says {cid} has {n.group(1)} questions, but its course file has {len(d.get("questions", []))}. Update FULL in app.js.')

for e in errors: print('ERROR', e)
print(f'Build checks: {len(errors)} errors.')
sys.exit(1 if errors else 0)
