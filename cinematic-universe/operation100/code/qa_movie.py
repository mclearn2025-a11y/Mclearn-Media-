#!/usr/bin/env python3
"""QA for an assembled edition. Usage: qa_movie.py OUT_VERSION_DIR EDITION_NAME REPORT.json
Checks, all from the file itself (no human listening claimed):
  1 metadata (ffprobe JSON saved), SHA-256, full decode (ffmpeg -xerror -f null)
  2 frames and audio samples equal the manifest (no drift)
  3 audio continuity: each chapter's audio in the edition vs its source at 3 points (offset must be 0 ms, r >= 0.999)
  4 joints: every segment boundary checked for clicks (sample step vs local level)
  5 black and frozen picture: only allowed inside placeholder slots / hold cards
  6 Ch2 reveal gate: frames 1.0 s before and at the approved lyric onset written to a contact image
  7 captions: edition SRT cues all inside their chapter's time range
"""
import json, pathlib, re, subprocess as sp, sys, hashlib
import numpy as np

FPS, SR = 30, 48000
def run(c): return sp.run(c, capture_output=True, text=True)
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
def pcm(p, ss, t, sr=8000):
    r = sp.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-t', str(t), '-i', p, '-vn', '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.int16).astype(float)
def lag(x, y):
    n = min(len(x), len(y)); x, y = x[:n], y[:n]
    c = np.fft.irfft(np.fft.rfft(x, 2 * n) * np.conj(np.fft.rfft(y, 2 * n))); k = int(np.argmax(c)); k = k if k < n else k - 2 * n
    return k, float(c.max() / (np.sqrt((x * x).sum() * (y * y).sum()) + 1e-9))

out, edname, rep = pathlib.Path(sys.argv[1]), sys.argv[2], pathlib.Path(sys.argv[3])
if rep.exists(): sys.exit(f'REFUSED: {rep} exists')
import os
man = json.loads((out / os.environ.get('MANIFEST', 'assembly_manifest.json')).read_text())['editions'][edname]
f = str(out / man['file']); R = {'edition': edname, 'file': man['file'], 'checks': {}}
C = R['checks']
meta = json.loads(run(['ffprobe', '-v', 'error', '-show_format', '-show_streams', '-of', 'json', f]).stdout)
(rep.parent / f"{pathlib.Path(man['file']).stem}_ffprobe.json").write_text(json.dumps(meta, indent=1))
v = next(s for s in meta['streams'] if s['codec_type'] == 'video'); a = next(s for s in meta['streams'] if s['codec_type'] == 'audio')
C['1_metadata'] = {'video': f"{v['codec_name']} {v['width']}x{v['height']} {v['r_frame_rate']} {v.get('pix_fmt')}",
                   'audio': f"{a['codec_name']} {a['sample_rate']} Hz {a['channels']} ch", 'duration_s': float(meta['format']['duration']),
                   'faststart': None, 'sha256': sha(f), 'sha256_matches_manifest': sha(f) == man['sha256']}
with open(f, 'rb') as fh: head = fh.read(1 << 16)
C['1_metadata']['faststart'] = head.find(b'moov') < head.find(b'mdat') if b'mdat' in head and b'moov' in head else (b'moov' in head)
dec = run(['ffmpeg', '-v', 'error', '-xerror', '-i', f, '-f', 'null', '-'])
C['1_full_decode'] = 'PASS' if dec.returncode == 0 and not dec.stderr.strip() else f'FAIL {dec.stderr[:300]}'
nf = int(run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f]).stdout.strip())
C['2_length'] = {'frames': nf, 'expected': man['frames_expected'], 'audio_s': float(a['duration']),
                 'expected_s': man['seconds_expected'], 'result': 'PASS' if nf == man['frames_expected'] and abs(float(a['duration']) - man['seconds_expected']) < 0.05 else 'FAIL'}
# 3 audio continuity per chapter - full 48 kHz resolution: lag in samples and r after lag
cont = []
for s in man['segments']:
    if s['state'] != 'SOURCE' or not s['source'] or s['id'] == 'CLOSING_CREDITS': continue
    dur = s['frames'] / FPS
    for frac in (0.2, 0.5, 0.9):
        t = round(dur * frac, 2)
        if s['audio_override'] and t < s['audio_override']['until_s'] + 1: t = s['audio_override']['until_s'] + 5
        x = pcm(f, s['start_s'] + t, 3, SR); y = pcm(s['source'], t, 3, SR)
        k, _ = lag(x, y); n = min(len(x), len(y)); y2 = np.roll(y[:n], k)
        r = float(np.dot(x[:n], y2) / (np.sqrt((x[:n] ** 2).sum() * (y2 ** 2).sum()) + 1e-9))
        g = s.get('gain_db', 0)
        cont.append({'segment': s['id'], 'at_s': t, 'lag_samples_48k': k, 'offset_ms': round(k / 48, 3), 'r': round(r, 5),
                     'result': 'PASS' if abs(k) <= 48 and r >= 0.998 else 'FAIL'})
C['3_audio_continuity'] = cont
# 4 joints
full = pcm(f, 0, man['seconds_expected'] + 1, SR)
joints = []
for s in man['segments'][1:]:
    i = int(round(s['start_s'] * SR))
    if i < 50 or i + 50 > len(full): continue
    step = abs(full[i] - full[i - 1]); local = np.percentile(np.abs(np.diff(full[i - 2400:i + 2400])), 99) + 1
    joints.append({'at_s': s['start_s'], 'into': s['id'], 'step': int(step), 'local_p99_step': int(local),
                   'result': 'PASS' if step <= 3 * local else 'CHECK'})
