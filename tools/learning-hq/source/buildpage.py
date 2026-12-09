import sys
sh=open('shell.html').read()
data=open('proto/courses.js').read()+"\n"+open('data.js').read()+"\n"+open('app.js').read().replace('/*EXAM*/', open('exam.js').read()).replace('/*DEVICE*/', '\n'.join(open(f).read() for f in ['device.js','charts.js','help.js','coach.js','professor.js','info.js','science.js','quality.js','i18n.js','tutor.js','media.js','intro.js','cloud.js','social.js','district.js','pack.js','classkit.js','records.js','rewards.js','cert.js','instructor.js','guide.js','prices.js','art.js','report.js','roadmap.js'] if __import__('os').path.exists(f)))
css=open('style.css').read()
if __import__('os').path.exists('premium.css'):
    prem=open('premium.css').read(); mk='/* ===== ACCESSIBILITY'
    css=css.replace(mk,prem+'\n'+mk,1) if mk in css else css+'\n'+prem
out=sh.replace('/*CSS*/',css).replace('/*DATA*/',data)
open(sys.argv[1],'w').write(out)
print(len(out))
