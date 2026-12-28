#!/usr/bin/env python3
"""Tests pics/fetch_media.py against a small pretend Commons: allowed licenses are kept and credited, all others are skipped."""
import http.server, io, json, os, shutil, subprocess, sys, tempfile, threading, urllib.parse
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(H, '..', 'pics', 'fetch_media.py'); T = tempfile.mkdtemp(); PORT = 8922
b = io.BytesIO(); Image.new('RGB', (960, 640), (200, 40, 40)).save(b, 'JPEG'); JPG = b.getvalue()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc=size=1280x720:rate=30:duration=12', '-c:v', 'libvpx', '-b:v', '1M', T + '/v.webm'], check=True); VID = open(T + '/v.webm', 'rb').read()
LIC = {'pd.jpg': ('Public domain', 'NASA'), 'cc0.jpg': ('CC0', '<a href="x">Ann &amp; Bo</a>'), 'by.jpg': ('CC BY 2.0', 'Cy'), 'sa.jpg': ('CC BY-SA 4.0', 'Di'), 'nc.jpg': ('CC BY-NC 2.0', 'Ed'), 'gfdl.jpg': ('GFDL 1.2', 'Fy'), 'none.jpg': ('', 'Gi'), 'byno.jpg': ('CC BY 4.0', ''), 'v.webm': ('Public domain', 'USGS')}
class S(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        u = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(u.query)
        if u.path == '/api':
            n = q['titles'][0][5:]; l = LIC.get(n); base = f'http://localhost:{PORT}/f/{n}'
            body = json.dumps({'query': {'pages': [{'title': n, 'missing': True} if not l else {'title': n, 'imageinfo': [{'url': base, 'thumburl': base, 'size': 1000, 'extmetadata': {'LicenseShortName': {'value': l[0]}, 'Artist': {'value': l[1]}}}]}]}}).encode()
        else: body = VID if u.path.endswith('.webm') else JPG
        self.send_response(200); self.end_headers(); self.wfile.write(body)
threading.Thread(target=http.server.ThreadingHTTPServer(('localhost', PORT), S).serve_forever, daemon=True).start()
L = T + '/learn'; os.makedirs(L + '/pics/photo'); shutil.copy(os.path.join(H, '..', '..', '..', 'learn', 'pics', 'CREDITS.txt'), L + '/pics/'); os.makedirs(T + '/data'); open(T + '/data/photos.txt', 'w').write('🐱 cat\n🍎 oldapple\n')
open(T + '/list.txt', 'w').write('\n'.join([f'photo | {k.split(".")[0]} | {e} | {k}' for k, e in zip([x for x in LIC if x != 'v.webm'], '🍎🍌🍇🍉🍒🍑🥝🥥')] + ['photo | gone | 🥭 | gone.jpg', 'clip | volcano | 🌋 s2_land | v.webm | 2 | 8 | Lava']))
env = dict(os.environ, LEARN=L, DATA=T + '/data', COMMONS_API=f'http://localhost:{PORT}/api', WAIT='0', NO_PROXY='localhost', no_proxy='localhost')
bad = 0
def ok(n, c, x=''):
    global bad; bad += not c; print('ok  ' if c else 'FAIL', n, '' if c else x)
for turn in (1, 2):
    r = subprocess.run([sys.executable, F, T + '/list.txt'], env=env, capture_output=True, text=True); ok(f'run {turn} finishes', r.returncode == 0, r.stderr[-400:])
ph = sorted(os.listdir(L + '/pics/photo')); ok('only public domain, CC0 and CC BY photos are kept', ph == ['by.jpg', 'cc0.jpg', 'pd.jpg'], ph)
ok('photos are 480 by 480', Image.open(L + '/pics/photo/pd.jpg').size == (480, 480))
c = open(L + '/pics/CREDITS.txt').read(); ok('credits are written once, in plain words', c.count('by.jpg: "by" by Cy. CC BY 2.0.') == 1 and 'by Ann & Bo.' in c and 'MIT License (Fluent Emoji)' in c and c.count('Photos from Wikimedia') == 1, c[-900:])
p = open(T + '/data/photos.txt').read(); ok('older photos stay, replaced ones go', '🐱 cat' in p and 'oldapple' not in p and '🍎 pd' in p, p)
v = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', L + '/clips/volcano.mp4'], capture_output=True, text=True).stdout)
ok('clip is 8 seconds, silent, web video', len(v['streams']) == 1 and v['streams'][0]['codec_name'] == 'h264' and abs(float(v['format']['duration']) - 8) < .2 and os.path.exists(L + '/clips/volcano.jpg') and 'USGS' in open(L + '/clips/CREDITS.txt').read())
shutil.rmtree(T); print(bad, 'failed'); sys.exit(bool(bad))
