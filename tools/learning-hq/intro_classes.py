"""Turns each short career overview into an introductory class.
Reads source/intro-*.txt (3 new lessons a class: how it works, a worked skill, on the job) and adds them, as one new unit, to the END of
learn/courses/<id>.json, so finished lessons, saved scores and question numbers stay as they were. Safe to run again: it rebuilds its own unit.
Lines: "@id|New title", then per lesson L title, G goal, O opener, C text (paragraphs split by " / "), E example, W key words, T task,
A sample answer, Q question, "* right = why", "- wrong > why not"."""
import glob, json, os, re
H = os.path.dirname(os.path.abspath(__file__)); CD = os.path.join(H, '../../learn/courses/')
UNIT = 'Skills and a look at the work'
def read():
    out, cur, l = {}, None, None
    for f in sorted(glob.glob(H + '/source/intro-*.txt')):
        for n, ln in enumerate(open(f, encoding='utf-8'), 1):
            ln = ln.rstrip('\n'); at = '%s:%d' % (os.path.basename(f), n)
            if not ln.strip(): continue
            if ln[0] == '@': i, t = ln[1:].split('|'); assert i not in out, at; cur = out[i] = {'title': t, 'lessons': []}; continue
            k, v = ln[0], ln[2:].strip(); assert ln[1] == ' ' and v, at
            if k == 'L': l = {'L': v, 'ch': []}; cur['lessons'].append(l)
            elif k == '*': a, b = v.split(' = ', 1); l['ch'].append((True, a, b))
            elif k == '-': a, b = v.split(' > ', 1) if not v.startswith('<') else v.split('> > ', 1); l['ch'].append((False, a + ('>' if v.startswith('<') else ''), b))
            else: assert k in 'GOCEWTAQ' and k not in l, at; l[k] = v
    for i, c in out.items():
        assert len(c['lessons']) == 3, i
        for x in c['lessons']: assert all(x.get(k) for k in 'GOCEWTAQ') and [y[0] for y in x['ch']] == [True, False, False] and len({y[1] for y in x['ch']}) == 3, (i, x['L'])
    return out
def main():
    D = read(); short = [json.load(open(p))['id'] for p in glob.glob(CD + '*.json') if '"career-primer"' in open(p).read() and '.es.' not in p]
    assert set(D) == set(short), sorted(set(D) ^ set(short))
    for n, (cid, c) in enumerate(sorted(D.items())):
        p = CD + cid + '.json'; raw = open(p, encoding='utf-8').read(); d = json.loads(raw)
        d['units'] = [u for u in d['units'] if u['title'] != UNIT]; old = sum(len(u['lessons']) for u in d['units']); d['questions'] = d['questions'][:old]; assert old == 6, cid
        d['objectives'] = [o for o in d['objectives'] if not any(o[1:] == x['G'][1:] + '.' for x in c['lessons'])]
        src = d['units'][0]['lessons'][0]['sources']; legal = d['units'][0]['lessons'][0].get('legal'); L = []
        for j, x in enumerate(c['lessons']):
            ch = x['ch'][:]; r = (n + j) % 3; ch = ch[-r:] + ch[:-r] if r else ch; a = [y[0] for y in ch].index(True)
            q = {'q': x['Q'], 'choices': [y[1] for y in ch], 'answer': a, 'explanation': ch[a][2], 'whyNot': [[y[1], y[2]] for y in ch if not y[0]], 'category': x['L']}
            goal = x['G'][0].upper() + x['G'][1:] + '.'
            L.append({'title': x['L'], 'objective': goal, 'content': x['C'].replace(' / ', '\n\n'), 'example': x['E'], 'apply': x['T'] + '\n\nUse only made-up facts, or facts that anyone may look up.',
                'terms': [dict(zip('td', w.split(': ', 1))) for w in x['W'].split('|')], 'teach': {'talk': x['O']}, 'sources': src, **({'legal': legal} if legal else {}),
                'practice': [{'task': x['T'], 'answer': x['A']}], 'quiz': [q], 'min': 20, 'intro': True})
            d['questions'].append({k: v for k, v in q.items()} | ({'lesson': 6 + j} if 'lesson' in d['questions'][0] else {})); d['objectives'].append(goal)
        d['units'].append({'title': UNIT, 'summary': 'Learn how it works, practice a real skill with a worked example, and follow the work from start to finish.', 'lessons': L})
        d['title'] = c['title']; d['duration'] = max(4, d.get('duration', 1))
        d['finalTest'] = {'count': 9, 'note': 'Nine questions, one from each lesson. 80 percent passes, 90 is mastery and 100 is excellence. Try as many times as you like, and go back to the lessons behind any you miss.'}
        d['description'] = re.sub(r'Six focused orientation lessons, including three applied cases, guided work products and a short formative self-check\.', 'An introductory class with nine lessons, three case studies, worked examples, practice tasks, a class project and a final test.', d['description'])
        d['extension'] = {**(d.get('extension') or {}), 'kind': 'introductory-class', 'previousLessons': 6, 'addedLessons': 3, 'addedBankItems': 3}
        d['reviewStatus'] = re.sub(r'New original short career foundation', 'Original introductory class', d['reviewStatus'])
        if 'January 1, 2027' not in d['reviewStatus']: d['reviewStatus'] += ' Three skill lessons added January 1, 2027; not yet independently reviewed.'
        ind = 2 if raw.startswith('{\n  ') else 1 if raw.startswith('{\n ') else None
        open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=ind, **({} if ind else {'separators': (',', ':') if '":"' in raw[:200] or raw[:8].count('": ') == 0 else (', ', ': ')})))
    print(len(D), 'introductory classes,', sum(len(c['lessons']) for c in D.values()), 'new lessons')
if __name__ == '__main__': main()
