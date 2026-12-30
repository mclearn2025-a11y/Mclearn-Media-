from pathlib import Path
from PIL import Image
import json, re, shutil, subprocess as sp, sys
from concurrent.futures import ThreadPoolExecutor
ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent
PLATES=ROOT/'plates'; SEG=ROOT/'segments'; FX=ROOT/'effects'; OUT=ROOT/'delivery'
for p in (PLATES,SEG,FX,OUT): p.mkdir(exist_ok=True)
# Require the exact prior internal review audio stream.
if len(sys.argv)!=3 or sys.argv[1]!='--reference-video':
    raise SystemExit('Usage: python3 build.py --reference-video /path/to/I_Cant_Tell_Chapter_3_Play.mp4')
reference=Path(sys.argv[2]).resolve()
expected='SHA256=f9b0506fe1f2149dbcd7eea9e71b5afac3f84787a63ae044fcd6b1584e5c34f1'
actual=sp.check_output(['ffmpeg','-v','error','-i',str(reference),'-map','0:a:0','-c','copy','-f','hash','-hash','sha256','-'],text=True).strip()
if actual!=expected: raise SystemExit('Reference soundtrack hash mismatch')
# Shot starts expressed on existing official cue clock; every frame allocated on 30fps grid.
# time, plate, effect, story beat
shots=[
(0,'A1','rain','Establish parked luxury SUV outside hotel'),
(3.2,'ref01','none','Michael speaks in parked cabin'),
(6.6,'ref01','none','MP responds, separately framed'),
(10,'mirror_night','rain','Rearview reflection opens film'),
(12,'city','dust','Title, reflective urban identity'),
(19.6,'A3','bokeh','Public opinions and wealthy circle'),
(25,'ref03','rain','Observe real people through rain-streaked glass'),
(33,'library','dust','Quiet thought before hook'),
(38.72,'A4','bokeh','Claims and mismatched receipts'),
(42.46,'A5','bokeh','Performative friendship for the camera'),
(45.76,'ref02','bokeh','Social mask comes down'),
(49.2,'gala','bokeh','MP studies those who talk big'),
(53.88,'A7','none','Wealth, bills and stress'),
(55.58,'A8','rain','Noise and social saturation'),
(58.98,'A9','none','MP quietly considers the contradiction'),
(65,'B1','rain','Pressure exposes unreliable friends'),
(69.16,'B2','none','Unsent letter and forgotten family'),
(70.86,'B3','none','Promises unfulfilled when care is needed'),
(72.68,'B4','bokeh','Pride and public self-image'),
(74.36,'B5','none','Performative street credibility online'),
(76.08,'B6','dust','Real honest work in the garage'),
(77.9,'B7','rain','Disrespect toward ordinary working people'),
(79.6,'B8','rain','Friends disappear when stakes rise'),
(81.32,'B9','none','Child waiting for absent family member'),
(82.94,'C1','dust','Faith compared with everyday actions'),
(84.7,'C2','none','Real cost of appearances'),
(88.38,'C3','none','Loyalty exchanged for money'),
(90.24,'C4','bokeh','Demanding respect for appearance'),
(93.76,'C5','dust','Mirrors and conflicting personalities'),
(95.42,'receipt','none','Hook: the paper trail contradicts claims'),
(98.32,'handshake','none','Business agreement hides a contradiction'),
(101.64,'F5','bokeh','A different face behind the mask'),
(105.24,'selfie','bokeh','Public performance and social media'),
(109.9,'C6','rain','Expensive appearance in ordinary surroundings'),
(112.94,'tear','none','Private cost of a smiling facade'),
(115,'sanctuary','dust','Quiet reflection')
,(121.38,'C7','bokeh','Expensive jewelry, troubled eyes'),
(125.02,'C8','dust','The price of climbing upward'),
(126.76,'C9','none','The ball does not reach its goal'),
(128.48,'D1','bokeh','Luxury party, peace lost'),
(130.32,'D2','none','Beauty treatment and hidden hurt'),
(131.8,'D3','none','A partner offers help; the woman hesitates'),
(133.54,'D4','rain','Private need for reassurance'),
(135.38,'D5','bokeh','Public smile, private tears'),
(137.16,'D6','none','Business arrangement that excludes a colleague'),
(140.62,'D7','none','Waiting together in difficult times'),
(142.28,'D8','dust','Choosing tangible help over comfort'),
(144.04,'D9','bokeh','Refusing to play the dishonest game'),
(147.66,'E1','dust','Michael and MP confront their reflections'),
(151.86,'E2','none','Success cannot fill emotional emptiness'),
(155.34,'E3','dust','Fear of taking a new step'),
(158.82,'E4','dust','A man below the empty throne'),
(160.08,'E5','none','Strength and loneliness'),
(162.3,'E6','none','Love that feels distant and cold'),
(164.38,'E7','rain','Remorse outside a church'),
(168.14,'E8','bokeh','Betrayal between friends'),
(171.6,'E9','rain','Cost of a life lost, represented respectfully'),
(175.5,'garage','dust','Solitude in a working garage'),
(178.28,'F1','none','Truth quietly spoken amid crowds'),
(180.14,'F2','rain','Everyone rushing past the window'),
(183.62,'letter','none','Words and tangible action'),
(185.42,'F4','bokeh','A prestigious party hides paper debts'),
(192.1,'gif_mask','none','Animated lowering of physical mask'),
(195.24,'mirror','none','Looking backward, seeing the truth'),
(198.42,'F6','bokeh','The lonely prosperous executive'),
(201.6,'F7','rain','Two protagonists remain calm amid chaos'),
(207.8,'dawn','dust','First light, moving beyond public noise'),
(215.76,'F8','rain','Observing and listening rather than performing'),
(222.86,'F9','dust','Two men walk toward a new chapter'),
(233.8666666667,'gif_receipt','none','Animated receipt: bridge to Chapter Four'),
(237.0666666667,'F3','bokeh','Diner conversation and next chapter reveal'),
]
frames=[round(t*30) for t,*_ in shots]+[7313]
assert frames[0]==0 and frames[4]==360 and frames[-3]==7016 and frames[-1]==7313
assert all(b>a for a,b in zip(frames,frames[1:]))
assert len(shots)==len(frames)-1
# Order 032 (Claude): owner reference scenes 3-01/3-02/3-03 cast into shots 1,2,6,10.
# Order 031 (Claude): lyrics_review.srt here is the OFFICIAL aligned film-clock SRT (Michael's wording, measured timing). Native 1920x1080 render.
s=(ROOT/'lyrics_review.srt').read_text()
def ms(t):
 h,m,ss,mmm=map(int,re.split('[:,]',t));return ((h*60+m)*60+ss)*1000+mmm
