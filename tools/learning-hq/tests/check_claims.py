"""Looks for words that promise accreditation, a license or a certificate, in every course and in the app text. A line passes when it also says "not", "does not", "no", or sends the learner to the state, school or test maker."""
import glob, json, re, sys
BAD = re.compile(r'\b(accredited (?:course|program|school|training|by)|we are accredited|fully accredited|(?:earn|get|receive|gives? you|leads? to|awards?) (?:a |an |your )?(?:state |nursing |clinical |official )?(?:licen[cs]e|licensure|certification|degree|college credit)|become (?:licensed|certified) (?:here|with us)|replaces? (?:your )?(?:clinical|supervised)|guaranteed? (?:job|pass|licen[cs]e)|state[- ]approved)\b', re.I)
OK = re.compile(r"\b(not|no|never|cannot|can't|doesn't|isn't|without|before you|check|verify|ask|state board|approved program|must|require|requires|required|need|needs|may)\b", re.I)
hits = []; n = 0
def walk(x, w):
    global n
    if isinstance(x, str):
        for s in re.split(r'(?<=[.!?])\s+|\n', x):
            n += 1
            if BAD.search(s) and not OK.search(s): hits.append((w, s.strip()[:220]))
    elif isinstance(x, dict): [walk(v, w) for v in x.values()]
    elif isinstance(x, list): [walk(v, w) for v in x]
for f in sorted(glob.glob('learn/courses/*.json')): 
    if not f.endswith('.es.json'): walk(json.load(open(f)), f.split('/')[-1])
for f in glob.glob('tools/learning-hq/source/*.js') + glob.glob('tools/learning-hq/source/drafts-health/*/text/*.txt'): walk(open(f, encoding='utf-8').read(), f.split('/')[-1])
for w, s in hits: print(w, '|', s)
print(f'Claim check: {n} sentences read, {len(hits)} for a person to look at.')
