"""Build the Academy browser from authored per-subject curricula. No content fetched or paid at runtime."""
from pathlib import Path
import json,sys,re,hashlib
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
GRADES=['K']+[str(i) for i in range(1,13)]
math={'9':'Algebra I','10':'Geometry','11':'Algebra II','12':'Precalculus and statistics'}
science={'6':'Earth and space science','7':'Life science','8':'Physical science','9':'Biology','10':'Chemistry','11':'Physics','12':'Earth and space science'}
social={'6':'Ancient civilizations','7':'World history','8':'U.S. history to 1877','9':'World geography','10':'U.S. history since 1877','11':'U.S. government and civics','12':'Economics'}
practice=[]
for g in GRADES:
 grade='Kindergarten' if g=='K' else 'Grade '+g
 for code,sub,topic in [('math','Mathematics',math.get(g,'Mathematics')),('ela','English','Reading and English language arts'),('spell','English','Spelling'),('sci','Science',science.get(g,'Science')),('soc','Social Studies',social.get(g,'Social studies'))]:
  practice.append(dict(id=f'practice-{g.lower()}-{code}',title=grade+' · '+topic,subject=sub,grades=[g],summary='Existing skill practice with instructions, examples and learning checks; not full-year coverage.',href=f'./#k12/{g}-{code}'))
source_files=['math.json','science.json','humanities.json','electives.json','grade5-decimals.json','grade5.json']
courses=[]
for f in source_files:
 p=HERE/f
 if not p.exists():
  assert '--partial' in sys.argv, f'Missing authored course source {f}'
  continue
 courses.extend(json.loads(p.read_text(encoding='utf-8')))
supplement=json.loads((HERE/"foundations-explanations.json").read_text(encoding="utf-8"))
ids=set();qcount=0;lcount=0;explained=0;matched=set()
for c in courses:
 assert re.fullmatch('[a-z0-9-]+',c['id']) and c['id'] not in ids, c['id'];ids.add(c['id'])
 assert c['title'] and c['summary'] and c['subject'] and set(c['grades']).issubset(GRADES) and c['grades']
 assert isinstance(c['prerequisites'],list) and len(c['units'])>=2 and len(c['lessons'])>=2 and c['sources']
 for u in c['units']:assert u['title'] and u['goal']
 for s in c['sources']:assert s['name'] and s['url'].startswith('https://')
 for l in c['lessons']:
  lcount+=1;assert l['title'] and l['objective'] and l['body'] and all(isinstance(x,str) and x.strip() for x in l['body']) and l['example'] and l['apply'] and l['questions']
  for q in l['questions']:
   if q['prompt'] in supplement:q.update(supplement[q['prompt']]);matched.add(q['prompt'])
   qcount+=1;assert q['prompt'] and q['explanation'] and len(q['choices'])==4 and len(set(q['choices']))==4 and type(q['answer']) is int and 0<=q['answer']<=3 and len(q['whyNot'])==4
   assert all(isinstance(x,str) and (bool(x.strip()) if i!=q['answer'] else not x.strip()) for i,x in enumerate(q['whyNot'])),q['prompt']
   assert isinstance(q.get('breakdown'),list) and len(q['breakdown'])>=3 and all(isinstance(x,str) and len(x.strip())>8 for x in q['breakdown']) and isinstance(q.get('visual'),str) and q['visual'].strip() and isinstance(q.get('tutor'),str) and q['tutor'].strip(), 'Missing worked re-teaching: '+q['prompt']
   explained+=1
assert matched==set(supplement), 'Unmatched foundation explanation'
# Stable per-build option order: balance correct answer slots without altering the source rationale/answer pair.
ordered=sorted((q for c in courses for l in c['lessons'] for q in l['questions']),key=lambda q:hashlib.sha256(q['prompt'].encode()).digest())
for i,q in enumerate(ordered):
    old=q['answer']; target=i%4
    if old!=target:
        q['choices'][old],q['choices'][target]=q['choices'][target],q['choices'][old]
        q['whyNot'][old],q['whyNot'][target]=q['whyNot'][target],q['whyNot'][old]
        q['answer']=target
maps=json.loads((HERE/'maps.json').read_text(encoding='utf-8'))
data={'maps':maps,'grades':GRADES,'courses':courses,'practice':practice,'source_review':'2026-12-31','status':'starter'}
render=(HERE/'page.template.html').read_text(encoding='utf-8').replace('/*GATEKIT*/',(HERE.parent/'source'/'gatekit.js').read_text(encoding='utf-8')).replace('DATA_HERE',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))
out=ROOT/'learn/academy.html'
if '--check' in sys.argv:assert out.read_text(encoding='utf-8')==render,'academy.html differs from curriculum source'
else:out.write_text(render,encoding='utf-8')
print(f'Academy: {len(GRADES)} grades, {len(practice)} grade practice routes, {len(courses)} introductory classes, {lcount} original lessons, {qcount} original explained questions, {explained} layered reviews')
