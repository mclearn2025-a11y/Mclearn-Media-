"""Openers and key words for the short career foundations, kept apart from the original course files.

primer-*.txt: a line "@course_id", then one line per lesson in order:
    opener||Key word: plain meaning|Key word: plain meaning
plain-*.txt: a line "@course_id", then one line per lesson in order: the main text in plain words, paragraphs split by " / ".
The lesson opens with the plain words and the original wording is one tap away.
qa-*.txt: "@course_id", then six kinds of line per lesson, in order: G goal, E worked example, T task, A sample answer, Q question
    (more lines may follow), and the choices in the SAME ORDER as the course file: "* right = reason" or "- wrong > why not".
    Scores are kept by question and choice number, so the order must never change.
The app lays these over a course when it opens (primerLayer in app.js). The course files never change."""
import glob, json, os
def load(here, learn):
    out = {}
    for f in sorted(glob.glob(os.path.join(here, 'primer-*.txt'))):
        cur = None
        for n, ln in enumerate(open(f, encoding='utf-8'), 1):
            ln = ln.strip()
            if not ln: continue
            if ln[0] == '@':
                cur = ln[1:]; assert cur not in out, 'course listed twice: ' + cur; out[cur] = []; continue
            talk, terms = ln.split('||'); T = [x.split(': ', 1) for x in terms.split('|')]
            assert talk and len(T) >= 2 and all(len(x) == 2 and x[0] and x[1] for x in T), '%s line %d' % (f, n)
            assert len({x[0].lower() for x in T}) == len(T), 'key word twice: %s line %d' % (f, n)
            out[cur].append([talk, T])
    for k, v in out.items():
        d = json.load(open(os.path.join(learn, 'courses', k + '.json'), encoding='utf-8'))
        L = [l for u in d['units'] for l in u['lessons'] if not l.get('intro')]
        assert len(L) == len(v), '%s has %d lessons but %d openers' % (k, len(L), len(v))
        assert not any(l.get('terms') or l.get('teach') for l in L), k + ' already has its own openers or key words'
    for f in sorted(glob.glob(os.path.join(here, 'plain-*.txt'))):
        cur, got = None, {}
        for n, ln in enumerate(open(f, encoding='utf-8'), 1):
            ln = ln.strip()
            if not ln: continue
            if ln[0] == '@':
                cur = ln[1:]; assert cur in out and cur not in got, 'plain words: unknown or repeated course ' + cur; got[cur] = []; continue
            P = [p.strip() for p in ln.split(' / ')]
            assert len(P) >= 2 and all(P), '%s line %d' % (f, n)
            got[cur].append('\n\n'.join(P))
        for k, v in got.items():
            assert len(v) == len(out[k]), '%s has %d openers but %d plain texts' % (k, len(out[k]), len(v))
            for row, t in zip(out[k], v): assert len(row) == 2, 'plain words given twice: ' + k; row.append(t)
    for f in sorted(glob.glob(os.path.join(here, 'qa-*.txt'))):
        for k, v in load_qa(f).items():
            d = json.load(open(os.path.join(learn, 'courses', k + '.json'), encoding='utf-8'))
            L = [l for u in d['units'] for l in u['lessons'] if not l.get('intro')]; assert len(v) == len(L) == len(out[k]) and len(d['questions']) == 9, k
            for i, (x, l, q) in enumerate(zip(v, L, d['questions'])):
                at = '%s lesson %d' % (k, i); assert len(l['quiz']) == 1 and len(l['practice']) == 1 and l['quiz'][0]['q'] == q['q'], at
                assert [j for j, c in enumerate(x['c']) if c[0]] == [q['answer']] == [l['quiz'][0]['answer']] and len(x['c']) == len(q['choices']), 'right answer moved: ' + at
                assert all(x.get(z) for z in 'geatq') and len({c[1] for c in x['c']}) == len(x['c']) and all(c[1] and c[2] for c in x['c']), at
                assert len(out[k][i]) == 3, 'plain text missing: ' + at
                out[k][i].append([x['g'], x['e'], x['t'], x['a'], x['q'], [c[1:] for c in x['c']]])
    return out
def load_qa(f):
    out, cur, last = {}, None, ''
    for n, ln in enumerate(open(f, encoding='utf-8'), 1):
        ln = ln.rstrip('\n'); tag = ln[:2]
        if ln[:1] == '@': assert ln[1:] not in out, ln; cur = out[ln[1:]] = []; continue
        if tag == 'G ': cur.append({'g': ln[2:], 'c': []})
        elif tag in ('E ', 'T ', 'A ', 'Q '): assert ln[0].lower() not in cur[-1], '%s line %d' % (f, n); cur[-1][ln[0].lower()] = ln[2:]
        elif tag in ('* ', '- '):
            a, b = ln[2:].split(' = ' if ln[0] == '*' else ' > ', 1); cur[-1]['c'].append([ln[0] == '*', a, b])
        else: assert last == 'Q ', '%s line %d: %s' % (f, n, ln); cur[-1]['q'] += '\n' + ln; continue
        last = tag
    return out
def js(here, learn): return 'const PRIMER_LAYER = ' + json.dumps(load(here, learn), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';\n'