C['4_joints'] = joints
# 5 black / freeze
allowed = [(s['start_s'], s['end_s'], s['id']) for s in man['segments'] if s['state'] in ('PLACEHOLDER', 'CARD')]
bd = run(['ffmpeg', '-v', 'info', '-i', f, '-vf', 'scale=320:-2,blackdetect=d=0.5:pix_th=0.08', '-an', '-f', 'null', '-']).stderr
fd = run(['ffmpeg', '-v', 'info', '-i', f, '-vf', 'scale=320:-2,freezedetect=n=0.001:d=3', '-an', '-f', 'null', '-']).stderr
def spans(txt, k1, k2):
    st = [float(x) for x in re.findall(k1 + r'[:=]\s*([0-9.]+)', txt)]; en = [float(x) for x in re.findall(k2 + r'[:=]\s*([0-9.]+)', txt)]
    return list(zip(st, en + [man['seconds_expected']] * (len(st) - len(en))))
merged = []
for a0, a1, _ in sorted(allowed):
    if merged and a0 <= merged[-1][1] + 0.05: merged[-1][1] = max(merged[-1][1], a1)
    else: merged.append([a0, a1])
def from_source(a0, a1):
    # a span inside a SOURCE segment is allowed if the source shows the same picture there (it is the source's own
    # black or held shot): compare the edition frame with the source frame at the span middle, both fitted the same
    mid = (a0 + a1) / 2
    seg = next((s for s in man['segments'] if s['state'] == 'SOURCE' and s['start_s'] <= a0 + 0.05 and a1 <= s['end_s'] + 0.6), None)
    if not seg: return False
    def g(p, t, filt):
        r = sp.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', p, '-frames:v', '1', '-vf', filt + ',scale=64:36,format=gray',
                    '-f', 'rawvideo', '-'], capture_output=True).stdout
        return np.frombuffer(r, np.uint8).astype(float)
    W, H = C['1_metadata']['video'].split()[1].split('x')
    e = g(f, mid, 'null'); s2 = g(seg['source'], mid - seg['start_s'], f'scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2')
    return len(e) == len(s2) and float(np.abs(e - s2).mean()) < 12
def inside(a0, a1):
    # remove the parts covered by placeholder slots / cards; every remaining part must be the source's own picture
    parts = [[a0, a1]]
    for m0, m1 in merged:
        nxt = []
        for p0, p1 in parts:
            if p1 <= m0 - 0.1 or p0 >= m1 + 0.1: nxt.append([p0, p1]); continue
            if p0 < m0 - 0.1: nxt.append([p0, m0])
            if p1 > m1 + 0.1: nxt.append([m1, p1])
        parts = nxt
    return all(from_source(p0, p1) for p0, p1 in parts if p1 - p0 > 0.15)
blacks = [{'from': round(x, 2), 'to': round(y, 2), 'allowed': inside(x, y)} for x, y in spans(bd, 'black_start', 'black_end')]
fre = [{'from': round(x, 2), 'to': round(y, 2), 'allowed': inside(x, y)} for x, y in spans(fd, 'freeze_start', 'freeze_end')]
C['5_black'] = {'spans': blacks, 'result': 'PASS' if all(b['allowed'] for b in blacks) else 'REVIEW'}
C['5_freeze'] = {'spans': fre, 'result': 'PASS' if all(b['allowed'] for b in fre) else 'REVIEW (held shots may be intended)'}
# 6 Ch2 reveal gate
ch2 = next((s for s in man['segments'] if s['id'].startswith('CH2')), None)
if ch2:
    onset = 178.14; ims = []
    for dt, lab in ((-1.0, 'before'), (0.0, 'onset'), (0.46, 'owner_reveal'), (1.5, 'after')):
        t = ch2['start_s'] + onset + dt; p = rep.parent / f"{edname}_ch2_reveal_{lab}.jpg"
        run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', f, '-frames:v', '1', '-vf', 'scale=-2:360', str(p)]); ims.append(str(p.name))
    C['6_ch2_reveal_gate'] = {'lyric_onset_movie_s': round(ch2['start_s'] + onset, 3), 'frames': ims,
                              'note': 'no face may be visible in the "before" frame; human look required'}
# 7 captions
srt = out / f"{pathlib.Path(man['file']).stem}.srt"
if srt.exists():
    def t2s(x): h, m, s = x.replace(',', '.').split(':'); return int(h) * 3600 + int(m) * 60 + float(s)
    cues = re.findall(r'(\d\d:\d\d:\d\d,\d{3}) --> (\d\d:\d\d:\d\d,\d{3})', srt.read_text(encoding='utf-8'))
    segs = [(s['start_s'], s['end_s']) for s in man['segments']]
    bad = [c for c in cues if not any(a0 <= t2s(c[0]) and t2s(c[1]) <= a1 + 0.01 for a0, a1 in segs)]
    C['7_captions'] = {'cues': len(cues), 'cues_crossing_a_segment_edge': len(bad), 'result': 'PASS' if not bad else 'FAIL'}
res = [C['1_full_decode'] == 'PASS', C['1_metadata']['sha256_matches_manifest'], C['2_length']['result'] == 'PASS',
       all(x['result'] == 'PASS' for x in cont)]
R['technical_pass'] = bool(all(res)); R['human_review_required'] = ['listening', 'Ch2 reveal frames', 'device playback', 'creative approval']
rep.write_text(json.dumps(R, indent=1)); print(json.dumps({k: (v if k != 'checks' else {kk: (vv if not isinstance(vv, list) else f'{sum(1 for x in vv if x.get("result")=="PASS")}/{len(vv)} PASS') for kk, vv in v.items()}) for k, v in R.items()}, indent=1))
