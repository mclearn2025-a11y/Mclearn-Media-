#!/usr/bin/env python3
"""Course standard check: every course in learn/courses/ against COURSE-STANDARD.md (run in CI).

It measures each course, rule by rule, and prints a scorecard (--report, or --markdown for a Markdown table).
The check fails when:
  - a NEW course (one not listed in standard_baseline.json) misses any rule, or
  - a listed course gets worse on any rule than its recorded level.
Recorded levels may only fall. When you fix a gap, lower the course's number in standard_baseline.json
(or run with --update-baseline, which only ever lowers numbers and drops rules that now pass, and never adds a new course).

Rules (exam = has an entry in source/evidence.json "courses"; original = everything else):
  units        at least 6 units                               lessons      at least 30 lessons
  short        lessons whose Teach me (content + Go deeper) has fewer than 600 words
  objective    lessons with no objective, or one that starts with "understand"/"know"/"learn about"
  example      lessons without a worked example (Show me)     apply        lessons without an Apply it task
  quiz         lessons with fewer than 3 quick-check questions, or a quick-check question with no explanation
  sources      lessons with no sources                        aids         units without study aids
  bank         exam banks under 150 questions, original banks under 60
  whynot       bank questions without a why-not reason for every wrong choice
  teach        original-course lessons without the teaching layer (Let's talk, Think it through, Reflect)
  crosswalk    exam courses with an official blueprint but no crosswalk to it
  record       course missing refs, a last-reviewed date, a review status or a final test
  honesty      exam course whose description/review status does not say it is independent and not affiliated
Giveaway-by-length, scenario share and absolute-word cues are checked by check_balance.py.
Usage: python3 -I tools/learning-hq/tests/check_standard.py [--report | --markdown | --update-baseline]
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
BASE = os.path.join(HERE, 'standard_baseline.json')
EVID = os.path.join(HERE, '..', 'source', 'evidence.json')
WEAK = re.compile(r'^\s*(understand|know|learn about|be aware|become familiar)\b', re.I)
LABELS = {'units': 'units short of 6', 'lessons': 'lessons short of 30', 'short': 'lessons under 600 words',
          'objective': 'lessons without a measurable objective', 'example': 'lessons without a worked example',
          'apply': 'lessons without Apply it', 'quiz': 'lessons with an incomplete quick check',
          'sources': 'lessons without sources', 'aids': 'units without study aids', 'bank': 'questions short of the bank minimum',
          'whynot': 'questions without why-not reasons', 'teach': 'lessons without the teaching layer',
          'crosswalk': 'no crosswalk to the official outline', 'record': 'missing course record items',
          'honesty': 'no independent / not-affiliated statement'}


def words(s):
    return len(re.sub(r'</?[a-zA-Z][^>]*>', ' ', s if isinstance(s, str) else json.dumps(s)).split())


def measure(path, exam_ids):
    d = json.load(open(path))
    cid = d['id']
    exam = cid in exam_ids
    U = d.get('units') or []
    L = [l for u in U for l in u.get('lessons', [])]
    qs = d.get('questions') or []
    n = len(L)
    m = {}
    m['units'] = max(0, 6 - len(U))
    m['lessons'] = max(0, 30 - n)
    m['short'] = sum(words(l.get('content', '')) + words(l.get('deeper', '')) < 600 for l in L)
    m['objective'] = sum(not str(l.get('objective', '')).strip() or bool(WEAK.match(l.get('objective', ''))) for l in L)
    m['example'] = sum(not str(l.get('example', '')).strip() for l in L)
    m['apply'] = sum(not str(l.get('apply', '')).strip() for l in L)
    m['quiz'] = sum(len(l.get('quiz', [])) < 3 or any(not str(q.get('explanation', '')).strip() for q in l.get('quiz', [])) for l in L)
    m['sources'] = sum(not l.get('sources') for l in L)
    m['aids'] = sum(not u.get('aids') for u in U)
    m['bank'] = max(0, (150 if exam else 60) - len(qs))
    m['whynot'] = sum(1 for q in qs if len(q.get('whyNot') or []) < len(q.get('choices', [])) - 1)
    m['teach'] = 0 if exam else sum(not l.get('teach') for l in L)
    m['crosswalk'] = int(exam and bool(d.get('blueprint')) and not d.get('crosswalk'))
    m['record'] = sum([not d.get('refs'), not d.get('reviewed'), not d.get('reviewStatus'), not d.get('finalTest')])
    txt = (str(d.get('description', '')) + ' ' + str(d.get('reviewStatus', ''))).lower()
    m['honesty'] = int(exam and not ('independent' in txt and ('not affiliated' in txt or 'not endorsed' in txt)))
    info = {'title': d.get('title', cid), 'kind': 'exam' if exam else 'original', 'n_lessons': n, 'n_units': len(U), 'n_bank': len(qs)}
    return cid, m, info


def main():
    exam_ids = set(json.load(open(EVID)).get('courses', {}))
    base = json.load(open(BASE)) if os.path.exists(BASE) else {}
    rows, errs = [], []
    primer_count, primer_errors = 0, []
    for path in sorted(glob.glob(os.path.join(ROOT, 'learn', 'courses', '*.json'))):
        if '.' in os.path.basename(path)[:-5]:
            continue  # language overlays (<id>.es.json)
        data=json.load(open(path))
        if data.get('format') == 'career-primer':
            primer_count += 1
            u=data.get('units',[])
            lessons=[l for unit in u for l in unit.get('lessons',[])]
            q=data.get('questions',[])
            def require(condition, label):
                if not condition: primer_errors.append(data.get('id',path)+': '+label)
            require(len(u)>=6 and len(lessons)>=6,'primer needs at least 6 focused lessons')
            require(len(q)>=6,'primer needs at least 6 original formative questions')
            require(all(l.get('objective') and l.get('content') and l.get('apply') and l.get('sources') and l.get('quiz') for l in lessons),'missing lesson objective, teaching, practice, application or source')
            require(all(len(x.get('whyNot') or []) == len(x.get('choices',[]))-1 for x in q),'incomplete rationale')
            require(data.get('reviewStatus') and 'Preview' in data['reviewStatus'] and 'not independently reviewed' in data['reviewStatus'],'missing honest status')
            require(data.get('finalTest',{}).get('count')==len(q),'inaccurate self-check length')
            continue
        cid, m, info = measure(path, exam_ids)
        rows.append((cid, m, info))
        allowed = base.get(cid)
        for rule, v in m.items():
            limit = 0 if allowed is None else allowed.get(rule, 0)
            if v > limit:
                errs.append(f'{cid}: {v} {LABELS[rule]} (allowed {limit}). See COURSE-STANDARD.md.'
                            + ('' if allowed is not None else ' New courses must meet every rule.'))
    if '--update-baseline' in sys.argv:
        out = {}
        for cid, m, _ in rows:
            prev = base.get(cid)
            if prev is None and base:
                continue  # never grandfather a new course: it must meet every rule
            gaps = {r: (v if prev is None else min(v, prev.get(r, 0))) for r, v in m.items()}
            gaps = {r: v for r, v in gaps.items() if v}
            if gaps or prev is not None:
                out[cid] = gaps
        json.dump(out, open(BASE, 'w'), indent=1, sort_keys=True)
        print('baseline written:', sum(1 for v in out.values() if v), 'courses still have recorded gaps')
        errs = [e for e in errs if e.split(':')[0] not in out]
    if '--markdown' in sys.argv:
        print('| Course | Type | Units | Lessons | Bank | Meets standard | Gaps |\n|---|---|---|---|---|---|---|')
        for cid, m, i in rows:
            gaps = [f'{v} {LABELS[r]}' if r not in ('crosswalk', 'honesty') else LABELS[r] for r, v in m.items() if v]
            print(f"| {i['title']} | {i['kind']} | {i['n_units']} | {i['n_lessons']} | {i['n_bank']} | "
                  f"{'Yes' if not gaps else 'Not yet'} | {'; '.join(gaps) or 'none'} |")
    elif '--report' in sys.argv or errs:
        for cid, m, i in rows:
            gaps = [f'{r}={v}' for r, v in m.items() if v]
            print(f"{cid:22} {'PASS' if not gaps else 'GAPS'} {' '.join(gaps)}")
    ok = sum(1 for _, m, _ in rows if not any(m.values()))
    print(f'Course standard: {ok} of {len(rows)} courses meet every rule; {len(errs)} problems.')
    print(f'Career foundation (separate short-course scope): {primer_count} checked; {len(primer_errors)} problems. Not counted as full courses.')
    for e in errs+primer_errors:
        print('  ' + e)
    sys.exit(1 if errs or primer_errors else 0)


if __name__ == '__main__':
    main()
