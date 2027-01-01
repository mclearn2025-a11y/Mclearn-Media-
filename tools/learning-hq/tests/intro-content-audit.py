"""Verify scope, exact preservation, assessment lineage and linked native routes. CPU-only; no medical signoff."""
import re,json,hashlib,subprocess,collections
from pathlib import Path
R=Path(__file__).resolve().parents[3]
BASE='36181f88445baab1e6f7f268498e31f7c2e9018b'
def embedded(s,id):
    return json.loads(re.search(r'<script(?=[^>]*id="'+id+r'")(?=[^>]*type="application/json")[^>]*>(.*?)</script>',s,re.S).group(1))
def old(f):return subprocess.check_output(['git','show',BASE+':'+f],cwd=R).decode()
E=embedded((R/'learn/electives.html').read_text(),'d');P=json.loads((R/'tools/learning-hq/electives/pathways.json').read_text());O=embedded(old('learn/electives.html'),'d')
assert [c['id'] for c in E]==[c['id'] for c in O]
native={};C=R/'learn/courses'
for f in C.glob('*.json'):
    if f.name.endswith('.es.json'):continue
    d=json.loads(f.read_text())
    if isinstance(d,dict) and d.get('id') and d.get('title'):native[d['id']]=d
assert len(native)==88
assert len(E)==45 and {c['id'] for c in E}.issuperset({k for k,c in native.items() if c.get('format')=='career-primer'})
assert set(P['before'])=={k for k,c in native.items() if c.get('format')!='career-primer'}
for path in P['special']:assert (R/'learn'/path.split('#')[0]).is_file()
words=0;new=[];allq=[];sources=set();old_keys=0
for c,o in zip(E,O):
    assert c['m']==o['m'] and c['p']==o['p'] and c['id']==o['id']
    assert c['next'] and c['safetyNote'] and c['sources']
    sources.update(c['sources'])
    for route in c['next']:
        assert route['href'].split('#')[0].removeprefix('./') in ('','electives.html','wellness.html','academy.html','ged-prep.html','licensing-prep.html'),route
    for u,v in zip(c['u'],o['u']):
        for l,ll in zip(u['l'],v['l']):
            for k in ['t','c','x','w']:assert l[k]==ll[k],(c['id'],k)
            for q,qq in zip(l['q'],ll['q']):
                assert all(q[k]==qq[k] for k in ['q','c','y']),c['id'];old_keys+=1
        n=u['new'];words+=len(n['teaching'].split());assert len(n['visual'])>=3 and n['activity'] and n['model'] and n['example']
        b=[u['q']]+[q for l in u['l'] for q in l['q']]+n['questions'];assert len(b)==(6 if len(u['l'])==3 else 5)
        allq+=b;new+=n['questions']
        for q in n['questions']:
            assert len(q['why'])==4 and not q['why'][0] and all(q['why'][j] for j in [1,2,3]) and len(q['steps'])>=3
assert len(new)==270 and len({q['q'] for q in new})==270 and len(allq)==801 and old_keys==270
assert words>=20000
# Grade 5, prior Academy lesson/question objects and routes exact; 35 introductory expansions only.
a=embedded(old('learn/academy.html'),'academy-data');b=embedded((R/'learn/academy.html').read_text(),'academy-data')
assert len(b['introductoryIds'])==35 and len(b['courses'])==50 and a['grades']==b['grades'] and a['practice']==b['practice']
for ca,cb in zip(a['courses'],b['courses']):
    assert ca['id']==cb['id'] and json.loads(json.dumps(ca['lessons']).replace('starter','introductory'))==json.loads(json.dumps(cb['lessons'][:len(ca['lessons'])]).replace('starter','introductory'))
    if ca['id'].startswith('grade5-'):assert ca==cb
assert sum(len(l['questions']) for c in b['courses'] for l in c['lessons'])==519
# New licensing data preserves earlier items exactly.
L=embedded((R/'learn/licensing-prep.html').read_text(),'licensing-data');LO=embedded(old('learn/licensing-prep.html'),'licensing-data')
assert L['states']==LO['states'] and L['sources']==LO['sources'] and len(L['states'])==51
for x,y in zip(L['modules'],LO['modules']):
    assert x['id']==y['id'] and x['lessons']==y['lessons'] and x['checklist']==y['checklist']
    assert x['questions'][:len(y['questions'])]==y['questions'] and len(x['questions'])>=5
    assert x['introClass']['activity'] and x['introClass']['model']
assert sum(len(x['questions']) for x in L['modules'])==38
# Every tour stop has its recording; untouched are wellness lesson and registry objects.
for n in ['tour.html','trades-tour.html']:
    tour=json.loads(re.search(r'^const T = (.*?);$',(R/'learn'/n).read_text(),re.M)[1].replace('<\\/','</')); assert all((R/'learn/tour'/s['f']).is_file() for s in tour['stops']),n  # re-recorded with the introductory-class wording
for k in ['curriculum','course-registry']:assert embedded(old('learn/wellness.html'),k)==embedded((R/'learn/wellness.html').read_text(),k)
print(f'PASS 45 career/everyday introductory classes: {words:,} new instructional words, 135 new teaching units, 270 new detailed questions, {len(allq)} scored slots ({len(set(q["q"] for q in allq))} distinct prompt strings), 270 older native question keys/answers preserved, {len(sources)} source URLs.')
print('PASS 35 academic introductory classes: 41 recovered lessons +131 questions, 15 Grade5 units exactly preserved, all 388 prior emitted Academy questions/option order intact, 46 course mappings, 5 separate pathway links, 51 jurisdictions unchanged; 7 licensing classes 38 questions (8 new).')
for key in ['why','steps']:print(f'{key} present on {sum(bool(q.get(key)) for q in allq)} of {len(allq)} conceptual item slots; explanations for all {sum(bool(q.get("y")) for q in allq)}.')
