#!/usr/bin/env python3
"""End-to-end test with stand-in slates (no real footage needed). About 2-10 minutes. Uses a temp folder only.
Test another version of the scripts:  python3 test_slates.py --scripts FOLDER --master mkv
Checks: 7,313 frames, all 16 cuts, full song kept, captions, checksums, and that bad inputs are refused."""
import argparse, array, hashlib, json, math, pathlib, subprocess, sys, tempfile, wave
ap = argparse.ArgumentParser(); ap.add_argument('--scripts', type=pathlib.Path); ap.add_argument('--master', choices=['mov', 'mkv'], default='mov'); A = ap.parse_args()
OWN = pathlib.Path(__file__).resolve().parent; H = (A.scripts or OWN).resolve(); M = json.loads((H/'I_Cant_Tell_Option_B_Manifest.json').read_text(encoding='utf-8')); F = M['frame_counts']
fails = 0
def ok(name, good, info=''):
    global fails; fails += not good; print(('PASS ' if good else 'FAIL ')+name, info)
def py(script, *a): return subprocess.run([sys.executable, str((OWN if script == 'make_captions.py' else H)/script), *map(str, a)], capture_output=True, text=True)
def raw(*a): return subprocess.run(['ffmpeg', '-v', 'error', *map(str, a), '-'], capture_output=True).stdout
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def refused(name, r): ok('refuses '+name, r.returncode != 0 and 'Traceback' not in r.stderr, r.stderr.strip()[-110:])
with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    def slates(d, size, less=0, ext=15):
        (t/d).mkdir()
        for i, n in enumerate(F):
            k = n-1 if less and i == 0 else n+ext
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', f'color=c=0x{(16+14*i)*0x10101:06x}:s={size}:r=30', '-frames:v', str(k), '-c:v', 'libx264', '-preset', 'ultrafast', str(t/d/f'scene_{i:02d}.mp4')], check=True, stderr=subprocess.DEVNULL)
    slates('wide', '640x360'); slates('tall', '360x640'); slates('one_short', '640x360', less=1)
    n = 10650240; s = array.array('h', (int((26000 if i < 4800 or i >= n-4800 else 1600)*math.sin(i*.1309)) for i in range(n) for _ in (0, 1)))
    with wave.open(str(t/'song.wav'), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes(s.tobytes())
    (t/'p.srt').write_text('1\n00:00:01,000 --> 00:00:03,000\nPrelude slate\n'); (t/'s.srt').write_text('1\n00:00:00,500 --> 00:00:02,000\nSong slate\n\n2\n00:03:39,000 --> 00:03:41,880\n1999\nLast slate\n'); (t/'z.srt').write_text('1\n00:00:00,000 --> 00:00:09,000\nTeaser slate\n')
    cap = ['--prelude', t/'p.srt', '--song', t/'s.srt', '--teaser', t/'z.srt', '--teaser-clock', 'own']
    r = py('make_captions.py', *cap, '--song-clock', 'own', '--out', t/'all.srt'); want = (t/'all.srt').read_text() if r.returncode == 0 else ''
    ok('captions joined', '00:00:12,500 --> 00:00:14,000\nSong slate' in want and '1999\nLast slate' in want and '00:03:53,880 --> 00:04:02,880' in want, r.stderr)
    refused('song captions left unshifted', py('make_captions.py', *cap, '--song-clock', 'full', '--out', t/'x.srt'))
    def build(d, asp, out, *x): return py('build_extended.py', '--assets', t/d, '--wav', t/'song.wav', '--aspect', asp, '--out', t/out, *x)
    refused('clip one frame short', build('one_short', '16x9', 'x.mov'))
    refused('widescreen clip in vertical', build('wide', '9x16', 'y.mov'))
    (t/'m').mkdir(); before = sha(t/'song.wav')
    for d, asp in (('wide', '16x9'), ('tall', '9x16')):
        r = build(d, asp, f'm/I_Cant_Tell_Extended_{asp}_Master.{A.master}', '--srt', t/'all.srt'); ok(f'{asp} master built, WAV unchanged', r.returncode == 0 and sha(t/'song.wav') == before, r.stderr[-300:] if r.returncode else '')
    refused('overwriting a master', build('wide', '16x9', f'm/I_Cant_Tell_Extended_16x9_Master.{A.master}'))
    a = raw('-i', t/f'm/I_Cant_Tell_Extended_16x9_Master.{A.master}', '-map', '0:a', '-f', 's16le'); ok('song in master is sample-for-sample the WAV', a[576000*4:576000*4+len(s)*2] == s.tobytes())
    r = py('export_delivery.py', '--input-dir', t/'m', '--output-dir', t/'d'); ok('export', r.returncode == 0, r.stderr[-300:] if r.returncode else '')
    led = [x.split() for p in (t/'d').glob('*.txt') for x in p.read_text().splitlines()]; ok('checksum list matches both files', len(led) == 2 and all(sha(t/'d'/x[1].lstrip('*')) == x[0] for x in led))
    for asp in ('16x9', '9x16'):
        f = t/'d'/f'I_Cant_Tell_Extended_{asp}_Final.mp4'
        if not f.is_file(): ok(f'{asp} final exists', False); continue
        g = raw('-i', f, '-vf', 'scale=2:2,format=gray', '-f', 'rawvideo')[::4]; cuts = [i for i in range(1, len(g)) if abs(g[i]-g[i-1]) > 5]
        ok(f'{asp} 7313 frames, 16 cuts on the right frame', len(g) == 7313 and cuts == [sum(F[:i]) for i in range(1, 17)], len(g))
        b = array.array('h', raw('-i', f, '-map', '0:a', '-ac', '1', '-ar', '48000', '-f', 's16le')); loud = [i for i in range(0, len(b)) if abs(b[i]) > 12000]
        ok(f'{asp} song runs 12.000 to 233.880s, end not cut', bool(loud) and abs(loud[0]/48000-12) < .003 and abs(loud[-1]/48000-233.88) < .003, f'{loud[0]/48000:.4f} {loud[-1]/48000:.4f}' if loud else 'silent')
        sub = raw('-i', f, '-map', '0:s:0', '-f', 'srt').decode().replace('\r', ''); ok(f'{asp} captions in the MP4 match', sub.strip() == want.strip())
    for f in (t/'d').glob('*.mp4'): f.unlink()
    refused('overwriting the checksum list', py('export_delivery.py', '--input-dir', t/'m', '--output-dir', t/'d'))
print('ALL PASSED' if not fails else f'{fails} FAILED'); sys.exit(bool(fails))
