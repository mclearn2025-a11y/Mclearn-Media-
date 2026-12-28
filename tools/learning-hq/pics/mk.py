import json,glob,os
N='models3d/np/netforge-asset-library-files-0.2.0/package/library/lowpoly/';K='models3d/np/cortico-world-coo-room-3d-1.2.2/'
def f(n):
    g=[x for x in glob.glob('models3d/free*/**/*.glb',recursive=True) if os.path.basename(x)==n+'.glb'];return g[0]
def k(n): return [x for x in glob.glob('models3d/np/cortico*/**/*.glb',recursive=True) if os.path.basename(x)==n+'.glb'][0]
L=[]
for a in 'apple van frog bat carrot pizza cheese ice_cream donut watermelon pumpkin tractor'.split(): L.append([a,N+a+'.glb'])
for a,b in dict(dog='shiba',fox='fox',car='sedan',suv='suv_luxury',cake='cake',truck='truck',firetruck='firetruck',police='police_car',ambulance='ambulance').items(): L.append([a,N+b+'.glb'])
for a,b in dict(pig='low-poly-farm-pig',cow='low-poly-dairy-cow',horse='low-poly-white-horse',sheep='low-poly-woolly-sheep',boat='pirate-rowboat',barn='low-poly-red-barn',train='steam-locomotive-train',snowman='snowman-with-top-hat',compass='survival-pocket-compass').items(): L.append([a,f(b)])
for a,b in dict(bed='bedDouble',books='books',desk='desk').items(): L.append([a,k(b)])
import re
for s in re.findall(r"^([a-z]+)\(\)\{",open('shapes.js').read()+open('more.js').read(),re.M)+['sphere','cone','cylinder','pyramid']: L.append([s,'shape:'+s])
Y={**{k:-.75 for k in 'van car suv truck firetruck police ambulance tractor train cow horse sheep pig dog fox boat'.split()}}
for x in L: x.append({'y0':Y[x[0]]} if x[0] in Y else {})
SW='cookie coin star moon kite stop clock map heart magnet web daisy abacus sock book num abc ten sun net pizza donut clip'.split()
for x in L:
    if x[0] in SW: x[2]['swing']=1
json.dump(L,open('list.json','w'));print(len(L))
