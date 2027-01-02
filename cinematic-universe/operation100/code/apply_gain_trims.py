#!/usr/bin/env python3
"""Pass 2 audio balance: plain gain trims on whole chapters (no EQ, no compression, no limiting - the songs are
not remastered). Video is copied bit-for-bit; audio comes from the edition's PCM WAV master (or the MP4 audio
when there is no WAV), gets the trims, and is encoded once to AAC 48 kHz. Writes a new versioned file; refuses
to overwrite. Usage: apply_gain_trims.py OUT_DIR EDITION NEW_TAG trims.json
trims.json: {"CH4_WORDS_DONT_WEIGH": -1.3}   (dB, whole segment)"""
import json, pathlib, subprocess as sp, sys, hashlib

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
out, ed, tag, tj = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3], json.loads(pathlib.Path(sys.argv[4]).read_text())
M = json.loads((out / 'assembly_manifest.json').read_text()); E = M['editions'][ed]
src = out / E['file']; wav = out / E['wav_master'] if E.get('wav_master') else None
dst = out / E['file'].replace('_v2_', f'_{tag}_'); dwav = out / E['wav_master'].replace('_v2_', f'_{tag}_') if wav else None
for p in [dst] + ([dwav] if dwav else []):
    if p.exists(): sys.exit(f'REFUSED: {p} exists')
expr = []
for s in E['segments']:
    if s['id'] in tj:
        g = 10 ** (tj[s['id']] / 20)
        expr.append(f"volume=volume={g:.6f}:enable='between(t,{s['start_s']:.4f},{s['end_s'] - 1/48000:.6f})'")
af = ','.join(expr) if expr else 'anull'
ain = ['-i', str(wav)] if wav else ['-i', str(src)]
sp.run(['ffmpeg', '-v', 'error', '-n', '-i', str(src), *ain, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', af,
        '-c:a', 'aac', '-b:a', '256k' if ed != 'phone' else '160k', '-ar', '48000', '-movflags', '+faststart', str(dst)], check=True)
if dwav:
    sp.run(['ffmpeg', '-v', 'error', '-n', '-i', str(wav), '-af', af, '-c:a', 'pcm_s24le', str(dwav)], check=True)
E2 = dict(E); E2['file'] = dst.name; E2['bytes'] = dst.stat().st_size; E2['sha256'] = sha(dst)
E2['wav_master'] = dwav.name if dwav else None; E2['wav_sha256'] = sha(dwav) if dwav else None
E2['gain_trims_db'] = tj; E2['derived_from'] = {'file': E['file'], 'sha256': E['sha256']}
M['editions'][f'{ed}_{tag}'] = E2
(out / f'assembly_manifest_{tag}.json').write_text(json.dumps(M, indent=1)) if not (out / f'assembly_manifest_{tag}.json').exists() else None
m2 = out / f'assembly_manifest_{tag}.json'; J = json.loads(m2.read_text()); J['editions'][f'{ed}_{tag}'] = E2; m2.write_text(json.dumps(J, indent=1))
print(dst.name, E2['bytes'], E2['sha256'][:16])
