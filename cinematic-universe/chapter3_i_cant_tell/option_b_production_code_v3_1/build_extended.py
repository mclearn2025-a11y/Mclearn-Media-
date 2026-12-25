#!/usr/bin/env python3
"""McLearn Media Chapter 3 extended assembly. Non-destructive; requires 17 approved clips per aspect.
Python 3.9+, ffmpeg/ffprobe with libx264 and aac. No third-party Python packages.
"""
import argparse, hashlib, json, pathlib, shutil, subprocess, tempfile
from make_captions import read_srt, check_cues

HERE = pathlib.Path(__file__).resolve().parent
MANIFEST = HERE / 'I_Cant_Tell_Option_B_Manifest.json'

def run(cmd):
    subprocess.run([str(x) for x in cmd], check=True)

def probe(path):
    p = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_type,width,height,duration:stream_side_data=rotation', '-of','json',str(path)], capture_output=True,text=True,check=True)
    return json.loads(p.stdout)

def digest(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()

def frame_count(path):
    p = subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',str(path)], capture_output=True,text=True,check=True)
    return int(p.stdout.strip().strip(','))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--assets',type=pathlib.Path,required=True,help='directory with scene_00.mp4 ... scene_16.mp4')
    ap.add_argument('--wav',type=pathlib.Path,required=True)
    ap.add_argument('--aspect',choices=['16x9','9x16'],required=True)
    ap.add_argument('--out',type=pathlib.Path,required=True)
    ap.add_argument('--prelude-audio',type=pathlib.Path,help='optional separate approved dialogue+ambient audio')
    ap.add_argument('--teaser-audio',type=pathlib.Path,help='optional separate approved teaser audio')
    ap.add_argument('--srt',type=pathlib.Path,help='finished captions on the full 4:03.76 timeline; added as a switchable track, never retimed')
    ap.add_argument('--dry-run',action='store_true')
    args=ap.parse_args()
    m=json.loads(MANIFEST.read_text(encoding='utf-8'))
    fps=m['fps']; frames=m['frame_counts']; w,h=map(int,m['resolutions'][args.aspect].split('x'))
    if len(frames)!=17 or sum(frames)!=m['total_frames']:raise SystemExit('manifest frame count mismatch')
    inputs=[args.assets/f'scene_{i:02d}.mp4' for i in range(17)]
    if args.out.resolve() in [p.resolve() for p in inputs+[args.wav]]:raise SystemExit('refusing to overwrite an input')
    if args.out.suffix.lower() not in ('.mp4','.mov','.mkv'):raise SystemExit('--out must end in .mov or .mkv (master, uncompressed audio) or .mp4')
    if args.out.exists():raise SystemExit(f'output exists: {args.out}; choose a new filename')
    for p in inputs+[args.wav]:
        if not p.is_file():raise SystemExit(f'missing required input: {p}')
    wav_info=probe(args.wav)
    duration=float(wav_info['format']['duration'])
    if abs(duration-m['song_duration_seconds'])>.03:raise SystemExit(f'WAV duration {duration} differs from approved 221.88s')
    for p,n in zip(inputs,frames):
        info=probe(p)
        vid=[x for x in info.get('streams',[]) if x.get('codec_type')=='video']
        if not vid:raise SystemExit(f'not video: {p}')
        # Use the picture length, not the file length: a longer audio track can hide a short picture.
        have=float(vid[0].get('duration') or info['format']['duration'])
        if have+.002 < n/fps:raise SystemExit(f'clip too short: {p} has {have:.3f}s, needs {n/fps:.3f}s')
        cw,ch=vid[0]['width'],vid[0]['height']
        turn=next((d['rotation'] for d in vid[0].get('side_data_list',[]) if 'rotation' in d),0)
        if abs(int(turn))%180==90:cw,ch=ch,cw          # phone clips stored sideways
        if abs((cw/ch)/(w/h)-1)>.005:raise SystemExit(f'wrong shape: {p} is {cw}x{ch}, needs native {args.aspect} footage (no cropping)')
        if cw<w:print(f'WARNING: {p} is only {cw}x{ch}; it will be enlarged to {w}x{h} and look soft')
    if args.srt and not args.srt.is_file():raise SystemExit('SRT file not found')
    for p in (args.prelude_audio,args.teaser_audio):
        if p and not p.is_file():raise SystemExit(f'optional audio missing: {p}')
    for p,n in ((args.prelude_audio,frames[0]),(args.teaser_audio,frames[16])):
        if p and float(probe(p)['format']['duration'])>n/fps+.01:print(f'WARNING: {p} is longer than its {n/fps:.2f}s slot and will be cut off')
    if args.srt:
        c=read_srt(args.srt); check_cues(c,0,sum(frames)/fps,'captions'); print(f'CAPTIONS: {len(c)} cues, {c[0][0]:.3f}s to {c[-1][1]:.3f}s (timing against the vocal still needs a human check)')
    print(f'VALIDATED: {len(inputs)} clips, {sum(frames)} frames, {w}x{h}, WAV {duration:.3f}s')
    if args.dry_run:return
    wav_before=digest(args.wav)
    sidecar=args.out.with_suffix('.srt')
    if args.srt and sidecar.exists() and sidecar.resolve()!=args.srt.resolve():raise SystemExit(f'caption file exists: {sidecar}; choose a new output name')
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='mclearn_ch3_') as td:
        temp=pathlib.Path(td); segs=[]
        for i,(src,n) in enumerate(zip(inputs,frames)):
            dst=temp/f'seg_{i:02d}.mp4'; segs.append(dst)
            run(['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-n','-i',src,
                 '-vf',f'fps={fps},scale={w}:{h}:flags=lanczos,setsar=1,format=yuv420p',
                 '-frames:v',str(n),'-an','-c:v','libx264','-crf','18','-preset','medium',
                 '-video_track_timescale',str(fps*1000),dst])
            got=frame_count(dst)
            if got!=n:raise SystemExit(f'{src} made {got} frames, needs {n}; every later scene would drift')
        lst=temp/'concat.txt'
        lst.write_text(''.join("file '"+str(p).replace("'","'\\''")+"'\n" for p in segs))
        joined=temp/'joined.mp4'
        run(['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-n','-f','concat','-safe','0','-i',lst,
             '-c:v','copy','-an',joined])
        # Audio timeline: optional prelude dialogue, full unmodified SOURCE WAV as input,
        # optional postlude audio. AAC encode required for broad MP4 compatibility.
        aud_inputs=[]; chains=[]
        # v3.1 (Claude QA 2026-12-24): the postlude audio fills exactly to the last video frame
        # (total frames/fps - prelude - real WAV length), so audio and picture end together.
        post_target=sum(frames)/fps-frames[0]/fps-duration
        for j,(source,n) in enumerate([(args.prelude_audio,frames[0]),(args.wav,sum(frames[1:16])),(args.teaser_audio,frames[16])]):
            target=post_target if j==2 else n/fps
            if source:
                aud_inputs+=['-i',str(source)]
                ix=(len(aud_inputs)//2)-1
                # song source MUST NOT be stretched or trimmed. Allow at most 1 frame of rounding.
                if j==1:
                    chains.append(f'[{ix}:a]aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[a{j}]')
                else:
                    chains.append(f'[{ix}:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={target:.6f},atrim=duration={target:.6f},asetpts=PTS-STARTPTS[a{j}]')
            else:
                chains.append(f'anullsrc=r=48000:cl=stereo,atrim=duration={target:.6f},asetpts=PTS-STARTPTS[a{j}]')
        # Guard: do not accidentally omit the official song input.
        if not args.wav in [p for p in (args.prelude_audio,args.wav,args.teaser_audio) if p]:raise SystemExit('song missing')
        # Input indexing is sequential for only supplied audio files.
        master=args.out.suffix.lower()!='.mp4'
        audio_out=temp/('audio.wav' if master else 'audio.m4a')
        run(['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-n',*aud_inputs,
             '-filter_complex',';'.join(chains+['[a0][a1][a2]concat=n=3:v=0:a=1[aout]']),
             '-map','[aout]',*(['-c:a','pcm_s16le'] if master else ['-c:a','aac','-b:a','320k']),audio_out])
        run(['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-n','-i',joined,'-i',audio_out,*(['-i',args.srt] if args.srt else []),
             '-map','0:v:0','-map','1:a:0',*(['-map','2:s:0','-c:s','srt' if args.out.suffix.lower()=='.mkv' else 'mov_text','-metadata:s:s:0','language=eng'] if args.srt else []),'-c:v','copy','-c:a','copy',*([] if args.out.suffix.lower()=='.mkv' else ['-movflags','+faststart']),args.out])
    info=probe(args.out)
    if frame_count(args.out)!=sum(frames):raise SystemExit('final frame count is wrong; do not use this file')
    if digest(args.wav)!=wav_before:raise SystemExit('source WAV changed during the build; stop and restore it')
    if args.srt and sidecar.resolve()!=args.srt.resolve():shutil.copyfile(args.srt,sidecar)
    print(json.dumps({'output':str(args.out),'bytes':args.out.stat().st_size,'sha256':digest(args.out),
                      'duration_seconds':float(info['format']['duration']),'source_wav_sha256':wav_before,'source_wav_unchanged':True,
                      'captions':f'{args.srt} (switchable track, not burned in)' if args.srt else 'NOT SUPPLIED'},indent=2))

if __name__=='__main__':main()
