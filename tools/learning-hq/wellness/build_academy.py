"""Build self-contained review edition from original authoring sources."""
import argparse, collections, hashlib, json, re, pathlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--source-dir',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--output',type=Path,required=True);p.add_argument('--check',action='store_true');a=p.parse_args()
d=a.source_dir
tracks=('Mental health','Autism & neurodiversity','Substance use & recovery','Co-occurring disorders')
all_data=[]
for name,track in zip(('mental.json','autism.json','substance.json','dual.json'),tracks):
    src=json.loads((d/name).read_text())
    assert isinstance(src,list) and (len(src)==5 if track=='Co-occurring disorders' else len(src)>=10), name
    assert all(l['track']==track for l in src)
    if track=='Co-occurring disorders': assert [l['id'] for l in src]==['cod-01','cod-02','cod-03','cod-04','cod-05']
    all_data.extend(src)
ids=set(); prompts=set(); source_set=set(); n=0; lengths=[]; original_indices=collections.Counter(); after=collections.Counter(); longest=0
def nonempty(x): return isinstance(x,str) and bool(x.strip())
def validate_q(q,where,full):
    global n,longest
    assert nonempty(q['prompt']),where
    assert len(q['choices'])==4 and len(set(q['choices']))==4 and all(nonempty(x) for x in q['choices']),where
    assert type(q['answer']) is int and q['answer'] in range(4),where
    assert len(q['feedback'])==4 and all(nonempty(x) for x in q['feedback']),where
    if full:
        assert q['prompt'] not in prompts,where;prompts.add(q['prompt']);n+=1
        assert len(q['steps'])>=3 and all(nonempty(x) for x in q['steps']),where
        assert nonempty(q['visual']) and nonempty(q['tutor']),where
        lens=list(map(len,q['choices']));longest+=int(lens[q['answer']]==max(lens) and lens.count(max(lens))==1)
        original_indices[q['answer']]+=1
for l in all_data:
    assert re.fullmatch(r'[a-z0-9-]+',l['id']) and l['id'] not in ids,l['id'];ids.add(l['id'])
    assert nonempty(l['title']) and nonempty(l['objective']) and type(l['minutes']) is int and 5<=l['minutes']<=90,l['id']
    assert l['audience'] and set(l['audience'])<=set(('Learners','Caregivers','Educators')),l['id']
    assert len(l['reading'])>=3 and all(nonempty(x) for x in l['reading']),l['id']
    lengths.append(len(' '.join(l['reading']).split()))
    assert len(l['visual'])>=3 and all(nonempty(x['label']) and nonempty(x['text']) for x in l['visual']),l['id']
    assert nonempty(l['practice']['scenario']),l['id'];validate_q(l['practice'],l['id']+' lab',False)
    assert len(l['questions'])==5,l['id']
    for q in l['questions']:validate_q(q,l['id']+' quiz',True)
    assert l['sources'] and all(nonempty(s['title']) and s['url'].startswith('https://') for s in l['sources']),l['id'];source_set.update(s['url'] for s in l['sources'])
# Check for unique-longest answer giveaways within every track (existing HQ target: <25%).
bias={}
for track in tracks:
    qs=[q for l in all_data if l['track']==track for q in l['questions']]
    lc=sum(len(q['choices'][q['answer']])>max(len(v) for i,v in enumerate(q['choices']) if i!=q['answer']) for q in qs)
    lw=sum(len(q['choices'][q['answer']].split())>max(len(v.split()) for i,v in enumerate(q['choices']) if i!=q['answer']) for q in qs)
    sc=sum(len(q['choices'][q['answer']])<min(len(v) for i,v in enumerate(q['choices']) if i!=q['answer']) for q in qs)
    sw=sum(len(q['choices'][q['answer']].split())<min(len(v.split()) for i,v in enumerate(q['choices']) if i!=q['answer']) for q in qs)
    bias[track]={'questions':len(qs),'longest_by_chars':lc,'longest_by_words':lw,'shortest_by_chars':sc,'shortest_by_words':sw}
    assert lc*4<len(qs), f'{track} answer-length bias: {lc}/{len(qs)}'
    assert lw*4<len(qs), f'{track} answer-word bias: {lw}/{len(qs)}'
    assert sc*4<len(qs), f'{track} shortest answer-character bias: {sc}/{len(qs)}'
    assert sw*4<len(qs), f'{track} shortest answer-word bias: {sw}/{len(qs)}'
# Rotate answer positions deterministically, pairing each option with its rationale. Keep content untouched.
# Keep the previously verified 240 emitted answer orders byte-for-byte stable.
# Balance only the new 25 questions as a separate addition.
for subset in ([l for l in all_data if l['track']!='Co-occurring disorders'],[l for l in all_data if l['track']=='Co-occurring disorders']):
    items=[q for l in subset for q in l['questions']]
    for index,q in enumerate(sorted(items,key=lambda q:hashlib.sha256(q['prompt'].encode()).digest())):
        old,target=q['answer'],index%4
        if old!=target:
            for k in ('choices','feedback'):
                q[k][old],q[k][target]=q[k][target],q[k][old]
            q['answer']=target
        after[q['answer']]+=1
registry=json.loads((d/'course-registry.json').read_text())
assert registry['id']=='cod_dual_diagnosis' and registry['lessons']==5 and registry['status']=='Preview' and registry['requires_sme_review'] is True and registry['evidence']['reviews']==[] and registry['evidence']['release_authorization']=='HOLD'
assert registry['lesson_ids']==[l['id'] for l in all_data if l['track']=='Co-occurring disorders']
tpl=(d/'ui/template.html').read_text();css=(d/'ui/style.css').read_text();js=(d/'ui/app.js').read_text()
reg_json=json.dumps(registry,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
content=json.dumps(all_data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
out=tpl.replace('/*CSS*/',css).replace('/*DATA*/',content).replace('/*JS*/',js).replace('/*REGISTRY*/',reg_json)
assert '/*DATA*/' not in out and '/*JS*/' not in out
if a.check: assert a.output.read_text()==out,'Rebuild differs'
else: a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(out)
print(json.dumps({'lessons':len(all_data),'by_track':dict(collections.Counter(l['track'] for l in all_data)),'questions':n,'practice_scenarios':len(all_data),'paragraph_words':sum(lengths),'min_words':min(lengths),'max_words':max(lengths),'distinct_sources':len(source_set),'original_answer_indices':dict(original_indices),'balanced_answer_indices':dict(after),'unique_longest_correct_count':longest,'per_track_answer_bias':bias,'sha256':hashlib.sha256(out.encode()).hexdigest()},indent=2))
