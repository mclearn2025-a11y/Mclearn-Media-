"""Turns grade5/*.txt into grade5.json and checks it. Original McLearn Media lessons.
Line codes: @ id|title|subject|summary|before you start   # lesson title   S standards   O goal   B teach   R passage   X example   A activity
? question   + right answer   - wrong answer :: why   = explanation   1 step | step | step   T tutor hint   P picture   V math check (must be true)."""
import json,pathlib,re,sys
from fractions import Fraction as F
H=pathlib.Path(__file__).resolve().parent; OFFICIAL={'Mathematics':[('2025 Mississippi College- and Career-Readiness Standards','https://mdek12.org/academiceducation/mississipp-college-and-career-readiness-standards/'),('OpenStax K–12 math library','https://openstax.org/k12/math')],
'Science':[('Mississippi College- and Career-Readiness Standards','https://mdek12.org/academiceducation/mississipp-college-and-career-readiness-standards/'),('NASA Science','https://science.nasa.gov/'),('Ready.gov: getting ready for disasters','https://www.ready.gov/')],
'Social Studies':[('Mississippi College- and Career-Readiness Standards','https://mdek12.org/academiceducation/mississipp-college-and-career-readiness-standards/'),('National Archives: founding documents','https://www.archives.gov/founding-docs'),('Library of Congress','https://www.loc.gov/')],
'English':[('Mississippi College- and Career-Readiness Standards','https://mdek12.org/academiceducation/mississipp-college-and-career-readiness-standards/'),('Library of Congress','https://www.loc.gov/')]}
def num(s): return float(s)
def pic(s):
    k,a=s.split(' ',1); g=[x.strip() for x in a.split(' ; ')]
    if k=='flow':
        t=re.split(r' ([<>]) ',a); st=[x.strip() for x in t[::2]]; ar=t[1::2]; return dict(k='flow',s=st,a=ar),'Steps: '+' → '.join(st)+'.' if '<' not in ar else ' ← '.join([' → '.join(st[:ar.index('<')+1])]+st[ar.index('<')+1:])+'.'
    if k=='table':
        c=[]
        for x in a.split(' | '): h,_,r=x.partition(':'); c.append([h.strip(),[y.strip() for y in r.split(';')]])
        return dict(k='table',c=c),' '.join(f"{h}: {', '.join(r)}." for h,r in c)
    if k=='bars':
        t=dict(x.rsplit('=',1) for x in a.split()); u=t.pop('unit','').replace('+',' '); b=[[n.replace('+',' '),num(v)] for n,v in t.items()]
        show=lambda v: ('$'+format(v,'.2f') if u=='dollars' else format(v,'g')+(' '+u if u else ''))
        return dict(k='bars',b=[[n,v,show(v)] for n,v in b]),'Bars: '+', '.join(f'{n} {show(v)}' for n,v in b)+'.'
    if k=='frac':
        r=[]
        for x in g: f,_,l=x.partition('='); n,d=map(int,f.split('/')); r.append([n,d,l or f, f])
        return dict(k='frac',r=[[n,d,(f if l==f else f+(' = ' if re.fullmatch(r'\d+/\d+',l) else ' ')+l)] for n,d,l,f in r]),'Fraction bars: '+', '.join(f if l==f else f'{f} ({l})' for n,d,l,f in r)+'.'
    if k=='cubes':
        b=[list(map(int,x.split())) for x in g]; return dict(k='cubes',b=b),' and '.join(f"{'A' if i==0 else 'a'} box {l} long, {w} wide and {h} tall" for i,(l,w,h) in enumerate(b))+'.'
    if k=='pts':
        p=[list(map(float,x.split(','))) for x in a.split()]; return dict(k='pts',p=p),'Points on a graph: '+', '.join(f'({x:g}, {y:g})' for x,y in p)+'.'
    if k=='plot':
        N={.25:'1/4',.5:'1/2',.75:'3/4',1:'1'}; p=[[num(v),int(c)] for v,c in (x.split('*') for x in a.split())]; return dict(k='plot',p=[[v,c,N[v]] for v,c in p]),'Line plot: '+', '.join(f"{c} mark{'s' if c>1 else ''} at {N[v]}" for v,c in p)+'.'
    if k=='polys': n=a.split(); return dict(k='polys',n=n),'Shapes: '+', '.join(n)+'.'
    if k=='area': b=list(map(int,a.split())); return dict(k='area',a=b),f'A square cut into {b[1]} columns and {b[3]} rows. {b[0]} of {b[1]} columns and {b[2]} of {b[3]} rows overlap in the dark part.'
    if k=='parts': n,t,o=a.split(); return dict(k='parts',n=int(n),top=t.replace('+',' '),one=o.replace('+',' ')),f"{t.replace('+',' ')} cut into {o.replace('+',' ')}."
    if k=='line':
        t=a.split(); mid=[x[4:] for x in t if x.startswith('mid=')]; d=[x.split('=',1) for x in t[3:] if not x.startswith('mid=')]; d=[[num(v),l.replace('+',' ')] for v,l in d]
        return dict(k='line',lo=num(t[0]),hi=num(t[1]),a=t[0],b=t[1],n=int(t[2]),dots=d,**({'mid':mid[0]} if mid else {})),f'Number line from {t[0]} to {t[1]} showing '+', '.join(l for v,l in d)+'.'
    raise ValueError(s)
