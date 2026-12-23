import re,json,math,sys
from fractions import Fraction as Fr
from functools import reduce
SUP=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻','0123456789-'); TO=str.maketrans('0123456789-','⁰¹²³⁴⁵⁶⁷⁸⁹⁻')
N=r'[−-]?\$?[\d,]*\.?\d+'
def f(x):
    x=x.replace('−','-').replace('$','').replace(',','').replace('%','').strip(); return Fr(x)
def D2(v): v=Fr(v)*100; return f'{int(v+Fr(1,2))/100:,.2f}'
def s(v,money=False):
    v=Fr(v); neg='−' if v<0 else ''; v=abs(v)
    if money: return neg+'$'+(D2(v) if v.denominator!=1 else f'{int(v):,}')
    if v.denominator==1: return neg+f'{int(v):,}'
    d=v.denominator
    while d%2==0:d//=2
    while d%5==0:d//=5
    if d==1 : 
        t=f'{float(v):.10f}'.rstrip('0'); a,b=t.split('.'); return neg+f'{int(a):,}.{b}'
    return neg+f'{v.numerator}/{v.denominator}'
def fr(v): v=Fr(v); return ('−' if v<0 else '')+(str(abs(v.numerator)) if v.denominator==1 else f'{abs(v.numerator)}/{v.denominator}')
def par(v): return f'({s(v)})' if v<0 else s(v)
def sg(v,first=False): return ('−' if v<0 else '' if first else '+')
def norm(a): return re.sub(r'[\s,$%]','',a.replace('−','-').replace('–','-')).lower().rstrip('.')
def nums(t): return [f(x) for x in re.findall(N,t)]
def fac(n):
    o=[];p=2
    while n>1:
        while n%p==0:o.append(p);n//=p
        p+=1
    return o
R=[]
def rule(p):
    def d(fn): R.append((re.compile(p,re.I),fn)); return fn
    return d
@rule(rf'^What is ({N})(%| percent) of ({N})\?')
def _(m,q,a): p,b=f(m[1]),f(m[3]); return [f'Write {s(p)}% as a decimal: {s(p)} ÷ 100 = {s(p/100)}.',f'“Of” means multiply: {s(p/100)} × {s(b)} = {s(p*b/100)}.']
@rule(rf'^({N}) is ({N})(%| percent) of what number')
def _(m,q,a): x,p=f(m[1]),f(m[2]); return [f'Write {s(p)}% as a decimal: {s(p/100)}.',f'{s(p/100)} times the number is {s(x)}.',f'Divide to undo the multiplying: {s(x)} ÷ {s(p/100)} = {s(x/(p/100))}.']
@rule(rf'^(?:({N}) is what (?:%|percent) of ({N})|What percent of ({N}) is ({N}))\??')
def _(m,q,a):
    x,b=(f(m[1]),f(m[2])) if m[1] else (f(m[4]),f(m[3])); return [f'Put the part over the whole: {s(x)}/{s(b)}.',f'Divide: {s(x)} ÷ {s(b)} = {s(x/b)}.',f'Multiply by 100 to make a percent: {s(x/b*100)}%.']
@rule(r'slope of the (?:line|segment).*?(?:through|joining|between) \(([^,]+), ([^)]+)\) and \(([^,]+), ([^)]+)\)')
def _(m,q,a):
    x1,y1,x2,y2=map(f,m.groups()); dy,dx=y2-y1,x2-x1
    if not dx: return
    return [f'Slope is rise over run: the change in y divided by the change in x.',f'Change in y: {s(y2)} − {par(y1)} = {s(dy)}.',f'Change in x: {s(x2)} − {par(x1)} = {s(dx)}.',f'Slope = {s(dy)} ÷ {par(dx)} = {fr(dy/dx)}.']
@rule(r'^What is the (?:LCM|least common multiple)(?: \(LCM\))? of (\d+) and (\d+)')
def _(m,q,a):
    x,y=int(m[1]),int(m[2]); l=x*y//math.gcd(x,y); b,c=max(x,y),min(x,y); k=[b*i for i in range(1,l//b+1)]
    if len(k)>9: return
    return [f'Count by the bigger number, {b}: {", ".join(map(str,k))}.',f'Look for the first one that {c} also divides evenly.',f'{l} ÷ {c} = {l//c} with nothing left over, so the answer is {l}.']
@rule(r'^What is the (?:GCF|greatest common factor)(?: \(GCF\))? of (\d+) and (\d+)')
def _(m,q,a):
    x,y=int(m[1]),int(m[2]); g=math.gcd(x,y); F=lambda n:', '.join(str(i) for i in range(1,n+1) if n%i==0)
    return [f'List the factors of {x}: {F(x)}.',f'List the factors of {y}: {F(y)}.',f'The biggest number on both lists is {g}.']
