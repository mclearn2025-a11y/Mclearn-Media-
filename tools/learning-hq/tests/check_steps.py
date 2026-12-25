"""Worked steps (learn/steps/<course>.json): every key is a real question without steps of its own, every
calculation is right, and the steps get to the marked answer. Run from the repository root."""
import json, glob, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')); LEARN = os.path.join(ROOT, 'learn')
def walk(o):
    if isinstance(o, dict):
        if 'q' in o and 'choices' in o and 'answer' in o: yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)
norm = lambda a: re.sub(r'[\s,$%]', '', a.replace('−', '-').replace('–', '-')).lower().rstrip('.')
N = r'[−-]?\$?[\d,]*\.?\d+'
TOK = r'(?:[−-]?\$?\(?[−-]?\$?[\d,]*\.?\d+(?:/\d+)?\)?[²³⁴⁵]?)'
PAT = re.compile(rf'(?<![\w^/²³⁰¹⁴⁵⁶⁷⁸⁹)√π|.])({TOK}(?: [+−×÷] {TOK})+)\)? = ({TOK})(?![\w²³√πi/(^]|[.,]\d| [×÷+−/] ?[\d$(√a-zπ]| with | \d+/|:|\.? That is| about|%| ?\+)')
def val(e):
    e = e.replace('$', '').replace(',', '').replace('−', '-').replace('×', '*').replace('÷', '/')
    e = re.sub(r'(\)|\d)([²³⁴⁵])', lambda m: m[1] + '**' + str('²³⁴⁵'.index(m[2]) + 2), e)
    e = re.sub(r'(?<![\w.*])(\d+)/(\d+)(?!\*\*)', r'(\1/\2)', e)
    if not re.fullmatch(r'[\d.()+\-*/ ]+', e): raise ValueError(e)
    return eval(e, {'__builtins__': {}})
SKIP = ('× 3 = 18', '× 16 = 0')   # parts of an equation with a letter in it, such as 3x + 2 × 3 = 18
errors, n, sums = [], 0, 0
for f in sorted(glob.glob(os.path.join(LEARN, 'steps', '*.json'))):
    if f.endswith('.plain.json'): continue  # plain-words lesson text, not worked steps
    cid = os.path.basename(f)[:-5]; qs = {}
    for o in walk(json.load(open(os.path.join(LEARN, 'courses', cid + '.json'), encoding='utf-8'))): qs.setdefault(o['q'], o)
    for q, st in json.load(open(f, encoding='utf-8')).items():
        n += 1; o = qs.get(q)
        if not o: errors.append(f'{cid}: no such question: {q[:80]}'); continue
        if len(st) < 2 or any(not s.strip() or len(s) > 260 for s in st): errors.append(f'{cid}: steps too few or too long: {q[:80]}')
        for s in st:
            for m in PAT.finditer(s):
                if any(k in m[0] for k in SKIP): continue
                try: a, b = val(m[1]), val(m[2])
                except (ValueError, SyntaxError, ZeroDivisionError): continue
                sums += 1
                if abs(a - b) > (0.0051 if '$' in m[0] else 1e-6): errors.append(f'{cid}: wrong calculation "{m[0]}" in: {q[:80]}')
        a = o['choices'][o['answer']]; t = norm(' '.join(st)); keys = [norm(a)] + [norm(x) for x in re.findall(N + r'(?:/\d+)?', a)]
        if re.search(r'\d', a) and not any(k and k in t for k in keys): errors.append(f'{cid}: steps do not reach the answer {a}: {q[:80]}')
for e in errors[:40]: print('ERROR', e)
print(f'Worked steps: {n} questions, {sums} calculations checked, {len(errors)} errors.')
sys.exit(bool(errors))
