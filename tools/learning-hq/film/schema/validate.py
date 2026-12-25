"""Validates McLearn scene manifests against the schema and runs the automatic part of VISUAL_QA_CHECKLIST.md (V01-V09).
Usage: python3 validate.py <folder with *.manifest.json, mp4 and vtt> [--write]   --write saves the results in each manifest"""
import html, sys, os, re, json, glob, subprocess, hashlib
from jsonschema import Draft202012Validator
HERE = os.path.dirname(os.path.abspath(__file__)); V = Draft202012Validator(json.load(open(HERE + '/mclearn-scene-1.1.schema.json'))); Draft202012Validator.check_schema(V.schema)
def ts(t): p = [float(x) for x in t.split(':')]; return sum(x * 60 ** i for i, x in enumerate(reversed(p)))
def cues(p): return [(ts(a), ts(b), html.unescape(re.sub(r'<[^>]+>|\s+', ' ', t)).strip()) for a, b, t in re.findall(r'([\d:.]+) --> ([\d:.]+)[^\n]*\n(.*?)(?:\n\n|\Z)', open(p, encoding='utf-8').read(), re.S)]
norm = lambda s: re.sub(r'[^\w]+', ' ', s.lower()).strip()
def check(path):
    d = os.path.dirname(path); m = json.load(open(path)); R = {}; errs = [f"{'/'.join(map(str, e.path))}: {e.message[:140]}" for e in V.iter_errors(m)]
    if errs: return m, errs, R
    f = os.path.join(d, m['master']['file']); S = m['scenes']; C = cues(os.path.join(d, m['captionTracks'][0]['file']))
    pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_name,codec_type,width,height', '-of', 'json', f], capture_output=True, text=True).stdout or '{}'); st = {s['codec_type']: s for s in pr.get('streams', [])}; dur = float(pr.get('format', {}).get('duration', 0))
    x = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-map', '0:v', '-map', '0:a', '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True); pk = re.search(r'max_volume: (\S+)', x.stderr); pk = float(pk[1]) if pk else None
    put = lambda k, ok, note='': R.__setitem__(k, ('PASS' if ok else 'FAIL', note))
    put('V01', x.returncode == 0 and not re.search(r'Error|Invalid', x.stderr) and st.get('video', {}).get('codec_name') == 'h264' and st.get('audio', {}).get('codec_name') == 'aac' and st['video']['width'] >= 1280 and hashlib.sha256(open(f, 'rb').read()).hexdigest() == m['master'].get('sha256'), 'also matches its SHA-256')
    put('V02', abs(dur - m['seconds']) <= .7, f"{dur:.2f} s and {m['seconds']:.2f} s"); put('V03', all(s['start'] < s['voiceEnd'] <= s['end'] + .01 for s in S) and all(a['end'] <= b['start'] + .01 for a, b in zip(S, S[1:])))
    put('V04', norm(' '.join(c[2] for c in C)) == norm(' '.join(s['narration'] for s in S)) and all(a[1] <= b[0] + .01 for a, b in zip(C, C[1:])))
    fast = max((len(c[2]) / max(.1, c[1] - c[0]) for c in C), default=99); put('V05', fast <= 20, f'fastest {fast:.1f} characters a second')
    put('V06', all(len(s['visual']['alt']) >= 3 for s in S)); put('V07', pk is not None and -12 <= pk <= 0, f'peak {pk} dB')
    q = [s['question']['thinkSeconds'] for s in S if s.get('question')]; put('V08', all(t >= 3 for t in q), f'{len(q)} questions'); put('V09', all(s['title'] and s['use'] for s in m['sources']))
    return m, errs, R
if __name__ == '__main__':
    P = sorted(glob.glob(sys.argv[1] + '/*.manifest.json')); bad = 0; T = {}
    for p in P:
        m, e, R = check(p); fails = [k for k, v in R.items() if v[0] == 'FAIL']; bad += bool(e or fails)
        for k, v in R.items(): T.setdefault(k, [0, 0])[v[0] == 'FAIL'] += 1
        if e or fails: print('FAIL', os.path.basename(p), e[:3], {k: R[k][1] for k in fails})
        if '--write' in sys.argv and not e:
            keep = [c for c in m['qa']['checks'] if c['id'] not in R]; m['qa']['checks'] = [{'id': k, 'result': v[0], 'by': 'validate.py', 'date': '2026-12-25', 'note': v[1]} for k, v in R.items()] + keep; json.dump(m, open(p, 'w'), indent=1, ensure_ascii=False)
    print(f'{len(P) - bad} of {len(P)} manifests valid and passing', {k: f'{v[0]} pass, {v[1]} fail' for k, v in T.items()}); sys.exit(bool(bad))