@rule(rf'(?:what is|find|which value is) the (mean|median|mode|range) (?:\(average\) )?(?:of|for) (?:the (?:data set|numbers|values|data|set)[: ]*)?((?:{N}(?:, and |, | and )?)+)\s*\??$')
def _(m,q,a):
    v=nums(m[2]); o=sorted(v); J=lambda z:', '.join(map(s,z)); n=len(v)
    if n<3: return
    if m[1].lower()=='mean': t=sum(v); return [f'Add the numbers: {" + ".join(map(par,v))} = {s(t)}.',f'Count them: there are {n}.',f'Divide: {s(t)} ÷ {n} = {s(t/n)}.']
    if m[1].lower()=='range': return [f'Find the biggest and smallest: {s(o[-1])} and {s(o[0])}.',f'Subtract: {s(o[-1])} − {par(o[0])} = {s(o[-1]-o[0])}.']
    if m[1].lower()=='mode': b=max(o,key=v.count); return [f'Put them in order: {J(o)}.',f'Find the one that shows up most: {s(b)}, {v.count(b)} times.']
    if n%2: return [f'Put them in order: {J(o)}.',f'There are {n} numbers, so the middle one is number {n//2+1}.',f'Count over to number {n//2+1}. It is {s(o[n//2])}.']
    A,B=o[n//2-1],o[n//2]; return [f'Put them in order: {J(o)}.',f'There are {n} numbers, so two are in the middle: {s(A)} and {s(B)}.',f'Find the number halfway between: ({s(A)} + {s(B)}) ÷ 2 = {s((A+B)/2)}.']
@rule(r'determinant.*?\[\[([^,]+), ([^\]]+)\], \[([^,]+), ([^\]]+)\]\]|\[\[([^,]+), ([^\]]+)\], \[([^,]+), ([^\]]+)\]\] has what determinant|matrix \[\[([^,]+), ([^\]]+)\], \[([^,]+), ([^\]]+)\]\] has what det')
def _(m,q,a):
    A,B,C,D=map(f,[g for g in m.groups() if g]); return ['For [[a, b], [c, d]], the determinant is a × d − b × c.',f'a × d: {s(A)} × {par(D)} = {s(A*D)}.',f'b × c: {s(B)} × {par(C)} = {s(B*C)}.',f'Subtract: {s(A*D)} − {par(B*C)} = {s(A*D-B*C)}.']
def root(n):
    n=int(n); k=int(math.isqrt(n))
    if k*k==n: return str(k)
    b=max(i for i in range(1,k+1) if n%(i*i)==0); return f'{b if b>1 else ""}√{n//(b*b)}'
@rule(r'distance between (?:the points )?\(([^,]+), ([^)]+)\) and \(([^,]+), ([^)]+)\)')
def _(m,q,a):
    x1,y1,x2,y2=map(f,m.groups()); X,Y=abs(x2-x1),abs(y2-y1); t=X*X+Y*Y
    if not X or not Y: return [f'The points share the same {"x" if not X else "y"}, {s(x1 if not X else y1)}, so they are straight {"up and down" if not X else "across"} from each other.',f'Count from {s(y1 if not X else x1)} to {s(y2 if not X else x2)}: that is {s(X+Y)} units.']
    return [f'How far apart sideways? {s(X)}. How far apart up and down? {s(Y)}.','These are the two short sides of a right triangle. The distance is the long side.',f'Square and add: {s(X)}² + {s(Y)}² = {s(X*X)} + {s(Y*Y)} = {s(t)}.',f'Take the square root: √{s(t)}'+(f' = {root(t)}.' if root(t)!=f'√{t}' else '.')]
@rule(r'right triangle (?:has|with) legs (?:of )?(\d+)(?: \w+)? and (\d+).*(hypotenuse|longest)')
def _(m,q,a):
    x,y=int(m[1]),int(m[2]); t=x*x+y*y; return ['Use a² + b² = c². The hypotenuse is c, the longest side.',f'{x}² + {y}² = {x*x} + {y*y} = {t}.',f'Take the square root: c = √{t}'+(f' = {root(t)}.' if root(t)!=f'√{t}' else '.')]
@rule(r'right triangle has (?:a )?hypotenuse (?:of )?(\d+) and (?:one|a) leg (?:of )?(\d+)')
def _(m,q,a):
    c,b=int(m[1]),int(m[2]); t=c*c-b*b; return ['Use a² + b² = c². The hypotenuse, c, is the longest side.',f'Square both: {c}² = {c*c} and {b}² = {b*b}.',f'Subtract to get the other leg squared: {c*c} − {b*b} = {t}.',f'Take the square root: √{t} = {root(t)}.']
@rule(r'midpoint of (?:the segment (?:joining|from|with endpoints) )?\(([^,]+), ([^)]+)\) (?:and|to) \(([^,]+), ([^)]+)\)')
def _(m,q,a):
    x1,y1,x2,y2=map(f,m.groups()); return ['The midpoint is halfway, so average the x’s and average the y’s.',f'x: ({s(x1)} + {par(x2)}) ÷ 2 = {s((x1+x2)/2)}.',f'y: ({s(y1)} + {par(y2)}) ÷ 2 = {s((y1+y2)/2)}.',f'The midpoint is ({s((x1+x2)/2)}, {s((y1+y2)/2)}).']
@rule(r'What is the (\d+)(?:st|nd|rd|th) term of the (arithmetic|geometric) sequence ([−\d]+), ([−\d]+), ([−\d]+)')
def _(m,q,a):
    n=int(m[1]);x,y,z=map(f,m.groups()[2:]); 
    if m[2]=='arithmetic': d=y-x; return [f'Each term goes {"up" if d>0 else "down"} by {s(abs(d))}.',f'To get from term 1 to term {n}, you take {n-1} steps.',f'{n-1} × {par(d)} = {s((n-1)*d)}.',f'{s(x)} + {par((n-1)*d)} = {s(x+(n-1)*d)}.']
    r=y/x; return [f'Each term is multiplied by {fr(r)}.',f'To get from term 1 to term {n}, multiply {n-1} times.',f'{s(x)} × {par(r)}{str(n-1).translate(TO)} = {s(x*r**(n-1))}.']
@rule(r'^(?:If |Solve(?: for \w)?: ?|Solve )?(?:([−]?\d*)([a-z]) ([+−]) (\d+) = ([−\d]+))(?:,? (?:what is(?: the value of)?|then) (\w)( =)?\??|\.|\?)?$')
def _(m,q,a):
    A=Fr({'':1,'−':-1}.get(m[1],m[1].replace('−','-'))); v=m[2]; b=int(m[4]); c=f(m[5]); op=m[3]; r=c-b if op=='+' else c+b
    if m[6] and m[6]!=v: return
    o=[f'Undo the {"+ " if op=="+" else "− "}{b}: {"subtract" if op=="+" else "add"} {b} on both sides. {m[1]}{v} = {s(r)}.']
    if A!=1: o.append(f'Undo the multiplying: divide both sides by {s(A)}. {v} = {fr(r/A)}.')
    x=r/A; o.append(f'Check: {s(A) if A!=1 else ""}{" × " if A!=1 else ""}{par(x)} {op} {b} = {s(c)}. ✓' if x.denominator==1 else f'{v} = {fr(x)}.'); return o
@rule(r'^(?:If |Solve(?: for \w)?: ?)?(\d*)([a-z]) ([+−]) (\d+) = (\d*)([a-z]) ([+−]) (\d+)')
def _(m,q,a):
    if m[2]!=m[6]: return
    A,C=int(m[1] or 1),int(m[5] or 1); b=f(m[4])*(1 if m[3]=='+' else -1); d=f(m[8])*(1 if m[7]=='+' else -1); v=m[2]
    if A<=C: return
    k=A-C; r=d-b; K='' if k==1 else k
    o=[f'Get the {v}’s on one side: subtract {m[5]}{v} from both sides. {K}{v} {m[3]} {m[4]} = {s(d)}.',f'{"Subtract" if b>0 else "Add"} {s(abs(b))} on both sides. {K}{v} = {s(r)}.']
    if k!=1: o.append(f'Divide both sides by {k}. {v} = {fr(r/k)}.')
    return o
@rule(r'^(?:What are the solutions of|Solve|Solve for x:|What are the solutions to|Which are the solutions of)[: ]*x² ([+−]) (\d*)x ([+−]) (\d+) = 0')
def _(m,q,a):
    b=int(m[2] or 1)*(1 if m[1]=='+' else -1); c=int(m[4])*(1 if m[3]=='+' else -1); D=b*b-4*c
    if D<0 or math.isqrt(D)**2!=D: return
    p,r=sorted([(-b+math.isqrt(D))//2,(-b-math.isqrt(D))//2],key=lambda z:a.replace('−','-').find('x = '+str(z))); g=lambda z:f'(x {"−" if z>0 else "+"} {abs(z)})'
    return [f'Find two numbers that multiply to {s(c)} and add to {s(b)}: {s(-p)} and {s(-r)}.',f'Write it as two parts: {g(p)}{g(r)} = 0.',f'One part must be 0, so x = {s(p)} or x = {s(r)}.']
@rule(r'^If (\d+)/x = (\d+)/(\d+), what is x|^If ()x/(\d+) = (\d+)/(\d+), what is x|^If (\d+)/(\d+) = x/(\d+), what is x')
def _(m,q,a):
    if m[1]: n,b,c=int(m[1]),int(m[2]),int(m[3]); L=n*c;k=b
    elif m[5]: d,b,c=int(m[5]),int(m[6]),int(m[7]); L=d*b;k=c;n=d;c=b
    else: b2,k,d=int(m[8]),int(m[9]),int(m[10]); L=b2*d;n=b2;c=d
    return [f'Cross multiply: {k} × x = {n} × {c}.',f'{k}x = {s(L)}.',f'Divide both sides by {k}: x = {fr(Fr(L,k))}.']
@rule(r'√\(?(\d+)\)?(?: in simplest(?: radical)? form)?\??$')
def _(m,q,a):
    if not re.match(r'^(Simplify|What is √|Which is equivalent to|Which expression is equivalent)',q): return
    n=int(m[1]); r=root(n)
    if '√' not in r or r[0]=='√': return
    b=int(r.split('√')[0]); return [f'Find the biggest perfect square that goes into {n}: {b*b}.',f'{n} = {b*b} × {n//b//b}.',f'√{b*b} = {b}, so √{n} = {r}.']
@rule(r'^What is the value of (\d+)\^\((\d+)/(\d+)\)')
def _(m,q,a):
    b,p,r=map(int,m.groups()); k=round(b**(1/r)); 
    if k**r!=b: return
    return [f'The bottom number, {r}, means take the {"square" if r==2 else "cube" if r==3 else f"{r}th"} root. The top number, {p}, is a power.',f'Root first: {" × ".join([str(k)]*r)} = {b}, so the root is {k}.',f'Then the power: {k}{str(p).translate(TO)} = {k**p}.']
@rule(r'^What is (\d+)/(\d+) ([÷×+−]) (\d+)/(\d+)')
def _(m,q,a):
    A,B,o,C,D=int(m[1]),int(m[2]),m[3],int(m[4]),int(m[5])
    if o=='÷': v=Fr(A*D,B*C); return [f'To divide by a fraction, flip the second one and multiply: {A}/{B} × {D}/{C}.',f'Multiply the tops and the bottoms: {A} × {D} = {A*D} and {B} × {C} = {B*C}.',f'{A*D}/{B*C} = {fr(v)}.']
    if o=='×': v=Fr(A*C,B*D); return [f'Multiply the tops: {A} × {C} = {A*C}.',f'Multiply the bottoms: {B} × {D} = {B*D}.',f'{A*C}/{B*D}'+(f' = {fr(v)}.' if fr(v)!=f'{A*C}/{B*D}' else ' is the answer.')]
    L=B*D//math.gcd(B,D); x,y=A*L//B,C*L//D; t=x+y if o=='+' else x-y; v=Fr(t,L); e=f'{t}/{L}'
    return [f'Find a bottom number both can use: {L}.',f'{A}/{B} = {x}/{L} and {C}/{D} = {y}/{L}.',f'{x} {o} {y} = {s(t)}, so you get {e}'+(f' = {fr(v)}.' if fr(v)!=e else '.')]
@rule(rf'^What is (\d*\.\d+|\d+) × (\d*\.\d+|\d+)\?')
def _(m,q,a):
    P=[len(x.split('.')[1]) if '.' in x else 0 for x in m.groups()]; X,Y=[int(x.replace('.','')) for x in m.groups()]
    if not sum(P): 
        if Y>9 and Y%10: t=Y//10*10; return [f'Split {Y} into {t} and {Y%10}.',f'{X} × {t} = {s(X*t)}.',f'{X} × {Y%10} = {s(X*(Y%10))}.',f'Add: {s(X*t)} + {s(X*(Y%10))} = {s(X*Y)}.']
        return
    return [f'Multiply without the decimal points: {X} × {Y} = {s(X*Y)}.',f'Count the places after the decimal points: {P[0]} + {P[1]} = {sum(P)}.',f'Put the point {sum(P)} place{"s" if sum(P)>1 else ""} from the right: {s(f(m[1])*f(m[2]))}.']
@rule(r'^What is (?:the inverse of f\(x\) = |the inverse of )(\d+)x ([+−]) (\d+)')
def _(m,q,a): o='−' if m[2]=='+' else '+'; return [f'Write y = {m[1]}x {m[2]} {m[3]}.',f'Trade x and y: x = {m[1]}y {m[2]} {m[3]}.',f'{"Subtract" if o=="−" else "Add"} {m[3]} on both sides: x {o} {m[3]} = {m[1]}y.',f'Divide by {m[1]}: f⁻¹(x) = (x {o} {m[3]})/{m[1]}.']
@rule(r'graph of y = \(x ([−+]) (\d+)\)² ([−+]) (\d+) is the graph of y = x² shifted')
def _(m,q,a): return [f'Inside the parentheses moves it sideways, the opposite way from the sign: x {m[1]} {m[2]} means {m[2]} units {"right" if m[1]=="−" else "left"}.',f'The number at the end moves it up or down, the same way as the sign: {m[3]} {m[4]} means {m[4]} units {"up" if m[3]=="+" else "down"}.']
@rule(rf'^(?:If )?log([₀-₉]+) ?\(?x\)? = (\d+)')
def _(m,q,a): b=int(m[1].translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉','0123456789'))); n=int(m[2]); return ['A log asks: what power do I raise the small number to?',f'So the problem says {b}{str(n).translate(TO)} = x.',f'{" × ".join([str(b)]*n)} = {s(b**n)}.']
@rule(r'^What is (?:the value of )?log([₀-₉]+) ?\(?(\d+)\)?')
def _(m,q,a):
    b=int(m[1].translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉','0123456789'))); x=int(m[2]); n=round(math.log(x,b)); return [f'Ask: {b} raised to what power makes {x}?',f'{" × ".join([str(b)]*n)} = {x}. That is {n} of them.',f'So the answer is {n}.'] if b**n==x else None
@rule(rf'^If [fgh]\(x\) = ([^,]+), what is [fgh]\(([−\d]+)\)')
def _(m,q,a):
    x=int(f(m[2])); e=m[1]; T=[t for t in re.finditer(r'(^|[+−] ?| [+−] )?(\d*)(x)?(²|³)?',e.replace(' ','')) if t[0]]; vals=[];show=[]
    if re.search(r'[^\dx²³+− ]',e): return
    for t in T:
        g=-1 if (t[1] or '').strip()=='−' else 1; c=int(t[2] or 1); p={'²':2,'³':3}.get(t[4],1) if t[3] else 0
        if not t[2] and not t[3]: return
        vals.append(g*c*(x**p)); 
        if t[3]: show.append(f'{t[2]}x{t[4] or ""} is {(t[2]+" × ") if t[2] else ""}{par(x)}{t[4] or ""} = {s(c*x**p)}')
    E=''.join((' − ' if v<0 else ' + ')+s(abs(v)) if i else s(v) for i,v in enumerate(vals)); return [f'Put {s(x)} in for x everywhere.']+[z+'.' for z in show]+[f'Put it together: {E} = {s(sum(vals))}.'+(' (Taking away a negative is the same as adding.)' if any(t[3] and (t[1] or '').strip()=='−' and int(t[2] or 1)*x**({'²':2,'³':3}.get(t[4],1))<0 for t in T) else '')]
@rule(r'^How many ways can (\d+) (\w+) (?:line up|be arranged|stand)')
def _(m,q,a): n=int(m[1]); return [f'There are {n} choices for the first spot, then {n-1} for the next, and so on.',f'Multiply: {" × ".join(str(i) for i in range(n,0,-1))} = {s(math.factorial(n))}.']
@rule(r'sum of the interior angles of an? \w+(?: \((\d+) sides\))?')
def _(m,q,a):
    n=int(m[1]) if m[1] else {'pentagon':5,'hexagon':6,'heptagon':7,'octagon':8,'decagon':10,'nonagon':9,'quadrilateral':4}.get(re.search(r'an? (\w+)',m[0])[1]); return n and [f'A shape with {n} sides splits into {n} − 2 = {n-2} triangles.',f'Each triangle has 180°: {n-2} × 180° = {(n-2)*180}°.']
@rule(r'^If ([a-z]) varies directly (?:with|as) ([a-z]) and \1 = (\d+) when \2 = (\d+), what is \1 when \2 = (\d+)')
def _(m,q,a): y,x,z=int(m[3]),int(m[4]),int(m[5]);k=Fr(y,x); return [f'“Varies directly” means {m[1]} is always the same number times {m[2]}.',f'Find that number: {y} ÷ {x} = {fr(k)}.',f'Use it: {fr(k)} × {z} = {fr(k*z)}.']
@rule(rf'(?:travels|rides|drives|runs|walks|covers|goes) ({N}) (miles|kilometers|km|meters) in ({N}) hours?.*average speed')
def _(m,q,a): d,t=f(m[1]),f(m[3]); return ['Speed is distance divided by time.',f'{s(d)} ÷ {s(t)} = {s(d/t)}.',f'The average speed is {s(d/t)} {m[2]} per hour.']
@rule(r'travels (\d+) miles in (\d+) hours at a constant speed.*in (\d+) hours')
def _(m,q,a): d,t,h=map(int,m.groups()); return [f'Find the miles in one hour: {d} ÷ {t} = {s(Fr(d,t))}.',f'Multiply by {h} hours: {s(Fr(d,t))} × {h} = {s(Fr(d*h,t))} miles.']
@rule(rf'shoes is marked ({N})\. It is on sale for (\d+)% off, and then a ({N}) coupon')
def _(m,q,a): p,r,c=map(f,m.groups()); d=p*r/100; return [f'Find the sale amount: {s(r)}% of {s(p,1)} is {s(r/100)} × {s(p,1)} = {s(d,1)}.',f'Take it off: {s(p,1)} − {s(d,1)} = {s(p-d,1)}.',f'Take off the coupon: {s(p-d,1)} − {s(c,1)} = {float(p-d-c):.2f}'.replace(' = ',' = $')+'.']
@rule(rf'jacket costs ({N})\. The price is raised (\d+)% and later the new price is cut by (\d+)%')
def _(m,q,a): p,r,c=map(f,m.groups()); u=p*(100+r)/100; v=u*(100-c)/100; return [f'Raise it: {s(r)}% of {s(p,1)} is {s(p*r/100,1)}. New price: {s(u,1)}.',f'Now cut the new price by {s(c)}%. That means you pay {s(100-c)}% of it.',f'Keep {s(100-c)}%: {s(u,1)} × {s(1-c/100)} = ${D2(v)}.','Careful: the second percent is of the new price, not the first price.']
@rule(rf'^(?:A supervisor.s monthly report says that )(\d+)% of the ([\d,]+)')
def _(m,q,a): p,n=int(m[1]),int(f(m[2])); return [f'Write {p}% as a decimal: {s(Fr(p,100))}.',f'Multiply: {s(Fr(p,100))} × {s(n)} = {s(Fr(p*n,100))}.']
@rule(rf'coupon takes (\d+)% off a purchase of ({N})')
def _(m,q,a): p,n=f(m[1]),f(m[2]); return [f'Write {s(p)}% as a decimal: {s(p/100)}.',f'Multiply: {s(p/100)} × {s(n,1)} = ${float(p*n/100):,.2f}.']
@rule(rf'paid ({N}) per hour works (\d+) hours (\d+) minutes')
def _(m,q,a): r,h,mi=f(m[1]),int(m[2]),int(m[3]); t=h+Fr(mi,60); return [f'Turn the minutes into part of an hour: {mi} ÷ 60 = {s(Fr(mi,60))}.',f'Total time: {h} + {s(Fr(mi,60))} = {s(t)} hours.',f'Multiply by the pay: {s(t)} × ${float(r):.2f} = ${float(t*r):,.2f}.']
@rule(r'is (\d+) feet (\d+) inches long. How many inches')
def _(m,q,a): A,B=int(m[1]),int(m[2]); return ['There are 12 inches in 1 foot.',f'{A} × 12 = {A*12} inches.',f'Add the extra inches: {A*12} + {B} = {A*12+B}.']
@rule(r'cuts (\d+) boards, each (\d+) feet (\d+) inches long')
def _(m,q,a): n,A,B=map(int,m.groups()); t=n*(A*12+B); return [f'Turn one board into inches: {A} × 12 + {B} = {A*12+B} inches.',f'Multiply by {n} boards: {n} × {A*12+B} = {t} inches.',f'Turn it back into feet: {t} ÷ 12 = {t//12} with {t%12} left over.',f'That is {t//12} feet {t%12} inches.']
@rule(rf'earns ({N}) per hour and wants to earn ({N})')
def _(m,q,a): r,t=f(m[1]),f(m[2]); return ['Hours × pay per hour = total pay.',f'So divide the total by the pay per hour: {s(t,1)} ÷ {s(r,1)} = {s(t/r)} hours.']
@rule(r'^([\d,]+) \w+ will be divided equally among (\d+)')
def _(m,q,a): n,k=int(f(m[1])),int(m[2]); return ['“Divided equally” means divide.',f'{s(n)} ÷ {k} = {s(Fr(n,k))}.',f'Check: {s(Fr(n,k))} × {k} = {s(n)}. ✓']
@rule(rf'Courier A charges ({N}) per package. Courier B charges ({N}) per day plus ({N})')
def _(m,q,a): A,B,C=map(f,m.groups()); d=A-C; n=B/d; k=math.floor(n)+1; return [f'Each package costs {s(d,1)} less with Courier B: {s(A,1)} − {s(C,1)} = {s(d,1)}.',f'B starts {s(B,1)} behind. Divide: {s(B)} ÷ {s(d)} is about {float(n):.2f}.' if n.denominator>1 else f'{s(B)} ÷ {s(d)} = {s(n)}. At {s(n)} packages they cost the same.',f'So B is first cheaper at {k} packages.']
@rule(r'^Each value in the data set ([\d, ]+) is multiplied by (\d+)')
def _(m,q,a): v=nums(m[1]); k=int(m[2]); M=sum(v)/len(v); return [f'Find the mean now: {" + ".join(map(s,v))} = {s(sum(v))}, and {s(sum(v))} ÷ {len(v)} = {s(M)}.',f'If every number is multiplied by {k}, the mean is multiplied by {k} too.',f'{s(M)} × {k} = {s(M*k)}.']
@rule(r'equivalent to \((\d+)\^(\d+)\)\^(\d+) ÷ \1\^(\d+)')
def _(m,q,a): b,x,y,z=map(int,m.groups()); return [f'A power of a power: multiply the powers. {x} × {y} = {x*y}, so you have {b}^{x*y}.',f'To divide, subtract the powers: {x*y} − {z} = {x*y-z}.',f'The answer is {b}^{x*y-z}.']
@rule(rf'game pays ({N}) with probability ({N}) and \$0')
def _(m,q,a): A,p=f(m[1]),f(m[2]); return ['Multiply each payout by its chance, then add.',f'{s(A,1)} × {s(p)} = ${float(A*p):.2f}.',f'$0 × {s(1-p)} = $0.',f'Add: ${float(A*p):.2f} + $0 = ${float(A*p):.2f}.']
@rule(r'^What is (\d+)/(\d+) (?:written )?as an? (percent|decimal)')
def _(m,q,a): A,B=int(m[1]),int(m[2]); v=Fr(A,B); return [f'Divide the top by the bottom: {A} ÷ {B} = {s(v)}.']+([f'Multiply by 100: {s(v)} × 100 = {s(v*100)}%.'] if m[3]=='percent' else [])
@rule(r'y-intercept of (?:the line )?y = ([−\d/]*x) ([+−]) (\d+)')
def _(m,q,a): return ['The y-intercept is where the line crosses the y-axis. There, x is 0.',f'Put 0 in for x: y = 0 {m[2]} {m[3]} = {"−" if m[2]=="−" else ""}{m[3]}.']
@rule(rf'lease a machine for ({N}) per month, or buy it for ({N}) and pay ({N})')
def _(m,q,a): L,B,M=map(f,m.groups()); d=L-M;n=B/d; k=math.floor(n)+1; return [f'Buying saves {s(L,1)} − {s(M,1)} = {s(d,1)} each month.',f'How many months to pay back the {s(B,1)} price? {s(B)} ÷ {s(d)} '+(f'= {s(n)}.' if n.denominator==1 else f'is about {float(n):.2f}.'),f'So buying is cheaper starting in month {k}.']
@rule(r'number comes next in the series\? ([\d, ]+), ')
def _(m,q,a):
    v=nums(m[1]); d=[y-x for x,y in zip(v,v[1:])]
    if len(set(d))==1: return [f'Find the change from one number to the next: {s(v[1])} − {s(v[0])} = {s(d[0])}.',f'It is the same every time.',f'{s(v[-1])} {"+" if d[0]>0 else "−"} {s(abs(d[0]))} = {s(v[-1]+d[0])}.']
    if all(x and y%x==0 for x,y in zip(v,v[1:])) and len({y/x for x,y in zip(v,v[1:])})==1: r=v[1]/v[0]; return [f'Each number is {s(r)} times the one before it: {s(v[0])} × {s(r)} = {s(v[1])}.',f'{s(v[-1])} × {s(r)} = {s(v[-1]*r)}.']
    e=[y-x for x,y in zip(d,d[1:])]
    if len(set(e))==1: k=d[-1]+e[0]; return [f'Write how much it goes up each time: {", ".join(map(s,d))}.',f'Those jumps change by {s(e[0])} each time, so the next jump is {s(k)}.',f'{s(v[-1])} + {s(k)} = {s(v[-1]+k)}.']
@rule(rf'starts the (?:month|week|quarter|year) at ({N})\. Entries in order: (.*?)\. What is the ending')
def _(m,q,a):
    b=f(m[1]); o=[f'Start with ${float(b):,.2f}. Deposits add. Withdrawals take away.']
    for t in m[2].split('; '):
        w,x=t.rsplit(' ',1); x=f(x); n=b+x if w.startswith('dep') else b-x; o.append(f'{w.capitalize()}: ${float(b):,.2f} {"+" if n>b else "−"} ${float(x):,.2f} = ${float(n):,.2f}.'); b=n
    return o
@rule(rf'total of ({N}), which includes ({N})% sales tax')
def _(m,q,a): t,r=map(f,m.groups()); k=1+r/100; return [f'The total is the price plus {s(r)}% of it. That is {s(100+r)}% of the price, or {s(k)} times the price.',f'Divide to undo it: ${float(t):,.2f} ÷ {s(k)} = ${float(t/k):,.2f}.',f'Do not just take {s(r)}% off the total. The tax was on the price, not on the total.']
def m2(v): return '$'+D2(v)
@rule(rf'^After a (\d+)% (raise|discount), .*?(?:earns|costs) ({N})')
def _(m,q,a):
    p,t=int(m[1]),f(m[3]); k=100+p if m[2]=='raise' else 100-p; w='wage' if m[2]=='raise' else 'price'
    return [f'The new {w} is {k}% of the old one.',f'So {s(Fr(k,100))} × the old {w} = {m2(t)}.',f'Divide to undo it: {m2(t)} ÷ {s(Fr(k,100))} = {m2(t*100/k)}.']
@rule(rf'normally costs ({N})\. It is on sale for (\d+)% off')
def _(m,q,a): p,r=f(m[1]),f(m[2]); d=p*r/100; return [f'Find the amount off: {s(r/100)} × {m2(p)} = {m2(d)}.',f'Take it off the price: {m2(p)} − {m2(d)} = {m2(p-d)}.']
@rule(rf'^An order includes one .*? for ({N}), one .*? for ({N}) and one .*? for ({N})\. What is the total')
def _(m,q,a): x,y,z=map(f,m.groups()); return ['“Total cost” means add them all. Line up the points.',f'{m2(x)} + {m2(y)} = {m2(x+y)}.',f'{m2(x+y)} + {m2(z)} = {m2(x+y+z)}.']
@rule(rf'(?:for|earns) ({N}) per hour(?:\. How much does \w+ earn for| and works) (\d+) hours')
def _(m,q,a): r,h=f(m[1]),f(m[2]); return ['Pay = hours × pay for one hour.',f'{s(h)} × {m2(r)} = {m2(r*h)}.']
@rule(r'must pack (\d+) (\w+) in cartons that hold (\d+)')
def _(m,q,a): n,k=int(m[1]),int(m[3]); d,r=divmod(n,k); return [f'Divide: {n} ÷ {k} = {d} with {r} left over.']+([f'The {r} left over still need a carton, so add 1.',f'{d} + 1 = {d+1} cartons.'] if r else [f'Nothing is left over, so the answer is {d} cartons.'])
@rule(rf'charges an? ({N}) service (?:call )?fee plus ({N}) per hour\. What (?:is the bill for|does) an? ([\d.]+)-hour')
def _(m,q,a): F_,r,h=map(f,m.groups()); return [f'Pay for the hours: {s(h)} × {m2(r)} = {m2(h*r)}.',f'Add the fee one time: {m2(h*r)} + {m2(F_)} = {m2(h*r+F_)}.']
@rule(r'^A mix uses (\d+) parts? (\w+) to (\d+) parts? (\w+)\. How many (\w+) of (\w+) go with (\d+) \w+ of (\w+)')
def _(m,q,a):
    A,x,B,y,u,w,n,g=m.groups(); A,B,n=int(A),int(B),int(n)
    if g!=x: A,B=B,A
    k=Fr(n,A); return [f'Find how many times bigger the batch is: {n} ÷ {A} = {s(k)}.',f'The {w} is {B} part{"s" if B>1 else ""}. Multiply by the same number: {B} × {s(k)} = {s(B*k)} {u}.']
@rule(r'found (\d+) defective parts, which was ([\d.]+)% of|says (\d+) rejected parts were ([\d.]+)% of')
def _(m,q,a): n,p=f(m[1] or m[3]),f(m[2] or m[4]); return [f'Write {s(p)}% as a decimal: {s(p/100)}.',f'{s(p/100)} × all the parts = {s(n)}.',f'Divide to undo it: {s(n)} ÷ {s(p/100)} = {s(n*100/p)} parts.']
@rule(r'(?:produces|prints) (\d+) (\w+) per minute\. How many \w+ does it (?:produce|print) in (\d+) minutes')
def _(m,q,a): x,y=int(m[1]),int(m[3]); return [f'It makes {x} every minute.',f'Multiply by the minutes: {x} × {y} = {s(x*y)} {m[2]}.']
@rule(r'part is (\d+) cm long.*nearest hundredth')
def _(m,q,a): x=int(m[1]); return ['There are 2.54 cm in 1 inch. Going to a bigger unit, so divide.',f'{x} ÷ 2.54 is about {D2(Fr(x*100,254))}.',f'The answer is {D2(Fr(x*100,254))} inches.']
@rule(r'vehicle travels at (\d+) miles per hour')
def _(m,q,a): x=int(m[1]); v=Fr(x*5280,3600); return [f'Turn miles into feet: {x} × 5,280 = {s(x*5280)} feet in 1 hour.','1 hour is 60 × 60 = 3,600 seconds.',f'Divide: {s(x*5280)} ÷ 3,600 is about {float(v):.1f} ft/s.']
@rule(rf'pays an? .*?fee of ({N}) with a ({N}) bill')
def _(m,q,a): x,y=f(m[1]),f(m[2]); return ['Change is what they gave, take away what it cost.',f'{m2(y)} − {m2(x)} = {m2(y-x)}.',f'Check: {m2(x)} + {m2(y-x)} = {m2(y)}. ✓']
@rule(rf'^After a (\d+)% government discount, .*? costs ({N})')
def _(m,q,a): p,t=int(m[1]),f(m[2]); k=100-p; return [f'After {p}% off, you pay {k}% of the list price.',f'So {s(Fr(k,100))} × list price = {m2(t)}.',f'Divide to undo it: {m2(t)} ÷ {s(Fr(k,100))} = {m2(t*100/k)}.']
@rule(r'They reported ([\d, ]+?) [a-z]')
def _(m,q,a):
    if 'mean' not in q: return
    v=nums(m[1]); 
    if ', ' in m[1]: v=[f(x) for x in m[1].split(', ')]
    return [f'Add them: {" + ".join(map(s,v))} = {s(sum(v))}.',f'There are {len(v)} offices, so divide by {len(v)}.',f'{s(sum(v))} ÷ {len(v)} = {s(sum(v)/len(v))}.']
@rule(r'lists ([\d.]+) (\w+)\. The inventory system needs the amount in (\w+) \(1 (\w+) = ([\d,]+) (\w+)\)')
def _(m,q,a):
    x,k=f(m[1]),f(m[5]); 
    if m[3]!=m[6]: return
    return [f'Each {m[4]} is {s(k)} {m[6]}.',f'You are going to a smaller unit, so multiply: {s(x)} × {s(k)} = {s(x*k)} {m[6]}.']
@rule(r'clocked in at (\d\d)(\d\d) and out at (\d\d)(\d\d), with (?:a (\d+)-minute|no) unpaid')
def _(m,q,a):
    A,B,C,D=map(int,m.groups()[:4]); br=int(m[5] or 0); o=[]; t=(C*60+D)-(A*60+B)
    if B: o.append(f'From {m[1]}{m[2]} to {A+1:02d}00 is {60-B} minutes.'); st=A+1
    else: st=A
    o.append(f'From {st:02d}00 to {C:02d}00 is {C-st} hours.'+(f' Then {D} more minutes to {m[3]}{m[4]}.' if D else ''))
    x=(60-B if B else 0)+D; o.append(f'Add them: {C-st} hours and {x} minutes'+(f' is {t//60} hours {t%60} minutes.' if x>=60 else '.'))
    if br: o.append(f'Take away the {br}-minute break: that leaves {(t-br)//60} h {(t-br)%60} min.')
    else: o.append(f'There is no unpaid break, so the answer is {t//60} h {t%60} min.')
    return o
def fx(a): 
    a=a.strip(); 
    if ' ' in a: w,r=a.split(' '); return int(w)+Fr(r)
    return Fr(a)
def mx(v): v=Fr(v); w,r=divmod(v.numerator,v.denominator); return f'{w}' if not r else (f'{w} ' if w else '')+f'{r}/{v.denominator}'
@rule(r'^An? (\d+)-acre farm is divided between corn and soybeans in the ratio (\d+):(\d+)')
def _(m,q,a): n,x,y=map(int,m.groups()); p=Fr(n,x+y); return [f'Add the parts: {x} + {y} = {x+y} parts.',f'Each part is {n} ÷ {x+y} = {s(p)} acres.',f'Soybeans get {y} parts: {y} × {s(p)} = {s(y*p)} acres.']
@rule(r'recipe uses ([\d ]*\d+/\d+) cups of flour to make (\d+) servings\. .* needed for (\d+) servings')
def _(m,q,a): c=fx(m[1]);x,y=int(m[2]),int(m[3]); o=[f'Turn the flour into one fraction: {m[1]} = {c.numerator}/{c.denominator}.'] if ' ' in m[1].strip() else []; k=Fr(y,x); return o+[f'See how many times bigger the batch is: {y} ÷ {x} = {mx(k)}, or {fr(k)}.',f'Multiply: {fr(c)} × {fr(k)} = {fr(c*k)}.',f'That is {mx(c*k)} cups.']
@rule(r'wall is (\d+) feet long and (\d+) feet high and has an? (\d+)-square-foot window\. One gallon of paint covers (\d+)')
def _(m,q,a): L,H,w,c=map(int,m.groups()); t=L*H-w; n=-(-t//c); return [f'Find the wall: {L} × {H} = {L*H} square feet.',f'Take out the window: {L*H} − {w} = {t}.',f'Divide by what one gallon covers: {t} ÷ {c} = {s(Fr(t,c)) if Fr(t,c).denominator in (1,2,4,5,10,20,25,50,100) else "about "+f"{t/c:.2f}"}.'.replace('= about','is about')]+([f'You can only buy whole gallons, so round up to {n}.'] if t%c else [])
@rule(rf'^A meal costs ({N}) before tax\. Sales tax is (\d+)%, and the diner leaves an? (\d+)% tip')
def _(m,q,a): p,t,g=map(f,m.groups()); x,y=p*t/100,p*g/100; return [f'Tax: {s(t/100)} × {m2(p)} = {m2(x)}.',f'Tip, also on the price before tax: {s(g/100)} × {m2(p)} = {m2(y)}.',f'Add them all: {m2(p)} + {m2(x)} + {m2(y)} = {m2(p+x+y)}.']
@rule(r'bag holds (\d+) red, (\d+) blue and (\d+) green tiles\. Two')
def _(m,q,a): r,b,g=map(int,m.groups()); n=r+b+g; v=Fr(r*(r-1),n*(n-1)); return [f'Count all the tiles: {r} + {b} + {g} = {n}.',f'First tile: {r} red out of {n}, so {r}/{n}.',f'Now {r-1} red are left out of {n-1}, so {r-1}/{n-1}.',f'Multiply: {r}/{n} × {r-1}/{n-1} = {r*(r-1)}/{n*(n-1)}.',f'{r*(r-1)}/{n*(n-1)} = {fr(v)}.']
@rule(r'Vectors u = ⟨([^,]+), ([^⟩]+)⟩ and v = ⟨([^,]+), ([^⟩]+)⟩\. What is (\d+)u \+ v')
def _(m,q,a): A,B,C,D,k=map(f,m.groups()); return [f'Multiply u by {s(k)}: {s(k)} × {par(A)} = {s(k*A)} and {s(k)} × {par(B)} = {s(k*B)}.',f'Add the first numbers: {s(k*A)} + {par(C)} = {s(k*A+C)}.',f'Add the second numbers: {s(k*B)} + {par(D)} = {s(k*B+D)}.',f'The answer is ⟨{s(k*A+C)}, {s(k*B+D)}⟩.']
@rule(rf'room (?:is |of )?(\d+) (?:feet|ft|foot) by (\d+) (?:feet|ft)\. (?:Carpet|Tile) costs ({N}) per square yard|costs ({N}) per square yard\. A room is (\d+) ft by (\d+) ft|^A floor is (\d+) feet by (\d+) feet\. Tile costs ({N}) per square yard')
def _(m,q,a):
    g=[x for x in m.groups() if x]; c=f(m[4]) if m[4] else f(g[2]); x,y=(int(g[1]),int(g[2])) if m[4] else (int(g[0]),int(g[1])); t=Fr(x*y,9); return [f'Find the floor: {x} × {y} = {x*y} square feet.',f'A square yard is 3 × 3 = 9 square feet: {x*y} ÷ 9 = {s(t)} square yards.',f'Multiply by the price: {s(t)} × {m2(c)} = {m2(t*c)}.']
@rule(r'^What is \((\d+) \+ (\d+)i\)\((\d+) − (\d+)i\)')
def _(m,q,a): A,B,C,D=map(int,m.groups()); r=A*C+B*D; i=B*C-A*D; return [f'Multiply each part by each part: {A*C} − {A*D}i + {B*C}i − {B*D}i².',f'i² is −1, so −{B*D}i² = {B*D}.',f'Numbers: {A*C} + {B*D} = {r}.',f'The i parts: −{A*D}i + {B*C}i = {s(i)}i.',f'The answer is {r} {"−" if i<0 else "+"} {abs(i) if abs(i)!=1 else ""}i.']
@rule(r'^If f\(x\) = (\d+)x ([+−]) (\d+) and g\(x\) = (\d+)x, what is f\(g\((\d+)\)\)')
def _(m,q,a): A,b,c,x=int(m[1]),int(m[3]),int(m[4]),int(m[5]); g=c*x; r=A*g+(b if m[2]=='+' else -b); return [f'Work from the inside out. g({x}) = {c} × {x} = {g}.',f'Now put {g} into f: {A} × {g} = {A*g}.',f'{A*g} {m[2]} {b} = {s(r)}.']
@rule(r'value of \|(\d+) − (\d+)\| − \|(\d+) − (\d+)\| \+ \|([^|]+)\|')
def _(m,q,a): A,B,C,D,E=[int(f(x)) for x in m.groups()]; return ['The bars mean distance from zero, so what comes out is never negative.',f'{A} − {B} = {s(A-B)}, so the first part is {abs(A-B)}.',f'{C} − {D} = {s(C-D)}, so the second part is {abs(C-D)}.',f'The last part is {abs(E)}.',f'{abs(A-B)} − {abs(C-D)} + {abs(E)} = {s(abs(A-B)-abs(C-D)+abs(E))}.']
def need(v,n,avg,w): t=sum(v); return [f'Total needed for {n}: {n} × {s(avg)} = {s(n*avg)}.',f'Total so far: {" + ".join(map(s,v))} = {s(t)}.',f'{s(n*avg)} − {s(t)} = {s(n*avg-t)}.']
@rule(r'first four test scores are ([\d, ]+)\. What score on the fifth test gives an average of exactly (\d+)')
def _(m,q,a): return need([f(x) for x in m[1].split(', ')],5,f(m[2]),'')
@rule(r'needs an average of (\d+) on four .*?first three scores are ([\d, ]+) and (\d+)')
def _(m,q,a): return need([f(x) for x in m[2].split(', ')]+[f(m[3])],4,f(m[1]),'')
@rule(r'must average (\d+) .*? over 5 weeks\. The first 4 weeks were ([\d, ]+)\.')
def _(m,q,a): return need([f(x) for x in m[2].split(', ')],5,f(m[1]),'')
@rule(rf'pays (\d+)% simple interest per year\. If ({N}) is deposited .* after (\d+) years')
def _(m,q,a): r,p,n=map(f,m.groups()); y=p*r/100; return [f'Interest for 1 year: {s(r/100)} × {m2(p)} = {m2(y)}.',f'For {s(n)} years: {s(n)} × {m2(y)} = {m2(y*n)}.',f'Add it to the deposit: {m2(p)} + {m2(y*n)} = {m2(p+y*n)}.']
@rule(r'^What is \((\d+) x 10\^(\d+)\) x \((\d+) x 10\^(\d+)\)')
def _(m,q,a): A,x,B,y=map(int,m.groups()); 
@rule(r'bed (\d+) ft by (\d+) ft needs mulch (\d+) inches deep\. Bagged mulch is (\d+) cubic feet per bag at (\$[\d.]+) a bag\. Bulk mulch is (\$[\d.]+) per cubic yard plus an? (\$[\d.]+)')
def _(m,q,a):
    x,y,d,b=map(int,m.groups()[:4]); p,c,e=map(f,m.groups()[4:]); V=Fr(x*y*d,12); n=math.ceil(V/b); B=n*p; U=V/27*c+e; yd=V/27
    ys=s(yd) if yd.denominator==1 else 'about '+f'{float(yd):.2f}'
    return [f'Turn the depth into feet: {d} ÷ 12 = {fr(Fr(d,12))} foot.',f'Volume: {x} × {y} × {fr(Fr(d,12))} = {s(V)} cubic feet.',f'Bags: {s(V)} ÷ {b} = {s(V/b)}. {n} × {m2(p)} = {m2(B)}.',f'Bulk: {s(V)} ÷ 27 is {ys} cubic yards. That costs {m2(U-e)}, plus {m2(e)} delivery is {m2(U)}.',f'{m2(max(B,U))} − {m2(min(B,U))} = {m2(abs(B-U))}. {"Bags" if B<U else "Bulk"} cost{"" if B<U else "s"} less.']
@rule(rf'^Supplier A sells (\d+) .*? for ({N})\. Supplier B sells (\d+) .*? for ({N})')
def _(m,q,a): n,p,k,r=map(f,m.groups()); x,y=p/n,r/k; return ['Divide the price by how many you get.',f'A: {m2(p)} ÷ {s(n)} = {m2(x)} each.',f'B: {m2(r)} ÷ {s(k)} = {m2(y)} each.',f'The lower price is Supplier {"A" if x<y else "B"}, at {m2(min(x,y))}.']
@rule(r'recorded these numbers of .*? on (\d+) days: ([\d, ]+)\.')
def _(m,q,a): v=[f(x) for x in m[2].split(', ')]; return [f'Add them: {" + ".join(map(s,v))} = {s(sum(v))}.',f'Divide by {len(v)} days: {s(sum(v))} ÷ {len(v)} = {s(sum(v)/len(v))}.']
@rule(rf'area (\d+) ft by (\d+) ft will be covered with .*? costs ({N}) per square foot')
def _(m,q,a): x,y,c=map(f,m.groups()); return [f'Find the area: {s(x)} × {s(y)} = {s(x*y)} square feet.',f'Multiply by the price: {s(x*y)} × {m2(c)} = {m2(x*y*c)}.']
@rule(rf'four walls of a room (\d+) ft by (\d+) ft with (\d+)-ft ceilings need (\d+) coats? of paint\. One gallon covers (\d+) sq ft, and paint costs ({N})')
def _(m,q,a): x,y,h,k,c=map(int,m.groups()[:5]); p=f(m[6]); A=2*(x+y)*h; t=A*k; n=-(-t//c); return [f'Go around the room: {x} + {y} = {x+y}, and 2 × {x+y} = {2*(x+y)} feet.',f'Multiply by the height: {2*(x+y)} × {h} = {A} square feet.',f'{k} coats: {k} × {A} = {t} square feet.',f'{t} ÷ {c} is {"about " if t%c else ""}{t/c:.1f}. Buy whole gallons: {n}.',f'{n} × {m2(p)} = {m2(n*p)}.']
@rule(rf'orders (\d+) .*? at ({N}) each and (\d+) .*? at ({N}) each|do (\d+) of .*? and (\d+) of .*? cost in all')
def _(m,q,a):
    if not m[1]: return
    n,p,k,r=map(f,m.groups()[:4]); return [f'First item: {s(n)} × {m2(p)} = {m2(n*p)}.',f'Second item: {s(k)} × {m2(r)} = {m2(k*r)}.',f'Add them: {m2(n*p)} + {m2(k*r)} = {m2(n*p+k*r)}.']
@rule(rf'buys items priced ((?:{N},? (?:and )?)+),? ?and pays with a ({N}) bill')
def _(m,q,a): v=nums(m[1]); b=f(m[2]); return [f'Add the items: {" + ".join(map(m2,v))} = {m2(sum(v))}.',f'Take it away from what was paid: {m2(b)} − {m2(sum(v))} = {m2(b-sum(v))}.']
@rule(r'transfer ([\d.]+) liters of solution into bottles that hold (\d+) fluid')
def _(m,q,a): L,b=f(m[1]),int(m[2]); t=338*L/10; n=math.ceil(t/b); return [f'Turn liters into ounces: {s(L)} × 33.8 = {s(t)}.',f'Divide by one bottle: {s(t)} ÷ {b} is about {float(t/b):.2f}.',f'The part left over still needs a bottle, so round up to {n}.']
@rule(r'reads (\d+)°F\. What')
def _(m,q,a): F_=int(m[1]); d=F_-32; return [f'Take away 32: {F_} − 32 = {d}.',f'Multiply by 5: {d} × 5 = {d*5}.',f'Divide by 9: {d*5} ÷ 9 = {s(Fr(d*5,9))}. The answer is {s(Fr(d*5,9))}°C.']
@rule(rf'item priced ({N}) is discounted (\d+)%\. Then (\d+)% sales tax')
def _(m,q,a): p,d,t=map(f,m.groups()); x=p*(100-d)/100; return [f'After {s(d)}% off, you pay {s(100-d)}%: {s(1-d/100)} × {m2(p)} = {m2(x)}.',f'Tax on the new price: {s(t/100)} × {m2(x)} = {m2(x*t/100)}.',f'Add it: {m2(x)} + {m2(x*t/100)} = {m2(x*(100+t)/100)}.']
@rule(rf'fence will go around a yard (\d+) ft long and (\d+) ft wide, leaving an? (\d+)-ft opening for a gate\. Fencing costs ({N})')
def _(m,q,a): x,y,g,c=map(f,m.groups()); P=2*(x+y); return [f'Go around the yard: {s(x)} + {s(y)} = {s(x+y)}, and 2 × {s(x+y)} = {s(P)} feet.',f'Take out the gate: {s(P)} − {s(g)} = {s(P-g)} feet.',f'Multiply by the price: {s(P-g)} × {m2(c)} = {m2((P-g)*c)}.']
@rule(r'used (\d+)/(\d+) of the (\d+)')
def _(m,q,a): A,B,n=map(int,m.groups()); return [f'Find 1/{B} of {n}: {n} ÷ {B} = {s(Fr(n,B))}.']+([f'Take {A} of those: {A} × {s(Fr(n,B))} = {s(Fr(n*A,B))}.'] if A>1 else [f'They used just one of those {B} parts, so the answer is {s(Fr(n,B))}.'])
@rule(rf'({N}) tool is (?:marked|discounted) (\d+)%(?: off)?, .*?(?:extra|another) (\d+)%')
def _(m,q,a): p,x,y=map(f,m.groups()); A=p*(100-x)/100; return [f'After {s(x)}% off, you pay {s(100-x)}%: {s(1-x/100)} × {m2(p)} = {m2(A)}.',f'The extra {s(y)}% comes off the new price: {s(1-y/100)} × {m2(A)} = ${D2(A*(100-y)/100)}.',f'Do not add {s(x)}% and {s(y)}%. The second one is off a smaller price.']
@rule(r'tank is (\d+) ft across and (\d+) ft tall')
def _(m,q,a): d,h=int(m[1]),int(m[2]); r=Fr(d,2); V=Fr(314,100)*r*r*h; return [f'The radius is half the distance across: {d} ÷ 2 = {s(r)}.',f'Volume: 3.14 × {s(r)} × {s(r)} × {h} = {s(V)} cubic feet.',f'Turn it into gallons: {s(V)} × 7.48 is about {s(int(V*Fr(748,100)+Fr(1,2)))}.']
@rule(rf'slab (\d+) ft by (\d+) ft will be poured (\d+) inches thick\. Concrete costs ({N})')
def _(m,q,a): x,y,t=map(int,m.groups()[:3]); c=f(m[4]); V=Fr(x*y*t,12); return [f'Turn the thickness into feet: {t} ÷ 12 = {fr(Fr(t,12))}.',f'Volume: {x} × {y} × {fr(Fr(t,12))} = {s(V)} cubic feet.',f'Turn it into cubic yards: {s(V)} ÷ 27 '+(f'= {s(V/27)}.' if (V/27).denominator==1 else f'is about {float(V/27):.2f}.'),f'Multiply by the price: about ${s(int(V/27*c+Fr(1,2)))}.']
@rule(rf'^Supplier A: ({N}) per unit,? (?:with )?free shipping\. Supplier B: ({N}) per unit plus ({N}) shipping, with (\d+)% off .*?over (\d+) units\. For (\d+) units')
def _(m,q,a):
    p,r,h,d,lim,n=map(f,m.groups()); A=n*p; B=n*r; o=[f'A: {s(n)} × {m2(p)} = {m2(A)}.',f'B before the discount: {s(n)} × {m2(r)} = {m2(B)}.']
    if n>lim: B=B*(100-d)/100; o.append(f'{s(n)} is over {s(lim)}, so take {s(d)}% off: {s(1-d/100)} × {m2(n*r)} = {m2(B)}.')
    else: o.append(f'{s(n)} is not over {s(lim)}, so there is no discount.')
    B+=h; o.append(f'Add the shipping: {m2(B-h)} + {m2(h)} = {m2(B)}.'); o.append(f'{m2(max(A,B))} − {m2(min(A,B))} = {m2(abs(A-B))}. Supplier {"A" if A<B else "B"} costs less.'); return o
@rule(r'finish a job in (\d+) hours and the second in (\d+) hours')
def _(m,q,a): x,y=int(m[1]),int(m[2]); t=Fr(x*y,x+y); L=x*y//math.gcd(x,y); return [f'In 1 hour, the first does 1/{x} of the job and the second does 1/{y}.',f'Together in 1 hour: {L//x}/{L} + {L//y}/{L} = {L//x+L//y}/{L} of the job.',f'Divide the whole job by that: {L} ÷ {L//x+L//y} = {s(t)} hours.']
@rule(rf'needs (\d+) boxes of tile\. Single boxes cost ({N}) each, or a pallet of (\d+) boxes costs ({N})')
def _(m,q,a): n,p,k,P=map(f,m.groups()); n,k=int(n),int(k); r=n%k; c=n//k; o=[f'All single boxes: {n} × {m2(p)} = {m2(n*p)}.']; o+= [f'{c} pallet{"s" if c>1 else ""} plus {r} single{"s" if r>1 else ""}: {m2(c*P)} + {m2(r*p)} = {m2(c*P+r*p)}.'] if r else [f'{c} pallet{"s" if c>1 else ""}: {m2(c*P)}.']; o+=[f'{c+1} pallets: {c+1} × {m2(P)} = {m2((c+1)*P)}.'] if r else []; return o+[f'The lowest is {m2(min(n*p,c*P+r*p,(c+1)*P))}.']
@rule(r'(?:rose|fell|went) from ([\d,]+)(?: last year)? to ([\d,]+)(?: this year)?\..*percent')
def _(m,q,a): x,y=f(m[1]),f(m[2]); d=abs(y-x); v=d/x; e=v.denominator in(1,2,4,5,8,10,20,25,40,50,100); return [f'Find the change: {s(max(x,y))} − {s(min(x,y))} = {s(d)}.',f'Divide by the old number: {s(d)} ÷ {s(x)} '+(f'= {s(v)}.' if e else f'is about {float(v):.3f}.'),f'That is {"" if e else "about "}{s(v*100) if e else round(float(v)*100)}%. The number went {"up, so it is an increase" if y>x else "down, so it is a decrease"}.']
@rule(rf'calculated (\d+)% of ({N}) and got ({N})')
def _(m,q,a): p,n,w=map(f,m.groups()); return [f'Write {s(p)}% as a decimal: {s(p/100)}.',f'Multiply: {s(p/100)} × {m2(n)} = {m2(p*n/100)}.',f'The coworker put the point in the wrong place.']
@rule(r'^Of ([\d,]+) .*?, (\d+)% (?:\w+ )+?.*?\. Of those .*?, (\d+)% were')
def _(m,q,a): n,x,y=map(f,m.groups()); A=n*x/100; return [f'First group: {s(x/100)} × {s(n)} = {s(A)}.',f'Now take {s(y)}% of that group, not of everyone: {s(y/100)} × {s(A)} = {s(A*y/100)}.']
@rule(rf'earns ({N}) an hour, with time-and-a-half for hours over 40 in a week\. Last week the worker logged (\d+)')
def _(m,q,a): r,h=f(m[1]),int(m[2]); o=r*Fr(3,2); x=h-40; return [f'First 40 hours: 40 × {m2(r)} = {m2(40*r)}.',f'Overtime pay for 1 hour: 1.5 × {m2(r)} = {m2(o)}.',f'Overtime hours: {h} − 40 = {x}. {x} × {m2(o)} = {m2(x*o)}.',f'Add them: {m2(40*r)} + {m2(x*o)} = {m2(40*r+x*o)}.']
@rule(r'^In one day, (\d+) workers (\w+) (\d+) (.*?)\. Every worker .*? can (\d+) workers')
def _(m,q,a): x,n,y=int(m[1]),int(m[3]),int(m[5]); return [f'Find what 1 worker does: {n} ÷ {x} = {s(Fr(n,x))}.',f'Multiply by {y} workers: {s(Fr(n,x))} × {y} = {s(Fr(n*y,x))}.']
@rule(r'carpet for a room (\d+) feet by (\d+) feet\. Carpet is sold by the square yard')
def _(m,q,a): x,y=int(m[1]),int(m[2]); return [f'Find the floor: {x} × {y} = {x*y} square feet.',f'Each square yard is 9 square feet: {x*y} ÷ 9 = {s(Fr(x*y,9))}.']
@rule(rf'^Using the .*? do (\d+) of .*? and (\d+) of .*? cost in all')
def _(m,q,a): return None
@rule(r'splits (\d+) .*? between two .*? in the ratio (\d+):(\d+)\. .* the (larger|smaller)')
def _(m,q,a): n,x,y=map(int,m.groups()[:3]); p=Fr(n,x+y); z=max(x,y) if m[4]=='larger' else min(x,y); return [f'Add the parts: {x} + {y} = {x+y} parts.',f'Each part is {n} ÷ {x+y} = {s(p)}.',f'The {m[4]} share is {z} part{"s" if z>1 else ""}: {z} × {s(p)} = {s(z*p)}.']
def solve(q,a):
    for p,fn in R:
        m=p.search(q)
        if m:
            try: o=fn(m,q,a)
            except Exception as e: o=None
            if o:
                na=norm(a); t=norm(' '.join(o)); k=re.sub(r'(units|degrees|hours|miles|mph|feet|inches|cm²?|packages|months|parts|cartons|in|ft\/s|pages)$','',na)
                keys=[na,k]+[norm(x) for x in re.findall(N+r'(?:/\d+)?',a)][:1]
                if re.search(r'shifted|happens to the mean|− 2i\), where|percent change',q) or k and (k in t or (len(re.findall(N,a))==1 and keys[-1] and re.search(r'(?<![\d.])'+re.escape(keys[-1])+r'(?![\d.]*\d)',norm(o[-2] if len(o)>1 else '')+' '+norm(o[-1])))): return o
                BAD.append((q,a,o))
    return None
BAD=[]
if __name__=='__main__':
    L=json.load(open('/tmp/hand.json')); n=0; out={}
    for i,r in enumerate(L):
        o=solve(r['q'],r['a'])
        if o: n+=1; out[i]=o
    json.dump(out,open('/tmp/solved.json','w'),ensure_ascii=False)
    print(n,'solved; mismatched',len(BAD))
    for b in BAD[:30]: print('BAD',b[0][:150],'=>',b[1],b[2])
    import random; random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
    for i in random.sample(sorted(out),30): print(L[i]['q'][:130],'=>',L[i]['a'],'\n    ',' / '.join(out[i]))
