"""Append two authored applied lessons to every V5 short career primer."""
from pathlib import Path
import json,copy,hashlib,random
HERE=Path(__file__).resolve().parent
COURSES=HERE.parents[2]/'learn/courses'
rows=(HERE/'career-labs.txt').read_text().splitlines()
assert len(rows)==42
for row in rows:
    cid,*parts=row.split('|')
    assert len(parts)==8,cid
    p=COURSES/f'{cid}.json'; d=json.loads(p.read_text())
    assert d['format']=='career-primer' and len(d['units'])==4 and len(d['questions'])==4,cid
    for pos in [0,4]:
        title,body,task,qraw=parts[pos:pos+4]
        stem,right,*rest=qraw.split('~'); wrong=rest[:3]; reason=rest[3]
        choices=[right,*wrong]
        random.Random(int(hashlib.sha256((cid+title).encode()).hexdigest()[:10],16)).shuffle(choices)
        q=dict(q=body.split(". ",1)[0].rstrip(".")+".\n\n"+stem,choices=choices,answer=choices.index(right),explanation=right+' '+reason,whyNot=[[w,w+' is not supported by the case. '+reason] for w in wrong],category='Career application')
        lesson=dict(title=title,objective='Analyze the fictional scenario and complete the documented task using relevant evidence.',content=body,example='A worked decision: '+right+' '+reason,apply=task+' Use only fictional or publicly available nonprivate information.',sources=d['refs'],quiz=[q],practice=[{'task':task,'answer':reason+' Include the relevant evidence, a clear next question and a limitation.'}],min=10,extension={'kind':'career-application','language':'en'})
        d['units'].append(dict(title=title,summary='A short conceptual career application and a documented exercise.',lessons=[lesson],aids={'table':{'title':'Case review','head':['Element','Action'],'rows':[['Evidence',body],['Work product',task]]},'anchors':[['Evidence','Distinguish a documented observation from an inference.'],['Work product',task]],'videos':[]}))
        d['questions'].append(copy.deepcopy(q))
        d['objectives'].append(lesson['objective'])
    d['description']=d['description'].replace('Four focused lessons, including an applied career case, guided application tasks and a short formative self-check.','Six focused orientation lessons, including three applied cases, guided work products and a short formative self-check.')
    d['finalTest']={'count':6,'note':'A six-item formative recap of the lesson checks, not a separate or full-length examination. Revisit the lessons behind missed questions.'}
    d['reviewStatus']+=' Two additional original fictional career applications added December 18, 2026. This remains a short foundation, not professional training or independent subject review.'
    d['extension']={'kind':'career-application','previousLessons':4,'addedLessons':2,'addedBankItems':2}
    p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print('42 career primers expanded: 84 lessons and 84 checks.')
