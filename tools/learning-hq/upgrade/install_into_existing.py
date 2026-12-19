#!/usr/bin/env python3
"""Dry-run by default; merge only release files, preserve unrelated files, create backup before applying."""
import argparse, hashlib, json, os, pathlib, shutil, tempfile, zipfile, sys
HERE=pathlib.Path(__file__).resolve().parent
PACKAGE=HERE.parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def gitsha(p):
    b=p.read_bytes();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('repository',type=pathlib.Path);ap.add_argument('--apply',action='store_true',help='Actually write local repository files after verification and backup.')
    args=ap.parse_args();repo=args.repository.resolve()
    if repo==PACKAGE or not (repo/'learn/index.html').is_file() or not (repo/'tools/learning-hq/source/app.js').is_file():
        sys.exit('Choose a separate existing repository checkout containing learn/ and tools/learning-hq/source/.')
    manifest=json.loads((HERE/'merge-manifest.json').read_text())
    issues=[];pending=[]
    def target(rel):
        p=repo/rel
        if p.resolve().is_relative_to(repo) and all(not x.is_symlink() for x in [p,*p.parents] if x.is_relative_to(repo)):return p
        raise ValueError('Unsafe target: '+rel)
    for row in manifest['files']:
        rel=row['path'];src=PACKAGE/rel;dest=target(rel)
        if not src.is_file() or sha(src)!=row['sha256']:issues.append('Package integrity mismatch: '+rel);continue
        if dest.is_file():
            if sha(dest)==row['sha256']:continue
            if not ((row.get('previousGitBlob') and gitsha(dest)==row['previousGitBlob']) or (sha(dest) in row.get('acceptedReleaseSha256',[]))):
                issues.append('Different or newer local version: '+rel);continue
        elif row.get('previousGitBlob'):
            issues.append('Expected baseline file missing: '+rel);continue
        if row['change']:pending.append((src,dest,rel))
    # A differing existing content set is not safe to merge with this generated catalog.
    known={r['path'] for r in manifest['files'] if r['path'].startswith('learn/courses/')}
    extra=[p.relative_to(repo).as_posix() for p in (repo/'learn/courses').glob('*.json') if p.relative_to(repo).as_posix() not in known]
    issues.extend('Additional local course must be merged and rebuilt: '+x for x in extra)
    if issues:
        print('Merge stopped. No files changed. Resolve these differences before trying again:');print('\n'.join(issues));return 2
    print(f'{len(pending)} release files to write. Existing data/config, unrelated apps and prior hashed script are never deleted or deployed.')
    if not args.apply:
        for _,_,rel in pending:print('  '+rel)
        print('Dry run only. Re-run with --apply once the list is reviewed.')
        return 0
    if not pending:print('Already integrated.');return 0
    backup=pathlib.Path(tempfile.mkdtemp(prefix='mclearn-hq-pre-v7-',dir=repo.parent))/'pre-merge.zip'
    with zipfile.ZipFile(backup,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('manifest.json',json.dumps({'files':[{'path':r,'existed':d.exists()} for _,d,r in pending]},indent=2))
        for _,dest,rel in pending:
            if dest.exists():z.write(dest,rel)
    with zipfile.ZipFile(backup) as z:assert z.testzip() is None
    print('Verified backup:',backup)
    written=[]
    try:
        for src,dest,rel in pending:
            dest.parent.mkdir(parents=True,exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=dest.parent,prefix='.hq-release-',delete=False) as out:
                tmp=pathlib.Path(out.name);out.write(src.read_bytes())
            try:
                if sha(tmp)!=sha(src):raise IOError('Staged file hash mismatch: '+rel)
                os.replace(tmp,dest);written.append(rel)
            finally:
                if tmp.exists():tmp.unlink()
    except Exception:
        print('Local write interrupted. Backup retained at:',backup,'; written paths:',written,file=sys.stderr);raise
    print(f'Wrote and verified {len(written)} files locally. Run release checks before committing or deploying. No network actions taken.')
    return 0
if __name__=='__main__':sys.exit(main())
