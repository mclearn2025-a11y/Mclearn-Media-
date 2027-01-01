import sys, importlib.util, os as _os
# Catalog counts and course status are generated from learn/courses/*.json and evidence.json (see catalog.py).
_spec=importlib.util.spec_from_file_location('catalog', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'catalog.py'))
_cat=importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_cat)
_here=_os.path.dirname(_os.path.abspath(__file__))
_spec2=importlib.util.spec_from_file_location('primer_layer', _os.path.join(_here,'primer_layer.py')); _pl=importlib.util.module_from_spec(_spec2); _spec2.loader.exec_module(_pl)
catalog=_pl.js(_here, _os.path.join(_here,'..','..','..','learn'))+_cat.js(_os.path.join(_here,'..','..','..','learn'), _here)
sh=open('shell.html').read()
def mathtext():
    import json
    return 'const MH_TEXT='+json.dumps(open('math-help-1.txt').read()+open('math-help-2.txt').read(),ensure_ascii=False)+',MH_VIZ='+json.dumps(open('math-viz.txt').read(),ensure_ascii=False)+';\n'
def trusted():
    import json; d={}
    for l in open('trusted.txt',encoding='utf-8'):
        if l.strip() and l[0]!='#':
            ids,t,org,u=[x.strip() for x in l.split(' | ')]; assert u.startswith('https://') and __import__('re').match(r'https://[\w.-]+\.gov/',u),u
            for k in ids.split(): d.setdefault(k,[]).append([t,org,u])
    return json.dumps(d,ensure_ascii=False)
data=open('proto/courses.js').read()+"\n"+open('data.js').read()+"\n"+catalog+open('app.js').read().replace('/*EXAM*/', open('exam.js').read()).replace('/*DEVICE*/', '\n'.join((mathtext() if f=='mathhelp.js' else 'const SD_LINES='+__import__('json').dumps(open('schoolday.txt').read(),ensure_ascii=False)+';\n' if f=='schoolday.js' else 'const HTES_TEXT='+__import__('json').dumps(open('health-terms-es.txt').read(),ensure_ascii=False)+';\n' if f=='manualses.js' else 'const SW_TEXT='+__import__('json').dumps(open('story-words.txt').read(),ensure_ascii=False)+';\n' if f=='story.js' else 'const PL_TEXT='+__import__('json').dumps(open('prompt-library.txt').read(),ensure_ascii=False)+';\n' if f=='promptlab.js' else 'const BOARD_TEXT='+__import__('json').dumps(open('k1-boards.txt').read(),ensure_ascii=False)+';\n' if f=='boards.js' else 'const KP_TRUSTED='+trusted()+';\n' if f=='k12plus.js' else '')+open(f).read() for f in ['px-data.js','px.js','device.js','clearvoice.js','voice-studio.js','charts.js','help.js','coach.js','professor.js','info.js','science.js','quality.js','i18n.js','tutor.js','media.js','intro.js','cloud.js','social.js','district.js','pack.js','classkit.js','records.js','rewards.js','greet.js','homeschool.js','finance.js','cert.js','instructor.js','guide.js','prices.js','art.js','report.js','roadmap.js','aids.js','mastery.js','lessontest.js','review.js','verify.js','offline.js','rest.js','campus.js','enroll.js','studygroups.js','states.js','blackhistory.js','games.js','reading.js','pictures.js','teach.js','lessonvideo.js','helpdesk.js','walkfix.js','structure.js','languages.js','k12math.js','k12math2.js','k12ela.js','k12ela2.js','k12.js','viz.js','story.js','boards.js','mathhelp.js','explain.js','k12spell.js','k12sci.js','k12soc.js','k12video.js','k12plus.js','k12gamedata.js','k12games.js','k12tests-data.js','gatekit.js','k12test.js','gate.js','k12class.js','plans.js','brand.js','classroom.js','civil.js','careerquiz.js','jobs.js','resume.js','excellence.js','media-excellence.js','writing.js','manuals.js','room.js','promptlab.js','kidworld.js','schoolday.js','gradesdata.js','grades.js','qvoice.js','thinkgym.js','manualses.js','wellcenter.js','intro-pathways.js','intro-class-links.js'] if __import__('os').path.exists(f)))
css=open('style.css').read()
if __import__('os').path.exists('premium.css'):
    prem=open('premium.css').read()+('\n'+open('y28.css').read() if __import__('os').path.exists('y28.css') else '')+('\n'+open('enroll.css').read() if __import__('os').path.exists('enroll.css') else '')+('\n'+open('studygroups.css').read() if __import__('os').path.exists('studygroups.css') else '')+('\n'+open('helpdesk.css').read() if __import__('os').path.exists('helpdesk.css') else '')+('\n'+open('pictures.css').read() if __import__('os').path.exists('pictures.css') else '')+('\n'+open('games.css').read() if __import__('os').path.exists('games.css') else '')+('\n'+open('reading.css').read() if __import__('os').path.exists('reading.css') else '')+('\n'+open('walkfix.css').read() if __import__('os').path.exists('walkfix.css') else '')+('\n'+open('structure.css').read() if __import__('os').path.exists('structure.css') else '')+('\n'+open('languages.css').read() if __import__('os').path.exists('languages.css') else '')+('\n'+open('plans.css').read() if __import__('os').path.exists('plans.css') else '')+('\n'+open('brand.css').read() if __import__('os').path.exists('brand.css') else '')+('\n'+open('classroom.css').read() if __import__('os').path.exists('classroom.css') else '')+('\n'+open('k12.css').read()+'\n'+open('k12plus.css').read() if __import__('os').path.exists('k12.css') else ''); prem += '\n' + open('excellence.css').read() if _os.path.exists('excellence.css') else ''; prem += '\n' + open('explain.css').read() if _os.path.exists('explain.css') else ''; prem += '\n' + open('jobs.css').read() if _os.path.exists('jobs.css') else ''; mk='/* ===== ACCESSIBILITY'
    prem+='\n'+open('room.css').read()+'\n'+open('promptlab.css').read()+'\n'+open('thinkgym.css').read()+'\n'+open('wellcenter.css').read()+'\n'+open('kidworld.css').read()+'\n'+open('schoolday.css').read()+'\n'+open('viz.css').read()+'\n'+open('campus.css').read()+'\n'+open('scene.css').read()
    css=css.replace(mk,prem+'\n'+mk,1) if mk in css else css+'\n'+prem
