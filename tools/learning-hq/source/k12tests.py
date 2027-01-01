"""Builds k12tests-data.js from k12tests/*.txt: for each K-12 skill, one hands-on activity and 5 test questions that are not in the practice bank.
"# id" starts a skill. s = sort ("Bin: a; b"), o = put in order, m = match ("a == b"). Any other line is: question | right | wrong | wrong [| wrong] | why."""
import re, json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
def read():
    D, cur = {}, None
    for f in ('k-2', '3-4', '6-8', '9-10', '11-12', 'extra', 'reading'):
        for n, l in enumerate(open(os.path.join(here, 'k12tests', f + '.txt'), encoding='utf-8'), 1):
            l = l.strip(); at = f'{f}:{n}'
            if not l: continue
            if l.startswith('# '): cur = l[2:]; assert cur not in D or f == 'reading', at; D.setdefault(cur, {'a': None, 'q': []}); continue
            k, _, x = l.partition(' ')
            if k in 'som' and len(k) == 1:
                p, *g = x.split(' | '); assert D[cur]['a'] is None and len(g) >= 2, at
                if k == 's': g = [[b.split(': ', 1)[0], b.split(': ', 1)[1].split('; ')] for b in g]; it = [i for b in g for i in b[1]]
                elif k == 'm': g = [b.split(' == ') for b in g]; assert all(len(b) == 2 for b in g), at; it = [b[1] for b in g] + [b[0] for b in g]
                else: it = g; assert len(g) >= 4, at
                assert len(set(it)) == len(it), (at, 'repeat'); D[cur]['a'] = [k, p, g]; continue
            if k == 'r': t, b = x.split(' | ', 1); D[cur]['r'] = [t, b.replace('\\n', '\n')]; continue   # a reading passage for this skill's 5 questions
            q = l.split(' | '); assert len(q) in (5, 6), (at, len(q)); assert len(set(q[1:-1])) == len(q) - 2, (at, 'same choices')
            D[cur]['q'].append([q[0], q[1], q[2:-1], q[-1]])
    for k, v in D.items(): assert v['a'] and len(v['q']) in (0, 5), (k, bool(v['a']), len(v['q']))
    return D
if __name__ == '__main__':
    D = read(); n = lng = 0; bad = []
    for k, v in D.items():
        for q in v['q']:
            n += 1; m = max(map(len, q[2])); lng += len(q[1]) > m
            if len(q[1]) > m * 1.5 and len(q[1]) > m + 9: bad.append((k, q[1], m))
    print(len(D), 'skills,', n, 'questions; right answer longest in', lng, 'chance about', round(sum(1/(1+len(q[2])) for v in D.values() for q in v['q'])), '; stand out:', len(bad)); [print(*b) for b in bad] if '-v' in sys.argv else None
    t = 'const K12T = ' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n'; o = os.path.join(here, 'k12tests-data.js')
    if '--check' in sys.argv: assert open(o, encoding='utf-8').read() == t
    else: open(o, 'w', encoding='utf-8').write(t)
