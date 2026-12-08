import sys
sh=open('shell.html').read()
data=open('proto/courses.js').read()+"\n"+open('data.js').read()+"\n"+open('app.js').read().replace('/*EXAM*/', open('exam.js').read()).replace('/*DEVICE*/', '\n'.join(open(f).read() for f in ['device.js','help.js','coach.js','professor.js','info.js','science.js','quality.js','i18n.js','tutor.js','media.js','cloud.js','social.js','cert.js','guide.js'] if __import__('os').path.exists(f)))
out=sh.replace('/*CSS*/',open('style.css').read()).replace('/*DATA*/',data)
open(sys.argv[1],'w').write(out)
print(len(out))
