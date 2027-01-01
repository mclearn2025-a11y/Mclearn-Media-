"""Builds learn/grade-k.html, grade-1.html ... grade-12.html from banks.json and the shared page (academy/grade5.template.html), and gives academy/grade5_page.py the
same parts for Grade 5. Grade 5 keeps its own larger bank. Run: python3 build.py [--check]"""
import json, sys, re, pathlib, hashlib, html
H = pathlib.Path(__file__).resolve().parent; LQ = H.parent; LEARN = LQ.parents[1] / 'learn'; sys.path.insert(0, str(H)); import required as RQ
GR = ['K'] + [str(n) for n in range(1, 13)]; rd = lambda p: p.read_text(encoding='utf-8'); e = lambda s: html.escape(str(s), quote=True)
name = lambda g: 'Kindergarten' if g == 'K' else 'Grade ' + g
file = lambda g: 'grade5.html' if g == '5' else f'grade-{g.lower()}.html'
SUB5 = {'English and Reading': 'English', 'Math': 'Mathematics', 'Spelling': None}   # Grade 5's bank uses these subject names
def req(g):
    fix = lambda s: SUB5.get(s, s) if g == '5' else s; R = RQ.rows(g); hi = g in RQ.HIGH; on = sorted({fix(r[3]) for r in R if r[3] and fix(r[3])})
    li = ''.join(f'<li><strong>{e(n)}</strong>{f" <span class=cr>({c} credit)</span>" if c else ""}{" <span class=badge>Required</span>" if st else " <span class=badge>Required credit</span>" if hi and c else ""}<br>' + (f'<span class="small">{e(t)}</span><br>' if t else '') + ' '.join(([f'<a href="#sub-{re.sub(r"[^a-z]+", "-", fix(s).lower())}">On this page</a>'] if s and fix(s) else []) + ([f'<a href="{e(l)}">{"Introductory class" if "academy" in l else "Open"}</a>'] if l else [])) + '</li>' for n, c, st, s, l, t in R)
    top = f'<p>{RQ.YEAR[g]}. These are the classes students usually take this year. Your school decides the year.</p><p class="small">The credits and the Required labels follow <strong>Mississippi\'s traditional diploma: 24 credits</strong>. <strong>Required</strong> means that exact class. <strong>Required credit</strong> means you need the credit, but another class in that subject may count. Other states ask for different numbers. <a href="./#mystate">Find your state\'s education office</a>, and check with your school counselor.</p>' if hi else '<p>These are the classes every student takes at this grade. Your school may add more.</p>'
    el = '<h3>More classes you can add</h3><div class="row">' + ''.join(f'<a class="btn" href="{e(l)}">{e(n)}</a>' for n, l in RQ.ELECT) + '</div><p><a class="btn main" href="credits.html">What credits are and why they matter</a></p>' if hi else '<p><a href="credits.html">High school is next. Learn how credits work</a></p>' if g in RQ.MID else ''
    h = f'<section class="card req" id="required"><h2>{"Required classes this year" if hi or g in RQ.MID else "What you learn this year"}</h2>{top}<ul>{li}</ul>{el}</section>'
    return 'const REQS=' + json.dumps(on if hi or g in RQ.MID else []) + ',REQ=()=>' + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + ';'
SYNC = """/* A class passed in the app counts here too, for the first learner on this device. Read only: this page never changes the app's record. */
try{const a=JSON.parse(localStorage.getItem("mclearn_learning_headquarters_v1")||"{}"),ct=(((a.k12||{}).p||{}).me||{}).ct||{},k=S.k["Learner 1"];if(k){k.c=k.c||{};ALL.forEach(l=>{const r=ct[l.id.replace("/",":")];if(r&&r.best>=PASS&&!((k.c[l.id]||{}).b>=r.best))k.c[l.id]={...(k.c[l.id]||{n:0}),b:r.best,n:Math.max(1,(k.c[l.id]||{}).n||0),at:Date.now()}})}}catch(e){}"""
def pics():   # the picture rules the questions need, from the app's own stylesheet
    css = re.sub(r'/\*.*?\*/', '', rd(LQ / 'source' / 'k12.css') + rd(LQ / 'source' / 'k12plus.css'), flags=re.S); return ''.join(m for m in re.findall(r'[^{}]+\{[^{}]*\}', css) if re.search(r'\.k12-(pic|em|gap|x|tenf|tf|row|op|sh|un|face|clock|shape|bar)\b', m.split('{')[0]) and '@' not in m).replace('\n', '')
def page(g, bank):
    b = json.dumps(bank, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c'); d = rd(LQ / 'academy' / 'grade5-drawing.js').rstrip(); five = g == '5'
    opts = '<option value="prek.html">Pre-K</option>' + ''.join(f'<option value="{file(x)}"{" selected" if x == g else ""}>{"K" if x == "K" else x}</option>' for x in GR)
    p = rd(LQ / 'academy' / 'grade5.template.html').replace('/*DRAW*/', d).replace('/*GATEKIT*/', rd(LQ / 'source' / 'gatekit.js')).replace('BANK_VERSION', hashlib.sha256(b.encode()).hexdigest()[:10]).replace('/*REQUIRED*/', req(g)).replace('/*SYNC*/', '' if five else SYNC)
    p = p.replace('GRADE_OPTIONS', opts).replace('FULL_LESSON', 'academy.html#course/${l.u.id}' if five else './#k12/${l.id}').replace('${FULL_LABEL}', 'Open the full lesson' if five else 'Open the animated video lesson').replace('GKEY', 'grade' + g.lower()).replace('GNAME', name(g)).replace('</style><link', pics() + '</style><link', 1)
    p = p.replace('<h2>${E(s)}${REQS', '<h2 id="sub-${s.toLowerCase().replace(/[^a-z]+/g,"-")}">${E(s)}${REQS')
    if not five: p = p.replace('lessons from all four subjects', 'lessons from every subject').replace('Science, social studies and English use the same questions in a new order', 'Other subjects use the same questions in a new order').replace('A teacher has not reviewed these tests yet.', 'A teacher has not reviewed these lessons or tests yet.')
    if g in ('K', '1', '2'): p = p.replace('<body>', '<body class="young">', 1)
    return p.replace('DATA_HERE', b)
def main():
    B = json.loads(rd(H / 'banks.json')); bad = 0
    for g in GR:
        if g == '5': continue
        p = page(g, B[g]); o = LEARN / file(g)
        if '--check' in sys.argv: bad += not o.exists() or rd(o) != p
        else: o.write_text(p, encoding='utf-8'); print(file(g), len(p.encode()) // 1024, 'KB', sum(len(u['l']) for u in B[g]), 'classes')
    t = '/* Written by grades/build.py from grades/required.py. */\nconst GR_REQ = ' + json.dumps({g: [[r[0], r[1], r[2]] for r in RQ.rows(g)] for g in GR if g in RQ.MID or g in RQ.HIGH}, ensure_ascii=False) + ';\n'; o = LQ / 'source' / 'gradesdata.js'
    if '--check' in sys.argv: bad += rd(o) != t
    else: o.write_text(t, encoding='utf-8')
    assert not bad, f'{bad} grade pages do not match their bank'
if __name__ == '__main__': main()
