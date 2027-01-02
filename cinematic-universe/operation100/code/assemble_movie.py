#!/usr/bin/env python3
"""The Weight of Truth - modular movie assembler (Operation 100-C).

One timeline (timeline.json) lists every segment in order: chapters, and SLOTS for the opening, the three
chapter transitions and the final scene. A slot uses its Gemini clip when `clip` points at a file, otherwise
a labelled placeholder (black, silent, `placeholder_seconds`). Replacing a slot = set `clip`, rerun; only that
segment re-renders (segments are cached by the hash of their recipe).

Rules built in:
  * sources are read-only; outputs never overwrite (new version folder each run)
  * never stretch: scale to fit, pad/blur-fill the rest; any upscale is recorded in the manifest
  * frame timestamps are rebuilt from the frame number (fps, then setpts=N/30/TB) before fitting: an uneven
    source timestamp made the blur-fill overlay drop Ch1's last frame (9,574 of 9,575) - caught by the length check
  * every segment is an exact number of frames at 30 fps, and its audio exactly frames*1600 samples at 48 kHz,
    so the joined movie has no drift; audio stays PCM until one final AAC encode (no per-joint AAC gaps)
  * chapter audio is never re-mixed or loudness-changed; only the Ch1 opening's first 24 s uses the cleaned
    dialogue (ch1_dewhistle_v2), which is sample-identical to the original after the 15.7 s crossfade

Usage: assemble_movie.py timeline.json OUT_VERSION_DIR
Needs: Python 3.10+, ffmpeg/ffprobe 6+ (libx264, aac).
"""
import hashlib, json, pathlib, subprocess as sp, sys, time

FPS, SR = 30, 48000
SPF = SR // FPS  # 1600 samples per frame

def run(cmd):
    r = sp.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit(f"FAILED: {' '.join(map(str, cmd))[:400]}\n{r.stderr[-1500:]}")
    return r.stdout

def probe(p):
    return json.loads(run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(p)]))

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()

def vfilter(kind, W, H, sw, sh):
    """Fit source (sw x sh) into W x H without stretching."""
    if kind == 'blurfill' and abs(sw / sh - W / H) > 0.01:
        return (f"split[a][b];[a]scale={W//8}:{H//8}:force_original_aspect_ratio=increase,crop={W//8}:{H//8},"
                f"gblur=sigma=5,eq=brightness=-0.12:saturation=0.8,scale={W}:{H}:flags=bicubic[bg];"
                f"[b]scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos[fg];"
                f"[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1")
    return (f"scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,"
            f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black,setsar=1")

def render_segment(seg, W, H, cache, tag):
    frames = int(seg['frames'])
    recipe = json.dumps({k: seg.get(k) for k in sorted(seg)}, sort_keys=True) + f'{W}x{H}'
    if seg.get('video'): recipe += sha(seg['video'])
    if seg.get('audio_override'): recipe += sha(seg['audio_override']['file'])
    key = hashlib.sha256(recipe.encode()).hexdigest()[:16]
    out = cache / f"{W}x{H}_{seg['id']}_{key}.mov"  # shared by editions of the same size
    if out.exists(): return out, key, True
    tmp = out.with_suffix('.part.mov')
    nsamp = frames * SPF
    if seg.get('video'):
        st = probe(seg['video'])['streams']; v = next(s for s in st if s['codec_type'] == 'video')
        fc = f"[0:v]fps={FPS},setpts=N/{FPS}/TB,{vfilter(seg.get('fit', 'pad'), W, H, v['width'], v['height'])},format=yuv420p,trim=end_frame={frames},setpts=PTS-STARTPTS[v]"
        inputs = ['-i', seg['video']]
        if seg.get('audio_override'):
            ov = seg['audio_override']; inputs += ['-i', ov['file']]
            cut = int(ov['until_s'] * SR)
            fc += (f";[1:a]aresample={SR},aformat=sample_fmts=s16:channel_layouts=stereo,atrim=end_sample={cut}[a1];"
                   f"[0:a]aresample={SR},aformat=sample_fmts=s16:channel_layouts=stereo,atrim=start_sample={cut},asetpts=PTS-STARTPTS[a2];"
                   f"[a1][a2]concat=n=2:v=0:a=1,apad=whole_len={nsamp},atrim=end_sample={nsamp}[a]")
        else:
            fc += (f";[0:a]aresample={SR},aformat=sample_fmts=s16:channel_layouts=stereo,"
                   f"apad=whole_len={nsamp},atrim=end_sample={nsamp}[a]")
        cmd = ['ffmpeg', '-v', 'error', '-n', *inputs, '-filter_complex', fc, '-map', '[v]', '-map', '[a]']
    else:  # placeholder or card
        secs = frames / FPS
        txt = seg.get('card_text', '')
        vf = f"color=c=black:s={W}x{H}:r={FPS}:d={secs}"
        if txt:
            fs = int(min(W, H) * 0.045)
            lines = txt.split('|')
            draws = ','.join(
                f"drawtext=text='{l}':fontfile=/usr/share/fonts/opentype/inter/Inter-SemiBold.otf:fontsize={fs}:"
                f"fontcolor=0xE6B963:x=(w-tw)/2:y=(h/2)+({i}-{(len(lines)-1)/2})*{int(fs*1.6)}-th/2"
                for i, l in enumerate(lines))
            vf += ',' + draws
        cmd = ['ffmpeg', '-v', 'error', '-n', '-f', 'lavfi', '-i', vf, '-f', 'lavfi', '-i',
               f'anullsrc=r={SR}:cl=stereo', '-filter_complex',
               f"[0:v]format=yuv420p,trim=end_frame={frames}[v];[1:a]aformat=sample_fmts=s16:channel_layouts=stereo,atrim=end_sample={nsamp}[a]",
               '-map', '[v]', '-map', '[a]']
    cmd += ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', str(FPS),
            '-g', '60', '-c:a', 'pcm_s16le', '-ar', str(SR), '-ac', '2', str(tmp)]
    run(cmd); tmp.rename(out)
    return out, key, False

