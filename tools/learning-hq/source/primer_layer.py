"""Openers and key words for the short career foundations, kept apart from the original course files.

primer-*.txt: a line "@course_id", then one line per lesson in order:
    opener||Key word: plain meaning|Key word: plain meaning
plain-*.txt: a line "@course_id", then one line per lesson in order: the main text in plain words, paragraphs split by " / ".
The lesson opens with the plain words and the original wording is one tap away.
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
        L = [l for u in d['units'] for l in u['lessons']]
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
    return out
def js(here, learn): return 'const PRIMER_LAYER = ' + json.dumps(load(here, learn), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';\n'
