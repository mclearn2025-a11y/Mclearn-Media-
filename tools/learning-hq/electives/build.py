"""Builds learn/electives.html: 45 introductory classes. Nothing is downloaded.
teach.txt         3 taught passages and 3 questions for each elective (McLearn original)
learn/courses/*   the 42 introductory career classes in the app: 9 lessons each (a new one closes each part), examples, key terms, references
new-courses.txt   6 short lessons each for the 3 electives that are not starter courses; new-terms.txt their key terms
projects.txt      the case and final project for each elective (from the ChatGPT review package)"""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; L = H.parents[2] / 'learn'
SAFE = {'bloodborne', 'patient_safety', 'ems', 'sterile_processing', 'surgical_tech', 'phlebotomy', 'respiratory', 'biomed_tech', 'hipaa', 'automotive', 'industrial', 'utility', 'welding'}
EVERYDAY_RATIONALES = json.loads((H / 'everyday-rationales.json').read_text(encoding='utf-8'))
TEACH_RATIONALES = json.loads((H / 'teacher-rationales.json').read_text(encoding='utf-8'))
ENRICH = json.loads((H / 'enrichment.json').read_text(encoding='utf-8'))
PATH = json.loads((H / 'pathways.json').read_text(encoding='utf-8'))
def legacy_steps(prompt,correct,explanation):
    # Break the existing explained answer into an explicit learning sequence without inventing a new factual claim.
    return ['Identify the question being asked: '+prompt, 'Apply the reason from this lesson: '+explanation, 'Therefore select: '+correct]
def everyday_q(l):
    choices=[l['r'],l['w1'],l['w2']]; rat=EVERYDAY_RATIONALES[l['q']]
    assert rat['choices']==choices and rat['explanation']==l['c'] and len(rat['whyNot'])==3
    return {'q':l['q'],'c':choices,'y':l['c'],'why':rat['whyNot'],'steps':legacy_steps(l['q'],l['r'],l['c'])}
def convert_question(q):
    order = [q['answer']] + [i for i in range(len(q['choices'])) if i != q['answer']]
    raw = q.get('whyNot', [])
    if raw and isinstance(raw[0], list):
        reasons = dict(raw); why = [reasons.get(q['choices'][i], '') for i in order]
    else: why = [raw[i] if len(raw) == len(q['choices']) else '' for i in order]
    return {'q': q['q'], 'c': [q['choices'][i] for i in order], 'y': q['explanation'], 'why': why, 'steps': q.get('breakdown') or legacy_steps(q['q'], q['choices'][q['answer']], q['explanation'])}
PICS = json.loads((H / 'pictures.json').read_text(encoding='utf-8'))
def blocks(f): return {b.split('\n')[0]: b.strip().split('\n')[1:] for b in re.split(r'^@', (H / f).read_text(encoding='utf-8'), flags=re.M)[1:]}
T = blocks('teach.txt'); NT = blocks('new-terms.txt'); N = {}; P = {r.split('|')[0]: r.split('|')[1:] for r in (H / 'projects.txt').read_text(encoding='utf-8').splitlines() if r.strip()}
rows = [r for r in (H / 'new-courses.txt').read_text(encoding='utf-8').splitlines() if r.strip()]
while rows:
    k, title, *case = rows.pop(0).split('|'); P[k] = case
    N[k] = (title, [dict(zip(('t', 'c', 'x', 'q', 'r', 'w1', 'w2'), rows.pop(0).split('|'))) for _ in range(6)])
