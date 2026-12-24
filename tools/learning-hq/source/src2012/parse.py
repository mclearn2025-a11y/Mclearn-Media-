"""Turns the course text in text/u*.txt into unit, deep and teach data for merge.py.
Line markers: #U unit | summary; #L lesson | objective; V term | meaning; C: content; D: deeper; E: example; A: apply;
P task | model answer; Q question | choices (right one starred) || ...; T: talk; X: second example; K think; N decide;
O done list; R reflect; W video search phrase; S source keys."""
import glob, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = {
 'ANT': ['Anthropic: Prompt engineering overview', 'https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview'],
 'OAI': ['OpenAI Help Center: What are tokens and how to count them', 'https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them'],
 'GOO': ['Google AI for Developers: Prompt design strategies', 'https://ai.google.dev/gemini-api/docs/prompting-strategies'],
 'NIST': ['NIST: AI Risk Management Framework', 'https://www.nist.gov/itl/ai-risk-management-framework'],
 'FTC': ['Federal Trade Commission: Consumer advice', 'https://consumer.ftc.gov/'],
 'COPY': ['U.S. Copyright Office: Copyright and Artificial Intelligence', 'https://www.copyright.gov/ai/'],
 'ED': ['U.S. Department of Education: Artificial intelligence', 'https://www.ed.gov/about/ed-overview/artificial-intelligence-ai-guidance'],
 'OWASP': ['OWASP Gen AI Security Project: Prompt injection', 'https://genai.owasp.org/llm2026/llm012026-prompt-injection/'],
 'HHS': ['U.S. Department of Health and Human Services: HIPAA for professionals', 'https://www.hhs.gov/hipaa/for-professionals/index.html'],
 'OSHA': ['OSHA: Control of hazardous energy (lockout/tagout)', 'https://www.osha.gov/control-hazardous-energy'],
 'USCIS': ['USCIS: Citizenship Resource Center', 'https://www.uscis.gov/citizenship'],
}
def parts(s, sep='|'):
    return [x.strip() for x in re.split(r'(?<!\|)\|(?!\|)' if sep == '|' else r'\|\|', s)]
def quiz(s, rot):
    head, rest = s.split('|', 1)
    opts = [parts(o) for o in rest.split('||')]
    opts = [o[-2:] if len(o) > 2 else o for o in opts]
    assert len(opts) == 4 and all(len(o) == 2 for o in opts), 'choices: ' + s[:100]
    assert opts[0][0].startswith('*') and not any(o[0].startswith('*') for o in opts[1:]), 'star: ' + s[:100]
    key, why = opts[0][0][1:].strip(), opts[0][1]
    ch = [o[0] for o in opts[1:]]; ch.insert(rot % 4, key)
    assert len(set(ch)) == 4, 'dup choice: ' + s[:100]
    return {'q': head.strip(), 'choices': ch, 'answer': rot % 4, 'explanation': why, 'whyNot': [[o[0], o[1]] for o in opts[1:]]}
