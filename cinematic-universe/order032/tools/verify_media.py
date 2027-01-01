"""verify_media.py (Order 032-C): record exact identity and health of media files.
For each file: name, source location (given by caller), bytes, SHA-256, container duration,
every stream (codec, profile, WxH, fps, frame count, sample rate, channels), and a full decode test
(audio and video decoded to null; errors counted). Writes JSON + CSV. Read-only on inputs.
Usage: python3 verify_media.py out_prefix "label|path" ["label|path" ...]
A file is VERIFIED-TECH only if it decodes with 0 errors. Approval status is recorded separately by people."""
import sys,json,csv,hashlib,subprocess as sp,os
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
out=sys.argv[1];rows=[]
for arg in sys.argv[2:]:
    label,p=arg.split('|',1)
    pr=json.loads(sp.run(['ffprobe','-v','error','-count_frames','-show_entries','format=duration,format_name,bit_rate:stream=index,codec_type,codec_name,profile,width,height,r_frame_rate,nb_read_frames,sample_rate,channels,duration','-of','json',p],capture_output=True,text=True).stdout or '{}')
    dec=sp.run(['ffmpeg','-v','error','-xerror','-i',p,'-map','0','-f','null','-'],capture_output=True,text=True)
    errs=[l for l in dec.stderr.splitlines() if l.strip()]
    v=[s for s in pr.get('streams',[]) if s.get('codec_type')=='video'];a=[s for s in pr.get('streams',[]) if s.get('codec_type')=='audio']
    r={'label':label,'file':os.path.basename(p),'source':os.path.dirname(os.path.abspath(p)),'bytes':os.path.getsize(p),'sha256':sha(p),
       'container':pr.get('format',{}).get('format_name'),'duration_s':round(float(pr.get('format',{}).get('duration',0)),3),
       'video':[{k:s.get(k) for k in ('codec_name','profile','width','height','r_frame_rate','nb_read_frames','duration')} for s in v],
       'audio':[{k:s.get(k) for k in ('codec_name','sample_rate','channels','nb_read_frames','duration')} for s in a],
       'decode_errors':len(errs),'decode_first_error':errs[0][:200] if errs else '','tech_status':'VERIFIED-TECH' if not errs and dec.returncode==0 else 'FAIL'}
    rows.append(r);print(r['tech_status'],r['label'],r['file'],r['bytes'],r['duration_s'],flush=True)
json.dump(rows,open(out+'.json','w'),indent=1)
with open(out+'.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['label','file','bytes','sha256','duration_s','video','audio','decode_errors','tech_status','source'])
    for r in rows:
        vv='; '.join(f"{x['codec_name']} {x['width']}x{x['height']} {x['r_frame_rate']} {x['nb_read_frames']}f" for x in r['video'])
        aa='; '.join(f"{x['codec_name']} {x['sample_rate']}Hz {x['channels']}ch" for x in r['audio'])
        w.writerow([r['label'],r['file'],r['bytes'],r['sha256'],r['duration_s'],vv,aa,r['decode_errors'],r['tech_status'],r['source']])
