#!/usr/bin/env python3
"""Packs or unpacks the movie version of each lesson.
  movies.py pack <film out folder> <zip>        after film.js: checks each movie, adds a still picture, makes one zip
  movies.py unpack <folder of zips> <learn/movies>   when the site is published: unpacks them and writes index.json"""
import glob, json, os, re, subprocess, sys, zipfile
def pack(d, z):
    out = zipfile.ZipFile(z, 'w', zipfile.ZIP_STORED); L = {}
    for f in sorted(glob.glob(d + '/*.scene.json')):
        j = json.load(open(f, encoding='utf-8')); n = os.path.basename(f)[:-len('.scene.json')]; v = f'{d}/{n}.mp4'
        assert re.fullmatch(r'[\w.-]+', n) and re.fullmatch(r'(K|1?\d)-[a-z]+/\w+', j['id']), (n, j['id'])
        p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', v], capture_output=True, text=True, check=True).stdout)
        assert {'video', 'audio'} <= {s['codec_type'] for s in p['streams']} and float(p['format']['duration']) > 15 and os.path.getsize(v) < 25e6, (n, 'bad movie')
        assert open(f'{d}/{n}.vtt', encoding='utf-8').read().count('-->') > 2, (n, 'no captions')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '9', '-i', v, '-frames:v', '1', '-vf', 'scale=640:-2', '-q:v', '5', f'{d}/{n}.jpg'], check=True)
        for e in ('mp4', 'vtt', 'jpg'): out.write(f'{d}/{n}.{e}', f'{n}.{e}')
        L[j['id']] = n
    assert L, 'no movies found'; out.writestr('lessons.json', json.dumps(L)); out.close(); print(len(L), 'movies packed')
def unpack(src, dst):
    os.makedirs(dst, exist_ok=True); L = {}
    for z in sorted(glob.glob(src + '/*.zip')):
        try:
            a = zipfile.ZipFile(z); assert a.testzip() is None; l = json.loads(a.read('lessons.json'))
            for k, n in l.items():
                assert re.fullmatch(r'(K|1?\d)-[a-z]+/\w+', k) and re.fullmatch(r'[\w.-]+', n)
                for e in ('mp4', 'vtt', 'jpg'): open(f'{dst}/{n}.{e}', 'wb').write(a.read(f'{n}.{e}'))
                L[k] = n
        except Exception as e: print(f'::warning::Skipped {os.path.basename(z)}: {e!r}')
    json.dump({'lessons': L}, open(f'{dst}/index.json', 'w')); print(len(L), 'lesson movies added')
{'pack': pack, 'unpack': unpack}[sys.argv[1]](*sys.argv[2:4])
