import sys
sh=open('shell.html').read()
data=open('proto/courses.js').read()+"\n"+open('data.js').read()+"\n"+open('app.js').read().replace('/*EXAM*/', open('exam.js').read()).replace('/*DEVICE*/', open('device.js').read() + '\n' + open('help.js').read())
out=sh.replace('/*CSS*/',open('style.css').read()).replace('/*DATA*/',data)
open(sys.argv[1],'w').write(out)
print(len(out))
