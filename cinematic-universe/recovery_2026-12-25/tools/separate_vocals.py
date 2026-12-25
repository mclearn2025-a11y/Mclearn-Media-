import onnxruntime as ort, numpy as np, soundfile as sf, sys, time
o=ort.SessionOptions(); o.enable_cpu_mem_arena=False; o.enable_mem_pattern=False; o.intra_op_num_threads=2
S=ort.InferenceSession('UVR-MDX-NET-Voc_FT.onnx',o); i=S.get_inputs()[0]; F=i.shape[2]; T=256; H=1024; N=7680
W=np.hanning(N+1)[:-1].astype('f4')
def run(x): # x (L,2) with L=H*(T-1)
    p=np.pad(x,((N//2,N//2),(0,0)),mode='reflect'); f=np.stack([p[k*H:k*H+N]*W[:,None] for k in range(T)]); Z=np.fft.rfft(f,axis=1) # T,bins,2
    q=Z[:,:F]; X=np.stack([q[:,:,0].real,q[:,:,0].imag,q[:,:,1].real,q[:,:,1].imag]).transpose(0,2,1)[None].astype('f4'); X[:,:,:3]=0
    Y=S.run(None,{i.name:X})[0][0].transpose(0,2,1); G=np.zeros_like(Z); G[:,:F,0]=Y[0]+1j*Y[1]; G[:,:F,1]=Y[2]+1j*Y[3]
    g=np.fft.irfft(G,N,axis=1)*W[None,:,None]; out=np.zeros((N+H*(T-1),2)); w=np.zeros(N+H*(T-1))
    for k in range(T): out[k*H:k*H+N]+=g[k]; w[k*H:k*H+N]+=W**2
    return (out/np.maximum(w,1e-8)[:,None])[N//2:N//2+len(x)]
if __name__=='__main__':
    a,sr=sf.read(sys.argv[1],dtype='float32',always_2d=True); assert sr==44100; L=H*(T-1); P=H*20; step=L-2*P; b=np.pad(a,((P,L),(0,0))); out=np.zeros_like(a); t=time.time()
    for s in range(0,len(a),step): v=run(b[s:s+L])[P:P+step]; e=min(len(a),s+step); out[s:e]=v[:e-s]
    out*=1.0; r=lambda x:float((x**2).mean()**.5); print(sys.argv[1],a.shape,round(time.time()-t),'s mix',r(a),'voc',r(out),'rest',r(a-out)); sf.write(sys.argv[2],out,sr)
