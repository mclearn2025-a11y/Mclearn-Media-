"""Build checks for Learning HQ, run on every push by .github/workflows/learning-hq-checks.yml.

Run from the repository root: python3 -I tools/learning-hq/tests/check_build.py
Fails when:
  - learn/index.html is not what the sources in tools/learning-hq/source build (someone edited the
    built page by hand, or forgot to run buildpage.py after changing a source file)
  - a file listed in learn/sw.js CORE, or an icon in learn/manifest.json, is missing
  - COURSE_VERSIONS (source/app.js) and the course files in learn/courses/ disagree, or the CATALOG of counts and
    course status built into the app no longer matches the course files and source/evidence.json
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

if open(os.path.join(tmp, 'trades-tour.html'), encoding='utf-8').read() != open(os.path.join(LEARN, 'trades-tour.html'), encoding='utf-8').read(): errors.append('learn/trades-tour.html does not match the sources. ' + REBUILD)
if subprocess.run([sys.executable, os.path.join(SRC, '..', 'licensing', 'build.py'), '--check'], capture_output=True).returncode: errors.append('learn/licensing-prep.html does not match tools/learning-hq/licensing/build.py')
if subprocess.run([sys.executable, os.path.join(SRC, '..', 'academy', 'grade5.py'), '--check'], capture_output=True).returncode: errors.append('academy/grade5.json does not match academy/grade5/*.txt: run grade5.py')
for f, args in (('grade5_bank.py', ['--check']), ('grade5_bank_check.py', []), ('grade5_page.py', ['--check'])):
    if subprocess.run([sys.executable, os.path.join(SRC, '..', 'academy', f), *args], capture_output=True).returncode: errors.append(f'Grade 5 practice and tests: {f} failed')
if subprocess.run([sys.executable, os.path.join(SRC, '..', 'academy', 'build.py'), '--check'], capture_output=True).returncode: errors.append('learn/academy.html does not match tools/learning-hq/academy: run build.py there')
# Applied wellness academy must rebuild exactly from source-backed class data.
wellness = os.path.join(SRC, '..', 'wellness', 'build_academy.py')
if subprocess.run([sys.executable, '-I', wellness, '--output', os.path.join(LEARN, 'wellness.html'), '--check'], capture_output=True).returncode:
    errors.append('learn/wellness.html does not match wellness source data, or a curriculum check failed')
# Pages built by their own scripts must match their sources too.
for rel in ('grades/build.py', 'electives/build.py', 'academy/build.py', 'academy/grade5_page.py', 'source/k12lessons.py'):
    r = subprocess.run([sys.executable, '-I', os.path.join(LEARN, '..', 'tools', 'learning-hq', rel), '--check'], capture_output=True, text=True)
    if r.returncode: errors.append(rel + ' --check failed: ' + (r.stderr.strip().splitlines() or ['?'])[-1][:200])
# The animated campus tour (tour_page.py) stops the build when a course or school is not explained, or a recording is out of date.
if open(os.path.join(tmp, 'tour.html'), encoding='utf-8').read() != open(os.path.join(LEARN, 'tour.html'), encoding='utf-8').read(): errors.append('learn/tour.html does not match the sources. ' + REBUILD)

sw = open(os.path.join(LEARN, 'sw.js'), encoding='utf-8').read()
for path in re.findall(r'"\./([^"]+)"', sw):
    if not os.path.exists(os.path.join(LEARN, path)): errors.append(f'sw.js lists {path}, which does not exist')
for icon in json.load(open(os.path.join(LEARN, 'manifest.json'), encoding='utf-8')).get('icons', []):
    if not os.path.exists(os.path.join(LEARN, icon['src'])): errors.append(f'manifest.json lists {icon["src"]}, which does not exist')

# Catalog counts are generated from the course files (source/catalog.py), so they cannot drift. Check that the
# hand-kept COURSE_VERSIONS list in app.js names exactly the complete courses that have a course file, and that the
# CATALOG inside the published app script matches what the course files and evidence.json produce today.
import importlib.util
spec = importlib.util.spec_from_file_location('catalog', os.path.join(SRC, 'catalog.py'))
catalog = importlib.util.module_from_spec(spec); spec.loader.exec_module(catalog)
cat = catalog.build(LEARN, catalog.load_evidence(SRC))
app = open(os.path.join(SRC, 'app.js'), encoding='utf-8').read()
cv = re.search(r'const COURSE_VERSIONS = \{(.*?)\n\};', app, re.S)
if not cv: errors.append('app.js has no COURSE_VERSIONS list')
else:
    listed = re.findall(r'^\s*(\w+):\d+', cv.group(1), re.M)
    for cid in listed:
        if cid not in cat: errors.append(f'COURSE_VERSIONS lists course {cid}, but learn/courses/{cid}.json is missing')
    for cid in cat:
        if cid not in listed: errors.append(f'learn/courses/{cid}.json exists but {cid} is not in COURSE_VERSIONS in app.js, so learners cannot open it')
if src and os.path.exists(os.path.join(LEARN, src.group(1))):
    m = re.search(r'^const CATALOG = (\{.*?\});$', open(os.path.join(LEARN, src.group(1)), encoding='utf-8').read(), re.M)
    if not m: errors.append('the app script has no generated CATALOG. ' + REBUILD)
    else:
        live_cat = json.loads(m.group(1))
        for cid in sorted(set(cat) | set(live_cat)):
            a, b = live_cat.get(cid), cat.get(cid)
            if a != b:
                diff = [k for k in sorted(set(a or {}) | set(b or {})) if (a or {}).get(k) != (b or {}).get(k)]
                errors.append(f'published catalog for {cid} disagrees with its course file or evidence ({", ".join(diff)}). ' + REBUILD)
missing_ev = [cid for cid, s in cat.items() if s.get('official') and not s.get('evidence')]
for cid in missing_ev: errors.append(f'{cid} is official exam prep but has no entry in source/evidence.json')
print('Course status: ' + ', '.join(f'{cid} {s["status"]["level"]}' for cid, s in cat.items()))

for e in errors: print('ERROR', e)
print(f'Build checks: {len(errors)} errors.')
sys.exit(1 if errors else 0)
