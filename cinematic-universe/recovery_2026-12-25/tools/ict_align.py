import ctc,numpy as np; from lines import L
l=np.load('ict16v.npy'); m=np.load('ict16m.npy'); mk=lambda s:f'{int(s//60)}:{s%60:05.2f}'
A=ctc.align(l,[ctc.ids(t) for t in L]); B=ctc.align(m,[ctc.ids(t) for t in L])
for n,(t,a,b) in enumerate(zip(L,A,B)): print(n,mk(a[0]+12),mk(a[1]+12),f'{a[2]:.1f}',mk(b[0]+12),f'{b[2]:.1f}','DIFF' if abs(a[0]-b[0])>.5 else '',t)
np.save('ict_align.npy',np.array(A))
