"""Builds learn/tour.html, the animated campus tour, from tour-script.txt, tour-voice.json, tour-art.js and the course files.
School names and course lists come from campus.js, so a new course that the script does not explain stops the build."""
import os, json, re
import tour_script
SHORT = {'intro': 'Start', 'education': 'Education', 'prep': 'College and Career', 'trades': 'Skilled Trades', 'business': 'Business and Money', 'arts': 'Creative Arts', 'humanities': 'Humanities and Life', 'health': 'Healthcare', 'technology': 'Technology', 'family': 'Family and Homeschool', 'finish': 'Finish'}
def build(outdir, learn, courses, schools, defaults):
    """courses: {id: {title, slug, description, division}}; schools: [{id, name, ids}]"""
    here = os.path.dirname(os.path.abspath(__file__)); stops, words = tour_script.read(); voice = json.load(open(os.path.join(here, 'tour-voice.json')))
    listed = {i: s['id'] for s in schools for i in s['ids']}; home = lambda i: listed.get(i) or defaults.get(courses[i].get('division') or 'original')
    miss = [i for i in courses if i not in words]; extra = [i for i in words if i not in courses]
    assert not miss and not extra, f'tour-script.txt does not explain {miss}; it explains courses that do not exist {extra}'
    out = []
    for s in stops:
        cues = [q[0] for l in s['lines'] for q in l['cues']]; bad = [q for q in cues if q not in courses]; assert not bad, bad
        school = next((x for x in schools if x['id'] == s['id']), None); mine = [i for i in courses if school and home(i) == s['id']]
        assert s['id'] == 'family' or set(mine) == set(cues), f"{s['id']}: spoken but not in this school {set(cues) - set(mine)}, in this school but not spoken {set(mine) - set(cues)}"
        v = voice['stops'][s['id']]; assert v['f'].split('.')[1] == tour_script.key([l['t'] for l in s['lines']]), f"{s['id']} changed: run tour_voice.py"
        assert os.path.exists(os.path.join(learn, 'tour', v['f'])), v['f']
        out.append({'id': s['id'], 'title': s['title'], 'short': SHORT[s['id']], 'school': bool(school), 'lines': s['lines'], 'f': v['f'], 'd': v['d'], 'tm': v['t'], 'list': list(dict.fromkeys(cues))})
    left = [x['id'] for x in schools if x['id'] not in [s['id'] for s in out]]; assert not left, f'no tour stop for {left}'
    C = {}
    for i, w in words.items():
        v = voice['courses'][i]; assert v['f'].split('.')[1] == tour_script.key([w['n'], w['s']]), f'{i} changed: run tour_voice.py'
        C[i] = {'n': w['n'], 's': w['s'], 't': courses[i]['title'], 'u': courses[i].get('slug') or i.replace('_', '-'), 'f': v['f'], 'q': int(courses[i].get('format') == 'career-primer')}
    h = open(os.path.join(here, 'tour.tpl.html'), encoding='utf-8').read(); mins = round(sum(s['d'] + 2.3 for s in out) / 60)
    data = 'const T = ' + json.dumps({'stops': out, 'c': C}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';'
    h = h.replace('@@MIN@@', str(mins)).replace('/*DATA*/', data).replace('/*ART*/', open(os.path.join(here, 'tour-art.js'), encoding='utf-8').read())
    open(os.path.join(outdir, 'tour.html'), 'w', encoding='utf-8').write(h); return len(out), len(C), mins
