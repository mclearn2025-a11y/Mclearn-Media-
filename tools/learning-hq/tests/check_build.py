"""Build checks for Learning HQ, run on every push by .github/workflows/learning-hq-checks.yml.

Run from the repository root: python3 -I tools/learning-hq/tests/check_build.py
Fails when:
  - learn/index.html is not what the sources in tools/learning-hq/source build (someone edited the
    built page by hand, or forgot to run buildpage.py after changing a source file)
  - a file listed in learn/sw.js CORE, or an icon in learn/manifest.json, is missing
  - a course listed in FULL (source/app.js) has no course file in learn/courses/
Writes the app script (learn/app-<hash>.js) to /tmp/learnhq-app.js so the workflow can syntax-check it with node --check.
"""
import json, os, re, subprocess, sys, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SRC = os.path.join(ROOT, 'tools', 'learning-hq', 'source')
LEARN = os.path.join(ROOT, 'learn')
errors = []

tmp = tempfile.mkdtemp(prefix='learnhq-')
out = os.path.join(tmp, 'index.html')
subprocess.run([sys.executable, '-I', 'buildpage.py', out], cwd=SRC, check=True, capture_output=True)
built, live = open(out, encoding='utf-8').read(), open(os.path.join(LEARN, 'index.html'), encoding='utf-8').read()
REBUILD = 'From tools/learning-hq/source run: python3 -I buildpage.py ../../../learn/index.html'
if built != live: errors.append('learn/index.html does not match the sources. ' + REBUILD)
src = re.search(r'<script src="(app-[0-9a-f]+\.js)"></script>', live)
if not src: errors.append('learn/index.html does not load an app-<hash>.js script. ' + REBUILD)
else:
    lf = os.path.join(LEARN, src.group(1))
    if not os.path.exists(lf): errors.append(f'learn/{src.group(1)} is missing. ' + REBUILD)
    else:
        js = open(lf, encoding='utf-8').read()
        if js != open(os.path.join(tmp, src.group(1)), encoding='utf-8').read(): errors.append(f'learn/{src.group(1)} does not match the sources. ' + REBUILD)
        open(os.path.join(tempfile.gettempdir(), 'learnhq-app.js'), 'w', encoding='utf-8').write(js)
    if f'"./{src.group(1)}"' not in open(os.path.join(LEARN, 'sw.js'), encoding='utf-8').read(): errors.append(f'learn/sw.js does not list ./{src.group(1)} for offline use. ' + REBUILD)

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
    nl, real = re.search(r'lessons:(\d+)', body), sum(len(u.get('lessons', [])) for u in d.get('units', []))
    if nl and int(nl.group(1)) != real: errors.append(f'FULL says {cid} has {nl.group(1)} lessons, but its course file has {real}. Every count on the home page, catalog and course page comes from FULL, so fix it in app.js.')

for e in errors: print('ERROR', e)
print(f'Build checks: {len(errors)} errors.')
sys.exit(1 if errors else 0)
