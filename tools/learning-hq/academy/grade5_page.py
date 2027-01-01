"""Builds learn/grade5.html from grade5-bank.json with the page every grade shares (see grades/build.py)."""
import json,sys,pathlib
H=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(H.parent/'grades')); import build
p=build.page('5',json.loads((H/'grade5-bank.json').read_text(encoding='utf-8'))); o=H.parents[2]/'learn'/'grade5.html'
if '--check' in sys.argv: assert o.read_text(encoding='utf-8')==p
else: o.write_text(p,encoding='utf-8'); print('grade5.html',len(p.encode())//1024,'KB')
