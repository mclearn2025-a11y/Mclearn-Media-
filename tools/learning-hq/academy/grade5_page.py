"""Builds learn/grade5.html from grade5-bank.json and grade5.template.html. The drawings come from page.template.html, so both pages draw the same way."""
import json,sys,pathlib,hashlib
H=pathlib.Path(__file__).resolve().parent; t=(H/'page.template.html').read_text(encoding='utf-8'); i=t.index('function drawPic('); d=t[i:t.index('function renderQuiz(',i)].rstrip()
b=json.dumps(json.loads((H/'grade5-bank.json').read_text(encoding='utf-8')),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
p=(H/'grade5.template.html').read_text(encoding='utf-8').replace('/*DRAW*/',d).replace('BANK_VERSION',hashlib.sha256(b.encode()).hexdigest()[:10]).replace('DATA_HERE',b); o=H.parents[2]/'learn'/'grade5.html'
if '--check' in sys.argv: assert o.read_text(encoding='utf-8')==p
else: o.write_text(p,encoding='utf-8'); print('grade5.html',len(p.encode())//1024,'KB')
