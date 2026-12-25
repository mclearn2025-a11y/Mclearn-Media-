"""Puts player.html and lessons.js (titles and captions) next to the finished lesson videos: python3 player.py <folder>"""
import glob, html, json, os, re, shutil, sys
d = sys.argv[1]; L = []; S = lambda t: sum(float(x) * 60 ** i for i, x in enumerate(reversed(t.split(':'))))
for f in sorted(glob.glob(d + '/*.vtt'), key=lambda f: (0 if 'Kinder' in f else 1, f)):
    n = os.path.basename(f)[:-4]; C = [[S(a), S(b), html.unescape(re.sub('<[^>]+>', '', t)).replace('\n', ' ').strip()] for a, b, t in re.findall(r'([\d:.]+) --> ([\d:.]+)[^\n]*\n(.*?)(?=\n\n|\Z)', open(f, encoding='utf-8').read(), re.S)]
    assert C and os.path.exists(f'{d}/{n}.mp4'), n; L.append({'title': n.replace('_', ' '), 'video': n + '.mp4', 'cues': C})
open(d + '/lessons.js', 'w', encoding='utf-8').write('const LESSONS=' + json.dumps(L, ensure_ascii=False) + ';'); shutil.copy(os.path.dirname(os.path.abspath(__file__)) + '/player.html', d); print(len(L), 'lessons,', sum(len(x['cues']) for x in L), 'captions')
