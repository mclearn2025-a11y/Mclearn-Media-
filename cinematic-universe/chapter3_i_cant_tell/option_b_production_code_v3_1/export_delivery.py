#!/usr/bin/env python3
"""Read-only intake + non-overwriting AAC MP4 delivery export for approved Option B masters."""
import argparse, hashlib, json, pathlib, subprocess

def probe(p):
    r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_type,codec_name,width,height,pix_fmt,r_frame_rate','-of','json',str(p)],capture_output=True,text=True,check=True)
    return json.loads(r.stdout)
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--input-dir',type=pathlib.Path,required=True)
    ap.add_argument('--output-dir',type=pathlib.Path,required=True)
    ap.add_argument('--dry-run',action='store_true')
    ap.add_argument('--no-captions',action='store_true',help='allow a master without captions (not for release)')
    a=ap.parse_args(); specs={'9x16':(1080,1920),'16x9':(1920,1080)}
    jobs=[]
    ledger=a.output_dir/'I_Cant_Tell_Final_Delivery_SHA256.txt'; report_file=a.output_dir/'I_Cant_Tell_Final_Delivery_Probe.json'
    for p in (ledger,report_file):
        if p.exists():raise SystemExit(f'REFUSING to overwrite: {p}')
    for aspect,(w,h) in specs.items():
        found=[p for p in (a.input_dir/f'I_Cant_Tell_Extended_{aspect}_Master{e}' for e in ('.mov','.mkv')) if p.is_file()]
        if len(found)>1:raise SystemExit(f'Two masters for {aspect}; keep only the approved one in {a.input_dir}')
        src=found[0] if found else a.input_dir/f'I_Cant_Tell_Extended_{aspect}_Master.mov'
        dst=a.output_dir/f'I_Cant_Tell_Extended_{aspect}_Final.mp4'
        if not src.is_file():raise SystemExit(f'MISSING master: {src}')
        if dst.exists():raise SystemExit(f'REFUSING to overwrite: {dst}')
        data=probe(src); vs=[s for s in data.get('streams',[]) if s['codec_type']=='video']; aud=[s for s in data.get('streams',[]) if s['codec_type']=='audio']
        if len(vs)!=1 or len(aud)<1:raise SystemExit(f'Expected one video and >=1 audio: {src}')
        if (vs[0].get('width'),vs[0].get('height'))!=(w,h):raise SystemExit(f'Not native {aspect} resolution: {src}')
        if not a.no_captions and not any(s['codec_type']=='subtitle' for s in data['streams']):raise SystemExit(f'NO CAPTIONS in {src}; build with --srt, or pass --no-captions for a test')
        dur=float(data['format']['duration'])
        if abs(dur-243.76)>0.12:raise SystemExit(f'Unexpected duration {dur}: {src}')
        # A build_extended.py .mov master already has delivery-ready video: copy it, so the picture is compressed only once.
        copy=src.suffix=='.mov' and vs[0].get('codec_name')=='h264' and vs[0].get('pix_fmt')=='yuv420p' and vs[0].get('r_frame_rate')=='30/1'
        jobs.append((src,dst,w,h,copy))
    if a.dry_run:
        print('VALIDATED both masters, native dimensions, duration; no encoding performed')
        return
    a.output_dir.mkdir(parents=True,exist_ok=True)
    report=[]
    for src,dst,w,h,copy in jobs:
        video=['-c:v','copy'] if copy else ['-vf',f'scale={w}:{h}:flags=lanczos,setsar=1','-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-r','30']
        subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-n','-i',str(src),'-map','0:v:0','-map','0:a:0','-map','0:s?','-c:s','mov_text',*video,'-c:a','aac','-b:a','320k','-movflags','+faststart',str(dst)],check=True)
        data=probe(dst)
        if abs(float(data['format']['duration'])-243.76)>0.12:raise SystemExit(f'Export has the wrong length: {dst}')
        report.append({'file':dst.name,'bytes':dst.stat().st_size,'sha256':sha(dst),'ffprobe':data})
    ledger.write_text(''.join(f'{x["sha256"]}  {x["file"]}\n' for x in report),encoding='utf-8')
    report_file.write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps([{'file':x['file'],'sha256':x['sha256']} for x in report],indent=2))
if __name__=='__main__':main()
