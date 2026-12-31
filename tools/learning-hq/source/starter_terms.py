"""Adds the key terms in starter-terms.txt to each starter course file (top-level key "starterTerms"). Safe to run again.
   Changes nothing else in the course: lessons, questions and versions stay as they were."""
import json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, '../../../learn/courses')
def read():
    T, cur = {}, None
    for ln in open(os.path.join(here, 'starter-terms.txt'), encoding='utf-8'):
        ln = ln.strip()
        if not ln: continue
        if ' = ' in ln: a, b = ln.split(' = ', 1); T[cur].append({'t': a, 'd': b + '.'})
        else: cur = ln; assert cur not in T, cur; T[cur] = []
    return T
if __name__ == '__main__':
    T = read(); bad = []; n = 0
    for f in sorted(os.listdir(out)):
        if f.count('.') > 1 or not f.endswith('.json'): continue
        p = os.path.join(out, f); raw = open(p, encoding='utf-8').read(); d = json.loads(raw)
        if d.get('format') != 'career-primer': continue
        t = T.pop(d['id'], []); names = [x['t'].lower() for x in t]
        if len(t) != 8 or len(set(names)) != 8: bad.append((d['id'], 'needs 8 different terms', len(t)))
        for x in t:
            if re.search(r'\b' + re.escape(x['t'].lower()) + r'\b', x['d'].lower()): bad.append((d['id'], x['t'], 'the meaning uses the term'))
        d['starterTerms'] = t; n += len(t)
        m = re.match(r'\{\n( +)"', raw); esc = '\\u' in raw
        new = json.dumps(d, ensure_ascii=esc, indent=len(m.group(1))) if m else json.dumps(d, ensure_ascii=esc, separators=(',', ':') if ', "' not in raw[:400] else (', ', ': '))
        open(p, 'w', encoding='utf-8').write(new + ('\n' if raw.endswith('\n') else ''))
    print(n, 'terms;', 'problems:', bad + [('not a starter course', k) for k in T]); sys.exit(bool(bad or T))