def units():
    out, rot = [], 0
    for p in sorted(glob.glob(os.path.join(HERE, 'text', 'u*.txt'))):
        U = L = None; block = None
        for ln in open(p, encoding='utf8').read().split('\n'):
            m = re.match(r'^(#U|#L|[VPQKNORWS]|[CDEATX]:)(?: |$)(.*)$', ln)
            if m and m[1] in ('#U',):
                a, b = parts(m[2]); U = {'title': a, 'summary': b, 'lessons': []}; block = None; continue
            if m and m[1] == '#L':
                a, b = parts(m[2]); L = {'title': a, 'objective': b, 'terms': [], 'quiz': [], 'practice': [], 'think': [], 'T': '', 'C': '', 'D': '', 'E': '', 'A': '', 'X': ''}
                U['lessons'].append(L); block = None; continue
            if m and m[1][0] in 'CDEATX' and m[1][1:] == ':':
                block = m[1][0]; L[block] = m[2] + '\n' if m[2] else ''; continue
            if m and L is not None:
                k, v = m[1], m[2]
                # A one-letter line is only a marker when it is not ordinary text such as "A good..."
                if k == 'V': a, b = parts(v); L['terms'].append({'t': a, 'd': b})
                elif k == 'P': a, b = parts(v); L['practice'].append({'task': a, 'answer': b})
                elif k == 'Q': L['quiz'].append(quiz(v, rot)); rot += 1
                elif k == 'K': L['think'].append(parts(v))
                elif k == 'N':
                    body, why = v.rsplit('||', 1); f = parts(body)
                    assert f[1].startswith('*') and len(f) in (4, 5), L['title'] + ' N'
                    L['decide'] = {'q': f[0], 'choices': [f[1][1:].strip()] + f[2:], 'answer': 0, 'why': why.strip()}
                elif k == 'O': L['done'] = parts(v)
                elif k == 'R': L['reflect'] = v.strip()
                elif k == 'W': L['watch'] = v.strip()
                elif k == 'S': L['sources'] = [SRC[x] for x in v.split()]
                block = None; continue
            if block: L[block] += ln + '\n'
        out.append(U)
    return out
def lengthen(us):
    rows = [ln.split(' => ') for ln in open(os.path.join(HERE, 'text', 'longer.txt'), encoding='utf8').read().split('\n') if ln.strip()]
    used = [0] * len(rows)
    for u in us:
        for l in u['lessons']:
            for q in l['quiz'] + [l['decide']]:
                for i, (stem, old, new) in enumerate(rows):
                    if q['q'].startswith(stem) and old in q['choices']:
                        used[i] += 1
                        q['choices'] = [new if c == old else c for c in q['choices']]
                        if 'whyNot' in q: q['whyNot'] = [[new if c == old else c, w] for c, w in q['whyNot']]
    assert all(used), 'unused: ' + str([rows[i] for i, n in enumerate(used) if not n])
    return us
def deepen(us):
    by = {l['title']: l for u in us for l in u['lessons']}
    for ln in open(os.path.join(HERE, 'text', 'more.txt'), encoding='utf8').read().split('\n'):
        if ln.strip():
            t, x = ln.split(' => ', 1); by[t]['D'] = by[t]['D'].rstrip() + '\n\n' + x
    return us
def course():
    return deepen(lengthen(units()))
def bank():
    out, cat = [], ''
    for ln in open(os.path.join(HERE, 'text', 'bank.txt'), encoding='utf8').read().split('\n'):
        if ln.startswith('@'): cat = ln[1:].strip()
        elif ln.strip():
            q = quiz(ln, len(out)); q['category'] = cat; out.append(q)
    return out
_C = None
def _course():
    global _C
    if _C is None: _C = course()
    return _C
def unit(n):
    u = _course()[n - 1]
    return {'title': u['title'], 'summary': u['summary'], 'lessons': [
        {'title': l['title'], 'objective': l['objective'], 'content': l['C'].strip(), 'example': l['E'].strip(),
         'terms': l['terms'], 'apply': l['A'].strip(), 'quiz': [dict(q) for q in l['quiz']]} for l in u['lessons']]}
def deep():
    return {l['title']: {'deeper': l['D'].strip(), 'practice': l['practice'], 'sources': l['sources']} for u in _course() for l in u['lessons']}
def teach():
    return {l['title']: {'talk': l['T'].strip(), 'example2': l['X'].strip(), 'think': l['think'], 'decide': l['decide'],
                         'done': l['done'], 'reflect': l['reflect'], 'watch': l['watch']} for u in _course() for l in u['lessons']}
def bankcat(i):
    b = bank(); cats = list(dict.fromkeys(q['category'] for q in b)); c = cats[i]
    return c, [(q['q'], q['choices'], q['answer'], q['explanation']) for q in b if q['category'] == c]
def why():
    return {q['q']: {a: w for a, w in q['whyNot']} for q in bank()}
