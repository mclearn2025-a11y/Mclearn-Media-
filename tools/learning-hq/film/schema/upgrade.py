"""Turns film.js scene files (mclearn-scene/1) into full manifests (mclearn-scene/1.1). Usage: upgrade.py <folder> <standards.json>"""
import sys, glob, json, hashlib, os
D, STD = sys.argv[1], json.load(open(sys.argv[2])); sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
for p in sorted(glob.glob(D + '/*.scene.json')):
    d = json.load(open(p)); s = STD.get(d['id'], {}); v = f"{D}/{d['video']}"; c = f"{D}/{d['captions']}"; std = s.get('std', ''); course, lesson = d['id'].split('/')
    src = [{'title': 'McLearn K-12 skill lesson: ' + d['title'], 'ref': d['id'], 'use': 'lesson words, example and questions'}]
    if std: src.append({'title': 'State standard code listed with this skill in the app', 'ref': std, 'use': 'grade level and topic'})
    m = {'format': 'mclearn-scene/1.1', 'id': d['id'], 'courseId': course, 'lessonId': lesson, 'title': d['title'], 'grade': d['grade'], 'subject': d['subject'], 'language': d['language'], 'presenter': d['presenter'], 'seconds': d['seconds'],
         'master': {'file': d['video'], 'width': d['size'][0], 'height': d['size'][1], 'fps': d['fps'], 'sha256': sha(v), 'bytes': os.path.getsize(v)},
         'aspectRatios': [{'ratio': '16:9', 'method': 'master', 'file': d['video']}, {'ratio': '9:16', 'method': 'responsive-player', 'file': 'player.html'}],
         'captionTracks': [{'language': d['language'], 'kind': 'captions', 'format': 'vtt', 'file': d['captions'], 'sha256': sha(c)}], 'voice': {'type': 'computer-made', **d['voice']},
         'scenes': [{'sceneId': f"{d['id']}#s{x['n']:02d}", **x} for x in d['scenes']], 'sources': src,
         'qa': {'status': 'HOLD', 'approvedBy': None, 'checks': [{'id': f'V{n}', 'result': 'NOT_RUN', 'note': n_} for n, n_ in ((10, 'sample frames were looked at while building; no full watch yet'), (11, ''), (12, ''), (13, 'needs a person to listen'), (14, ''), (15, ''), (16, ''), (17, ''), (18, ''), (19, ''))]}}
    json.dump(m, open(p.replace('.scene.json', '.manifest.json'), 'w'), indent=1, ensure_ascii=False)
print('done')
