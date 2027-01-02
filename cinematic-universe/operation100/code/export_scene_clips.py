#!/usr/bin/env python3
"""Export each timeline segment of an edition as its own playable MP4 (video copied bit-for-bit from the
assembly segment, PCM audio encoded once to AAC 48 kHz), named MP_TWOT_<segment>_<aspect>_<version>.mp4.
Also writes share copies of whole editions under a size cap. Usage:
  export_scene_clips.py OUT_VERSION_DIR EDITION ASPECT VERSION CLIP_DIR [--only CH1,CH2,...]
  export_scene_clips.py --share IN.mp4 OUT.mp4 MAX_MIB WIDTH HEIGHT
Refuses to overwrite."""
import json, pathlib, subprocess as sp, sys, hashlib

def run(c):
    r = sp.run(c, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-800:])
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()

if sys.argv[1] == '--share':
    src, dst, cap, w, h = sys.argv[2], pathlib.Path(sys.argv[3]), float(sys.argv[4]), sys.argv[5], sys.argv[6]
    if dst.exists(): sys.exit(f'REFUSED: {dst} exists')
    dur = float(sp.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
    vk = int((cap * 0.94 * 8 * 1024 * 1024 / dur - 160_000) / 1000)   # 6 % headroom for container overhead
    run(['ffmpeg', '-v', 'error', '-n', '-i', src, '-vf', f'scale={w}:{h}:flags=lanczos', '-c:v', 'libx264', '-preset', 'veryfast',
         '-b:v', f'{vk}k', '-maxrate', f'{int(vk*1.5)}k', '-bufsize', f'{vk*3}k', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
         '-ar', '48000', '-movflags', '+faststart', str(dst)])
    size = dst.stat().st_size
    print(json.dumps({'file': dst.name, 'bytes': size, 'MiB': round(size / 2**20, 1), 'cap_MiB': cap, 'video_kbps': vk, 'sha256': sha(dst)}))
    sys.exit(0 if size <= cap * 2**20 else 1)

outdir, ed, aspect, ver, clipdir = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], pathlib.Path(sys.argv[5])
only = set(sys.argv[7].split(',')) if len(sys.argv) > 7 and sys.argv[6] == '--only' else None
man = json.loads((outdir / 'assembly_manifest.json').read_text())['editions'][ed]
clipdir.mkdir(parents=True, exist_ok=True); rows = []
for s in man['segments']:
    if only and not any(s['id'].startswith(o) for o in only): continue
    seg = next(pathlib.Path(p) for p in [outdir.parent / 'cache' / s['segment_file']] if p.exists())
    dst = clipdir / f"MP_TWOT_{s['id']}_{aspect}_{ver}.mp4"
    if dst.exists(): sys.exit(f'REFUSED: {dst} exists')
    run(['ffmpeg', '-v', 'error', '-n', '-i', str(seg), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', str(dst)])
    rows.append({'clip': dst.name, 'segment': s['id'], 'state': s['state'], 'frames': s['frames'], 'bytes': dst.stat().st_size, 'sha256': sha(dst)})
(clipdir / f'clips_{aspect}_{ver}.json').write_text(json.dumps(rows, indent=1)); print(len(rows), 'clips')