DESC = {'email': 'Write messages that get read, answered and understood.', 'sheets': 'Set up a clean table, use formulas and show the answer in a chart.', 'media': 'Check a claim, a picture or a site before you believe it or share it.'}
out = []
for k, lines in T.items():
    assert len(lines) == 6 and k in P and len(P[k]) == 4, k
    say = [x for x in lines if not x.startswith('q ')]; mine = []
    for x in lines:
        if x.startswith('q '):
            q, r, *w, y = x[2:].split('|'); assert len(w) == 3 and len({r, *w}) == 4, x
            result = {'q': q, 'c': [r, *w], 'y': y, 'steps': legacy_steps(q,r,y)}
            if q in TEACH_RATIONALES:
                rat = TEACH_RATIONALES[q]; assert rat['choices'] == result['c'] and rat['explanation']==y and len(rat['whyNot'])==4, q
                result['why'] = rat['whyNot']
            mine.append(result)
    if k in N:
        title, ls = N[k]; area = 'everyday'; d = DESC[k]; refs = []; note = ''; new = []
        les = [{'t': l['t'], 'c': l['c'], 'x': l['x'], 'w': 'Make up your own example of this. Tell someone how it works.', 'q': [everyday_q(l)]} for l in ls]; terms = [x.split('|') for x in NT[k]]
    else:
        c = json.loads((L / 'courses' / f'{k}.json').read_text(encoding='utf-8')); title, area, d, refs, note = c['title'], c['academy'], c['tagline'], c['refs'], c['legalNotice']['text']
        les = []; new = []
        for l in (l for u in c['units'] for l in u['lessons']):
            (new if l.get('intro') else les).append({'t': l['title'], 'c': (l['teach']['talk'] + '\n\n' if l.get('intro') else '') + l['content'], 'x': '' if l.get('example', '').startswith('Apply the concept in a fictional') else l.get('example', ''), 'w': l['apply'], **({'a': l['practice'][0]['answer']} if l.get('intro') else {}), 'q': [convert_question(q) for q in l['quiz']]})
        terms = [[t['t'], t['d']] for t in c['starterTerms']]
    assert len(les) == 6 and len(new) in (0, 3) and len(terms) == 8, (k, len(les), len(new), len(terms))
    o, g, rec, task = P[k]
    extra = ENRICH[k]
    assert len(extra['units']) == 3
    extended = []
    for j, unit in enumerate(extra['units']):
        assert all(unit.get(field) for field in ['title','objective','teaching','example','activity','model','visual','questions']), (k,j)
        assert len(unit['questions']) == 2 and len(unit['visual']) >= 3
        extended.append({**{field: unit[field] for field in ['title','objective','teaching','example','activity','model','visual']}, 'questions': [convert_question(q) for q in unit['questions']]})
    for j, unit in enumerate(extended):  # the animated board: one line at a time, with its pictures, then the steps
        said = [x.strip() for x in re.findall(r'\S.*?(?:[.!?]+(?=\s|$)|$)', unit['teaching']) if x.strip()]; pics = PICS[k][j]; assert len(pics) == len(said) + len(unit['visual']), (k, j, 'run pictures_build.js')
        unit['beats'] = [[t, pics[n]] if pics[n] else [t] for n, t in enumerate(said + unit['visual'])]; unit['said'] = len(said)
    next_ids = PATH['next'][k]
    out.append({'id': k, 't': title, 'a': area, 'd': d, 's': k in SAFE, 'n': note, 'r': [r for r in refs if r[1].startswith('https://')], 'm': terms, 'p': [o, g, rec, task], 'u': [{'say': say[j], 'q': mine[j], 'l': les[2 * j:2 * j + 2] + new[j:j + 1], 'new': extended[j]} for j in range(3)], 'next': next_ids, 'safetyNote': extra['safetyNote'], 'sources': extra['sources']})
assert len(out) == 45 and set(ENRICH) == {c['id'] for c in out}
page = (H / 'page.template.html').read_text(encoding='utf-8').replace('/*GATEKIT*/', (H.parent / 'source' / 'gatekit.js').read_text(encoding='utf-8')).replace('DATA_HERE', json.dumps(out, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c'))
o = L / 'electives.html'
if '--check' in sys.argv: assert o.read_text(encoding='utf-8') == page, 'electives.html is not the built page'
else: o.write_text(page, encoding='utf-8')
qs = sum(3 + sum(len(l['q']) for u in c['u'] for l in u['l']) + 6 for c in out); terms = sum(len(c['m']) for c in out); print(f'Introductory classroom: {len(out)} classes of 3 taught units, {qs} scored item slots, {terms} glossary definitions, {len(page.encode()) // 1024} KB')
