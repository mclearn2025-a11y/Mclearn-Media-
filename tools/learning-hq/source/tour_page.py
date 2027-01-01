"""Builds learn/tour.html, the animated campus tour, from tour-script.txt, tour-voice.json, tour-art.js and the course files.
School names and course lists come from campus.js, so a new course that the script does not explain stops the build."""
import os, json, re
import tour_script
SHORT = {'intro': 'Start', 'education': 'Education', 'prep': 'College and Career', 'trades': 'Skilled Trades', 'business': 'Business and Money', 'arts': 'Creative Arts', 'humanities': 'Humanities and Life', 'health': 'Healthcare', 'wellness': 'Wellness', 'technology': 'Technology', 'family': 'Family and Homeschool', 'finish': 'Finish'}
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
    art = open(os.path.join(here, 'tour-art.js'), encoding='utf-8').read()
    page(here, outdir, 'tour.html', out, C, art, CFG_ALL)
    # The skilled trades loop: one stop for each course in the trades school, with that course's own units.
    loop = tour_script.read(os.path.join(here, 'trades-script.txt'))[0]; mine = [i for i in courses if home(i) == 'trades']; got = [s['id'] for s in loop[1:-1]]
    assert set(mine) == set(got), f'trades loop: missing {set(mine) - set(got)}, extra {set(got) - set(mine)}'
    L = []
    for s in loop:
        v = voice['stops'][s['id']]; assert v['f'].split('.')[1] == tour_script.key([l['t'] for l in s['lines']]), f"{s['id']} changed: run tour_voice.py"
        assert os.path.exists(os.path.join(learn, 'tour', v['f'])), v['f']; real = s['id'] in courses; u = [x['title'] for x in courses[s['id']].get('units', [])] if real else []
        L.append({'id': s['id'], 'title': s['title'], 'short': TRADE.get(s['id'], s['title']), 'school': real, 'lines': s['lines'], 'f': v['f'], 'd': v['d'], 'tm': v['t'], 'list': [s['id']] if real else [], 'units': u, 'href': './#course-' + C[s['id']]['u'] if real else ''})
    page(here, outdir, 'trades-tour.html', L, {i: C[i] for i in got}, art + '\n' + open(os.path.join(here, 'trades-art.js'), encoding='utf-8').read(), CFG_TRADES)
    return len(out), len(C)
TRADE = {'loop-start': 'Start', 'jobsite_safety': 'Safety', 'carpentry': 'Carpentry', 'electrician': 'Electrical', 'plumbing': 'Plumbing', 'hvac': 'Heating and Air', 'automotive': 'Automotive', 'welding': 'Welding', 'industrial': 'Industrial', 'utility': 'Water and Utilities', 'loop-finish': 'Finish'}
CFG_ALL = {'page': 'tour.html', 'name': 'McLearn campus tour', 'open': 'Ride through all ten schools', 'cards': 'All ten schools', 'unit': 'school', 'back': ['./#schools', 'All schools'],
  'led': {'intro': 'ALL ABOARD', 'education': 'EDUCATION', 'prep': 'COLLEGE + CAREER', 'trades': 'SKILLED TRADES', 'business': 'BUSINESS', 'arts': 'CREATIVE ARTS', 'humanities': 'HUMANITIES', 'health': 'HEALTHCARE', 'wellness': 'WELLNESS', 'technology': 'TECHNOLOGY', 'family': 'HOMESCHOOL', 'finish': 'PICK A CLASS'},
  'hook': {'education': 'Get ready for Praxis, Foundations of Reading and National Board.', 'prep': 'Practice for the ACT, digital SAT, WorkKeys and government job tests.', 'trades': 'Learn the safety, ideas and code behind electrical, plumbing, HVAC, carpentry and more.', 'business': 'Start a business, lead people and take charge of your money.', 'arts': 'Make a film, a song or a book you can finish and share.', 'humanities': 'Study Black history, autism, ministry, citizenship and clear thinking.', 'health': 'Learn medical terms, prepare for the CNA exam and explore 30 health careers.', 'wellness': 'Learn to cope, get help and help someone: mental health, recovery and autism.', 'technology': 'Start with computer basics, then try AI, networks, data and web pages.', 'family': 'A real School Day for every grade, K to 12, plus Study Hall and homeschool records.'}}
CFG_TRADES = {'page': 'trades-tour.html', 'name': 'Skilled trades loop', 'open': 'Ride the nine skilled trades', 'cards': 'All nine trades', 'unit': 'course', 'back': ['./#schools/trades', 'Trades school'],
  'led': {'loop-start': 'HARD HATS ON', 'jobsite_safety': 'JOBSITE SAFETY', 'carpentry': 'CARPENTRY', 'electrician': 'ELECTRICIAN', 'plumbing': 'PLUMBING', 'hvac': 'HEATING + AIR', 'automotive': 'AUTOMOTIVE', 'welding': 'WELDING', 'industrial': 'INDUSTRIAL', 'utility': 'WATER + UTILITY', 'loop-finish': 'PICK A TRADE'}, 'hook': {}}
def page(here, outdir, name, out, C, art, cfg):
    h = open(os.path.join(here, 'tour.tpl.html'), encoding='utf-8').read(); mins = round(sum(s['d'] + 2.3 for s in out) / 60)
    data = 'const T = ' + json.dumps({'cfg': cfg, 'stops': out, 'c': C}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';'
    for k in ('name', 'open', 'cards'): h = h.replace(f'@@{k.upper()}@@', cfg[k])
    cur = lambda n: ' aria-current="page"' if cfg['page'] == n else ''
    h = h.replace('@@BACK@@', f'<a href="{cfg["back"][0]}">{cfg["back"][1]}</a>').replace('@@SWITCH@@', f'<a href="tour.html"{cur("tour.html")}>All ten schools</a><a href="trades-tour.html"{cur("trades-tour.html")}>Nine skilled trades</a>')
    h = h.replace('@@MIN@@', str(mins)).replace('/*DATA*/', data).replace('/*ART*/', art)
    open(os.path.join(outdir, name), 'w', encoding='utf-8').write(h)
