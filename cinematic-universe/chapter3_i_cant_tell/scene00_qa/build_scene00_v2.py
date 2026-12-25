#!/usr/bin/env python3
"""Non-destructive dual-aspect Scene 00 builder. Requires approved composite stills.
v2.2 (Claude QA 2026-12-25): all-or-nothing. Each format renders to a hidden temp file and is validated;
only when every requested format has passed are they renamed into place. Any failure deletes the temp files.
v2.1 (Claude QA 2026-12-25): preflight checks all inputs and outputs before any render.
v2 (Claude QA 2026-12-25): the slow zoom is rendered frame by frame with sub-pixel resampling
(Pillow affine transform) instead of ffmpeg zoompan, which moved in whole-pixel jumps (it stood
still on 322 of 359 frames and stepped backward 41-59 times in tests). Same inputs, outputs,
timing, bubbles, checks and checksums as v1; bubble text uses Inter when it is installed."""
import argparse, subprocess, json, hashlib, pathlib, sys, os
from PIL import Image, ImageDraw, ImageFont
ROOT=pathlib.Path(__file__).resolve().parent
SPECS={'16x9':(1920,1080),'9x16':(1080,1920)}
DIALOGUE=[('MICHAEL',"Everybody swears they're solid when the lights are on.",3.2,6.2),('MP',"Then I look at the ledger — and I can't tell.",6.6,9.8)]
def run(cmd):
    p=subprocess.run(cmd,capture_output=True,text=True)
    if p.returncode: raise RuntimeError(p.stderr[-2500:])
    return p.stdout

def font(size):
    for p in ['/usr/share/fonts/opentype/inter/Inter-SemiBold.otf','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf']:
        if pathlib.Path(p).exists():return ImageFont.truetype(p,size)
    return ImageFont.load_default()

def wrap(draw,text,ft,maxw):
    words=text.split();lines=[];line=''
    for word in words:
        trial=(line+' '+word).strip()
        if draw.textbbox((0,0),trial,font=ft)[2]>maxw and line: lines.append(line);line=word
        else:line=trial
    if line:lines.append(line)
    return lines

def bubble_image(mode,who,text):
    w,h=SPECS[mode];im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im)
    if mode=='16x9':
        bw,bh=int(w*.42),int(h*.19);x=int(w*(.06 if who=='MICHAEL' else .52));y=int(h*.70);fs=30
    else:
        bw,bh=int(w*.84),int(h*.12);x=int(w*.08);y=int(h*(.16 if who=='MICHAEL' else .73));fs=34
    d.rounded_rectangle((x,y,x+bw,y+bh),radius=22,fill=(10,22,50,235),outline=(212,175,55,255),width=4)
    label_font=font(fs);body_font=font(fs-2)
    d.text((x+25,y+17),who,font=label_font,fill=(212,175,55,255))
    lines=wrap(d,text,body_font,bw-50)
    maxlines=3 if mode=='16x9' else 4
    if len(lines)>maxlines:raise ValueError(f'Text exceeds safe bubble: {who}: {lines}')
    for i,line in enumerate(lines):d.text((x+25,y+58+i*(fs+7)),line,font=body_font,fill='white')
    return im

