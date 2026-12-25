"""Deployment guard: internal folders and files must never reach the public site.

Usage (from the repository root):
  python3 -I tools/learning-hq/tests/check_public.py public     check an already staged folder (the deploy workflow)
  python3 -I tools/learning-hq/tests/check_public.py --stage    stage the site exactly as the deploy workflow does
                                                               (rsync with .assetsignore) into a temp folder, then check it
Fails if the public output contains source tools, plans, drafts, cloud-function code, CI files, secrets or notes:
  tools/, plan/, drafts/, functions/, .github/, .git/, node_modules/, wrangler config, .env files, Python
  scripts, Markdown notes, or anything else listed in FORBIDDEN. Also fails if .assetsignore stops excluding them.
"""
import fnmatch, os, shutil, subprocess, sys, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
FORBIDDEN_DIRS = ['tools', 'cinematic-universe', 'plan', 'drafts', 'functions', '.github', '.git', 'node_modules', 'source']
FORBIDDEN_FILES = ['*.py', '*.md', '.env', '.env.*', '*.pem', '*.key', 'wrangler.toml', 'wrangler.jsonc', '.assetsignore', '.gitignore', '.dev.vars', 'evidence.json']
MUST_IGNORE = ['tools', 'cinematic-universe', 'plan', 'functions', '.github', '.git', 'node_modules', '*.md']

def check(pub):
    errors = []
    for dirpath, dirnames, filenames in os.walk(pub):
        rel = os.path.relpath(dirpath, pub)
        for d in dirnames:
            if d in FORBIDDEN_DIRS: errors.append(f'internal folder is public: {os.path.normpath(os.path.join(rel, d))}/')
        for f in filenames:
            if any(fnmatch.fnmatch(f, pat) for pat in FORBIDDEN_FILES): errors.append(f'internal file is public: {os.path.normpath(os.path.join(rel, f))}')
    ign = [l.strip().rstrip('/') for l in open(os.path.join(ROOT, '.assetsignore'), encoding='utf-8') if l.strip() and not l.startswith('#')]
    for pat in MUST_IGNORE:
        if pat not in ign and pat + '/*' not in ign: errors.append(f'.assetsignore no longer excludes {pat}')
    return errors

if __name__ == '__main__':
    if '--stage' in sys.argv:
        pub = os.path.join(tempfile.mkdtemp(prefix='learnhq-public-'), 'public')
        if shutil.which('rsync'):
            subprocess.run(['rsync', '-a', '--exclude-from=.assetsignore', '--exclude', 'public', './', pub + '/'], cwd=ROOT, check=True)
        else:  # no rsync (local machines): same rule as rsync for these simple patterns, matched on each name
            pats = [l.strip() for l in open(os.path.join(ROOT, '.assetsignore'), encoding='utf-8') if l.strip() and not l.startswith('#')] + ['public']
            def skip(rel):
                parts = rel.split(os.sep)
                for pat in pats:
                    if pat.endswith('/*'):
                        if pat[:-2] in parts[:-1]: return True
                    elif '/' not in pat.rstrip('/') and any(fnmatch.fnmatch(x, pat.rstrip('/')) for x in parts): return True
                    elif fnmatch.fnmatch(rel, pat.rstrip('/')): return True
                return False
            for dirpath, dirnames, filenames in os.walk(ROOT):
                rel = os.path.relpath(dirpath, ROOT)
                dirnames[:] = [d for d in dirnames if not skip(os.path.normpath(os.path.join(rel, d)))]
                for f in filenames:
                    r = os.path.normpath(os.path.join(rel, f))
                    if not skip(r):
                        os.makedirs(os.path.join(pub, os.path.dirname(r)), exist_ok=True); shutil.copy2(os.path.join(ROOT, r), os.path.join(pub, r))
    else:
        pub = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'public')
    errs = check(pub)
    for e in errs: print('ERROR', e)
    n = sum(len(f) for _, _, f in os.walk(pub))
    print(f'Public output: {n} files checked, {len(errs)} internal items exposed.')
    if '--stage' in sys.argv: shutil.rmtree(os.path.dirname(pub), ignore_errors=True)
    sys.exit(1 if errs else 0)
