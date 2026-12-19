"""One-time integration of the generated course data into existing source. Safe on the pinned baseline."""
import json, re
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
SRC=ROOT/'tools/learning-hq/source'
# ROOT above refers to project; check using expected file.
assert (SRC/'buildpage.py').is_file(),ROOT
def read(n): return (SRC/n).read_text()
def update(n,old,new):
    s=read(n)
    if old not in s: raise RuntimeError(f'Missing integration anchor: {n}: {old[:80]}')
    (SRC/n).write_text(s.replace(old,new,1))
def replace_all(n,old,new):
    s=read(n);(SRC/n).write_text(s.replace(old,new))
data=[json.loads(p.read_text()) for p in sorted((ROOT/'learn/courses').glob('*.json'))]
primers=[x for x in data if x.get('format')=='career-primer']
assert len(primers)==42,len(primers)
cats={'health':'Healthcare career foundations','technology':'Technology career foundations','trades':'Trade career foundations'}
listings=[]
for d in primers:
    lid=d['units'][0]['lessons'][0]
    listings.append(dict(id=d['id'],division='original',category=cats[d['academy']],title=d['title'],
        description=d['description'],tagline=d['tagline'],level='Beginner',duration=1,format='career-primer',academy=d['academy'],
        tags=['career',d['academy'],'healthcare' if d['academy']=='health' else d['academy']],
        lessons=[{'title':lid['title'],'content':lid['content'],'objective':lid['objective']}]))
