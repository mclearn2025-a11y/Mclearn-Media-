"""Refresh the Praxis passing scores in states.js from ETS's own Score Requirements page (praxis.ets.org/scores).
ETS publishes each state's or agency's passing score; ETS does not set them. Run from tools/learning-hq/source:
  python3 -I ets_scores.py            (rewrites the PRAXIS_PASS block in states.js and the date)
Only tests McLearn has courses for are kept."""
import json, re, datetime, urllib.request, urllib.parse, http.cookiejar, os, uuid
TESTS = ['5358', '5412', '5362', '5355', '5622', '5205', '5713', '5723', '5733']
B = 'https://praxis.ets.org'
cj = http.cookiejar.CookieJar(); op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
page = op.open(B + '/scores').read().decode('utf-8', 'replace')
tok = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
codes = sorted(set(re.findall(r'data-value="([A-Z]{2,4})"', page)))
bd = uuid.uuid4().hex; parts = []
for k, v in [('csrf_token', tok), ('stateOrAgencyCodes', ','.join(codes)), ('testProducts', ','.join(TESTS))]:
    parts.append(f'--{bd}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n')
body = (''.join(parts) + f'--{bd}--\r\n').encode()
req = urllib.request.Request(B + '/on/demandware.store/Sites-ETS-Praxis-Site/en_US/Scores-Compare', data=body, headers={'Content-Type': 'multipart/form-data; boundary=' + bd})
rows = json.loads(op.open(req).read())['productTestFiltered']
out = {}
for r in rows:
    if r['publicTestCode'] in TESTS and isinstance(r['score'], int): out.setdefault(r['stateCode'], {})[r['publicTestCode']] = r['score']
assert len(out) > 30, 'ETS returned too few states; page may have changed'
js = 'const PRAXIS_PASS = ' + json.dumps(dict(sorted(out.items())), separators=(',', ':')) + ';'
day = datetime.date.today().isoformat()
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'states.js'); t = open(p).read()
t = re.sub(r'const PRAXIS_PASS = .*?;\n', js + '\n', t, count=1, flags=re.S)
t = re.sub(r"const PRAXIS_PASS_ASOF = '[^']*';", f"const PRAXIS_PASS_ASOF = '{day}';", t, count=1)
open(p, 'w').write(t); print(len(out), 'states/agencies,', len(rows), 'scores, as of', day)
