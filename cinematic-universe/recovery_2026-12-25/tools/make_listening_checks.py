import json,subprocess
C3,C1=json.load(open('caps.json')); T=lambda s:f'{int(s//3600)}:{int(s//60)%60:02d}:{s%60:05.2f}'; mk=lambda s:f'{int(s//60)}:{int(s%60):02d}'
HEAD='''[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: L,Inter,60,&H00F0F0F4,&H0,&H0,&H0,1,0,0,0,100,100,0,0,1,0,0,5,60,60,20,1
Style: T,Inter,40,&H0060C0E8,&H0,&H0,&H0,1,0,0,0,100,100,0,0,1,0,0,8,60,60,40,1
Style: N,Inter,34,&H00C8C8D0,&H0,&H0,&H0,0,0,0,0,100,100,0,0,1,0,0,2,60,60,50,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
ev=lambda a,b,s,t:f'Dialogue: 0,{T(a)},{T(b)},{s},,0,0,0,,{t}\n'
def render(ass,audio,dur,out): open('x.ass','w').write(ass); subprocess.run(['ffmpeg','-v','error','-n','-f','lavfi','-i',f'color=c=0x0b0b12:s=1280x720:r=15:d={dur}','-i',audio,'-vf','ass=x.ass','-c:v','libx264','-preset','veryfast','-crf','24','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-t',str(dur),'-movflags','+faststart',out],check=True)
def full(C,off,audio,dur,title,out):
    s=HEAD+ev(0,dur,'T',title); 
    for k in range(int(dur)): s+=ev(k,k+1,'N',f'Final video time {mk(k+off)}')
    for i,c in enumerate(C,1):
        a,b=c['start']-off,c['end']-off
        if a<dur: s+=ev(max(0,a),min(dur,b),'L',c['t']+(r'\N{\fs30\c&H60C0E8&}CHECK: '+c['flag'].split(': ')[-1].split(' (')[0].lower() if 'FLAG' in c['flag'] or 'REVIEW' in c['flag'] else ''))
    render(s,audio,dur,out)
#full(C3,12,'../drive/i-cant-tell-use.mp3',221.8,"I Can't Tell - caption listening check",'../out/ICT_Listening_Check_Full_Song.mp4')
#full(C1,9,'wgyb44.wav',300.8,'Who Got Your Back? - caption listening check','../out/WGYB_Listening_Check_Full_Song.mp4')
S=[('0:12 - 0:19',0,7.4,'"Yeah..."','CUT: no clear word found'),('0:12 - 0:19',0,7.4,'"Uh..."','CUT: no clear word found'),('1:04 - 1:09',51.5,57.5,'"Look-"','CUT: not found'),('2:00 - 2:05',107.5,113.2,'"Yeah..." before verse 2','CUT: held note only'),
('2:20 - 2:25',128.4,133,'"Or sacrifice comfort for faith"','KEEP words, please confirm'),('2:57 - 3:02',166,170,'"This world loud, truth whispered low"','KEEP words, please confirm'),
('0:58 - 1:05',47,53.2,'Second "I just nod like, I can\'t tell"','KEEP: heard'),('1:54 - 2:01',102.8,109,'Second "I just nod like, I can\'t tell"','KEEP: heard'),('3:25 - 3:36',193.3,204,'Second "I just nod..." and one more "I can\'t tell"','KEEP: both heard')]
S=[S[0]]+S[2:]; S[0]=('0:12 - 0:19',0,7.4,'"Yeah... Uh..."','CUT: no clear word found'); lab=['1','2','3','4','5','6','7','8-9']
s=HEAD; t=0; fl=[]
for (w,a,b,q,f),n in zip(S,lab):
    d=b-a+2.5; s+=ev(t,t+d,'T',f'ITEM {n} OF 9   |   final video {w}')+ev(t,t+d,'L',q)+ev(t,t+d,'N',f'Claude suggests {f}'); fl.append((a,b,t)); t+=d
N=len(fl); fc=f'[0:a]asplit={N}'+''.join(f'[i{i}]' for i in range(N))+';'+''.join(f'[i{i}]atrim={a}:{b},asetpts=PTS-STARTPTS,adelay=1500:all=1,apad=whole_dur={b-a+2.5}[a{i}];' for i,(a,b,_) in enumerate(fl))+''.join(f'[a{i}]' for i in range(len(fl)))+f'concat=n={len(fl)}:v=0:a=1[o]'
subprocess.run(['ffmpeg','-v','error','-y','-i','song44.wav','-filter_complex',fc,'-map','[o]','spots.wav'],check=True); render(s,'spots.wav',round(t,2),'../out/ICT_Nine_Spots_Listening_Check.mp4')
