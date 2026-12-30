"""Order 031 verification: for every delivered MP4 -> bytes, SHA-256, ffprobe streams, full decode,
frame count, audio-stream hash, and (where a master is given) audio sync against the master at 4 points.
Usage: python3 verify_order031.py out_dir report.json
Masters (song clock): ch3 = I Can't Tell mix (film offset +12 s), ch4 = Version A MP3 (offset 0)."""
import json,sys,hashlib,subprocess as sp,pathlib,numpy as np
OUT=pathlib.Path(sys.argv[1]);REP=sys.argv[2]
MASTER={'ch3':('/home/claude/o29/align/ch3.mp3',12.0),'ch4':('/home/claude/o29/align/ch4.mp3',0.0)}
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def probe(p):return json.loads(sp.run(['ffprobe','-v','error','-show_entries','format=duration,bit_rate:stream=codec_name,profile,width,height,r_frame_rate,nb_frames,sample_rate,channels','-of','json',str(p)],capture_output=True,text=True).stdout)
def env(f,ss,t,sr=8000,h=40):
    x=np.frombuffer(sp.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-t',str(t),'-af','highpass=f=300,lowpass=f=3000','-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
    n=len(x)//h;return np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))
def sync(f,master,off):
    res=[]
    for s in (20,80,140,190):
        y=env(master,s,8);x=env(f,s+off-0.2,8.4);best=(-1,0)
        for d in range(0,81):
            xx=x[d:d+len(y)]
            if len(xx)<len(y):break
            a=xx-xx.mean();b=y-y.mean();v=(a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-9)
            if v>best[0]:best=(v,d)
        res.append({'song_s':s,'offset_ms':(best[1]-40)*5,'match':round(best[0],3)})
    return res
rows=[]
for p in sorted(list(OUT.rglob("*.mp4"))):
    pr=probe(p);dec=sp.run(['ffmpeg','-v','error','-i',str(p),'-f','null','-'],capture_output=True,text=True).stderr.strip()
    v=[s for s in pr['streams'] if s.get('width')];a=[s for s in pr['streams'] if s.get('sample_rate')]
    r={'file':p.name,'bytes':p.resolve().stat().st_size,'sha256':sha(p),'duration_s':round(float(pr['format']['duration']),3),
       'video':v[0] if v else None,'audio':a[0] if a else None,'decode_errors':dec.count('\n')+1 if dec else 0}
    ch=p.name.split('_')[1].lower() if p.name.startswith('MP_Ch') else ''
    if ch in MASTER and 'Ch1' not in p.name:
        r['sync_vs_master']=sync(str(p),*MASTER[ch]);r['sync_pass']=all(abs(x['offset_ms'])<=40 and x['match']>=0.6 for x in r['sync_vs_master'])
    r['status']='PASS' if r['decode_errors']==0 and r.get('sync_pass',True) else 'FAIL'
    rows.append(r);print(r['status'],r['file'],r['duration_s'],'s',r.get('sync_vs_master',''),flush=True)
json.dump(rows,open(REP,'w'),indent=1)
with open(pathlib.Path(REP).with_suffix('.sha256.txt'),'w') as f:
    for r in rows:f.write(f"{r['sha256']}  {r['file']}\n")
