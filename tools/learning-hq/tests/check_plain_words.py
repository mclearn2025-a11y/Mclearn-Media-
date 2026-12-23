"""Reading level and answer-length check for the plain-words files. Usage: python3 -I check_plain_words.py [-v]"""
import json, os, re, sys, glob
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, '../source'); sys.path.insert(0, S)
import primer_layer as pl
L = pl.load(S, os.path.join(H, '../../../learn'))
def syl(w):
    w = re.sub('[^a-z]', '', w.lower()); n = len(re.findall('[aeiouy]+', w)); return max(1, n - (bool(re.search('[^l]e$', w)) and n > 1))
def grade(t):
    w = re.findall(r"[A-Za-z’']+", t); s = len(re.findall(r'[.!?]+["”)]?(?:\s|$)', t)) or 1; return .39 * len(w) / s + 11.8 * sum(map(syl, w)) / len(w) - 15.59
G = {'opener': [], 'main text': [], 'questions': []}; cue = []; long = []
for k, rows in L.items():
    qs = json.load(open(os.path.join(H, '../../../learn/courses', k + '.json'), encoding='utf-8'))['questions']
    for i, r in enumerate(rows):
        g, e, t, a, q, ch = r[3]
        for n, x in (('opener', r[0]), ('main text', r[2]), ('questions', ' '.join([g, t, a, q] + ['%s. %s' % tuple(c) for c in ch]))): G[n].append((round(grade(x), 1), k, i))
        c = [len(x[0]) for x in ch]; p = c.pop(qs[i]['answer']); cue.append((round(p / max(c), 2), k, i))
        long += [(len(p), k, i) for p in r[2].split('\n\n') if len(p) > 300]
bad = 0
for n, v in G.items():
    v.sort(); print('%-10s average grade %.1f, hardest %s' % (n, sum(x[0] for x in v) / len(v), v[-3:])); bad += v[-1][0] > 8
n = sum(x[0] > 1.2 for x in cue); print(len(cue), 'questions; right answer clearly longest in', n); bad += n > len(cue) * .1
print('paragraphs too long for a video slide:', long); bad += len(long)
if '-v' in sys.argv: print(sorted(cue)[-12:])
sys.exit(1 if bad else 0)
