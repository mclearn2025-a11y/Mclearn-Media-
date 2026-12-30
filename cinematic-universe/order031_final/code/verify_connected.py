import subprocess as sp,json,hashlib,numpy as np,sys
def env(f,ss,t,sr=8000,h=40):
    x=np.frombuffer(sp.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-t',str(t),'-af','highpass=f=300,lowpass=f=3000','-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
    n=len(x)//h;return np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))
def off(f,m,mo,s):
    y=env(m,s,8);x=env(f,s+mo-0.2,8.4);best=(-1,0)
    for d in range(81):
        xx=x[d:d+len(y)];a=xx-xx.mean();b=y-y.mean();v=(a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-9)
        if v>best[0]:best=(v,d)
    return {'song_s':s,'offset_ms':(best[1]-40)*5,'match':round(float(best[0]),3)}
f=sys.argv[1];C3=199+14+12.0;C4=199+14+243.766667
pr=json.loads(sp.run(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_name,width,height,r_frame_rate,nb_frames,sample_rate','-of','json',f],capture_output=True,text=True).stdout)
dec=sp.run(['ffmpeg','-v','error','-i',f,'-f','null','-'],capture_output=True,text=True).stderr.strip()
h=hashlib.sha256();fh=open(f,'rb')
for b in iter(lambda:fh.read(1<<20),b''):h.update(b)
r={'file':f.split('/')[-1],'bytes':__import__('os').path.getsize(f),'sha256':h.hexdigest(),'duration_s':round(float(pr['format']['duration']),3),'streams':pr['streams'],'decode_errors':len(dec.splitlines()),
   'ch3_sync':[off(f,'/home/claude/o29/align/ch3.mp3',C3,s) for s in (20,100,190)],'ch4_sync':[off(f,'/home/claude/o29/align/ch4.mp3',C4,s) for s in (20,100,190)]}
r['status']='PASS' if r['decode_errors']==0 and all(abs(x['offset_ms'])<=10 and x['match']>0.6 for x in r['ch3_sync']+r['ch4_sync']) else 'FAIL'
print(json.dumps(r));json.dump(r,open(sys.argv[2],'w'),indent=1)