cues=[]
for block in re.split(r'\n\s*\n',s.strip()):
 lines=block.splitlines();a,b=map(ms,lines[1].split(' --> '));cues.append((a/1000,b/1000,'\n'.join(lines[2:])))
assert len(cues)==83
header='''[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
WrapStyle: 0
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lyric,DejaVu Sans,33,&H00F8F4EF,&H00FFFFFF,&H00110E0A,&H80110E0A,-1,0,0,0,100,100,0,0,1,2.8,1.5,2,96,96,53,1
Style: Gold,DejaVu Sans,35,&H0068D1F0,&H00FFFFFF,&H00110E0A,&H80110E0A,-1,0,0,0,100,100,0,0,1,2.8,1.5,2,96,96,53,1
Style: Dialogue,DejaVu Sans,29,&H00F8F6F0,&H00FFFFFF,&H24100F0B,&H24100F0B,-1,0,0,0,100,100,0,0,3,12,0,2,90,90,57,1
Style: Small,DejaVu Sans,21,&H0054C5E8,&H00FFFFFF,&H00100D09,&H00100D09,-1,0,0,0,100,100,3,0,1,1,0,5,50,50,0,1
Style: Title,DejaVu Serif,65,&H00F8F6EE,&H00FFFFFF,&H00100D09,&H00100D09,-1,0,0,0,100,100,1,0,1,1.5,1,5,60,60,0,1
Style: Credit,DejaVu Sans,25,&H00F8F6F0,&H00FFFFFF,&H00100D09,&H00100D09,0,0,0,0,100,100,1,0,1,1.5,0,5,60,60,0,1
Style: Next,DejaVu Serif,48,&H00FAF3DD,&H00FFFFFF,&H00100D09,&H00100D09,-1,0,0,0,100,100,1,0,1,2,0,5,70,70,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
def at(t):
 cs=max(0,round(t*100));return f'{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}'
def make_ass(i):
 a,b=frames[i]/30,frames[i+1]/30
 rows=[]
 def add(start,end,style,txt):
  aa=max(start,a);bb=min(end,b)
  if bb-aa>.004: rows.append(f'Dialogue: 0,{at(aa-a)},{at(bb-a)},{style},,0,0,0,,{txt}')
 for st,en,t in cues:
  norm=t.lower().rstrip(' .')
  style='Gold' if norm in ['i can’t tell','(i can’t tell)','i can’t tell.','i just nod like— i can’t tell','words don’t weigh what actions owe'] else 'Lyric'
  add(st,en,style,t.replace('\n',r'\N'))
 add(.20,3.15,'Small',r'{\pos(640,252)\fad(250,180)}MCLEARN MEDIA PRESENTS')
 add(.20,3.15,'Title',r'{\pos(640,324)\fad(250,180)}THE WEIGHT OF TRUTH')
 add(.20,3.15,'Credit',r'{\pos(640,391)\fad(250,180)}CHAPTER THREE')
 add(3.2,6.2,'Dialogue',r'{\c&H54C5E8&}MICHAEL{\c&H00F8F6F0&}\NEverybody swears they’re solid when the lights are on.')
 add(6.6,9.8,'Dialogue',r'{\c&H54C5E8&}MP{\c&H00F8F6F0&}\NThen I look at the ledger — and I can’t tell.')
 add(12.2,19.2,'Small',r'{\an7\pos(75,76)\fad(250,400)}CHAPTER THREE')
 add(12.2,19.2,'Title',r'{\an7\pos(70,108)\fad(250,400)}I CAN’T TELL')
 add(12.2,19.2,'Credit',r'{\an7\pos(75,201)\fad(250,400)}REMASTERED x2')
 add(12.2,19.2,'Credit',r'{\an7\pos(75,237)\fad(250,400)}Michael McLaurin and MP')
 add(237.15,243.68,'Small',r'{\pos(640,192)\fad(350,400)}TO BE CONTINUED')
 add(237.15,243.68,'Next',r'{\pos(640,282)\fad(350,400)}WORDS DON’T WEIGH\NWHAT ACTIONS OWE')
 add(237.15,243.68,'Credit',r'{\pos(640,400)\fad(350,400)}KEEP THE RECEIPT  •  CHAPTER FOUR')
 add(237.15,243.68,'Credit',r'{\pos(640,554)\fad(350,400)}Michael McLaurin and MP  |  McLearn Media')
 p=SEG/f'{i:03d}.ass'
 if not p.exists():p.write_text(header+'\n'.join(rows)+'\n',encoding='utf-8')
 return p
def render(i):
 a,b=frames[i:i+2];n=b-a;t,name,fx,meaning=shots[i]
 ass=make_ass(i);dst=SEG/f'{i:03d}.mp4'
 if dst.exists():return
 args=['ffmpeg','-nostdin','-v','error','-n','-filter_threads','1','-filter_complex_threads','1']
 if name.startswith('gif_'):
  g=PLATES/(name+'.gif')
  # Generated frame animations are independent moving subjects, not pans. Fill using crop and smooth blended interpolation.
  args+=['-ignore_loop','1','-i',str(g)]
  # vertically track subject into frame; use crop through center and pan as mask descends
  base="fps=30,scale=1920:1920:flags=lanczos,crop=1920:1080:0:'min(840,180+270*t)',setsar=1,tpad=stop_mode=clone:stop_duration=1"
 else:
  args+=['-i',str(PLATES/(name+'.jpg'))]
  # Smooth camera motion, direction changes by shot. Use slight pull-backs, lateral traverses and push-ins.
  q=i%5
  z0,z1=[(1.015,1.085),(1.09,1.03),(1.075,1.105),(1.045,1.105),(1.08,1.02)][q]
  if i in (1,2): z0,z1=(1.10,1.16); ax0=ax1=.30 if i==1 else .72
  elif q==2:ax0,ax1=.20,.76
  elif q==3:ax0,ax1=.75,.26
  else:ax0,ax1=.50,.50
  den=max(1,n-1)
  # sine eased motion reduces sudden speed changes.
  e=f'(1-cos(PI*on/{den}))/2'
  base=f"scale=2880:1620:force_original_aspect_ratio=increase:flags=lanczos:out_range=tv,crop=2880:1620,format=yuv420p,zoompan=z='{z0}+({z1-z0})*{e}':x='(iw-iw/zoom)*({ax0}+({ax1-ax0})*{e})':y='(ih-ih/zoom)*0.5':d={n}:s=1920x1080:fps=30,setsar=1"
 if i==0:base+=',eq=brightness=-0.17'
 if i==4:base+=',eq=brightness=-0.08'
 if i==len(shots)-1:base+=',eq=brightness=-0.24'
 if fx!='none':
  args+=['-stream_loop','-1','-i',str(FX/(fx+'.mp4'))]
  graph=f'[0:v]{base}[bg];[1:v]scale=1920:1080,setsar=1,format=yuv420p[fx];[bg][fx]blend=all_mode=screen:all_opacity={0.20 if fx=="rain" else 0.14 if fx=="dust" else 0.18}:shortest=1,ass={ass},format=yuv420p[v]'
  args+=['-filter_complex',graph,'-map','[v]']
 else:args+=['-vf',base+f',ass={ass},scale=in_range=auto:out_range=tv,format=yuv420p']
 args+=['-frames:v',str(n),'-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-profile:v','main','-level','4.0','-color_range','tv','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-g','60','-video_track_timescale','90000',str(dst)]
 sp.run(args,check=True)
 print(f'{i+1}/{len(shots)} {name} {n} frames / {fx}',flush=True)
def main():
 if (OUT/'MP_Ch3_I_Cant_Tell_71shot_REFCAST_OFFICIAL_LYRICS_16x9_1080p.mp4').exists(): raise SystemExit('Refusing to overwrite output')
 print('Shot count:',len(shots),'new images:',len([n for _,n,*_ in shots if re.fullmatch('[A-F][1-9]',n)]),flush=True)
 # Render independent scenes, then concatenate without recompressing picture or the verified AAC soundtrack.
 with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(render,range(len(shots))))
 (ROOT/'concat.txt').write_text(''.join(f"file 'segments/{i:03d}.mp4'\n" for i in range(len(shots))))
 info=[{'index':i,'start_frame':frames[i],'end_frame':frames[i+1],'plate':name,'effect':fx,'description':story} for i,(_,name,fx,story) in enumerate(shots)]
 (ROOT/'timeline.json').write_text(json.dumps({'fps':30,'total_frames':7313,'caption_cues':83,'shots':info},indent=2))
 dst=OUT/'MP_Ch3_I_Cant_Tell_71shot_REFCAST_OFFICIAL_LYRICS_16x9_1080p.mp4'
 sp.run(['ffmpeg','-nostdin','-v','error','-n','-f','concat','-safe','0','-i',str(ROOT/'concat.txt'),'-i',str(reference),'-map','0:v','-map','1:a:0','-c','copy','-movflags','+faststart','-metadata','title=I Can’t Tell (Remastered x2) — Chapter Three: Cinematic Upgrade','-metadata','artist=Michael McLaurin and MP','-metadata','publisher=McLearn Media',str(dst)],check=True)
 print('FINISHED',dst,flush=True)
if __name__=='__main__':main()
