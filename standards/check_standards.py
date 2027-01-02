"""Checks the McLearn Media standards files. Run from the repository root:
  python3 -I standards/check_standards.py
Checks: files exist, skill copies match, file references are real, phone and email are right, brand color contrast,
QA points total 100, and .assetsignore keeps internal folders off the public site. It does not grade an app."""
import json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SK = 'skills/mclearn-media-standards/SKILL.md'
S = ['MASTER_STANDARDS.md', 'QA_CHECKLIST.md', 'BRAND_TOKENS.json', 'DEPLOYMENT_POLICY.md', 'IP_POLICY.md']
FILES = ['AGENTS.md', 'CLAUDE.md', 'GEMINI.md', '.github/copilot-instructions.md', f'.agents/{SK}', f'.claude/{SK}'] + ['standards/' + x for x in S]
errors = []
def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f: return f.read()
text = {}
for p in FILES:
    try: text[p] = read(p)
    except OSError: errors.append(f'missing file: {p}')
if text.get(f'.agents/{SK}') != text.get(f'.claude/{SK}'): errors.append('the two SKILL.md copies are different')
front = re.match(r'---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n', text.get(f'.agents/{SK}', ''))
if not front or front[1] != 'mclearn-media-standards' or len(front[2]) > 1024: errors.append('SKILL.md header is not valid')
if not text.get('CLAUDE.md', '').startswith('@AGENTS.md'): errors.append('CLAUDE.md does not import AGENTS.md')
if not text.get('GEMINI.md', '').startswith('@./AGENTS.md'): errors.append('GEMINI.md does not import AGENTS.md')
for p, t in text.items():
    for n in re.findall(r'\b601[-. ]\d{3}[-. ]\d{4}\b', t):
        if n != '601-808-9559': errors.append(f'wrong phone number in {p}: {n}')
    for m in re.findall(r'[\w.]+@[\w-]+\.com', t):
        if m != 'Mclearn2025@gmail.com': errors.append(f'wrong email in {p}: {m}')
    for ref in re.findall(r'`((?:standards|\.agents|\.claude)/[\w./-]+\.\w+)`', t):
        if not os.path.exists(os.path.join(ROOT, ref)): errors.append(f'{p} points to a missing file: {ref}')
def lum(h):
    c = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
if 'standards/BRAND_TOKENS.json' in text:
    b = json.loads(text['standards/BRAND_TOKENS.json'])
    def col(k): g, n = k.split('.'); return b['color'][g][n]
    for q in b['pairs']:
        hi, lo = sorted((lum(col(q['text'])), lum(col(q['background']))), reverse=True)
        r = (hi + .05) / (lo + .05)
        print(f"contrast {r:5.2f}:1 (needs {q['min']})  {q['use']}")
        if r < q['min']: errors.append(f"contrast too low: {q['use']} {r:.2f}:1")
pts = [int(x) for x in re.findall(r'^\| [^*|]+ \| (\d+) \|', text.get('standards/QA_CHECKLIST.md', ''), re.M)]
if sum(pts) != 100: errors.append(f'QA points total {sum(pts)}, not 100')
ig = os.path.join(ROOT, '.assetsignore')
SITE = [f for f in ('wrangler.toml', 'wrangler.jsonc', 'wrangler.json', '_headers', '_redirects') if os.path.exists(os.path.join(ROOT, f))]
if not os.path.exists(ig):
    if SITE: errors.append(f'.assetsignore is missing but this repository publishes a website ({SITE[0]} found)')
else:
    have = {l.strip().rstrip('/') for l in open(ig, encoding='utf-8')}
    for d in ('standards', '.agents', '.claude', '.gemini', '*.md'):
        if d not in have: errors.append(f'.assetsignore does not exclude {d}')
for e in errors: print('ERROR', e)
print(f'{len(text)} files checked, {len(errors)} errors.')
sys.exit(1 if errors else 0)
