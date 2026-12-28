# joins the frames of each model into one 8x5 picture sheet (webp, clear background)
import glob,os,json
from PIL import Image
S=208;out='/home/claude/pics/lib/3d';os.makedirs(out,exist_ok=True);t=0
import sys
for k,*_ in json.load(open(sys.argv[1] if len(sys.argv)>1 else 'list.json')):
    sh=Image.new('RGBA',(S*8,S*5))
    for i in range(40): sh.paste(Image.open(f'/home/claude/pics/frames/{k}-{i:02d}.png').resize((S,S),Image.LANCZOS),(i%8*S,i//8*S))
    f=f'{out}/{k}.webp'; sh.save(f,quality=74,alpha_quality=80,method=5); t+=os.path.getsize(f)
print(t/1e6,'MB')
