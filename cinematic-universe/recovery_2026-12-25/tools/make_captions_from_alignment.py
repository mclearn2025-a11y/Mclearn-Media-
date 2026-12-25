import numpy as np, json, csv, re, sys, textwrap, subprocess, hashlib, os
from lines import L as I; from t6 import A as W
st=lambda s:(lambda ms:f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}')(int(round(s*1000)))
mk=lambda s:f'{int(s//60)}:{s%60:05.2f}'
def wrap(t):
    if len(t)<=42: return t
    w=t.split(); c=[(abs(len(' '.join(w[:i]))-len(' '.join(w[i:])))-(6 if w[i-1][-1] in ',?.' else 0),i) for i in range(1,len(w))]; i=min(c)[1]; return ' '.join(w[:i])+'\n'+' '.join(w[i:])
def cues(R,last):
    R=sorted(R,key=lambda r:r['a']); out=[]
    for n,r in enumerate(R):
        nx=R[n+1]['a']-.08 if n+1<len(R) else last; s=max(0,r['a']-.08); e=min(nx-.04,max(r['b']+.25,s+1.0)); out.append(dict(r,start=round(s,3),end=round(e,3)))
    return out
def write(p,C): open(p,'w',encoding='utf-8').write('\n'.join(f"{i}\n{st(c['start'])} --> {st(c['end'])}\n{wrap(c['t'])}\n" for i,c in enumerate(C,1)))
def clean(t): return t.replace('’',"'").replace('nod like, I','nod like, I')
# ---- Chapter Three: full 4:03.76 clock (song + 12.000 s)
a=np.load('ict_align.npy'); R=[]
OUT={0:'Yeah…',1:'Uh…',16:'Look—',43:'Yeah…',91:'dup'}
for i,t in enumerate(I):
    if i in OUT: continue
    x,y,s=a[i]; x+=12; y+=12; f=''
    if i in (15,42,85): f='FLAGGED repeat: KEEP (heard)'
    if i==85: y=210.80+.0; 
    if i==55: f='FLAGGED words: REVIEW'
    if i==72: f='FLAGGED words: REVIEW'
    if i in (10,37,80): f='low score, official lyric kept'
    R.append(dict(a=float(x),b=float(y),t=clean(t).lstrip('+'),score=round(float(s),1),flag=f,i=i))
R.append(dict(a=213.16,b=214.5,t="I can't tell",score=-3.4,flag='FLAGGED extra line: KEEP (heard)',i=900))
C3=cues(R,233.88); write('../out/I_Cant_Tell_Captions_v4_CLAUDE_89cue_REVIEW.srt',C3)
song=[dict(c,start=round(c['start']-12,3),end=round(c['end']-12,3)) for c in C3]; write('../out/I_Cant_Tell_Captions_v4_SONG_CLOCK.srt',song)
# ---- Chapter One: v5 master clock (song + 9.000 s)
a=np.load('wgyb_align.npy'); R=[]
for i,t in enumerate(W):
    x,y,s=a[i]; f='REVIEW: repeat order' if 49<=i<=56 else "REVIEW: sheet says 'Who got your back?!'" if i in (61,62) else 'repeat' if t=='Who got your back?' else ''
    R.append(dict(a=float(x)+9,b=float(y)+9,t=t,score=round(float(s),1),flag=f,i=i))
C1=cues(R,305.0)
C1+=[dict(start=305.05,end=309.8,t="MP · Who Got Your Back? · Out now on all platforms",score='',flag='card, from v5 file'),dict(start=309.85,end=312.6,t="[Low cinematic drone]",score='',flag='from v5 file')]
write('../out/MP_WGYB_Ch1_v5_English_v4_RETIMED_REVIEW.srt',C1); json.dump({'clock':'v5 master (song + 9.000 s)','status':'REVIEW - software timing, not approved by ear','cues':[{'start':c['start'],'end':c['end'],'text':c['t'],'flag':c['flag']} for c in C1]},open('../out/MP_WGYB_Ch1_full_song_cues_v5clock.json','w'),indent=1,ensure_ascii=False)
for p,C in (('I_Cant_Tell_cue_evidence.csv',C3),('MP_WGYB_Ch1_cue_evidence.csv',C1)):
    w=csv.writer(open('../out/'+p,'w',newline='')); w.writerow(['cue','start','end','start_m:ss','text','alignment score (0 best; below -3.5 weak)','flag']); [w.writerow([i,c['start'],c['end'],mk(c['start']),c['t'],c['score'],c['flag']]) for i,c in enumerate(C,1)]
print(len(C3),len(C1),'min dur',min(c['end']-c['start'] for c in C3),min(c['end']-c['start'] for c in C1),'max',max(c['end']-c['start'] for c in C3),max(c['end']-c['start'] for c in C1)); 
bad=[(x['t'],y['t']) for C in (C3,C1) for x,y in zip(C,C[1:]) if x['end']>y['start']]; print('overlaps',bad); json.dump([C3,C1],open('caps.json','w'))
# drift of the current v5 file
norm=lambda s:re.sub('[^a-z ]','',s.lower().replace("you're","you").replace('feels','feel')).split()
B='/home/claude/cine/wt/cinematic-universe/chapter1_who_got_your_back/'
S=open(B+'captions/MP_WGYB_Ch1_v5_with_Ending_English_v2.srt').read().strip().split('\n\n'); rows=[]; j0=0
for b in S:
    l=b.split('\n'); h,m,s=l[1].split(' --> ')[0].replace(',','.').split(':'); t0=int(h)*3600+int(m)*60+float(s); q=set(norm(' '.join(l[2:])))
    best=max(((len(q&set(norm(c['t'])))/max(1,len(q|set(norm(c['t'])))),-abs(c['start']-t0),c) for c in C1),key=lambda z:z[:2])
    if best[0]>=.6 and 'who got your back' not in best[2]['t'].lower(): rows.append((t0,best[2]['start'],round(t0-best[2]['start'],2),best[2]['t']))
w=csv.writer(open('../out/MP_WGYB_Ch1_v5_caption_drift.csv','w',newline='')); w.writerow(['current v5 start s','sung at s','late by s','line']); w.writerows(rows)
for r in rows: print(r)
P=[r for r in csv.reader(open(B+'v6_optionD_lyrics_v2/CUE_TIMING_TABLE_for_listening_check.csv'))][1:]; d=[]
for r in P:
    q=norm(r[-4] if 0 else [x for x in r if 'verse' not in x and 'chorus' not in x and len(x)>10 and ' ' in x][0]); t=float(r[3]); c=min((c for c in C1 if norm(c['t'])==q or set(q)<=set(norm(c['t']))),key=lambda c:abs(c['a']-t) if 'a' in c else 99); d.append(abs(c['a']-t))
print('Option D provisional 24 cues vs this pass: median',np.median(d),'max',max(d),'within .5s',sum(x<=.5 for x in d),len(d))