def main():
    a=argparse.ArgumentParser();a.add_argument('--mode',choices=['16x9','9x16','both'],default='both');args=a.parse_args()
    modes=SPECS if args.mode=='both' else {args.mode:SPECS[args.mode]}
    # Preflight (v2.1): check every plate and every output before rendering anything, so a missing or
    # wrong second image can never leave a half-finished two-format build.
    problems=[]
    for mode,(w,h) in modes.items():
        src=ROOT/'approved'/f'lexus_scene00_{mode}.png'; out=ROOT/'masters'/f'Scene00_Lexus_Opening_{mode}.mp4'
        if not src.exists(): problems.append(f'Approved composite plate required: {src}')
        else:
            with Image.open(src) as im:
                if im.size!=(w,h): problems.append(f'{src.name}: expected {w}x{h}, got {im.size}')
        if out.exists(): problems.append(f'Refusing overwrite: {out}')
        for who,txt,_,_ in DIALOGUE:
            try: bubble_image(mode,who,txt)
            except ValueError as e: problems.append(str(e))
    if problems: raise RuntimeError('preflight failed, nothing rendered:\n  '+'\n  '.join(problems))
    staged=[];results=[]
    try:
      for mode,(w,h) in modes.items():
        src=ROOT/'approved'/f'lexus_scene00_{mode}.png'
        if not src.exists():raise FileNotFoundError(f'Approved composite plate required: {src}')
        with Image.open(src) as im:
            if im.size!=(w,h):raise ValueError(f'{src.name}: expected {w}x{h}, got {im.size}')
        overlays=[]
        for idx,(who,txt,start,end) in enumerate(DIALOGUE):
            path=ROOT/'masters'/f'.overlay_{mode}_{idx}.png';bubble_image(mode,who,txt).save(path)
            overlays.append((path,start,end))
        final=ROOT/'masters'/f'Scene00_Lexus_Opening_{mode}.mp4'
        if final.exists():raise FileExistsError(f'Refusing overwrite: {final}')
        output=ROOT/'masters'/f'.partial_Scene00_Lexus_Opening_{mode}.mp4'
        output.unlink(missing_ok=True); staged.append((output,final))
        if os.environ.get('SCENE00_TEST_FAIL')==mode: raise RuntimeError(f'injected test failure while rendering {mode}')
        # Smooth centred zoom 1.000 -> 1.054 over 360 frames, rendered with sub-pixel accuracy.
        (ROOT/'masters').mkdir(exist_ok=True)
        plate=Image.open(src).convert('RGB')
        bubbles=[(Image.open(p).convert('RGBA'),s0,e0) for p,s0,e0 in overlays]
        ff=subprocess.Popen(['ffmpeg','-nostdin','-n','-hide_banner','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24',
                             '-s',f'{w}x{h}','-r','30','-i','-','-frames:v','360','-an','-c:v','libx264','-crf','19',
                             '-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',str(output)],stdin=subprocess.PIPE)
        try:
            for k in range(360):
                z=min(1.0+k*0.00015,1.055); t=k/30
                # inverse map: output pixel (u,v) samples source at centre + (u-centre)/z
                a=1/z; c=(w/2)*(1-a); f_=(h/2)*(1-a)
                fr=plate.transform((w,h),Image.AFFINE,(a,0,c,0,a,f_),resample=Image.BICUBIC).convert('RGBA')
                for b,s0,e0 in bubbles:
                    if s0<=t<e0: fr.alpha_composite(b)
                ff.stdin.write(fr.convert('RGB').tobytes())
            ff.stdin.close()
            if ff.wait(): raise RuntimeError('ffmpeg encode failed')
        finally:
            for path,_,_ in overlays:path.unlink(missing_ok=True)
        probe=json.loads(run(['ffprobe','-v','error','-select_streams','v:0','-count_frames','-show_entries','stream=width,height,nb_read_frames,r_frame_rate,duration','-of','json',str(output)]))['streams'][0]
        if (probe['width'],probe['height'],int(probe['nb_read_frames']),probe['r_frame_rate'])!=(w,h,360,'30/1'):raise RuntimeError(f'Validation failed: {probe}')
        sha=hashlib.sha256(output.read_bytes()).hexdigest()
        results.append({'file':str(final),'frames':360,'dimensions':f'{w}x{h}','sha256':sha,'audio':'none (visual plate only)'})
      for tmp,final in staged:
          if final.exists(): raise FileExistsError(f'Refusing overwrite: {final}')
      for tmp,final in staged: os.link(tmp,final); tmp.unlink()   # same folder: no cross-drive problem
      for r in results: print(json.dumps(r,indent=2))
    except BaseException:
        for tmp,_ in staged: tmp.unlink(missing_ok=True)
        for f in (ROOT/'masters').glob('.overlay_*.png'): f.unlink(missing_ok=True)
        raise
if __name__=='__main__':
    try:main()
    except Exception as e:print(f'ERROR: {e}',file=sys.stderr);sys.exit(1)