# The app script ships as its own file, app-<hash>.js, next to the page. The hash in the name changes with
# every change, so browsers and the offline cache never mix an old script with a new page. Old copies are removed
# and learn/sw.js is pointed at the new file. Pass --inline to build a single self-contained page instead.
import hashlib, os, re, glob
if '/*RRDATA*/' in data: data=data.replace('/*RRDATA*/{}', __import__('json').dumps(__import__('json').load(open('reading/books.json', encoding='utf-8')), ensure_ascii=False, separators=(',',':')).replace('</', '<\\/'), 1)
js='"use strict";\n'+data
if '--inline' in sys.argv:
    out=sh.replace('/*CSS*/',css).replace('/*DATA*/',data)
else:
    name='app-'+hashlib.sha256(js.encode('utf-8')).hexdigest()[:12]+'.js'
    d=os.path.dirname(os.path.abspath(sys.argv[1]))
    out=re.sub(r'<script>\s*"use strict";\s*/\*DATA\*/\s*</script>', '<script src="'+name+'"></script>', sh.replace('/*CSS*/',css))
    assert name in out, 'shell.html must end with the /*DATA*/ script block'
    for old in glob.glob(os.path.join(d,'app-*.js')):
        if os.path.basename(old)!=name: os.remove(old)
    open(os.path.join(d,name),'w').write(js)
    sw=os.path.join(d,'sw.js')
    if os.path.exists(sw):
        t=open(sw).read()
        t2=re.sub(r'"\./app-[0-9a-f]+\.js"', '"./'+name+'"', t) if re.search(r'"\./app-[0-9a-f]+\.js"', t) else t.replace('"./index.html", ', '"./index.html", "./'+name+'", ',1)
        if t2!=t: open(sw,'w').write(t2)
# The Kids page uses the same teaching pictures.
if '--inline' not in sys.argv: _pd=os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'pics'); os.makedirs(_pd,exist_ok=True); open(os.path.join(_pd,'px.js'),'w').write(open('px-data.js').read()+open('px.js').read())
open(sys.argv[1],'w').write(out)
print(len(out))
# The McLearn front page (welcome.html) is rebuilt next to the app so its course counts always match.
if '--inline' not in sys.argv and os.path.exists(os.path.join(_here,'welcome.py')):
    _ws=importlib.util.spec_from_file_location('welcome', os.path.join(_here,'welcome.py')); _w=importlib.util.module_from_spec(_ws); _ws.loader.exec_module(_w)
    _w.build(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'welcome.html'))
