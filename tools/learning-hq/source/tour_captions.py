"""Writes WebVTT captions for every tour recording from tour-script.txt and tour-voice.json. Usage: python3 tour_captions.py <folder>"""
import json, os, sys
import tour_script
H = os.path.dirname(os.path.abspath(__file__)); V = json.load(open(os.path.join(H, 'tour-voice.json')))['stops']; out = sys.argv[1]; os.makedirs(out, exist_ok=True)
ts = lambda s: f'{int(s // 3600):02}:{int(s % 3600 // 60):02}:{s % 60:06.3f}'
S = tour_script.read()[0] + tour_script.read(os.path.join(H, 'trades-script.txt'))[0]
for s in S:
    v = V[s['id']]; assert len(v['t']) == len(s['lines']), s['id']; last = 0; L = ['WEBVTT', '']
    for (a, b), l in zip(v['t'], s['lines']):
        assert last <= a < b <= v['d'] + .5, (s['id'], a, b); W = l['t'].split(); n = max(1, -(-len(W) // 14)); k = -(-len(W) // n)   # long sentences are cut into short captions, timed by length
        P = [' '.join(W[i:i + k]) for i in range(0, len(W), k)]; tot = sum(map(len, P)); t = a
        for p in P: e = t + (b - a) * len(p) / tot; L += [f'{ts(t)} --> {ts(e)}', p, '']; t = e
        last = b
    open(os.path.join(out, v['f'].replace('.mp3', '.vtt')), 'w', encoding='utf-8').write('\n'.join(L))
print(len(S), 'caption files')
