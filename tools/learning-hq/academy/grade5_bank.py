"""Builds grade5-bank.json: practice, unit tests, quarter tests, final, retakes and written questions for all 52 Grade 5 lessons.
Science, social studies and English come from grade5/bank/*.txt. Math is worked out here with exact fractions, so every answer is computed, and each wrong choice is a known mistake.
bank codes: # lesson   K key idea | step | step | step   p practice   u unit test   q quarter test   f final   r passage (questions marked * use it)."""
import json,random,re,sys,pathlib
from fractions import Fraction as F
H=pathlib.Path(__file__).resolve().parent; B=H/'grade5'/'bank'
def fr(x):
    x=F(x); w,n=divmod(x.numerator,x.denominator); return str(w) if not n else (f'{w} ' if w else '')+f'{n}/{x.denominator}'
def im(x): x=F(x); return str(x.numerator) if x.denominator==1 else f'{x.numerator}/{x.denominator}'
def d(x,p=None):
    x=F(x); s=f'{float(x):.6f}'.rstrip('0').rstrip('.') if p is None else f'{float(x):.{p}f}'; assert p is not None or F(s)==x,x; return s
def dec(R,a,b): return F(R.randint(a,b),1000)
PL=['tenths','hundredths','thousandths']; NAMES=['Ava','Ben','Cora','Dev','Eli','Fay','Gus','Hana','Ivan','Jada','Kai','Lena','Milo','Nia','Omar','Pia']
def place(R):
    g=R.sample(range(1,10),4); i=R.randint(0,2); n=f'{g[0]}.{g[1]}{g[2]}{g[3]}'; v=F(g[i+1],10**(i+1)); o=[j for j in range(3) if j!=i]
    return f'In {n}, what is the {g[i+1]} worth?',d(v),[(d(F(g[i+1],10**(j+1))),f'That would be {g[i+1]} {PL[j]}. This digit is in the {PL[i]} place.') for j in o]+[(str(g[i+1]),'The digit is after the decimal point, so it is worth less than 1.')],f'The {g[i+1]} is in the {PL[i]} place, so it is worth {d(v)}.'
def ten(R):
    k=R.randint(2,9); i=R.randint(1,2); a,b=F(k,10**i),F(k,10**(i+1)); up=R.random()<.5
    return (f'{d(a)} is how many times as much as {d(b)}?' if up else f'What is 1/10 of {d(a)}?'),('10' if up else d(b)),([('1/10',f'That is backward. {d(a)} is the bigger one.'),('100','The two digits are one place apart. That is 10 times, not 100.'),('1','The digits match, but their places do not.')] if up else [(d(a*10),'That is 10 times as much. 1/10 is smaller.'),(d(b/10),'That is 1/100. Move only one place to the right.'),(d(a),'The value must change when you take 1/10.')]),f'One place to the right is worth 1/10 as much, so {d(b)} × 10 = {d(a)}.'
def howmany(R):
    i=R.randint(0,1); k=R.randint(2,9); return f'How many {PL[i+1]} are equal to {k} {PL[i]}?',str(k*10),[(str(k),'The pieces are smaller, so you need more of them.'),(str(k*100),'Neighboring places differ by 10 times, not 100.'),(str(k+10),'Multiply by 10. Do not add 10.')],f'1 of the {PL[i]} makes 10 {PL[i+1]}, so {k} make {k*10}.'
