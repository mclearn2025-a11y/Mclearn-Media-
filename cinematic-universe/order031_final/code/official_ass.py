"""Build an ASS lyric layer from an OFFICIAL caption SRT (McLearn Media, Order 031).
Usage: python3 official_ass.py captions.srt shape(16x9|9x16) out.ass [--titles template.ass] [--hook REGEX] [--offset SEC] [--lyric-y N --hook-y N]
- Keeps the house style (Inter lyric, gold Anton hook lines).
- --titles copies ONLY the title/brand events from an existing layer (no old lyric lines).
- Never adds a line that is not in the SRT."""
import re,sys,argparse
ap=argparse.ArgumentParser();ap.add_argument('srt');ap.add_argument('shape');ap.add_argument('out')
ap.add_argument('--titles');ap.add_argument('--hook',default=r"words don.t weigh what actions owe|i can.t tell")
ap.add_argument('--offset',type=float,default=0.0);ap.add_argument('--lyric-y',type=int);ap.add_argument('--hook-y',type=int)
a=ap.parse_args()
W,H=(1920,1080) if a.shape=='16x9' else (1080,1920)
ly=a.lyric_y or (930 if a.shape=='16x9' else 1480); hy=a.hook_y or (ly-25)
lsz,hsz,mg=(54,96,160) if a.shape=='16x9' else (58,100,90)
head=f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lyric,Inter SemiBold,{lsz},&H00D5E8F2,&H00D5E8F2,&H96000000,&H00000000,0,0,0,0,100,100,0.5,0,1,3,1,5,{mg},{mg},0,1
Style: Hook,Anton,{hsz},&H004AA2C9,&H004AA2C9,&H96000000,&H00000000,0,0,0,0,100,100,2,0,1,3,1,5,{mg-40},{mg-40},0,1
Style: Brand,Inter SemiBold,24,&H804AA2C9,&H804AA2C9,&H00000000,&H00000000,0,0,0,0,100,100,6,0,1,0,0,7,0,0,0,1
Style: Kicker,Inter SemiBold,32,&H004AA2C9,&H004AA2C9,&H00000000,&H00000000,0,0,0,0,100,100,8,0,1,0,0,5,0,0,0,1
Style: Big,Anton,150,&H00F2F2F7,&H00F2F2F7,&H96000000,&H00000000,0,0,0,0,100,100,3,0,1,2,0,5,40,40,0,1
Style: Sub,Lora,48,&H00C8C2B6,&H00C8C2B6,&H96000000,&H00000000,0,0,0,0,100,100,0.5,0,1,2,0,5,60,60,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def t2s(h,m,s,ms): return int(h)*3600+int(m)*60+int(s)+int(ms)/1000
def s2a(t): t=max(t,0);h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h}:{m:02d}:{s:05.2f}"
ev=[]
if a.titles:
    for l in open(a.titles,encoding='utf-8'):
        if l.startswith('Dialogue:') and l.split(',')[3] in ('Brand','Kicker','Big','Sub'): ev.append(l.rstrip('\n'))
cues=re.findall(r'(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)\n(.+?)(?:\n\n|\n*$)',open(a.srt,encoding='utf-8').read(),re.S)
hook=re.compile(a.hook,re.I);n=0
for c in cues:
    s=t2s(*c[0:4])+a.offset;e=t2s(*c[4:8])+a.offset;txt=c[8].strip().replace('\n','\\N')
    st='Hook' if hook.search(txt.replace('’',"'")) and len(txt)<48 else 'Lyric';y=hy if st=='Hook' else ly
    ev.append(f"Dialogue: 1,{s2a(s)},{s2a(e)},{st},,0,0,0,,{{\\pos({W//2},{y})\\blur1.2\\fad(140,200)}}{txt}");n+=1
open(a.out,'w',encoding='utf-8').write(head+'\n'.join(ev)+'\n')
print(a.out,'lyric lines',n,'title/brand events',len(ev)-n)
