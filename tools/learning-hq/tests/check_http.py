from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from urllib.request import urlopen
import json,re
ROOT=Path(__file__).resolve().parents[3]
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)))
thread=Thread(target=server.serve_forever,daemon=True);thread.start()
base=f'http://127.0.0.1:{server.server_port}/learn/'
def get(p):
    with urlopen(base+p,timeout=5) as r:
        assert r.status==200 and len(r.read())>0,p
        return (ROOT/'learn'/p).read_bytes()
try:
    html=get('index.html').decode();get('welcome.html');get('sw.js')
    get(re.search(r'<script src="(app-[a-f0-9]+\.js)"></script>',html)[1])
    manifest=json.loads(get('manifest.json'))
    for icon in manifest['icons']:get(icon['src'])
    files=list((ROOT/'learn/courses').glob('*.json'))+list((ROOT/'learn/languages').glob('*.json'))
    for f in files:assert isinstance(json.loads(get(f.relative_to(ROOT/'learn').as_posix())),dict)
    print(f'Local HTTP smoke: shell, welcome, app script, worker, manifest, icons and {len(files)} curriculum JSON files return successful non-empty responses.')
finally:server.shutdown();server.server_close()
