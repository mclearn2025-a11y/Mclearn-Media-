"""Whole-song lyric alignment (McLearn Media, Order 029/030).
Matches every official lyric word to the performed word stream with a global
dynamic-programming alignment (gaps allowed on both sides), then times each
official line from its matched words. Nothing is invented:
  PLACED      >= 50% of the line's words heard in order -> timed from those words
  UNRESOLVED  otherwise -> kept in the report, never shown on screen
Performed passages with no sheet line (repeats, ad-libs) are listed separately.
Usage: python3 align_global.py lyrics.txt words.json out_prefix"""
import json,re,sys,difflib
import numpy as np
def norm(s):
    s=s.lower().replace("’","'").replace("‘","'").replace("…"," ")
    s=re.sub(r"in'\b","ing",s)
    return [w.strip("'") for w in re.sub(r"[^a-z0-9' ]"," ",s).split() if w.strip("'")]
def lines(p):
    L=[];sec=''
    for raw in open(p,encoding='utf-8'):
        t=raw.strip()
        if not t: continue
        if t.startswith('[') and t.endswith(']'): sec=t[1:-1];continue
        if not sec or (sec=='Intro' and t.startswith('(Ad-lib:')): continue
        for part in [x.strip() for x in t.split(' / ')]:
            L.append({'sec':sec,'text':part,'adlib':part.startswith('(')})
    return L
def sim(a,b):
    if a==b: return 2.0
    r=difflib.SequenceMatcher(None,a,b).ratio()
    return 1.0 if r>=0.75 else -1.0
lyr,wf,outp=sys.argv[1:4]
L=lines(lyr)
d=json.load(open(wf));raw=d['novad'] if len(d['novad'])>=len(d['vad']) else d['vad']
H=[]
for w in raw:
    for t in norm(w[0]): H.append((t,w[1],w[2],w[3]))
T=[];owner=[]
for i,l in enumerate(L):
    for t in norm(l['text']): T.append(t);owner.append(i)
n,m=len(T),len(H);G=-0.6
S=np.zeros((n+1,m+1));P=np.zeros((n+1,m+1),np.int8)
S[1:,0]=G*np.arange(1,n+1);S[0,1:]=G*0.5*np.arange(1,m+1)   # skipping heard words is cheaper (ad-libs, repeats)
P[1:,0]=1;P[0,1:]=2
for i in range(1,n+1):
    for j in range(1,m+1):
        a=S[i-1,j-1]+sim(T[i-1],H[j-1][0]);b=S[i-1,j]+G;c=S[i,j-1]+G*0.5
        if a>=b and a>=c: S[i,j]=a;P[i,j]=0
        elif b>=c: S[i,j]=b;P[i,j]=1
        else: S[i,j]=c;P[i,j]=2
i,j=n,m;match={}
while i>0 or j>0:
    p=P[i,j]
    if p==0:
        if sim(T[i-1],H[j-1][0])>0: match[i-1]=j-1
        i-=1;j-=1
    elif p==1: i-=1
    else: j-=1
res=[]
def cluster(hit):
    # keep the largest run of matched words with no gap > 1.6 s (stops a line swallowing repeats)
    hit=sorted(hit);runs=[[hit[0]]]
    for k in hit[1:]:
        (runs[-1].append(k) if H[k][1]-H[runs[-1][-1]][2]<=1.6 else runs.append([k]))
    return max(runs,key=len)
for li,l in enumerate(L):
    idx=[k for k,o in enumerate(owner) if o==li];hit=[match[k] for k in idx if k in match]
    frac=len(hit)/max(len(idx),1)
    if idx and frac>=0.5:
        run=cluster(hit);a,b=run[0],run[-1];conf=float(np.mean([H[k][3] for k in run]))
        if len(run)/len(idx)<0.5 or conf<0.30:
            for k in idx: match.pop(k,None)
            res.append({**l,'status':'UNRESOLVED','matched':round(frac,2),'why':'low confidence or split match'});continue
        for k in idx:
            if k in match and match[k] not in run: match.pop(k)
        res.append({**l,'status':'PLACED','start':H[a][1],'end':H[b][2],'matched':round(len(run)/len(idx),2),
                    'conf':round(conf,2),'heard':' '.join(H[k][0] for k in range(a,b+1))})
    else: res.append({**l,'status':'UNRESOLVED','matched':round(frac,2)})
# second pass: performed repeats of an official line (official wording, real performed timing)
usedH=set(match.values());uniq={}
for l in L:
    t=tuple(norm(l['text']))
    if len(t)>=3 and not l['adlib']: uniq.setdefault(t,l)
k=0
while k<len(H):
    if k in usedH: k+=1;continue
    best=None
    for t,l in uniq.items():
        n_=len(t);seg=[x for x in range(k,min(len(H),k+n_+2)) if x not in usedH]
        if len(seg)<n_-1: continue
        sm=difflib.SequenceMatcher(None,list(t),[H[x][0] for x in seg[:n_+1]],autojunk=False)
        blocks=[b for b in sm.get_matching_blocks() if b.size]
        sc=sum(b.size for b in blocks)/n_
        if sc>=0.7 and blocks and blocks[0].b==0 and (best is None or sc>best[0]):
            last=seg[blocks[-1].b+blocks[-1].size-1];best=(sc,l,seg[0],last)
    if best:
        sc,l,a,b=best;conf=float(np.mean([H[x][3] for x in range(a,b+1)]))
        if conf>=0.30 and H[b][2]-H[a][1]<=8:
            res.append({**l,'status':'PLACED','repeat':True,'start':H[a][1],'end':H[b][2],'matched':round(sc,2),'conf':round(conf,2),
                        'heard':' '.join(H[x][0] for x in range(a,b+1))})
            usedH.update(range(a,b+1));k=b+1;continue
    k+=1
res.sort(key=lambda r:(r.get('start',1e9)))
extra=[];cur=[]
for k,h in enumerate(H):
    if k not in usedH: cur.append(h)
    else:
        if len(cur)>=4: extra.append(cur)
        cur=[]
if len(cur)>=4: extra.append(cur)
json.dump({'lines':res,'performed_not_on_sheet':[{'start':e[0][1],'end':e[-1][2],'heard':' '.join(x[0] for x in e)} for e in extra]},open(outp+'_alignment.json','w'),indent=1)
def ts(t):
    ms=int(round(t*1000));return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
pl=[r for r in res if r['status']=='PLACED']
with open(outp+'_OFFICIAL.srt','w',encoding='utf-8') as f:
    for k,r in enumerate(pl):
        nxt=pl[k+1]['start'] if k+1<len(pl) else r['end']+2
        end=max(min(r['end']+0.5,nxt-0.04),r['start']+0.7)
        f.write(f"{k+1}\n{ts(r['start'])} --> {ts(end)}\n{r['text']}\n\n")
print(f"{outp}: {len(pl)}/{len(res)} official lines placed")
for r in res:
    tag=('RPT' if r.get('repeat') else 'OK ') if r['status']=='PLACED' else '-- '
    tm=f"{r['start']:7.2f}-{r['end']:7.2f} c{r['conf']:.2f}" if r['status']=='PLACED' else f"{'':15} m{r['matched']:.2f}"
    print(f" {tag}{tm} [{r['sec'][:7]}] {r['text'][:62]}")
for e in extra: print(f"  PERFORMED-NOT-ON-SHEET {e[0][1]:6.1f}-{e[-1][2]:6.1f}: {' '.join(x[0] for x in e)[:80]}")
