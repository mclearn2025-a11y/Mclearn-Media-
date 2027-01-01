"""Build a source-derived introductory class routing table. No native course or progress keys change."""
import json
from pathlib import Path
H=Path(__file__).resolve().parent; L=H.parents[2]/'learn'
N={}
for f in L.joinpath('courses').glob('*.json'):
    if f.name=='evidence.json' or f.name.endswith('.es.json'):continue
    d=json.loads(f.read_text(encoding='utf-8'))
    if isinstance(d,dict) and d.get('id') and d.get('title'):N[d['id']]=d
# Explicit curriculum order and cross-links: actual native IDs only. Never imply official admission eligibility.
BEFORE={
'medterm':['patient_rights','patient_safety','medical_assistant'],
'cna':['patient_rights','patient_safety','home_health','patient_care_tech'],
'autism':['patient_rights','community_health'],
'mental_wellness':['mental_health','patient_rights','community_health'],
'substance_recovery':['mental_health','community_health','patient_rights'],
'tech_plus':['it_support','networking','cybersecurity'],
'ai':['media','data_analytics','cybersecurity'],
'prompting':['media','email','it_support'],
'jobsite_safety':['industrial','welding','utility'],
'electrician':['industrial','utility'],
'hvac':['industrial','utility'],
'carpentry':['industrial','project_management'],
'plumbing':['utility','industrial'],
'leadership':['email','project_management','media'],
'management':['project_management','sheets','email'],
'entrepreneurship':['email','sheets','project_management'],
'financial_literacy':['sheets','media'],
'money_basics':['sheets'],
'credit_debt':['sheets','media'],
'college_pay':['sheets','media'],
'small_biz_money':['sheets','email','project_management'],
'taxes101':['sheets','media'],
'investing_basics':['sheets','media'],
'civil_service':['email','sheets','media'],
'workkeys':['sheets','email','media'],
'thinking':['media','sheets'],
'filmmaking':['project_management','media','email'],
'music':['project_management','media'],
'publishing':['media','email'],
'ministry':['email','media','mental_health'],
'citizenship':['media','email'],
'black_history':['media'],
'praxis5001':['media','sheets'],
'praxis5752':['media','sheets'],
'praxis5205':['media'],
'praxis5355':['mental_health','patient_rights','media'],
'praxis5358':['media'],
'praxis5362':['email','media'],
'praxis5412':['project_management','email','sheets'],
'praxis_plt':['email','media'],
'for890':['media'],
'nbpts_ens':['media'],
'nbpts_ens_portfolio':['email','media'],
'nbpts_gifted':['media'],
'act':['sheets','media'],
'sat':['sheets','media'],
}
# Supplemental routes exist outside native course catalog; only the paths already implemented.
SPECIAL={'wellness.html': ['mental_health','patient_rights','community_health'], 'wellness.html#cod_dual_diagnosis':['mental_health','patient_rights','community_health'], 'academy.html':['media','sheets','email'],'licensing-prep.html':['automotive','industrial','media'],'ged-prep.html':['sheets','media']}
E=json.loads((H/'enrichment.json').read_text()); ids=set(E)
assert len(ids)==45 and set(BEFORE)=={k for k,v in N.items() if v.get('format')!='career-primer'}, (set(BEFORE)-N.keys(),{k for k,v in N.items() if v.get('format')!='career-primer'}-set(BEFORE))
# related class -> actual related existing extended program or other introductory class; never self-link or invent a route.
nexts={}
for k,e in E.items():
    cand=[x for x in e.get('next',[]) if x in N and x!=k]+[x for x,v in BEFORE.items() if k in v]
    # classes without native advanced programs still link to sensible existing shared precursor and other classes
    if k in ['mental_health','community_health','patient_rights']:cand+=['@wellness.html','@wellness.html#cod_dual_diagnosis']
    if k in ['automotive','industrial','welding','utility']:cand+=['@licensing-prep.html']
    if k in ['media','sheets','email']:cand+=['@academy.html','@ged-prep.html']
    cand=list(dict.fromkeys(cand))
    assert cand,k
    # include all actual related candidates; extended routes first.
    cand.sort(key=lambda x: (x in ids, x.startswith('@')))
    nexts[k]=[{'id':x,'title':N[x]['title'] if x in N else {'@wellness.html':'Mental Health, Wellness & Neurodiversity (Preview)','@wellness.html#cod_dual_diagnosis':'Co-Occurring Disorders (Preview)','@licensing-prep.html':'Licensing Preparation Academy','@academy.html':'Academic Learning Studio','@ged-prep.html':'GED Preparation'}[x],'href':('electives.html#'+x if x in ids else './#course-'+x.replace('_','-')) if x in N else x[1:]} for x in cand]
P={'before':BEFORE,'special':SPECIAL,'next':nexts,'names':{k:(N[k]['title'] if k in N else {'email':'Workplace Email and Follow-up','sheets':'Spreadsheets for Everyday Decisions','media':'Checking Claims and Online Sources'}[k]) for k in sorted(ids)}}
assert all(k in ids for a in BEFORE.values() for k in a)
(H/'pathways.json').write_text(json.dumps(P,ensure_ascii=False,indent=2)+'\n')
# slim inline map for native routing, separate from class content
(H.parent/'source'/'intro-pathways.js').write_text('/* Generated from electives/pathway_map.py; recommended learning sequence only. */\nconst INTRO_PATHWAYS='+json.dumps({'before':BEFORE,'special':SPECIAL,'names':P['names']},ensure_ascii=False,separators=(',',':'))+';\n')
print(f'{len(ids)} introductory classes; {len(BEFORE)} native extended course mappings; {len(SPECIAL)} supplemental pathways')
