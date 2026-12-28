# Microsoft Fluent animated emoji (MIT) -> picture sheets the lessons can hold at any exact moment.
import json,os
from PIL import Image,ImageSequence
from concurrent.futures import ProcessPoolExecutor
A='/home/claude/m3d/np/anim/assets/';O='/home/claude/pics/lib/';E=json.load(open('/home/claude/pics/emo.json'))
for d in('m','s'): os.makedirs(O+d,exist_ok=True)
S=152
def one(c):
    k=c[1]; im=Image.open(A+k+'.webp'); n=im.n_frames; T=0; fr=[]
    for f in ImageSequence.Iterator(im): fr.append(f.convert('RGBA').copy()); T+=f.info.get('duration',0) or 0
    fr[0].resize((96,96),Image.LANCZOS).save(f'{O}s/{k}.webp',quality=82,method=6)
    N=1
    if n>1:
        N=24; sh=Image.new('RGBA',(S*8,S*3))
        for i in range(N): sh.paste(fr[int(i*n/N)].resize((S,S),Image.LANCZOS),(i%8*S,i//8*S))
        sh.save(f'{O}m/{k}.webp',quality=74,alpha_quality=80,method=5)
    else: fr[0].resize((S*2-48,)*2,Image.LANCZOS).save(f'{O}m/{k}.webp',quality=84,method=6)
    return c[0],k,N,T,n
if __name__=='__main__':
    with ProcessPoolExecutor(2) as p: R=list(p.map(one,[(e,k) for e,k in E.items() if k]))
    json.dump(R,open('/home/claude/pics/emo-info.json','w'),ensure_ascii=False)
    print(len(R),sum(r[2]>1 for r in R),sorted({r[3] for r in R})[:20],sorted({r[3] for r in R})[-5:])
