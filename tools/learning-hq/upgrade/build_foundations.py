"""Generate standalone career foundation course JSON from reviewed-in-build authored curriculum.
Existing courses are never overwritten. Run once for the integrated release, then edit curriculum.txt
and re-run with --refresh to update only matching foundation IDs.
"""
from pathlib import Path
import json, sys, hashlib, random, re
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
COURSES=ROOT/'learn/courses'
REF={
'health':[['BLS Occupational Outlook Handbook — Healthcare occupations','https://www.bls.gov/ooh/healthcare/']],
'nursing':[['NCSBN — nursing licensure','https://ncsbn.org/nursing-regulation/licensure.page'],['NCSBN — regulatory bodies','https://www.ncsbn.org/nursing-regulation/about-nursing-regulatory-bodies.page'],['BLS — registered nurses','https://www.bls.gov/ooh/healthcare/registered-nurses.htm']],
'privacy':[['HHS — HIPAA Privacy Rule','https://www.hhs.gov/hipaa/for-professionals/privacy/index.html']],
'osha':[['OSHA — Bloodborne Pathogens','https://www.osha.gov/bloodborne-pathogens'],['OSHA — Bloodborne Pathogens quick reference','https://www.osha.gov/bloodborne-pathogens/quick-reference']],
'safety':[['OSHA — bloodborne pathogens and workplace safeguards','https://www.osha.gov/bloodborne-pathogens/general'],['BLS — healthcare occupations','https://www.bls.gov/ooh/healthcare/']],
'tech':[['BLS — computer and information technology occupations','https://www.bls.gov/ooh/computer-and-information-technology/home.htm'],['MDN — Learn web development','https://developer.mozilla.org/en-US/docs/Learn_web_development']],
'trade':[['U.S. Department of Labor — apprenticeship finder','https://www.apprenticeship.gov/apprenticeship-job-finder'],['U.S. Department of Labor — career seekers','https://www.apprenticeship.gov/career-seekers']]
}
SPECIAL={
'medical_assistant':[['BLS — Medical assistants','https://www.bls.gov/ooh/healthcare/medical-assistants.htm']],
'pharmacy_tech':[['BLS — Pharmacy technicians','https://www.bls.gov/ooh/healthcare/pharmacy-technicians.htm']],
'lab_tech':[['BLS — Clinical laboratory technologists and technicians','https://www.bls.gov/OOH/healthcare/clinical-laboratory-technologists-and-technicians.htm']],
'pt':[['BLS — Physical therapists','https://www.bls.gov/ooh/healthcare/physical-therapists.htm']],
'cybersecurity':[['BLS — Information security analysts','https://www.bls.gov/ooh/computer-and-information-technology/information-security-analysts.htm']],
}
def parse():
    c=None; result=[]
    for ln, line in enumerate((HERE/'curriculum.txt').read_text().splitlines(),1):
        if not line.strip(): continue
        if line.startswith('@'):
            id,title,academy,source,description=line[1:].split('|')
            assert re.fullmatch(r'[a-z][a-z0-9_]*',id),id
            c=dict(id=id,title=title,academy=academy,source=source,description=description,lessons=[])
            result.append(c)
        elif line.startswith('#') and c:
            parts=line[1:].split('|')
            assert len(parts)==8,(ln,len(parts))
            title,body,task,question,*opts=parts
            options=[x.split('~',1) for x in opts]
            assert all(len(x)==2 and all(x) for x in options),ln
            c['lessons'].append(dict(title=title,body=body,task=task,question=question,options=options))
        else: raise ValueError(f'Unexpected line {ln}')
    assert len({c['id'] for c in result})==len(result)
    return result