def compile_():
    C=[];checks=0
    for f in ['math','science','social','english']:
        q=l=c=None
        for n,line in enumerate((H/'grade5'/(f+'.txt')).read_text(encoding='utf-8').split('\n'),1):
            if not line.strip(): continue
            k,_,x=line.partition(' '); w=f'{f}.txt:{n}'
            if k=='@': i,t,s,m,p=[y.strip() for y in x.split(' | ')]; c=dict(id=i,title=t,subject=s,grades=['5'],summary=m,prerequisites=[p],units=[],sources=[dict(name=a,url=b) for a,b in OFFICIAL[s]],lessons=[]); C.append(c)
            elif k=='#': l=dict(title=x,objective='',body=[],example='',apply='',standards=[],questions=[]); c['lessons'].append(l); q=None
            elif k=='S': l['standards']=x.split(', ')
            elif k=='O': l['objective']=x
            elif k=='B': l['body'].append(x)
            elif k=='R': l['passage']=x
            elif k=='X': l['example']=x
            elif k=='A': l['apply']=x
            elif k=='?': q=dict(prompt=x,choices=[],answer=0,explanation='',whyNot=[],breakdown=[],visual='',tutor=''); l['questions'].append(q)
            elif k=='+': assert not q['choices'],w; q['choices']=[x]; q['whyNot']=['']
            elif k=='-': a,b=x.split(' :: '); q['choices'].append(a); q['whyNot'].append(b)
            elif k=='=': q['explanation']=x
            elif k=='1': q['breakdown']=x.split(' | '); assert len(q['breakdown'])==3,w
            elif k=='T': q['tutor']=x
            elif k=='P':
                p,v=pic(x)
                if q is None: l['pic'],l['picText']=p,v
                else: q['pic'],q['visual']=p,v
            elif k=='V': assert eval(x,{'__builtins__':{'all':all},'F':F}),(w,x); checks+=1
            else: raise ValueError(w+line)
    for c in C:
        for l in c['lessons']:
            assert l['standards'] and l['objective'] and len(l['body'])>=2 and l['example'] and l['apply'] and len(l['questions'])==4,(c['id'],l['title'])
            for q in l['questions']: assert len(q['choices'])==4==len(q['whyNot']) and q['explanation'] and q['visual'] and q['tutor'],q['prompt']
        c['units']=[dict(title=l['title'],goal=l['objective']+' ('+', '.join(l['standards'])+')') for l in c['lessons']]
        assert len(c['units'])>=2
    return C,checks
if __name__=='__main__':
    C,n=compile_(); t=json.dumps(C,ensure_ascii=False,indent=1)+'\n'; o=H/'grade5.json'
    if '--check' in sys.argv: assert o.read_text(encoding='utf-8')==t
    else: o.write_text(t,encoding='utf-8')
    print(len(C),'courses',sum(len(c['lessons']) for c in C),'lessons',sum(len(l['questions']) for c in C for l in c['lessons']),'questions;',n,'math checks true')