def count(p):
    st = probe(p)['streams']
    v = run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
             'stream=nb_read_packets', '-of', 'csv=p=0', str(p)]).strip()
    a = next(s for s in st if s['codec_type'] == 'audio')
    return int(v), int(round(float(a['duration']) * SR))

def build(tl, outdir):
    cache = pathlib.Path(tl['cache']); cache.mkdir(parents=True, exist_ok=True)
    outdir.mkdir(parents=True, exist_ok=False)
    manifest = {'title': tl['title'], 'built_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                'timeline_sha256': hashlib.sha256(json.dumps(tl, sort_keys=True).encode()).hexdigest(),
                'editions': {}}
    for ed in tl['editions']:
        W, H = ed['size']; tag = ed['name']
        listfile = outdir / f"{tag}_concat.txt"; parts, segs, t = [], [], 0
        for seg in tl['segments']:
            s = dict(seg); s.update(seg.get('per_edition', {}).get(tag, {})); s.pop('per_edition', None)
            if s.get('type') == 'slot':
                clip = s.get('clip')
                if clip and pathlib.Path(clip).exists():
                    s['video'] = clip; s['frames'] = s.get('clip_frames') or count(clip)[0]; state = 'CLIP'
                else:
                    s['frames'] = int(round(s['placeholder_seconds'] * FPS)); state = 'PLACEHOLDER'
            else: state = 'SOURCE' if s.get('video') else 'CARD'
            p, key, cached = render_segment(s, W, H, cache, tag)
            vf, an = count(p)
            ok = vf == s['frames'] and abs(an - s['frames'] * SPF) <= SPF // 2
            src = s.get('video')
            sv = next((x for x in probe(src)['streams'] if x['codec_type'] == 'video'), None) if src else None
            up = bool(sv and min(W / sv['width'], H / sv['height']) > 1.001)
            segs.append({'id': s['id'], 'state': state, 'start_frame': t, 'frames': s['frames'],
                         'start_s': round(t / FPS, 4), 'end_s': round((t + s['frames']) / FPS, 4),
                         'source': src, 'source_sha256': sha(src) if src else None,
                         'source_size': [sv['width'], sv['height']] if sv else None, 'upscaled': up,
                         'fit': s.get('fit', 'pad') if src else None, 'audio_override': s.get('audio_override'),
                         'segment_file': p.name, 'segment_frames_check': 'PASS' if ok else f'FAIL v={vf} a={an}',
                         'cached': cached, 'note': s.get('note', '')})
            if not ok: sys.exit(f'segment length check failed: {segs[-1]}')
            parts.append(p); t += s['frames']
        listfile.write_text(''.join(f"file '{p.resolve()}'\n" for p in parts))
        mov = outdir / f"{tag}_joined.mov"
        run(['ffmpeg', '-v', 'error', '-n', '-f', 'concat', '-safe', '0', '-i', str(listfile), '-c', 'copy', str(mov)])
        mp4 = outdir / f"{ed['filename']}"
        vcodec = ['-c:v', 'copy'] if not ed.get('reencode') else \
            ['-vf', f"scale={ed['reencode']['size'][0]}:{ed['reencode']['size'][1]}:flags=lanczos", '-c:v', 'libx264',
             '-preset', 'veryfast', '-crf', str(ed['reencode'].get('crf', 24)), '-maxrate', ed['reencode'].get('maxrate', '3M'),
             '-bufsize', '6M', '-pix_fmt', 'yuv420p']
        run(['ffmpeg', '-v', 'error', '-n', '-i', str(mov), *vcodec, '-c:a', 'aac', '-b:a', ed.get('abitrate', '256k'),
             '-ar', str(SR), '-movflags', '+faststart', str(mp4)])
        wav = outdir / f"{pathlib.Path(ed['filename']).stem}_MASTER.wav"
        if ed.get('wav_master'):
            run(['ffmpeg', '-v', 'error', '-n', '-i', str(mov), '-vn', '-c:a', 'pcm_s24le', str(wav)])
        mov.unlink()
        manifest['editions'][tag] = {'file': mp4.name, 'bytes': mp4.stat().st_size, 'sha256': sha(mp4),
                                     'frames_expected': t, 'seconds_expected': round(t / FPS, 4), 'size': ed['size'],
                                     'wav_master': wav.name if ed.get('wav_master') else None,
                                     'wav_sha256': sha(wav) if ed.get('wav_master') else None, 'segments': segs}
        print(f"{tag}: {mp4.name} {t} frames {t/FPS:.3f} s")
    (outdir / 'assembly_manifest.json').write_text(json.dumps(manifest, indent=1))
    return manifest

if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    tl = json.loads(pathlib.Path(sys.argv[1]).read_text())
    build(tl, pathlib.Path(sys.argv[2]))
