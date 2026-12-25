import numpy as np, onnxruntime as ort, soundfile as sf, re
D='sherpa-onnx-nemo-ctc-en-conformer-large/'
tok=[l.rstrip('\n').rsplit(' ',1)[0] for l in open(D+'tokens.txt',encoding='utf-8')]; BL=len(tok)-1
def mel(sr=16000,n=512,m=80):
    f=np.linspace(0,sr/2,n//2+1); h=lambda x:np.where(x<1000,x/(200/3),15+np.log(np.maximum(x,1e-9)/1000)/(np.log(6.4)/27)); ih=lambda y:np.where(y<15,y*200/3,1000*np.exp((y-15)*np.log(6.4)/27))
    p=ih(np.linspace(h(np.array(0.)),h(np.array(sr/2)),m+2)); d=np.diff(p); r=p[:,None]-f[None]; w=np.maximum(0,np.minimum(-r[:-2]/d[:-1,None],r[2:]/d[1:,None])); return w*(2/(p[2:]-p[:-2]))[:,None]
M=mel(); o=ort.SessionOptions(); o.enable_cpu_mem_arena=False; S=ort.InferenceSession(D+'model.int8.onnx',o); SUB=None
def logp(x):
    x=np.append(x[0],x[1:]-.97*x[:-1]); x=np.pad(x,256); w=np.zeros(512); w[56:456]=np.hanning(400); k=1+(len(x)-512)//160
    P=np.abs(np.fft.rfft(np.lib.stride_tricks.as_strided(x,(k,512),(x.strides[0]*160,x.strides[0]))*w))**2; L=np.log(P@M.T+2**-24); L=(L-L.mean(0))/(L.std(0,ddof=1)+1e-5)
    i=S.get_inputs(); return S.run(None,{i[0].name:L.T[None].astype('f4'),i[1].name:np.array([k])})[0][0]
def full(f,win=24,hop=16):
    x,sr=sf.read(f); H=0.04; n=int(np.ceil(len(x)/sr/H)); out=np.zeros((n,BL+1),'f4'); 
    for s in np.arange(0,len(x)/sr,hop):
        a=max(0,s-4); y=x[int(a*sr):int((a+win)*sr)]
        if len(y)<sr: break
        l=logp(y); b0=int(round(s/H)); 
        for t in range(b0,min(n,int(round((s+hop)/H)))):
            j=t-int(round(a/H)); 
            if 0<=j<len(l): out[t]=l[j]
    return out
def ids(t):
    t=re.sub(r"[^a-z' ]",' ',t.lower().replace('’',"'")); r=[]
    for w in t.split():
        w='▁'+w
        while w:
            for k in range(len(w),0,-1):
                if w[:k] in T2: r.append(T2[w[:k]]); w=w[k:]; break
            else: w=w[1:]
    return r
T2={t:i for i,t in enumerate(tok)}
def greedy(l):
    a=l.argmax(1); r=[]; p=-1
    for t,k in enumerate(a):
        if k!=p and k!=BL: r.append((t*.04,tok[k]))
        p=k
    return r
def align(l,seqs,star=-0.0):
    """Viterbi over lines; free 'filler' (best token, at a small cost) is allowed only between lines. Returns per line (start,end,score per token frame vs best)."""
    best=l.max(1); st=[]; # states: (kind,line,tok)
    for n,s in enumerate(seqs):
        st.append(('F',n,None))
        for k,t in enumerate(s): st+= [('T',n,t),('B',n,None)] if k<len(s)-1 else [('T',n,t)]
    st.append(('F',len(seqs),None)); N=len(st); E=np.zeros((len(l),N),'f4')
    for j,(k,n,t) in enumerate(st): E[:,j]= l[:,t] if k=='T' else l[:,BL] if k=='B' else np.maximum(l[:,BL],best-FILL)
    V=np.full(N,-1e9,'f4'); V[0]=E[0,0]; V[1]=E[0,1]; bp=np.zeros((len(l),N),'i2')
    kind=np.array([k for k,_,_ in st]); skip=np.zeros(N,bool)
    for j in range(2,N): skip[j]= (kind[j]=='T' and kind[j-1] in 'BF' and kind[j-2]=='T' and st[j][2]!=st[j-2][2])
    for t in range(1,len(l)):
        c=np.stack([V,np.append(-1e9,V[:-1]),np.where(skip,np.append([-1e9,-1e9],V[:-2]),-1e9)]); b=c.argmax(0); bp[t]=b; V=c[b,np.arange(N)]+E[t]
    j=N-1 if V[N-1]>=V[N-2] else N-2; path=[]
    for t in range(len(l)-1,-1,-1): path.append(j); j-=bp[t][j]
    path=path[::-1]; R=[]
    for n in range(len(seqs)):
        f=[t for t,j in enumerate(path) if st[j][1]==n and st[j][0]!='F']; tk=[t for t in f if st[path[t]][0]=='T']; R.append((f[0]*.04,(f[-1]+1)*.04,float(np.mean([E[t,path[t]]-best[t] for t in tk]))))
    return R
FILL=4.0
