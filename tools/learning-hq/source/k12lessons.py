"""Builds ../../../learn/k12lessons.json from k12lessons/*.txt: the taught part of each English, science and social studies class.
# id   T paragraph   V word = meaning | ...   X problem > step > ... > answer   M mistake > fix   W homework task. (Math lessons: math-help-1.txt and -2.txt.)"""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
def read():
    D, cur = {}, None
    for f in sorted(os.listdir(os.path.join(here, 'k12lessons'))):
        for n, l in enumerate(open(os.path.join(here, 'k12lessons', f), encoding='utf-8'), 1):
            l = l.strip(); at = (f, n)
            if not l: continue
            if l.startswith('# '): cur = l[2:]; assert cur not in D, at; D[cur] = {'T': [], 'V': [], 'X': [], 'M': None, 'W': ''}; continue
            k, x = l[0], l[2:]; assert k in 'TVXMW' and l[1] == ' ', at; e = D[cur]
            if k == 'T': e['T'].append(x)
            elif k == 'V': e['V'] = [w.split(' = ', 1) for w in x.split(' | ')]; assert all(len(w) == 2 for w in e['V']), at
            elif k == 'X': p = [z.strip() for z in x.split(' > ')]; assert len(p) >= 4, (at, p); e['X'].append(p)
            elif k == 'M': e['M'] = x.split(' > ', 1); assert len(e['M']) == 2, at
            else: e['W'] = x
    for k, e in D.items(): assert e['T'] and e['V'] and e['X'] and e['M'] and e['W'], k
    return D
if __name__ == '__main__':
    D = read(); t = json.dumps(D, ensure_ascii=False, separators=(',', ':')) + '\n'; o = os.path.join(here, '..', '..', '..', 'learn', 'k12lessons.json')
    if '--check' in sys.argv: assert open(o, encoding='utf-8').read() == t
    else: open(o, 'w', encoding='utf-8').write(t); print(len(D), 'lessons', len(t) // 1024, 'KB')
