"""Append original case-study labs to a clean V5 curriculum.
Each lab includes explicitly labeled selected prerequisite reading, original scenario,
analysis, practice deliverable, three authored checks, and a worked example. This
is reinforcement, not a claim of 600 newly authored words per case. Old IDs remain.
"""
from pathlib import Path
from collections import defaultdict
import json, re, copy, random, hashlib
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]; COURSES=ROOT/'learn/courses'
def digest(s):return int(hashlib.sha256(s.encode()).hexdigest()[:12],16)
def read(cid):return json.loads((COURSES/f'{cid}.json').read_text())
def dump(cid,d):(COURSES/f'{cid}.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def words(t):return len(re.sub(r'</?[a-zA-Z][^>]*>',' ',t).split())
def reading(l,needed):
    # Complete paragraphs, avoiding cut-off sentences. Original source labels travel with reading.
    paragraphs=[p.strip() for p in re.split(r'\n\s*\n',l['content']+'\n\n'+l.get('deeper','')) if p.strip()]
    out=[]
    for p in paragraphs:
        out.append(p)
        if words('\n\n'.join(out))>=needed:break
    excerpt='\n\n'.join(out)
    assert words(excerpt)>=needed,(l['title'],words(excerpt),needed)
    return excerpt
def question(line,case,title,cid,seq,cat):
    prompt,right,w1,w2,w3,reason=line.split('~')
    choices=[right,w1,w2,w3]
    assert len(set(choices))==4
    # Each case is self-contained in a shuffled bank, not dependent on preceding question.
    random.Random(digest(cid+title+str(seq))).shuffle(choices)
    numeric=bool(re.match(r'^[−-]?\$?\d',right))
    why=[[wrong, (f'{wrong} is not the result of the stated calculation. {reason}' if numeric else f'The option "{wrong}" does not meet the case criterion. {reason}')] for wrong in choices if wrong!=right]
    return dict(q=case+'\n\n'+prompt,choices=choices,answer=choices.index(right),explanation=right+'. '+reason,whyNot=why,category=cat)
def make():
    lines=(HERE/'capstone-cases.txt').read_text().splitlines()
    assert len(lines)==609
    grouped=defaultdict(list)
    for i in range(0,len(lines),7):
        header,case,analysis,task,*q=lines[i:i+7]
        cid,idx,title=header[1:].split('|')
        grouped[cid].append((int(idx),title,case,analysis,task,q))
    assert len(grouped)==15
    for cid,rows in grouped.items():
        d=read(cid)
        assert len(d['units'])==6
        prior=[l for u in d['units'] for l in u['lessons']]
        assert len(prior) in (24,27) and len(prior)+len(rows)==30
        prev_count=len(d['questions'])
        name='Applied mastery studio'
        lessons=[];bank=[]
        for n,(idx,title,case,analysis,task,q) in enumerate(rows):
            base=prior[idx]
            category=(['Identification and Measurement','Curriculum and Instruction','Social-Emotional Growth, Twice-Exceptional Learners and Families'][n] if cid=='nbpts_gifted' else name)
            qs=[question(line,case,title,cid,j,category) for j,line in enumerate(q)]
            # Case, analysis and explicit task are newly written. Prerequisite excerpt is revisited
            # rather than misrepresented as new content; selected from the corresponding prior lesson.
            original=f'Case study (fictional)\n\n{case}\n\nMethod and reasoning\n\n{analysis}\n\nYour work product\n\n{task} In your final response, show the evidence or computation you relied on, distinguish assumptions from confirmed information, and identify one limitation of the conclusion.'
            excerpt=reading(base,max(0,610-words(original)))
            content=original
            deeper=f'Prerequisite review — selected reading from lesson {idx+1}, "{base["title"]}". This earlier course material is repeated deliberately for reinforcement; review the original lesson for the complete discussion.\n\n{excerpt}'
            assert words(content)+words(deeper)>=600
            example='Worked reasoning for the fictional case:\n\n'+analysis
            refs=base.get('sources') or d['refs']
            # Authored open-response exercise, distinct from multiple-choice answers. The case
            # solution is the model; in a classroom, a separate quick decision is optional.
            teach={'talk':f'Put your knowledge into practice. This lab focuses on {title[0].lower()+title[1:]}. Work through the new case first, then revisit the related reading if you need a refresher.',
             'example2':'','think':[['Which information in the case is a direct observation or a stated assumption?','Use the scenario to distinguish known conditions from the conclusion; write down the source or calculation.'],['What new information could change your conclusion?','Identify an unresolved detail that matters to the case, and name a reliable way to check it.']],
             'done':['Complete the specific work product described in Apply it.','State the evidence and assumptions supporting your result.','Check the result and identify one remaining uncertainty.'],
             'reflect':f'How could you adapt the method from "{title}" to a different fictional case without overclaiming the result?',
             'watch':'','decide':None}
            lesson={'title':title,'objective':'Apply the method in an original case, justify the conclusion with evidence, and produce a documented work product.',
            'content':content,'deeper':deeper,'example':example,'apply':task,'terms':copy.deepcopy((base.get('terms') or [])[:3]),'sources':refs,'quiz':qs,
            'practice':[{'task':task,'answer':analysis+' A strong response includes a complete work product and identifies an unresolved question.'}],
            'teach':teach,'min':18,'extension':{'kind':'case-lab','prerequisiteLesson':idx,'newCaseWords':words(original),'reviewWords':words(excerpt),'language':'en'}}
            if base.get('legal'):lesson['legal']=base['legal']
            lessons.append(lesson);bank.extend(copy.deepcopy(qs))
        # retain original overlay as a validated prefix; English remainder is disclosed in UI.
        if (COURSES/f'{cid}.es.json').exists():
            o=read(cid+'.es');d['translationCoverage']={'es':{'units':len(o['units']),'lessons':sum(len(u['lessons']) for u in o['units']),'bank':len(o['bank'])}}
        d['units'].append(dict(title=name,summary='Apply core course concepts through original fictional scenarios, clear reasoning and documented work products.',lessons=lessons,
          aids={'table':{'title':'Applied mastery casebook','head':['Case','Work product'],'rows':[[l['title'],l['apply']] for l in lessons]},'anchors':[['Evidence','Distinguish known facts and assumptions.'],['Transfer','Explain the result and identify a limit.']],'videos':[]}))
        d['questions'].extend(bank)
        if d.get('bankSegments'):d['bankSegments'].append(len(d['questions']))
        d['finalTest']['note']='An independent mixed knowledge review including applied mastery cases. It is not an official credential or guaranteed exam score.'
        d['reviewStatus']+=' December 18, 2026: applied mastery casebook appended using fictional cases and clearly labeled prerequisite readings. Independent qualified review remains pending.'
        d['extension']={'kind':'applied-mastery','previousLessons':len(prior),'addedLessons':len(rows),'addedBankItems':len(bank)}
        dump(cid,d)
        print(cid,len(prior)+len(rows),prev_count+len(bank),min(words(l['content'])+words(l['deeper']) for l in lessons))
if __name__=='__main__':make()
