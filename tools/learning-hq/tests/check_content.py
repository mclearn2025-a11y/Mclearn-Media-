"""Content checks for every course file in learn/courses/.

Run from the repository root:  python3 -I tools/learning-hq/tests/check_content.py [--warnings]
Exits with an error (and the GitHub workflow fails) for real faults:
  - a question with a missing or out-of-range answer key, fewer than 2 choices, an empty
    question or explanation, or two identical choices
  - the same question text keyed to different answers
  - a bank category that the course's timed exam does not use
  - a course file listed in the service worker (learn/sw.js) that does not exist
  - a lesson without a title or content
  - evidence.json: undated or future reviews, placeholder or missing reviewer names, subject/assessment reviews
    without a credential, an official exam course with no evidence entry
  - a course reference or lesson source without an https URL or a descriptive label
  - crosswalk rows naming bank categories no question uses, topics with no lesson or a lesson that does not exist
  - a bank item with no domain tag, a malformed why-not rationale, a missing passage, a bank size that no longer
    matches its published segments (question positions are permanent ids)
  - media.json: self-hosted video without captions or transcript, audio without transcript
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
    cov=d.get('translationCoverage',{}).get('es')
    partial=bool(cov and cov=={'units':len(o.get('units',[])),'lessons':sum(len(u.get('lessons',[])) for u in o.get('units',[])),'bank':len(o.get('bank',[]))} and cov['units']<len(d['units']) and cov['bank']<len(d['questions']))
    if len(o.get('units', [])) != len(d.get('units', [])) and not partial: errors.append(f'{name}: unit count differs from the English course'); continue
    if not partial and len(o.get('bank',[]))!=len(d.get('questions',[])): errors.append(f'{name}: bank count differs')
    for ui, (ou, u) in enumerate(zip(o['units'], d['units'])):
        if len(ou.get('lessons', [])) != len(u.get('lessons', [])): errors.append(f'{name} unit {ui + 1}: lesson count differs'); continue
        for li, (ol, l) in enumerate(zip(ou['lessons'], u['lessons'])):
            for k, (oq, q) in enumerate(zip(ol.get('quiz', []) or [], l.get('quiz', []) or [])):
                if 'answer' in oq or len(oq.get('choices', [])) != len(q.get('choices', [])): errors.append(f'{name} unit {ui + 1} lesson {li + 1} quick check {k + 1}: does not line up with English')
    for i, (oq, q) in enumerate(zip(o.get('bank', []), d.get('questions', []))):
        if 'answer' in oq or len(oq.get('choices', [])) != len(q.get('choices', [])): errors.append(f'{name} bank #{i + 1}: does not line up with English')

# ---- Evidence, sources, outline mapping, question records and media accessibility ----
URL = re.compile(r'^https://[a-z0-9.-]+\.[a-z]{2,}(/[^\s"<>]*)?$', re.I)
VAGUE = {'link', 'source', 'here', 'click here', 'website', 'more', 'read more', 'pdf', 'article'}
PLACEHOLDER = re.compile(r'^(tbd|tba|todo|n/?a|none|name|reviewer|expert|john doe|jane doe|test|x+|\?+)$', re.I)
DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
import datetime
def date_ok(v): 
    if not isinstance(v, str) or not DATE.match(v): return False
    try: return datetime.date.fromisoformat(v) <= datetime.date.today() + datetime.timedelta(days=1)
    except ValueError: return False

def check_source(where, s):
    if not (isinstance(s, (list, tuple)) and len(s) == 2): errors.append(f'{where}: a source must be [label, https link]'); return
    label, url = str(s[0]).strip(), str(s[1]).strip()
    if not URL.match(url): errors.append(f'{where}: source link is not a valid https URL: {url[:80]}')
    if len(label) < 8 or label.lower() in VAGUE or label.lower().startswith(('http:', 'https:', 'www.')): errors.append(f'{where}: source label "{label[:60]}" does not say what the source is')

def check_review(where, r, kinds=('content', 'subject', 'assessment')):
    if not isinstance(r, dict): errors.append(f'{where}: each review must be an object'); return
    if r.get('kind') not in kinds: errors.append(f'{where}: kind must be one of {", ".join(kinds)}')
    if not date_ok(r.get('date')): errors.append(f'{where}: date must be a real YYYY-MM-DD date, not in the future')
    by = str(r.get('by', '')).strip()
    if not by or PLACEHOLDER.match(by) or len(by.split()) < 2: errors.append(f'{where}: "by" must be the reviewer\'s real full name (never a placeholder)')
    if not str(r.get('scope', '')).strip(): errors.append(f'{where}: say what was reviewed (scope)')
    if r.get('kind') in ('subject', 'assessment') and not str(r.get('credential', '')).strip(): errors.append(f'{where}: a {r.get("kind")} review needs the reviewer\'s credential')
    if r.get('record') and not URL.match(str(r['record'])): errors.append(f'{where}: record must be an https link')

ev_path = os.path.join(ROOT, 'tools', 'learning-hq', 'source', 'evidence.json')
try: EV = json.load(open(ev_path, encoding='utf-8'))
except Exception as e: EV = {'courses': {}}; errors.append(f'evidence.json: cannot load it ({e})')
course_ids = {os.path.basename(f)[:-5] for f in glob.glob(os.path.join(COURSES, '*.json')) if not f.endswith('.es.json')}
for cid, ev in list((EV.get('courses') or {}).items()) + [('(original courses)', EV.get('original') or {})]:
    w = f'evidence.json {cid}'
    if cid != '(original courses)' and cid not in course_ids: errors.append(f'{w}: no such course file')
    if not date_ok(ev.get('aligned')): errors.append(f'{w}: aligned must be a YYYY-MM-DD date, not in the future')
    if not str(ev.get('checked', '')).strip(): errors.append(f'{w}: say honestly what was checked')
    if ev.get('next') and not DATE.match(str(ev['next'])): errors.append(f'{w}: next must be YYYY-MM-DD')
    sc = ev.get('specCompared')
    if sc:
        if not (date_ok(sc.get('date')) and str(sc.get('document', '')).strip()): errors.append(f'{w}: specCompared needs a date and the official document')
        if not str(sc.get('by', '')).strip() or PLACEHOLDER.match(str(sc.get('by', '')).strip()): errors.append(f'{w}: specCompared needs who compared it')
    for k, r in enumerate(ev.get('reviews') or []): check_review(f'{w} review {k + 1}', r)
    if 'reviewer' in ev: errors.append(f'{w}: use reviews: [...] instead of a reviewer field')

for f in sorted(glob.glob(os.path.join(COURSES, '*.json'))):
    name = os.path.basename(f)
    if name.endswith('.es.json'): continue
    d = json.load(open(f, encoding='utf-8')); cid = d.get('id')
    qs = d.get('questions', []); lessons = [l for u in d.get('units', []) for l in u.get('lessons', [])]
    cw = d.get('crosswalk')
    if cw and cid not in (EV.get('courses') or {}): errors.append(f'{name}: official exam prep course with no entry in evidence.json')
    for k, s in enumerate(d.get('refs') or []): check_source(f'{name} course reference {k + 1}', s)
    for li, l in enumerate(lessons):
        for k, s in enumerate(l.get('sources') or []): check_source(f'{name} lesson {li + 1} source {k + 1}', s)
        for key in ('video', 'audio'):
            if l.get(key) and not str(l[key]).startswith(('https://', 'media/')) and not re.fullmatch(r'[\w-]{11}', str(l[key])): errors.append(f'{name} lesson {li + 1}: {key} must be an https link, a media/ file or a YouTube id')
        if l.get('audio') and not l.get('transcript'): warns.append(f'{name} lesson {li + 1}: audio has no transcript')
    # Question records: a question's position is its permanent id (learner history is keyed by it), so the
    # published size must match the last bank segment, and every item needs a domain tag.
    segs = d.get('bankSegments')
    if qs and segs and segs[-1] != len(qs): errors.append(f'{name}: bankSegments ends at {segs[-1]} but the bank has {len(qs)} questions (positions would shift)')
    if segs and any(b <= a for a, b in zip(segs, segs[1:])): errors.append(f'{name}: bankSegments must only grow')
    for i, q in enumerate(qs):
        if not str(q.get('category', '')).strip(): errors.append(f'{name} bank #{i + 1}: no domain (category) tag')
        for pair in q.get('whyNot') or []:
            if not (isinstance(pair, list) and len(pair) == 2 and pair[0] in q['choices'] and q['choices'].index(pair[0]) != q['answer'] and str(pair[1]).strip()):
                errors.append(f'{name} bank #{i + 1}: whyNot entry must name a wrong choice and say why it is wrong'); break
        if q.get('p') and q['p'] not in (d.get('passages') or {}): errors.append(f'{name} bank #{i + 1}: passage {q["p"]} is missing')
    if any(q.get('rc') for q in qs) and not all(q.get('rc') for q in qs): errors.append(f'{name}: some bank items have an official reporting category and some do not')
    # Crosswalk: every row maps to real bank categories, every topic to real lessons.
    if cw:
        if not str(cw.get('source', '')).strip(): errors.append(f'{name}: crosswalk has no official source named')
        names = {q.get('category', '').lower() for q in qs} | {q.get('rc', '').lower() for q in qs}
        for r in cw.get('rows', []):
            w = f'{name} crosswalk "{r.get("cat", "?")}"'
            if r.get('group') is None and not r.get('bank') and not r.get('topics'): errors.append(f'{w}: row has no bank categories or topics')
            for b in r.get('bank', []):
                if b.lower() not in names: errors.append(f'{w}: bank category "{b}" is not used by any question')
            for t in r.get('topics', []):
                if not t.get('lessons'): errors.append(f'{w}: topic "{t.get("t", "")[:60]}" has no lesson')
                if any(not isinstance(x, int) or not 0 <= x < len(lessons) for x in t.get('lessons', [])): errors.append(f'{w}: topic "{t.get("t", "")[:60]}" points to a lesson that does not exist')
                if not t.get('q'): warns.append(f'{w}: topic "{t.get("t", "")[:60]}" has no tagged practice items')

# Media accessibility (learn/media.json, edited from the Video studio): self-hosted video needs captions or a
# transcript; audio needs a transcript; YouTube videos should have edited captions.
try: MEDIA = json.load(open(os.path.join(ROOT, 'learn', 'media.json'), encoding='utf-8'))
except Exception as e: MEDIA = {}; errors.append(f'media.json: not valid JSON ({e})')
for cid, per in (MEDIA or {}).items():
    if cid not in course_ids: errors.append(f'media.json: unknown course {cid}'); continue
    for key, m in (per or {}).items():
        if not isinstance(m, dict): continue
        w = f'media.json {cid} {key}'
        for k in ('mp4', 'vtt', 'audio'):
            if m.get(k) and not str(m[k]).startswith(('https://', 'media/')): errors.append(f'{w}: {k} must be an https link or a media/ file')
        if m.get('mp4') and not (m.get('vtt') or m.get('transcript')): errors.append(f'{w}: self-hosted video needs captions (vtt) or a transcript')
        if m.get('audio') and not m.get('transcript') and key != 'intro': errors.append(f'{w}: audio needs a transcript')
        if m.get('yt') and not (m.get('captions') or m.get('transcript')): warns.append(f'{w}: YouTube video has no edited captions or transcript recorded')

sw = open(os.path.join(ROOT, 'learn', 'sw.js'), encoding='utf-8').read()
for path in re.findall(r'"\./(courses/[^"]+)"', sw):
    if not os.path.exists(os.path.join(ROOT, 'learn', path)): errors.append(f'sw.js lists {path}, which does not exist')

if SHOW_WARN:
    for w in warns: print('WARNING', w)
for e in errors: print('ERROR', e)
print(f'{len(glob.glob(os.path.join(COURSES, "*.json")))} course files checked: {len(errors)} errors, {len(warns)} items for a human look.')
sys.exit(1 if errors else 0)