T1='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); T2='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def wd(n): return T1[n] if n<20 else T2[n//10]+('-'+T1[n%10] if n%10 else '') if n<100 else T1[n//100]+' hundred'+(' '+wd(n%100) if n%100 else '')
def write(R):
    w=R.randint(2,9); n=R.randint(11,98); n+=n%10==0; return f'How do you write {wd(w)} and {wd(n)} thousandths?',f'{w}.0{n}',[(f'{w}.{n}',f'That is {n} hundredths. Thousandths needs three digits after the point.'),(f'{w}.{n}0',f'That is {n*10} thousandths.'),(f'{w}.00{n}','That is one place too far.')],f'Thousandths is the third place, so put a 0 in the tenths place: {w}.0{n}.'
def read(R):
    n=R.randint(101,989); n+=n%10==0; return f'Which words name 0.{n}?',wd(n)+' thousandths',[(wd(n)+' hundredths','The last digit is in the thousandths place.'),(wd(n)+' tenths','The last digit is in the thousandths place.'),(wd(n//10)+' thousandths','One digit was left out.')],f'Read {n}, then name the last place, thousandths.'
def expand(R):
    a,b,c=R.sample(range(1,10),3); return f'Which number equals {a} × 1 + {b} × (1/10) + {c} × (1/1000)?',f'{a}.{b}0{c}',[(f'{a}.{b}{c}',f'That puts the {c} in the hundredths place.'),(f'{a}.0{b}{c}',f'That puts the {b} in the hundredths place.'),(f'{a}{b}.0{c}',f'The {b} is worth tenths, so it goes after the point.')],f'There are no hundredths, so that place gets a 0: {a}.{b}0{c}.'
def comp(R):
    t=R.randint(3,9); lo=F((t-1)*10+R.randint(1,9),100); hi=F(t,10); return f'Which is true?',f'{d(hi)} > {d(lo)}',[(f'{d(hi)} < {d(lo)}',f'Write {d(hi,2)} and {d(lo)}. The tenths decide it.'),(f'{d(hi)} = {d(lo)}','They are not the same amount.'),(f'{d(lo)} > {d(hi,2)}',f'{d(hi,2)} is the same as {d(hi)}, and it is greater.')],f'{d(hi)} = {d(hi,2)}. Compare the tenths: {t} is more than {t-1}.'
def rnd(R):
    p=R.randint(1,2); a=R.randint(1,9)*1000+R.randint(100,980); a+=(a%10==0)*3; x=F(a,1000); m=10**p; q=F((x*m+F(1,2)).__floor__(),m); down=F((x*m).__floor__(),m); other=down if q!=down else q+F(1,m)
    o=3-p; mo=10**o; z=F((x*mo+F(1,2)).__floor__(),mo); nd=int(x*m*10)%10; pn=PL[p-1][:-1]
    W=[(d(other,p),f'The next digit is {nd}, so the {pn} digit '+('goes up.' if q!=down else 'stays the same.')),(d(z,o),f'That rounds to the nearest {PL[o-1][:-1]}.'),(d(q+F(2,m),p),'That is too far from the number.')]
    return f'Round {d(x)} to the nearest {pn}.',d(q,p),W,f'The digit after the {pn}s place is {nd}. '+('5 or more means round up.' if nd>=5 else '4 or less means stay.')
def order(R):
    t=R.randint(2,8); v=[F(t,10),F(t*100+R.randint(1,9),1000),F(t*10+R.randint(1,9),100),F(R.randint(5,9),100)]; s=sorted(v); j=lambda l:', '.join(d(x) for x in l); return 'Which list goes from least to greatest?',j(s),[(j(s[::-1]),'This goes from greatest to least.'),(j([s[1],s[0],s[3],s[2]]),f'{d(s[0])} has 0 tenths, so it is the least.'),(j([s[0],s[1],s[3],s[2]]),'The last two are switched.')],'Give each number three places after the point, then compare.'
def share(R):
    n=R.choice(NAMES); b=R.randint(3,9); a=R.choice([x for x in range(2,14) if x%b]); it=R.choice([('pans of cornbread','pan','friends'),('yards of ribbon','yard','children'),('pounds of clay','pound','students')]); return f'{b} {it[2]} share {a} {it[0]} equally. How much does each one get?',f'{fr(F(a,b))} '+(it[1] if a<b else it[1]+'s' if it[1]!='pan' else 'pans'),[(f'{fr(F(b,a))} '+(it[1] if b<a else it[1]+'s'),'This flips the division.'),(f'1/{b} {it[1]}','This is the share from only one of them.'),(f'{fr(F(a,a+b))} {it[1]}','Sharing equally means divide by the number of people only.')],f'{a} ÷ {b} = {a}/{b}'+(f' = {fr(F(a,b))}.' if a>b or im(F(a,b))!=f'{a}/{b}' else '.')
def betw(R):
    b=R.randint(3,9); w=R.randint(2,8); a=b*w+R.randint(1,b-1); return f'{a} ÷ {b} is between which two whole numbers?',f'{w} and {w+1}',[(f'{w-1} and {w}',f'{w} × {b} = {w*b}, which is still less than {a}.'),(f'{w+1} and {w+2}',f'{w+1} × {b} = {(w+1)*b}, which is more than {a}.'),(f'{b} and {a}','These are the numbers in the problem.')],f'{w} × {b} = {w*b} and {w+1} × {b} = {(w+1)*b}. {a} is between them.'
def mean(R):
    b=R.randint(3,12); a=R.choice([x for x in range(1,12) if x!=b]); return f'Which division equals {a}/{b}?',f'{a} ÷ {b}',[(f'{b} ÷ {a}','This is upside down.'),(f'{a} × {b}','The fraction bar means divide, not multiply.'),(f'{b} − {a}','The fraction bar means divide, not subtract.')],'The top number is divided by the bottom number.'
def addsub(R):
    n=R.choice(NAMES); b1,b2=R.sample([2,3,4,5,6,8,10],2); x,y=F(R.randint(1,b1-1),b1),F(R.randint(1,b2-1),b2)
    if x==y or x.denominator==y.denominator: return None
    if R.random()<.5: s=x+y; bad=F(x.numerator+y.numerator,x.denominator+y.denominator); return f'{n} walked {im(x)} mile to school and {im(y)} mile to the park. How far is that in all?',f'{fr(s)} mile'+('s' if s>1 else ''),[(f'{fr(bad)} mile','This adds the tops and adds the bottoms.'),(f'{fr(abs(x-y))} mile','This subtracts. In all means add.'),(f'{fr(F(x.numerator+y.numerator,max(x.denominator,y.denominator)))} mile','The bottoms must match before you add the tops.')],f'Make the bottoms match, then add: {fr(s)}.'
    x,y=max(x,y),min(x,y); s=x-y; return f'A rope is {im(x)} yard long. {n} cuts off {im(y)} yard. How much is left?',f'{fr(s)} yard',[(f'{fr(x+y)} yard'+('s' if x+y>1 else ''),'This adds. Cutting makes it shorter.'),(f'{im(x)} yard','This is the rope before the cut.'),(f'{fr(s+F(1,x.denominator*y.denominator))} yard','Check your subtraction after you match the bottoms.')],f'Make the bottoms match, then subtract: {fr(s)}.'
def est(R):
    near={0:[F(1,10),F(1,12),F(2,25)],1:[F(9,10),F(11,12),F(14,15),F(7,8)],F(1,2):[F(5,11),F(6,11),F(7,15),F(5,9)]}; k=R.sample(list(near),2); a,b=R.choice(near[k[0]]),R.choice(near[k[1]]); s=F(k[0])+F(k[1]); opts=[F(1,2),F(1),F(3,2),F(2),F(0)]; W=[o for o in opts if o!=s]; R.shuffle(W); return f'Which is the best estimate for {im(a)} + {im(b)}?',f'About {fr(s)}',[(f'About {fr(o)}','Round each fraction to 0, 1/2 or 1 first.') for o in W[:3]],f'{im(a)} is close to {fr(k[0])} and {im(b)} is close to {fr(k[1])}.'
def grow(R):
    n=R.randint(12,90); a=R.randint(2,9); b=a+R.randint(1,3); m=R.choice([2,3,4,5]); return f'Without multiplying, which product is less than {n}?',f'{n} × {a}/{b}',[(f'{n} × {b}/{a}',f'{b}/{a} is more than 1, so {n} grows.'),(f'{n} × {m}/{m}',f'{m}/{m} equals 1, so {n} stays the same.'),(f'{n} × 1 1/{b}',f'1 1/{b} is more than 1, so {n} grows.')],f'{a}/{b} is less than 1, so {n} shrinks.'
def eqv(R):
    b=R.randint(3,9); a=R.randint(1,b-1); m=R.randint(2,6); return f'{a}/{b} = {a*m}/{b*m}. What was {a}/{b} multiplied by?',f'{m}/{m}',[(f'{m}','Multiplying by a whole number would change only the top.'),(f'1/{m}','That would make the fraction smaller.'),(f'{a*m}/{b}','Compare the tops, then the bottoms.')],f'The top and the bottom were both multiplied by {m}. {m}/{m} is 1, so the size stays the same.'
def scale(R):
    w=R.choice([6,8,10,12,15,20]); b=R.choice([x for x in (2,3,4,5) if w%x==0]); a=R.choice([x for x in range(1,2*b+2) if x!=b and F(x,b).denominator!=1] or [1]); r=F(a,b); v=w*r; big=r>1; return f'A drawing {w} inches wide is made {im(r)} times as wide. What happens?',f'It gets '+('wider' if big else 'narrower')+f': {fr(v)} inches.',[(f'It gets '+('narrower' if big else 'wider')+f': {fr(v)} inches.',f'Compare {im(r)} with 1.'),(f'It stays at {w} inches.','Only multiplying by 1 keeps the size.'),(f'It gets wider: {fr(w+r)} inches.','This adds. Times means multiply.')],f'{im(r)} is '+('more' if big else 'less')+f' than 1. {w} × {im(r)} = {fr(v)}.'
def area(R):
    p=[F(1,2),F(2,3),F(3,4),F(4,5),F(3,2),F(5,2),F(5,4),F(5,3)]; x,y=R.sample(p,2); v=x*y; return f'A rectangle is {fr(x)} feet long and {fr(y)} feet wide. What is its area?'.replace(' feet long',' foot long' if x<1 else ' feet long').replace(' feet wide',' foot wide' if y<1 else ' feet wide'),f'{fr(v)} square '+('foot' if v<=1 else 'feet'),[(f'{fr(x+y)} square '+('foot' if x+y<=1 else 'feet'),'This adds the sides. Area multiplies them.'),(f'{fr(2*(x+y))} feet','This is the distance around.'),(f'{fr(F(x.numerator+y.numerator,x.denominator+y.denominator))} square '+('foot' if F(x.numerator+y.numerator,x.denominator+y.denominator)<=1 else 'feet'),'This adds the tops and the bottoms.')],f'{im(x)} × {im(y)} = {fr(v)}.'
def part(R):
    n=R.choice(NAMES); x=R.choice([F(3,4),F(2,3),F(4,5),F(5,6),F(3,5)]); y=R.choice([F(1,2),F(1,3),F(1,4),F(2,3)]); v=x*y; return f'{im(x)} of a pie is left. {n} eats {im(y)} of what is left. How much of the whole pie is that?',f'{fr(v)} of the pie',[(f'{fr(x+y)} of the pie','This adds. Of what is left means multiply.'),(f'{im(y)} of the pie','This would be right only if the whole pie were left.'),(f'{im(1-x)} of the pie','This is the part that was already gone.')],f'{im(y)} × {im(x)} = {fr(v)}.'
def recipe(R):
    x=F(R.randint(1,3))+R.choice([F(1,2),F(1,4),F(3,4),F(1,3)]); k=R.choice([F(1,2),F(1,3),F(2)]); v=x*k; w=x.__floor__(); fp=x-w; L=lambda z:f'{fr(z)} cup'+('s' if z>1 else ''); return f'A recipe uses {fr(x)} cups of flour. How much flour is needed for {fr(k)}'+(' times the recipe?' if k==2 else ' of the recipe?'),L(v),[(L(w*k+fp),'The fraction part must be multiplied too.'),(L(x/k if k!=2 else x/2),'This goes the wrong way.'),(L(x+k),'This adds. Multiply instead.')],f'{im(x)} × {im(k)} = {fr(v)}.'
def fit(R):
    b=R.randint(2,8); w=R.randint(2,9); it=R.choice([('cup','scoop','jar holds','cups'),('foot','piece','board is','feet long'),('mile','lap','trail is','miles long')]); return f'A {it[2]} {w} {it[3]}. How many 1/{b}-{it[0]} {it[1]}s make that much?',str(w*b),[(fr(F(w,b)),'This multiplies by the fraction. The pieces are small, so there are many.'),(str(w+b),'This adds.'),(str(w*b-b),f'This is short by one whole {it[0]}.')],f'Each whole has {b} pieces of 1/{b}. {w} × {b} = {w*b}.'
def splitu(R):
    b=R.randint(2,8); k=R.randint(2,6); n=R.choice(['friends','children','cousins']); return f'{k} {n} share 1/{b} of a cake equally. How much of the whole cake does each get?',f'1/{b*k} of the cake',[('All of the cake' if k==b else f'{fr(F(k,b))} of the cake','This multiplies. A share must be smaller than what they started with.'),(f'1/{b+k} of the cake','This adds the numbers on the bottom. Multiply them.'),(f'1/{k} of the cake','This shares a whole cake.')],f'1/{b} ÷ {k} = 1/{b*k}.'
def story(R):
    b=R.randint(3,8); w=R.choice([x for x in range(2,9) if x!=b]); return f'Which question matches {w} ÷ 1/{b}?',f'How many 1/{b}-pound bags can you fill from {w} pounds?',[(f'What is 1/{b} of {w} pounds?',f'This is {w} × 1/{b}.'),(f'How much is each share if {w} people split 1/{b} pound?',f'This is 1/{b} ÷ {w}.'),(f'What is {w} pounds and 1/{b} pound together?',f'This is {w} + 1/{b}.')],f'Dividing by 1/{b} asks how many 1/{b}s fit in {w}.'
UN=[('feet','inches',12),('yards','feet',3),('pounds','ounces',16),('gallons','quarts',4),('meters','centimeters',100),('kilometers','meters',1000),('kilograms','grams',1000),('quarts','cups',4)]
def conv(R):
    a,b,k=R.choice(UN); x=R.randint(2,12) if k in(12,3,16,4) else F(R.randint(12,95),10); v=x*k; g=lambda z:f'{int(z):,}' if F(z).denominator==1 else d(z)
    return f'How many {b} are in {g(x)} {a}?',f'{g(v)} {b}',[(f'{g(v*10) if k>=100 else g(x+k)} {b}',f'1 {a[:-1] if a!="feet" else "foot"} = {k:,} {b}.' if k>=100 else 'This adds. Multiply instead.'),(f'{g(v/10) if k>=100 else g(v+k)} {b}',f'Multiply by {k:,}.'),(f'{g(x) if k>=100 else g(v-k)} {b}',f'Multiply by {k:,}. The {b} are smaller, so there are more of them.')],f'{b.capitalize()} are smaller, so multiply: {g(x)} × {k:,} = {g(v)}.'
def conv2(R):
    n=R.choice(NAMES); a,b,k=R.choice(UN[:4]); x=R.randint(3,8); c=R.randint(2,k*x//2); v=x*k-c; return f'{n} has {x} {a} of '+{'feet':'rope','yards':'cloth','pounds':'rice','gallons':'juice'}[a]+f' and uses {c} {b}. How many {b} are left?',f'{v} {b}',[(f'{x*k+c} {b}','This adds. Used means take away.'),(f'{x*k} {b}','This is the whole amount before any was used.'),(f'{abs(x-c) if abs(x-c)>1 else x+c} {b}','Change the units first so they match.')],f'{x} × {k} = {x*k}. Then {x*k} − {c} = {v}.'
def back(R):
    a,b,k=R.choice(UN[:6]); x=R.randint(2,9); return f'{x*k:,} {b} is how many {a}?',f'{x} {a}',[(f'{x*k*k:,} {a}',f'{a.capitalize()} are bigger, so there should be fewer of them. Divide.'),(f'{x+1} {a}',f'{x+1} × {k:,} is too many.'),(f'{x*10} {a}',f'Divide by {k:,}.')],f'Divide to change to a bigger unit: {x*k:,} ÷ {k:,} = {x}.'
def lp(R):
    vals=[F(1,4),F(1,2),F(3,4),F(1)]; c=[R.randint(1,5) for _ in vals]; th=R.choice([('beads','bead'),('nails','nail'),('leaves','leaf'),('shells','shell')]); intro='Line plot: '+', '.join(f'{im(v)} inch: {n} {th[0] if n>1 else th[1]}' for v,n in zip(vals,c))+'. '; k=R.randint(0,2)
    if k==0: s=sum(c); return intro+f'How many {th[0]} were measured?',str(s),[('4','This counts the lengths, not the marks.'),(fr(sum(vals)),'This adds the four lengths.'),(str(s-c[3]),'The last group was left out.')],' + '.join(map(str,c))+f' = {s}.'
    if k==1:
        i=R.choice([j for j in range(3) if c[j]>1] or [0]); 
        if c[i]<2: return None
        v=vals[i]*c[i]; return intro+f'What is the total length of the {im(vals[i])}-inch {th[0]}?',f'{fr(v)} inch'+('es' if v>1 else ''),[(f'{fr(vals[i]+c[i])} inches','This adds. Multiply instead.'),(f'{im(vals[i])} inch','This is only one of them.'),(f'{c[i]} inches','This is how many there are, not their length.')],f'{c[i]} × {im(vals[i])} = {fr(v)}.'
    s=sum(v*n for v,n in zip(vals,c)); return intro+f'If all the {th[0]} were laid end to end, how long would the line be?',f'{fr(s)} inch'+('es' if s>1 else ''),[(f'{fr(sum(vals))} inches','This adds each length only once.'),(f'{sum(c)} inches',f'This counts the {th[0]}.'),(f'{fr(s+F(1,2))} inches','Check each group: length times how many.')],f'Multiply each length by how many, then add: {fr(s)}.'
def vol(R):
    l,w,h=R.randint(2,9),R.randint(2,6),R.randint(2,6); k=R.randint(0,2)
    if k==0: return f'A box is {l} cubes long, {w} cubes wide and {h} cubes tall. What is its volume?',f'{l*w*h} cubic units',[(f'{l+w+h} cubic units','This adds the sides. Multiply them.'),(f'{l*w} cubic units','This is only one layer.'),(f'{l*w*h} square units','Volume is measured in cubic units.')],f'One layer has {l} × {w} = {l*w} cubes. {h} layers make {l*w*h}.'
    if k==1: return f'One layer of a box holds {l*w} cubes. The box has {h} layers. How many cubes fill it?',str(l*w*h),[(str(l*w+h),'This adds. Each layer has the same number, so multiply.'),(str(l*w*(h-1) if h>2 else l*w*(h+1)),'Count the layers again.'),(str(l*w),'This is only one layer.')],f'{l*w} × {h} = {l*w*h}.'
    return f'A box is {l} cubes long, {w} cubes wide and {h} cubes tall. How many cubes are in the bottom layer?',str(l*w),[(str(l*w*h),'This is the whole box.'),(str(l+w),'This adds. The layer is rows of cubes, so multiply.'),(str(l*h) if h!=w else str(l*w+l),'Use the length and the width for the bottom.')],f'The bottom is {l} by {w}. {l} × {w} = {l*w}.'
def join(R):
    a=[R.randint(2,6) for _ in range(3)]; b=[R.randint(1,5) for _ in range(3)]; p=lambda q:q[0]*q[1]*q[2]; s=lambda q:' × '.join(map(str,q)); u=R.choice(['feet','inches','meters'])
    if R.random()<.6: return f'Two boxes are joined: {s(a)} {u} and {s(b)} {u}. What is the total volume?',f'{p(a)+p(b)} cubic {u}',[(f'{p(a)*p(b)} cubic {u}','This multiplies the two volumes. Add them.'),(f'{sum(a)+sum(b)} cubic {u}','This adds all six sides.'),(f'{p(a)} cubic {u}','This is only the first box.')],f'{p(a)} + {p(b)} = {p(a)+p(b)}.'
    return f'A shape made of two boxes has a volume of {p(a)+p(b)} cubic {u}. One box is {s(a)} {u}. What is the volume of the other?',f'{p(b)} cubic {u}',[(f'{p(a)} cubic {u}','This is the box you already know.'),(f'{2*p(a)+p(b)} cubic {u}','This adds. Take the known box away from the whole.'),(f'{p(a)+p(b)-sum(a)} cubic {u}','Multiply the sides to find the volume of the known box.')],f'The known box is {p(a)}. {p(a)+p(b)} − {p(a)} = {p(b)}.'
def expr(R):
    a,b=R.sample(range(3,20),2); c=R.randint(2,9); k=R.randint(0,2)
    if k==0: return f'Which expression means add {a} and {b}, then multiply by {c}?',f'{c} × ({a} + {b})',[(f'{c} × {a} + {b}',f'Without parentheses, {c} × {a} happens first.'),(f'{a} + {b} × {c}',f'Without parentheses, {b} × {c} happens first.'),(f'({c} + {a}) × {b}','This adds the wrong numbers.')],'Put the first step in parentheses.'
    if k==1: x,y=max(a,b)*c,min(a,b); return f'Which words match ({x} − {y}) ÷ {c}?',f'Take {y} from {x}, then divide by {c}.',[(f'Take {x} from {y}, then divide by {c}.','This switches the subtraction.'),(f'Divide {y} by {c}, then take it from {x}.','The parentheses come first.'),(f'Divide {x} by {c}, then take away {y}.','The parentheses come first.')],f'Do {x} − {y} first, then divide.'
    x,y=R.randint(100,900),R.randint(11,99); return f'Without solving, how does {c} × ({x} + {y}) compare with {x} + {y}?',f'It is {c} times as large.',[(f'It is {c} more.',f'{c} more would be + {c}.'),(f'It is {c} times smaller.',f'That would be ÷ {c}.'),('They are equal.',f'Multiplying by {c} changes the size.')],f'The amount in parentheses is taken {c} times.'
def buy(R):
    p,q=R.sample(range(2,13),2); k=R.randint(3,8); return f'A sandwich costs ${p} and a drink costs ${q}. Which expression gives the cost for {k} people who each get both?',f'{k} × ({p} + {q})',[(f'{k} × {p} + {q}','This buys only one drink.'),(f'{k} + {p} + {q}','This adds the number of people to the prices.'),(f'{p} + {q} × {k}','This buys only one sandwich.')],f'One person pays {p} + {q}. {k} people pay that {k} times.'
def pat(R):
    a=R.randint(1,5); m=R.randint(2,5); b=a*m; k=R.randint(0,2); j=lambda s:', '.join(str(s*i) for i in range(4))
    if k==0: return f'Pattern A: {j(a)}. Pattern B: {j(b)}. How does B compare with A?',f'Each number in B is {m} times the one in A.',[(f'Each number in B is {b-a} more than the one in A.','That is true for only one pair.'),(f'Each number in A is {m} times the one in B.','This is backward.'),(f'Each number in B is {b} times the one in A.' if a>1 else f'Each number in B is {m+1} times the one in A.','Test it on every pair.')],f'{a} × {m} = {b}, and it works for every pair.'
    n=R.randint(3,6)
    if k==1: return f'Pattern A starts at 0 and adds {a}. Pattern B starts at 0 and adds {b}. Which point is on the graph of A and B?',f'({a*n}, {b*n})',[(f'({b*n}, {a*n})','This switches the numbers. A comes first.'),(f'({a*n}, {a*n+b})','Count each step for B.'),(f'({a*n+a}, {b*n})','These two numbers are not from the same step.')],f'After {n} steps A is {a*n} and B is {b*n}.'
    r=R.randint(6,15); return f'A graph shows hours across the bottom and dollars earned up the side. What does ({n}, {n*r}) mean?',f'{n} hours of work earned ${n*r}.',[(f'{n*r} hours of work earned ${n}.','This switches the numbers.'),(f'Each hour of work earned ${n*r}.',f'${n*r} is the total for {n} hours.'),(f'{n} hours of work earned ${r}.',f'${r} is the pay for one hour.')],'The first number is across, and the second is up.'
def ddiv(R):
    k=R.randint(0,2)
    if k==0: b=R.randint(2,9); q=F(R.randint(11,99),10); a=b*q; return f'{d(a)} ÷ {b} = ?',d(q),[(d(q/10),'This is 10 times too small.'),(d(q*10),'This is 10 times too big.'),(d(a-b) if a!=b else d(a+b),'This subtracts.')],f'Check: {b} × {d(q)} = {d(a)}.'
    if k==1: b=F(R.randint(2,9),10**R.randint(1,2)); q=R.randint(3,40); a=b*q; return f'{d(a)} ÷ {d(b)} = ?',str(q),[(d(F(q,10)),'This is 10 times too small. Multiply both numbers the same way.'),(str(q*10),'This is 10 times too big.'),(d(F(q,100)),'This is 100 times too small.')],f'Check: {q} × {d(b)} = {d(a)}.'
    n=R.randint(3,8); q=F(R.randint(75,495),100); a=n*q; return f'{n} notebooks cost ${d(a,2)} in all. Each costs the same. How much is one?',f'${d(q,2)}',[(f'${d(a*n,2)}','This multiplies. One costs less than all of them.'),(f'${d(q+1,2)}',f'{n} × ${d(q+1,2)} is too much.'),(f'${d(q/10,2)}','Check the decimal point.')],f'Check: {n} × ${d(q,2)} = ${d(a,2)}.'
SH=[l.split('|') for l in '''Which shape always has 4 equal sides and 4 right angles?|Square|Rectangle|Rhombus|Trapezoid|A rectangle may have two long sides, and a rhombus may have no right angles.
Which name fits every shape with 4 sides?|Quadrilateral|Parallelogram|Rectangle|Rhombus|Quad means four.
What must every parallelogram have?|2 pairs of parallel sides|4 right angles|4 equal sides|Exactly 1 pair of parallel sides|Right angles and equal sides are extra rules for special ones.
All parallelograms have opposite sides that are equal. What does this tell you about rectangles?|Their opposite sides are equal.|All 4 of their sides are equal.|They have no equal sides.|They are not parallelograms.|A rectangle is a parallelogram, so it follows the rule.
Which sentence is true?|Some rectangles are squares.|All rectangles are squares.|No rectangles are squares.|All rectangles have 4 equal sides.|Only rectangles with 4 equal sides are squares.
Which sentence is false?|Every quadrilateral is a parallelogram.|Every square is a rhombus.|Every rectangle is a quadrilateral.|Every rhombus is a parallelogram.|A quadrilateral may have no parallel sides at all.
A shape has 4 equal sides but no right angles. What is it?|A rhombus|A square|A rectangle|A triangle|A square and a rectangle both need right angles.
A shape has 4 right angles. Two sides are 9 inches and two are 4 inches. What is it?|A rectangle|A square|A rhombus|A triangle|The sides are not all equal, so it is not a square or a rhombus.
Which shape is NOT in the parallelogram family?|Triangle|Square|Rhombus|Rectangle|A triangle has only 3 sides.
All rhombuses have 4 equal sides. Which shape must also have 4 equal sides?|Square|Rectangle|Trapezoid|Triangle|Every square is a rhombus.
Which two shapes always have 4 right angles?|Square and rectangle|Rhombus and square|Rectangle and rhombus|Trapezoid and rhombus|A rhombus may lean to one side.
Which family is the biggest?|Quadrilaterals|Squares|Rectangles|Rhombuses|It needs only one rule, 4 sides, so the most shapes fit.
Lee drew a parallelogram with one right angle. What else must be true?|It has 4 right angles.|It has 4 equal sides.|It has only 1 right angle.|It has 3 sides.|If one corner of a parallelogram is square, all four are.
Which rule makes a rectangle a square?|All 4 sides are equal.|It has 4 corners.|It has 4 right angles.|Its opposite sides are equal.|Every rectangle already has the other three.
A square is also which of these?|A rectangle, a rhombus and a parallelogram|A rectangle, but it is never a rhombus|A rhombus, but it is never a rectangle|A trapezoid, a triangle and a circle|It follows all of their rules.
Which could be the sides of a rhombus?|6, 6, 6, 6|6, 4, 6, 4|3, 4, 5, 6|6, 6, 6|A rhombus has 4 equal sides.
How are a rectangle and a rhombus alike?|Both have 2 pairs of parallel sides.|Both always have 4 right angles.|Both always have 4 equal sides.|Both have only 3 corners.|Both are parallelograms.
Kim says a shape with 4 sides must be a rectangle. Which shape proves her wrong?|A kite with no right angles|A square with 2-inch sides|A rectangle 3 by 5|A square with 9-inch sides|It has 4 sides but no right angles.
Which sentence is true?|Every square is a parallelogram.|Every parallelogram is a square.|Every rhombus is a square.|Every quadrilateral is a square.|A square has 2 pairs of parallel sides.
A shape has exactly 4 sides and none are parallel. What can you call it?|A quadrilateral|A parallelogram|A rectangle|A square|The other three all have parallel sides.
Which shape can have two long sides, two short sides and no right angles?|A parallelogram|A square|A rectangle|A rhombus|A square and a rectangle have right angles, and a rhombus has equal sides.
How many pairs of parallel sides does a rhombus have?|2|1|0|4|A rhombus is a parallelogram, so it has 2 pairs.
A shape has 4 right angles and all sides are 7 inches. What is its best name?|Square|Rectangle|Quadrilateral|Trapezoid|The other names may fit, but square tells the most.
Which shape is a rectangle but not a square?|A shape 3 by 8 with 4 right angles|A shape 5 by 5 with 4 right angles|A shape with 3 sides and 1 right angle|A shape 4 by 4 with no right angles|It has 4 right angles, but its sides are not all equal.
What do we call sides that never meet, no matter how long they get?|Parallel|Equal|Right|Crossing|Parallel lines stay the same distance apart.
Which shape could have 4 equal sides and lean to one side?|Rhombus|Square|Rectangle|Triangle|A square cannot lean, because all its angles are right angles.
A trapezoid has sides that are parallel. What is the fewest pairs it can have?|1 pair|2 pairs|3 pairs|4 pairs|One pair of parallel sides is enough to make a trapezoid.
Pat sorts shapes by "has 4 right angles." Which shape does NOT go in the group?|A leaning rhombus|A 2 by 6 rectangle|A 6 by 6 square|A 1 by 9 rectangle|A leaning rhombus has no right angles.
Is every rhombus a square?|No, some have no right angles|No, a rhombus has only 3 sides|Yes, because all sides are equal|Yes, because all angles are right|It is a square only when its angles are right angles too.
The opposite angles of a parallelogram are equal. What must be true of a rhombus?|Its opposite angles are equal|All of its angles are right angles|None of its angles are equal|It has only 3 angles|A rhombus is a parallelogram, so it follows that rule.
Which clue is enough to know that a shape is a quadrilateral?|It has exactly 4 straight sides|It has at least 1 right angle|It has 2 equal sides|It has 3 corners|Any closed shape with 4 straight sides is a quadrilateral.'''.split('\n')]
MATH={'What each decimal place is worth':[place,ten,howmany],'Read and write decimals to thousandths':[write,read,expand],'Compare and round decimals':[comp,rnd,order],'A fraction is a division':[share,betw,mean],'Add and subtract in stories':[addsub,est,addsub],'Will the product grow or shrink?':[grow,scale,eqv],'Multiply fractions in real problems':[area,part,recipe],'Divide in fraction stories':[fit,splitu,story],'Change measurement units':[conv,conv2,back],'Line plots with fractions':[lp],'What volume means':[vol],'Volume of joined boxes':[join],'Write and read expressions':[expr,buy],'Patterns and graphs':[pat],'Divide decimals':[ddiv],'Shape families':None}
KEY={'What each decimal place is worth':'Each step to the right makes a digit worth 1/10 as much.|Name the place: tenths, hundredths, thousandths.|Put the digit in that place and fill the rest with 0.|That is what the digit is worth.','Read and write decimals to thousandths':'The last word tells you where the last digit goes.|Find the last word: thousandths is the third place.|Put the last digit there.|Fill any empty place with 0.','Compare and round decimals':'Line up the points. The left side matters most.|Add zeros so both have the same number of places.|Compare from left to right.|To round, look only one place to the right.','A fraction is a division':'The bar means divided by.|Put what is shared on top.|Put the number of sharers on the bottom.|If the top is bigger, find the whole numbers first.','Add and subtract in stories':'You can only add pieces that are the same size.|Guess first with 0, 1/2 and 1.|Change both fractions so the bottoms match.|Add or subtract the tops, then check your guess.','Will the product grow or shrink?':'Compare the second number with 1.|More than 1 makes it grow.|Less than 1 makes it shrink.|Equal to 1 keeps it the same.','Multiply fractions in real problems':'Of means multiply.|Change mixed numbers to fractions.|Multiply the tops, then the bottoms.|Make the answer as simple as you can.','Divide in fraction stories':'Ask: am I counting pieces, or sharing a piece?|Counting how many small pieces fit gives a big number.|Sharing one small piece gives an even smaller one.|Draw it to check.','Change measurement units':'Smaller units mean you need more of them.|Going to a smaller unit? Multiply.|Going to a bigger unit? Divide.|Make the units match before you add or subtract.','Line plots with fractions':'Each mark is one real thing.|Count the marks to find how many.|Length times marks gives the total for a group.|Add the groups to get it all.','What volume means':'Think of filling a box with blocks.|Count the blocks in the bottom layer.|Count the layers.|Multiply. Use cubic units.','Volume of joined boxes':'Cut the shape into two plain boxes.|Find the volume of each box.|Make sure they do not overlap.|Add the two volumes.','Write and read expressions':'Parentheses mean do this first.|Find the first step in the words.|Put that step in parentheses.|Write the next step outside.','Patterns and graphs':'Match the two patterns, step by step.|Write both patterns in a table.|Each pair makes a point: across, then up.|Look for what turns the first into the second.','Divide decimals':'Make the number you divide by a whole number.|Multiply both numbers by 10 or 100.|Now divide.|Multiply back to check.','Shape families':'More rules means a smaller family.|Count the sides.|Look for parallel sides, right angles and equal sides.|A shape belongs to every family whose rules it follows.'}
def val(t):
    m=re.fullmatch(r'\$?(?:(\d+) )?(\d+)/(\d+)( .*)?|\$?([\d,]+(?:\.\d+)?)( .*)?',t)
    if not m: return None
    return (F(int(m[1] or 0))+F(int(m[2]),int(m[3])),(m[4] or '').strip().rstrip('s')) if m[2] else (F(m[5].replace(',','')),(m[6] or '').strip().rstrip('s'))
def same(ch):
    v=[val(x) for x in ch]; return v[0] is not None and v[0] in v[1:]  # a wrong choice may never equal the right one
def q(p,r,w,why,pas=None):
    ch=[r]+[x[0] for x in w[:3]]; assert len(set(ch))==4 and not same(ch),(p,ch); o=dict(p=p,c=ch,w=[x[1] for x in w[:3]],y=why)
    if not any(o['w']): del o['w']
    if pas: o['r']=pas
    return o
NEED=[('p',9),('u',3),('U',3),('q',2),('Q',2),('f',1),('F',1),('c',10)]
def math(title,ban=()):
    out={k:[] for k,_ in NEED}; seen=set()
    if MATH[title] is None:
        assert len(SH)==31; i=0
        for k,n in NEED:
            for _ in range(n): s=SH[i]; i+=1; out[k].append(q(s[0],s[1],[(x,'') for x in s[2:5]],s[5]))
        return out
    R=random.Random('mclearn5 '+title); g=0
    for k,n in NEED:
        t=0
        while len(out[k])<n:
            t+=1; assert t<4000,(title,k); x=MATH[title][g%len(MATH[title])](R)
            if x is None: continue
            c=[x[1]]+[y[0] for y in x[2][:3]]
            key=x[0]+'|'+x[1]
            if len(set(c))<4 or same(c) or x[0] in seen and x[0] not in('Which is true?','Which list goes from least to greatest?') or key in seen or k=='c' and x[0] in ban and x[0] not in('Which is true?','Which list goes from least to greatest?'): continue
            seen|={key,x[0]}; g+=1; out[k].append(q(*x))
    return out
def build():
    C=json.loads((H/'grade5-decimals.json').read_text(encoding='utf-8'))+json.loads((H/'grade5.json').read_text(encoding='utf-8')); T={}; K={}
    for f in ('science','social','english'):
        t=pas=None
        for n,l in enumerate((B/(f+'.txt')).read_text(encoding='utf-8').split('\n'),1):
            if not l.strip(): continue
            k,_,x=l.partition(' ')
            if k=='#': t=x; pas=None; T[t]={a:[] for a in 'puqf'}; continue
            if k=='K': K[t]=x.split(' | '); assert len(K[t])==4,(f,n); continue
            if k=='r': pas=x; continue
            y=x.split(' | '); assert len(y)==6,(f,n,len(y)); w=[tuple(z.split(' :: ')) if ' :: ' in z else (z,'') for z in y[2:5]]; assert k[0]!='p' or all(z[1] for z in w),(f,n)
            T[t][k[0]].append(q(y[0],y[1],w,y[5],pas if k.endswith('*') else None))
        assert True
    # End-of-class work for all 52 lessons: one hands-on activity (s sort, o put in order, m match) and, outside math, 5 new questions (c).
    A={}; t=pas=None
    for n,l in enumerate((B/'class.txt').read_text(encoding='utf-8').split('\n'),1):
        if not l.strip(): continue
        k,_,x=l.partition(' '); y=x.split(' | ')
        if k=='#': t=x; pas=None; assert t not in A,(n,t); continue
        if k=='r': pas=x; continue
        if k=='s': A[t]=dict(k=k,p=y[0],g=[[z.split(': ',1)[0],z.split(': ',1)[1].split('; ')] for z in y[1:]]); continue
        if k=='o': A[t]=dict(k=k,p=y[0],g=y[1:]); assert len(set(y))==len(y)>4,n; continue
        if k=='m': A[t]=dict(k=k,p=y[0],g=[z.split(' == ') for z in y[1:]]); assert all(len(z)==2 for z in A[t]['g']),n; continue
        assert k in('c','c*') and len(y)==6,(n,k,len(y)); T[t].setdefault('c',[]).append(q(y[0],y[1],[(z,'') for z in y[2:5]],y[5],pas if k=='c*' else None))
    W={}
    for l in (B/'written.txt').read_text(encoding='utf-8').strip().split('\n'): i,p,s,*r=l.split(' | '); assert len(r)==3,i; W[i]=dict(p=p,s=s,r=r)
    U=[];pos={}
    order={'Mathematics':0,'Science':1,'Social Studies':2,'English':3}; C.sort(key=lambda c:order[c['subject']]); cnt={}
    for c in C: cnt[c['subject']]=cnt.get(c['subject'],0)+len(c['lessons'])
    for c in C:
        L=[]
        for i,l in enumerate(c['lessons']):
            t=l['title']; b=T.get(t) or math(t,[y['prompt'] for y in l['questions']]); s=c['subject']; j=pos.get(s,0); pos[s]=j+1; k=K.get(t) or KEY[t].split('|'); a=A.pop(t); assert len(b['c'])==(10 if s=='Mathematics' else 5),(t,len(b['c'])); assert len(b['p'])>=3 and len(b['u'])==3 and b['q'] and len(b['f'])==1,(t,{a:len(v) for a,v in b.items()})
            L.append(dict(id=f"{c['id']}/{i}",t=t,s=l.get('standards') or [['5.NBT.1'],['5.NBT.3a'],['5.NBT.3b','5.NBT.4']][i],k=k,a=a,qr=1+j*4//cnt[s],b=b,x=[dict(p=y['prompt'],a=y['choices'][y['answer']],b=y['breakdown'],pic=y.get('pic'),v=y['visual'],r=l.get('passage') if ('?' in y['prompt'] and l.get('passage')) else None) for y in l['questions']]))
        U.append(dict(id=c['id'],t=c['title'].replace('Grade 5 ',''),s=c['subject'],w=W[c['id']],l=L))
    assert sum(len(u['l']) for u in U)==52 and len(W)==15 and not A,A.keys()
    return U
if __name__=='__main__':
    U=build(); t=json.dumps(U,ensure_ascii=False,separators=(',',':'))+'\n'; o=H/'grade5-bank-original.json'
    if '--check' in sys.argv: assert o.read_text(encoding='utf-8')==t
    else: raise SystemExit('Raw historical generator is read-only; use --check. Canonical 54-class bank is preserved.')
    n={}
    for u in U:
        for l in u['l']:
            for k,v in l['b'].items(): n[k]=n.get(k,0)+len(v)
    print(len(U),'units; questions by set',n,'total',sum(n.values()),'+ 15 written')
