"""Print every external link used by Learning HQ, one per line, for the link checker.

Run from the repository root: python3 -I tools/learning-hq/tests/list_links.py > links.txt
Collects https links from every course file (sources, references, lessons) and from the app's source files.
"""
import glob, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
URL = re.compile(r'https://[^\s"\'<>`\]\\…]+')
links = set()
for f in glob.glob(os.path.join(ROOT, 'learn', 'courses', '*.json')):
    links |= set(URL.findall(json.dumps(json.load(open(f, encoding='utf-8')), ensure_ascii=False)))
for f in glob.glob(os.path.join(ROOT, 'tools', 'learning-hq', 'source', '*.js')) + [os.path.join(ROOT, 'tools', 'learning-hq', 'source', 'trusted.txt')]:
    links |= set(URL.findall(open(f, encoding='utf-8').read()))
skip = ('${', 'example.com', 'fonts.g', 'cdn.', 'api.', 'accounts.', 'claude.ai/new?q', 'perplexity.ai/search?q', 'chatgpt.com/?q', 'google.com/search?q', 'workers.dev')
# ftc.gov answers 404 to automated checkers (GitHub runners) even for live pages, so it is checked by hand.
skip = skip + ('ftc.gov/',)
for u in sorted(links):
    u = u.rstrip('.,;:')
    while u.endswith(')') and u.count(')') > u.count('('): u = u[:-1].rstrip('.,;:')
    if not any(s in u for s in skip):
        print(u)
