"""Append v5 curriculum, preserving existing units and question positions.
The management practicum is authored in management-practicum.txt.
Foundation applied cases are authored in foundation-cases.txt. This is not an
exam-alignment or independent review process.
"""
from pathlib import Path
import json, re, hashlib, random, copy
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
COURSES=ROOT/'learn/courses'
NIST=['NIST: About the Baldrige Excellence Framework','https://www.nist.gov/baldrige/about-baldrige-excellence-framework']
def read(cid):return json.loads((COURSES/f'{cid}.json').read_text())
def save(d): (COURSES/f"{d['id']}.json").write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def pair(x):return x.split('~',1)
def question(s,cat,seed):
    stem,*raw=s.split('|')
    assert len(raw)==4
    opts=list(map(pair,raw)); assert all(len(x)==2 and all(x) for x in opts)
    right,reason=opts[0]; random.Random(seed).shuffle(opts)
    choices=[x[0] for x in opts]
    return dict(q=stem,choices=choices,answer=choices.index(right),explanation=right+'. '+reason,
                whyNot=[[x,r] for x,r in opts if x!=right],category=cat)
def unit(title,summary,lessons,terms):
    return dict(title=title,summary=summary,lessons=lessons,
        aids=dict(table=dict(title='Concepts and decisions',head=['Concept','Meaning'],rows=terms),
                  anchors=terms,videos=[]))
def management():
    c=read('management'); title='Executive management practicum'; refs=[NIST,c['refs'][1]]
    if any(u['title']==title for u in c['units']):raise ValueError('Management practicum already installed; restore v4 baseline before re-running')
    lessons=[]; bank=[]; terms=[]
    text=(HERE/'management-practicum.txt').read_text()
    for i,raw in enumerate(re.split(r'^@',text,flags=re.M)[1:]):
        header,*sections=re.split(r'^#(Teach|Example|Apply|Terms|Think|Quiz)\n',raw,flags=re.M)
        name,objective=header.strip().split('|')
        sec={sections[j]:sections[j+1].strip() for j in range(0,len(sections),2)}
        assert len(sec['Teach'].split())>=600,(name,len(sec['Teach'].split()))
        checks=[question(line,title,500+i*3+k) for k,line in enumerate(sec['Quiz'].splitlines())]
        assert len(checks)==3
        definitions=[pair(t) for t in sec['Terms'].split(';')]
        assert all(len(x)==2 for x in definitions)
        terms.extend(definitions)
        think=[pair(t) for t in sec['Think'].split(';')]
        # Scenario-specific teaching supports. Core explanation and quizzes are independently authored
        # as visible in the source text; the opener references the concrete lesson task.
        q=question((HERE/'management-decisions.txt').read_text().splitlines()[i],title,800+i)
        talk=f"Today you will {objective[0].lower()+objective[1:]} Start with the fictional case and notice which evidence is observed and which is modeled."
        examples=[
          'A volunteer office receives 18 new requests a day and reliably closes 15. Three more requests remain each day; buying a faster scanner would not help if approvals are the constraint.',
          'A workshop fills 30 of 40 seats one week and 35 of 50 next week. Attendance rose by five while fill rate declined from 75% to 70%.',
          'A meeting room rental can be tested for a day before signing a longer agreement. A bounded trial has a different risk profile from the permanent commitment.',
          'A designer completes three complex original layouts while another completes eight template revisions. Compare complexity and quality before drawing a performance conclusion.',
          'A volunteer group pilots digital sign-in at one event with a staffed alternative; it observes missing records and waiting time before deciding whether to expand.',
          'A bookstore tests an improved order pickup system before adding promotional weekends, tracking service quality as well as additional demand.'
        ]
        done=[
          ['Label intake, review, printing, finishing and pickup.','Show five-day accumulation and the pilot comparison.','Specify a quality measure and its owner.'],
          ['Write each indicator definition and denominator.','Report both attendance rates and count change.','Name an incentive risk and investigation.'],
          ['Calculate expected values and sensitivity.','List constraints and uncertain assumptions.','Identify the approval owner and stop rule.'],
          ['Compare both modeled workload totals.','Capture employee perspective without judgment.','Agree on support, measure and review date.'],
          ['Identify at least three stakeholder needs.','Specify test cases and measurable acceptance criteria.','Describe fallback and reconciliation.'],
          ['Calculate service rates and capacity gap.','Compare three alternatives and recommend one.','Name accountable roles and three review milestones.']
        ]
        reflect=[
          'What evidence would make you revise the first bottleneck hypothesis?',
          'Which workplace metric could create an unintended incentive?',
          'Which assumption would you spend limited time verifying first?',
          'How could a manager recognize previously invisible work?',
          'Which affected group might be missing from a pilot discussion?',
          'What evidence would cause you to change your board recommendation?'
        ]
        lessons.append(dict(title=name,objective=objective,content=sec['Teach'],example=sec['Example'],apply=sec['Apply'],
          terms=[dict(t=t,d=d) for t,d in definitions],sources=refs,quiz=checks,min=15,
          teach=dict(talk=talk,example2=examples[i],think=think,done=done[i],reflect=reflect[i],
                     watch='management '+name,decide=dict(q=q['q'],choices=q['choices'],answer=q['answer'],why=q['explanation']))))
        bank.extend(copy.deepcopy(checks))
    assert len(lessons)==6
    c['units'].append(unit(title,'Six original integrated management cases: service flow, measures, decisions, people, change and executive delivery.',lessons,terms))
    c['questions'].extend(bank)
    c['refs'].append(NIST)
    c['finalTest']['note']='A 30-question mixed review drawing from the original course and the executive management practicum. It is independent study practice, not a credential.'
    c['reviewStatus'] += ' December 18, 2026: six original management practicum lessons and 18 original knowledge checks added; independent subject review pending.'
    save(c)
def foundations():
    rows=(HERE/'foundation-cases.txt').read_text().splitlines(); assert len(rows)==42
    for row in rows:
        cid,name,body,task,*qraw=row.split('|')
        c=read(cid); assert c.get('format')=='career-primer'
        assert len(c['units'])==3,'Restore the v4 foundation before applying again: '+cid
        q=question('|'.join(qraw),name,int(hashlib.sha256(cid.encode()).hexdigest()[:8],16))
        right=q['choices'][q['answer']]
        lesson=dict(title=name,objective='Apply the key distinction in this fictional case and explain the evidence needed before a conclusion.',
            content=body,example='A worked decision: '+right+'. '+q['explanation'].split('. ',1)[1],
            apply=task+' Use only fictional or publicly available nonprivate study information.',
            quiz=[q],sources=c['refs'],practice=[{'task':task,'answer':q['explanation']+' Include a clear boundary, source or evidence, and an appropriate follow-up question.'}],min=15)
        c['units'].append(unit('Applied career case',name,[lesson],[['Case',name],['Key judgment',right],['Study task',task]]))
        c['questions'].append(copy.deepcopy(q))
        c['objectives'].append(lesson['objective'])
        c['description']=c['description'].replace('Three focused lessons, guided application tasks and a short formative self-check.','Four focused lessons, including an applied career case, guided application tasks and a short formative self-check.')
        c['finalTest']={'count':len(c['questions']),'note':'A four-item formative recap of the lesson checks, not a separate or full-length examination. Revisit the lessons behind missed questions.'}
        c['reviewStatus'] += ' Added an original applied career case on December 18, 2026; independent review remains pending.'
        save(c)
if __name__=='__main__':
    management();foundations()
    print('Added 6 full management lessons, 42 applied career cases, and 60 original questions. Existing unit and bank positions unchanged.')
