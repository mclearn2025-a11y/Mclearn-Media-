#!/usr/bin/env python3
"""Writes source/px-data.js: which real photo, turning 3-D model and moving picture stands for each emoji.
Run after adding pictures to learn/pics/. A photo is added by dropping <key>.jpg in learn/pics/photo and a line in photo-credits.tsv."""
import json,os,re
H=os.path.dirname(os.path.abspath(__file__));L=os.path.join(H,'..','..','..','learn','pics')
info=json.load(open(os.path.join(H,'emoji-info.json')))
D='''🧮 abacus|🔤 abc|🔠 abc|🚑 ambulance|🍎 apple|🎒 backpack|⚽ ball|🎈 balloon|🍌 banana|🏚️ barn|🦇 bat|🛏️ bed|🐝 bee|🚲 bike|🛶 boat|📖 book|📚 books|📦 box|🍞 bread|🐛 bug|🚌 bus|🎂 cake|🧢 cap|🚗 car|🥕 carrot|🐱 cat|🐈 cat|📎 clip|⏰ clock|🪙 coin|🧭 compass|🍪 cookie|🐄 cow|🖍️ crayon|🌸 daisy|🎲 dice|🐶 dog|🐕 dog|🍩 donut|🦆 duck|🐘 elephant|🌀 fan|🚒 firetruck|🐟 fish|🧪 flask|🦊 fox|🐸 frog|🎁 gift|🌎 globe|🌍 globe|🎩 hat|❤️ heart|🐔 hen|🐎 horse|🏠 house|🍦 ice_cream|🪁 kite|🐞 ladybug|🚦 light|🧲 magnet|📬 mailbox|🗺️ map|🥛 milk|🐒 monkey|🐵 monkey|🌙 moon|🐭 mouse|🐁 mouse|🐀 mouse|🪺 nest|🥅 net|🔢 num|🖊️ pen|✏️ pencil|🐷 pig|🐖 pig|🌲 pine|🍕 pizza|🚓 police|🎃 pumpkin|🚀 rocket|🪢 rope|🏫 school|🐑 sheep|🚢 ship|🐍 snake|⛄ snowman|🧼 soap|🧦 sock|⭐ star|🛑 stop|☀️ sun|🚙 van|🧸 teddy|🔟 ten|🚜 tractor|🚂 train|🗑️ trash|🌳 tree|🚚 truck|🐢 turtle|🚐 suv|🍉 watermelon|🕸️ web|🔵 sphere|🧀 cheese|☕ cup'''
three=dict(x.rsplit(' ',1) for x in D.split('|'))
P='''🐱 cat|🐈 cat|🌸 flower|🚀 rocket|☕ coffee|🧑‍🚀 astronaut|🌌 galaxies'''
f=os.path.join(H,'photos.txt')
photo=dict(l.split()[:2] for l in open(f,encoding='utf-8') if l.strip() and l[0]!='#') if os.path.exists(f) else {}
out={}
clips={'emoji':{},'skills':{}}; cf=os.path.join(H,'clips.txt')
if os.path.exists(cf):
    for l in open(cf,encoding='utf-8'):
        if l.strip() and l[0]!='#':
            key,uses,title=[x.strip() for x in l.split(' | ')]; assert os.path.exists(os.path.join(L,'..','clips',key+'.mp4')),key
            for u in uses.split(): (clips['skills'].__setitem__(u,[key,title]) if re.fullmatch(r'[a-z]\w+',u) else clips['emoji'].__setitem__(u,key))
for e,k,n,T,_ in info:
    if e=='📎': k=''
    out[e]=[k,n if k else 0,round(T/1000,2) if n>1 else 0,three.get(e,''),photo.get(e,'')]
for d in (three,photo):
    for e in d: out.setdefault(e,['',0,0,three.get(e,''),photo.get(e,'')])
bad=[]
for e,(m,n,t,d,p) in out.items():
    for a in ([f'm/{m}.webp',f's/{m}.webp'] if m else [])+([f'3d/{d}.webp'] if d else [])+([f'photo/{p}.jpg'] if p else []):
        if not os.path.exists(os.path.join(L,a)): bad.append((e,a))
assert not bad,bad
open(os.path.join(H,'..','source','px-data.js'),'w',encoding='utf-8').write('/* Made by tools/learning-hq/pics/build.py. emoji: [moving picture, frames, seconds, 3-D model, photo] */\nconst PX_MAP = '+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\nconst PX_CLIPS = '+json.dumps(clips,ensure_ascii=False)+';\n')
print(len(out),'pictures;',len(three),'with a 3-D model;',sum(1 for v in out.values() if v[1]>1),'moving;',len(photo),'with a photo')