p=SRC/'proto/courses.js'; s=p.read_text(); assert 'CAREER_FOUNDATIONS_RELEASE' not in s
# Append to original array without changing original entries or progress order.
s+='\n// CAREER_FOUNDATIONS_RELEASE: scoped short courses, not full training programs.\ncourses.push(...'+json.dumps(listings,ensure_ascii=False,indent=2)+');\n'
p.write_text(s)
update('app.js','  medterm:1\n};','  medterm:1,\n'+',\n'.join('  '+d['id']+':1' for d in primers)+'\n};')
update('app.js','<span class="tag orig">Complete course</span>','<span class="tag orig">\''+" + (c.format === 'career-primer' ? 'Career foundation' : 'Full course') + "+'\'</span>')
# Fix dynamically accurate practice button (even the 3-item foundation).
update('app.js','data-n="5">Quick 5</button>','data-n="${Math.min(5,c.questions.length)}">Quick ${Math.min(5,c.questions.length)}</button>')
update('app.js','data: S','data: S') if 'data: S' in read('app.js') else None
# Prevent outdated/invalid hashes from throwing an unhelpful top-level router error.
update('app.js',"const h = decodeURIComponent(location.hash.slice(1)) || 'home';","let h; try { h = decodeURIComponent(location.hash.slice(1)) || 'home'; } catch (_) { h = location.hash.slice(1) || 'home'; }")
# Asynchronous load failure must never overwrite a newer screen following navigation.
update('app.js',"const p = ensureFull(c); if (p) p.then(() => render(), () => { $('#main').innerHTML", "const requestedHash = location.hash; const p = ensureFull(c); if (p) p.then(() => { if (location.hash === requestedHash) render(); }, () => { if (location.hash !== requestedHash) return; $('#main').innerHTML")
# Keep learner progress when opening original versions: no changes to COURSE_VERSIONS existing entries.
# Honest status presentation for the new foundations.
update('verify.js',"'Preview':'Content is complete and checked by McLearn, but no documented outside review has been recorded yet.'","'Preview':'Learning content is available, but no documented outside review has been recorded yet.'")
# Attach academy metadata to school source for welcome page generator.
health=[d['id'] for d in primers if d['academy']=='health']
trade=[d['id'] for d in primers if d['academy']=='trades']
tech=[d['id'] for d in primers if d['academy']=='technology']
jsarr=lambda a: ', '.join("'"+x+"'" for x in a)
update('campus.js',"ids:['medterm', 'cna']","ids:['medterm', 'cna', "+jsarr(health)+"]")
update('campus.js',"ids:['jobsite_safety', 'carpentry', 'electrician', 'plumbing', 'hvac']","ids:['jobsite_safety', 'carpentry', 'electrician', 'plumbing', 'hvac', "+jsarr(trade)+"]")
update('campus.js',"{id:'family', icon:'family'", "{id:'technology', icon:'tools', tint:'s-prep', name:['Technology and Digital Careers','Tecnología y carreras digitales'],\n    blurb:['IT support, networking, cybersecurity, data, software, cloud and project foundations. Short career courses are independent education, not industry certifications.','Soporte informático, redes, ciberseguridad, datos, software, nube y proyectos. Cursos introductorios; no son certificaciones.'],\n    ids:['ai', "+jsarr(tech)+"], tools:[['careers','Discover your career path'], ['pathway','My pathway'], ['portfolio','My portfolio']]},\n  {id:'family', icon:'family'")
update('campus.js',"'workkeys', 'civil_service', 'ai'","'workkeys', 'civil_service'")
update('campus.js',"beginning with nurse aide (CNA). Hands-on training and licenses come from approved programs and your state.","including CNA prep and short foundations for nursing, allied health and healthcare technology. Hands-on training and licensure come from approved programs and the appropriate authority.")
replace_all('campus.js','complete courses, all free, all working offline.','learning courses and foundations, free to study. Open or download a course online before using it offline.')
replace_all('campus.js','cursos completos, gratis y sin conexión.','cursos y fundamentos gratuitos. Abre o descarga un curso antes de usarlo sin conexión.')
replace_all('campus.js',"'complete courses', 'cursos completos'","'courses and foundations', 'cursos y fundamentos'")
# Navigation makes careers a primary destination.
update('campus.js',"['explore', 'Course catalog'], ['practice', 'Practice']","['explore', 'Course catalog'], ['careers', 'Career finder'], ['practice', 'Practice']")
update('campus.js',"['studyhelp', 'Study help'], ['learning', 'My progress']","['studyhelp', 'Study help'], ['learning', 'My progress']")
# Career quiz recommendations point at real added courses (not a fictional 'coming soon').
changes={
"courses:['jobsite_safety'], soon:true":"courses:['welding', 'jobsite_safety']",
"courses:['jobsite_safety', 'workkeys'], soon:true":"courses:['industrial', 'jobsite_safety', 'workkeys']",
"courses:['workkeys'], soon:true":"courses:['automotive', 'workkeys']",
"courses:['jobsite_safety', 'civil_service'], soon:true":"courses:['utility', 'jobsite_safety', 'civil_service']",
"courses:['cna', 'medterm']":"courses:['medterm', 'cna', 'lpn', 'rn', 'medical_assistant', 'patient_care_tech', 'phlebotomy', 'imaging', 'mental_health', 'pt', 'ot', 'sterile_processing']",
"courses:['ai', 'workkeys']":"courses:['it_support', 'networking', 'cybersecurity', 'web_dev', 'data_analytics', 'cloud_foundations', 'database', 'ai', 'workkeys']"
}
for a,b in changes.items():update('careerquiz.js',a,b)
# Keep existing check's full course standard. Distinct short course type is made explicit and audited separately.
update('catalog.py',"'file': 'courses/%s.json' % d['id'],","'file': 'courses/%s.json' % d['id'],\n        **({'format': 'career-primer'} if d.get('format') == 'career-primer' else {}),")
# Add the source layer to standard build pipeline.
update('buildpage.py',"'civil.js','careerquiz.js']","'civil.js','careerquiz.js','excellence.js']")
update('buildpage.py',"mk='/* ===== ACCESSIBILITY'","prem += '\\n' + open('excellence.css').read() if _os.path.exists('excellence.css') else ''; mk='/* ===== ACCESSIBILITY'")
# Landing page counts and honest description.
replace_all('welcome.py','{courses} complete courses','{courses} courses and foundations')
replace_all('welcome.py',"'complete courses'","'courses & foundations'")
replace_all('welcome.py',"(6, 'schools, from teacher licensing to the creative arts')","(len(schools), 'schools and learning academies')")
replace_all('welcome.py',"'lessons with pictures and narrated video'","'guided lessons'")
replace_all('welcome.py','complete courses in six schools','courses and career foundations')
replace_all('welcome.py','Explore the six schools','Explore the schools')
replace_all('welcome.py','Pass the teacher exam. Raise the ACT score.','Prepare for your teacher exam. Build ACT readiness.')
# tools icon exists in UI; welcome standalone generator must define it.
update('welcome.py',"def ico(name, size=24):","ICONS['tools'] = '<rect x=\"3\" y=\"3\" width=\"7\" height=\"7\" rx=\"1\"/><rect x=\"14\" y=\"3\" width=\"7\" height=\"7\" rx=\"1\"/><rect x=\"3\" y=\"14\" width=\"7\" height=\"7\" rx=\"1\"/><rect x=\"14\" y=\"14\" width=\"7\" height=\"7\" rx=\"1\"/>'\n\ndef ico(name, size=24):")
# Include independent evidence as original baseline; no invented independent expert review.
print('Integrated',len(primers),'foundation courses.')
