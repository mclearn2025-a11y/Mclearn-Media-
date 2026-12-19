"""Verify v5 curriculum preservation and append-only migration, without shipping a duplicate archive."""
from pathlib import Path
import hashlib,json,sys,re
ROOT=Path(__file__).resolve().parents[3]
record=json.loads(Path(__file__).with_name('append-only-baseline.json').read_text())
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
errors=[]
corrections=json.loads(Path(__file__).with_name('accuracy-corrections.json').read_text())['changes']
def original(p,path):
    d=json.loads(p.read_text())
    for row in corrections.get(path,[]):
        x=d
        for k in row['path'][:-1]:x=x[k]
        k=row['path'][-1]
        if k!='explanation' or x[k]!=row['new']:raise ValueError('Unexpected correction '+path)
        x[k]=row['old']
    return d
for path,row in record['files'].items():
    p=ROOT/path
    if not p.is_file(): errors.append(path+' missing');continue
    if 'sha256' in row:
        if path in corrections:
            d=original(p,path)
            candidates=[json.dumps(d,ensure_ascii=False,separators=(',',':')).encode(),(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n').encode()]
            if not any(hashlib.sha256(b).hexdigest()==row['sha256'] for b in candidates):errors.append(path+' change beyond recorded corrections')
        elif hashlib.sha256(p.read_bytes()).hexdigest()!=row['sha256']:errors.append(path+' changed unexpectedly')
    else:
        d=original(p,path)
        if digest(d['units'][:row['units']])!=row['unitPrefix']:errors.append(path+' old units changed')
        if digest(d['questions'][:row['questions']])!=row['bankPrefix']:errors.append(path+' old bank sequence changed')
        if len(d['units'])<=row['units'] or len(d['questions'])<=row['questions']:errors.append(path+' expected extension absent')
        if d['id']!=row['id']:errors.append(path+' course ID changed')
versions=re.search(r'const COURSE_VERSIONS = \{[\s\S]*?\n\};',(ROOT/'tools/learning-hq/source/app.js').read_text())[0]
if hashlib.sha256(versions.encode()).hexdigest()!=record['courseVersionsSha256']:errors.append('Course versions changed; existing learner progress may reset')
for e in errors:print('ERROR',e)
print(f"Append-only preservation: {len(record['files'])} course/language files checked; {len(errors)} errors. Existing course version table unchanged.")
sys.exit(bool(errors))