def make(c):
    refs=REF[c['source']]+SPECIAL.get(c['id'],[])
    aid_template=[]
    units=[]; bank=[]; objectives=[]
    if c['academy']=='health':
        scope='Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.'
    elif c['academy']=='trades':
        scope='Independent trade career orientation, not operating instructions, apprenticeship hours, OSHA training, approved hands-on instruction or a trade license. Verify training and legal requirements locally.'
    else:
        scope='Independent technology education. Practise only on your own or expressly authorized synthetic systems. Not an industry certification or employment guarantee.'
    for i, l in enumerate(c['lessons']):
        seed=int(hashlib.sha256((c['id']+str(i)).encode()).hexdigest()[:8],16)
        shuffled=l['options'][:]; random.Random(seed).shuffle(shuffled)
        right,reason=l['options'][0]
        q=dict(q=l['question'],choices=[x[0] for x in shuffled],answer=[x[0] for x in shuffled].index(right),
               explanation=right+'. '+reason,whyNot=[[x,y] for x,y in shuffled if x!=right],category=l['title'])
        bank.append(q)
        objective='Explain '+l['title'][0].lower()+l['title'][1:]+' and apply the key distinction to a fictional or authorized study example.'
        objectives.append(objective)
        # The application is self-assessed; the model response gives an evaluation method, not a clinical instruction.
        lesson=dict(title=l['title'],objective=objective,content=l['body'],
                    deeper='Check your understanding by distinguishing the evidence you can observe from a conclusion you would need to verify. Before relying on this topic outside a study example, consult the relevant current source listed below and follow its scope. Record a specific next learning step.',
                    example='Apply the concept in a fictional situation: '+l['task']+' The underlying principle is that '+reason[0].lower()+reason[1:]+' Use it to justify your decision rather than relying on the job title or a guess.',
                    apply=l['task']+' Save only your own fictional or public-information work. Include what you know, what needs verification and your next step.',
                    sources=refs,
                    practice=[{'task':l['task'],'answer':right+'. '+reason+' A strong response applies that principle to the example, identifies what still needs verification and ends with a justified next step.'}],
                    quiz=[q],min=15)
        units.append({'title':l['title'],'summary':l['body'].split('. ')[0]+'.','lessons':[lesson],
                      'aids':{'table':{'title':'Topic and decision guide','head':['Concept','What to remember'],'rows':[[l['title'],l['body'].split('. ')[0]+'.'],['Reasoning',reason],['Application',l['task']]]},'anchors':[[l['title'],reason]],'videos':[]}})
    return {'id':c['id'],'schema':2,'format':'career-primer','academy':c['academy'],'division':'original',
            'title':c['title'],'tagline':c['description'],'description':c['description']+' Three focused lessons, guided application tasks and a short formative self-check. '+scope,
            'objectives':objectives,'refs':refs,'reviewed':'2026-12-17','reviewStatus':'New original short career foundation (Preview). Source-linked conceptual orientation, not independently reviewed or full exam alignment. '+scope,
            'units':units,'questions':bank,'finalTest':{'count':len(bank),'note':'A three-item formative recap of the lesson checks, not a separate or full-length examination. Use missed questions to choose what to revisit.'},
            'duration':1,'legalNotice':{'date':'December 17, 2026','text':scope}}
if __name__=='__main__':
    entries=parse()
    expanded=[c['id'] for c in entries if (COURSES/(c['id']+'.json')).exists() and len(json.loads((COURSES/(c['id']+'.json')).read_text()).get('units',[]))>3]
    if expanded: raise ValueError('Expanded foundations present; use existing JSON or restore a clean v4 baseline before rebuilding: '+', '.join(expanded))
    for c in entries:
        p=COURSES/(c['id']+'.json')
        if p.exists():
            assert '--refresh' in sys.argv and json.loads(p.read_text()).get('format')=='career-primer',f'Refusing to overwrite {p}'
        if p.exists() and len(json.loads(p.read_text()).get('units', [])) > 3:
            raise ValueError(f'{p}: refusing to replace the expanded foundation; edit its existing JSON and preserve unit/question positions.')
        p.write_text(json.dumps(make(c),ensure_ascii=False,indent=2)+'\n')
    print(f'Generated {len(entries)} career primers, {sum(len(c["lessons"]) for c in entries)} lessons and original checks')
