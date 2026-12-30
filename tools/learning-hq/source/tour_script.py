"""Reads tour-script.txt: stops = [{id,title,lines:[{t, cues:[[course, start, end]]}]}], courses = {id:{n,s}}."""
import os, re, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
def read(path=None):
    stops, courses = [], {}
    for l in open(path or os.path.join(HERE, 'tour-script.txt'), encoding='utf-8').read().split('\n'):
        l = l.strip()
        if not l or l[0] == '#': continue
        if l.startswith('== '): i, t = [x.strip() for x in l[3:].split('|')]; stops.append({'id': i, 'title': t, 'lines': []}); continue
        if l.startswith('~~ '): i, n, s = [x.strip() for x in l[3:].split('|')]; assert i not in courses, i; courses[i] = {'n': n, 's': s}; continue
        t, cues, at = '', [], 0
        for m in re.finditer(r'\{(\w+)\|([^}]*)\}', l):
            t += l[at:m.start()]; cues.append([m[1], len(t), len(t) + len(m[2])]); t += m[2]; at = m.end()
        stops[-1]['lines'].append({'t': t + l[at:], 'cues': cues})
    return stops, courses
def key(texts): return hashlib.sha256(('af_heart 1 ' + '\n'.join(texts)).encode()).hexdigest()[:10]
