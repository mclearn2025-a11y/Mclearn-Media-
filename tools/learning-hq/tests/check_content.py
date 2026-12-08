"""Content checks for every course file in learn/courses/.

Run from the repository root:  python3 -I tools/learning-hq/tests/check_content.py [--warnings]
Exits with an error (and the GitHub workflow fails) for real faults:
  - a question with a missing or out-of-range answer key, fewer than 2 choices, an empty
    question or explanation, or two identical choices
  - the same question text keyed to different answers
  - a bank category that the course's timed exam does not use
  - a course file listed in the service worker (learn/sw.js) that does not exist
  - a lesson without a title or content
With --warnings it also lists items worth a human look (they never fail the build):
  - the explanation quotes another choice word for word but not the keyed one
  - a numeric keyed answer whose number never appears in the explanation
  - "all of the above" / "none of the above" choices
"""
import glob, json, os, re, sys, collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
COURSES = os.path.join(ROOT, 'learn', 'courses')
SHOW_WARN = '--warnings' in sys.argv
errors, warns = [], []
norm = lambda s: re.sub(r'\s+', ' ', str(s)).strip().lower()
num = lambda s: re.fullmatch(r'[-−]?\$?\d[\d,]*(\.\d+)?%?', norm(s).replace(' ', ''))


def exam_cats():
    """Category names used by EXAMS in exam.js, per course id."""
    src = open(os.path.join(ROOT, 'tools', 'learning-hq', 'source', 'exam.js'), encoding='utf-8').read()
    out = {}
    for m in re.finditer(r'\n  (\w+):\{name:', src):
        cid, start = m.group(1), m.end()
        nxt = re.search(r'\n  \w+:\{name:', src[start:])
        block = src[start:start + (nxt.start() if nxt else len(src))]
        found = set()
        for inner in re.findall(r"\[\s*'[^']+',\s*[\d.]+,\s*\[([^\]]*)\]", block): found |= set(re.findall(r"'([^']+)'", inner))
        out[cid] = found
    return out


def check_q(where, q):
    ch = q.get('choices') or []
    if not str(q.get('q', '')).strip(): errors.append(f'{where}: empty question text')
    if len(ch) < 2: errors.append(f'{where}: fewer than 2 choices')
    a = q.get('answer')
    if not isinstance(a, int) or not 0 <= a < len(ch): errors.append(f'{where}: answer key {a!r} is not one of the {len(ch)} choices'); return
    if not str(q.get('explanation', '')).strip(): errors.append(f'{where}: no explanation')
    if len({norm(c) for c in ch}) < len(ch): errors.append(f'{where}: two choices are the same')
    ex = norm(q.get('explanation', ''))
    if any(norm(c) in ('all of the above', 'none of the above') for c in ch): warns.append(f'{where}: uses all/none of the above')
    key = norm(ch[a])
    others = [norm(c) for k, c in enumerate(ch) if k != a and len(norm(c)) > 6]
    if len(key) > 6 and key not in ex and any(o in ex and o not in key for o in others):
        warns.append(f'{where}: explanation quotes another choice, not the keyed one | Q: {q["q"][:90]} | key: {ch[a][:60]}')
    if num(ch[a]):
        n = re.sub(r'[^\d.]', '', ch[a]).rstrip('.')
        if n and n not in re.sub(r'(?<=\d),(?=\d)', '', ex): warns.append(f'{where}: keyed number {ch[a]} not in explanation | Q: {q["q"][:90]}')


cats = exam_cats()
for f in sorted(glob.glob(os.path.join(COURSES, '*.json'))):
    name = os.path.basename(f)
    if name.endswith('.es.json'): continue
    try: d = json.load(open(f, encoding='utf-8'))
    except Exception as e: errors.append(f'{name}: not valid JSON ({e})'); continue
    cid = d.get('id') or name[:-5]
    seen = {}
    for i, q in enumerate(d.get('questions', [])):
        check_q(f'{name} bank #{i + 1}', q)
        k = norm(q.get('q', '')) + '|' + '|'.join(sorted(norm(c) for c in q.get('choices', [])))
        ans = norm(q['choices'][q['answer']]) if isinstance(q.get('answer'), int) and q.get('choices') and q['answer'] < len(q['choices']) else None
        if k in seen and seen[k][1] != ans: errors.append(f'{name} bank #{i + 1}: same question as #{seen[k][0]} but a different answer')
        seen.setdefault(k, (i + 1, ans))
        if cid in cats and cats[cid] and q.get('category') not in cats[cid]: errors.append(f'{name} bank #{i + 1}: category "{q.get("category")}" is not in the exam format')
    for ui, u in enumerate(d.get('units', [])):
        for li, l in enumerate(u.get('lessons', [])):
            w = f'{name} unit {ui + 1} lesson {li + 1}'
            if not str(l.get('title', '')).strip() or not str(l.get('content', '')).strip(): errors.append(f'{w}: missing title or content')
            for k, q in enumerate(l.get('quiz', []) or []): check_q(f'{w} quick check {k + 1}', q)
    pos = collections.Counter(q.get('answer') for q in d.get('questions', []))
    tot = sum(pos.values())
    if tot >= 40 and max(pos.values()) / tot > 0.4: warns.append(f'{name}: {max(pos.values())} of {tot} answers sit in the same position (shuffled on screen, so learners are not affected)')

# Spanish overlays (<id>.es.json): text only, and every item must line up with the English course.
for f in sorted(glob.glob(os.path.join(COURSES, '*.es.json'))):
    name = os.path.basename(f)
    try: o = json.load(open(f, encoding='utf-8')); d = json.load(open(f[:-8] + '.json', encoding='utf-8'))
    except Exception as e: errors.append(f'{name}: cannot load it or its English course ({e})'); continue
    if len(o.get('units', [])) != len(d.get('units', [])): errors.append(f'{name}: unit count differs from the English course'); continue
    for ui, (ou, u) in enumerate(zip(o['units'], d['units'])):
        if len(ou.get('lessons', [])) != len(u.get('lessons', [])): errors.append(f'{name} unit {ui + 1}: lesson count differs'); continue
        for li, (ol, l) in enumerate(zip(ou['lessons'], u['lessons'])):
            for k, (oq, q) in enumerate(zip(ol.get('quiz', []) or [], l.get('quiz', []) or [])):
                if 'answer' in oq or len(oq.get('choices', [])) != len(q.get('choices', [])): errors.append(f'{name} unit {ui + 1} lesson {li + 1} quick check {k + 1}: does not line up with English')
    for i, (oq, q) in enumerate(zip(o.get('bank', []), d.get('questions', []))):
        if 'answer' in oq or len(oq.get('choices', [])) != len(q.get('choices', [])): errors.append(f'{name} bank #{i + 1}: does not line up with English')

sw = open(os.path.join(ROOT, 'learn', 'sw.js'), encoding='utf-8').read()
for path in re.findall(r'"\./(courses/[^"]+)"', sw):
    if not os.path.exists(os.path.join(ROOT, 'learn', path)): errors.append(f'sw.js lists {path}, which does not exist')

if SHOW_WARN:
    for w in warns: print('WARNING', w)
for e in errors: print('ERROR', e)
print(f'{len(glob.glob(os.path.join(COURSES, "*.json")))} course files checked: {len(errors)} errors, {len(warns)} items for a human look.')
sys.exit(1 if errors else 0)
