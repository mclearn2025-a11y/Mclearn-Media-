#!/usr/bin/env python3
"""Answer-balance check for every course bank (run in CI).

1. Longest-answer giveaway: the share of questions whose correct choice is at least 30% longer than every other
   choice. A learner who always picks the longest answer should gain little; aim for under 25%.
2. Scenario share (exam courses with a scenario target): the share of questions whose stem sets up a situation
   (two or more sentences) before asking.
3. Absolute-word cue: the share of questions where every wrong choice uses an absolute word (never, always, only,
   all, none...) and the correct choice uses none. Test-wise learners skip those choices without knowing the content.
   Aim for 0; the recorded level may only fall.

The check fails when a course gets WORSE than its recorded level in balance_baseline.json, or when a course with no
recorded level is over the target. Lower a course's recorded level whenever its bank improves, so it can only go down.
Usage: python3 -I tools/learning-hq/tests/check_balance.py [--report]
"""
import glob, json, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'balance_baseline.json')
TARGET = 25.0
SENT = re.compile(r'[.!?)"”]\s+[A-Z(]')


def giveaway(q):
    ch, k = q.get('choices') or [], q.get('answer')
    if len(ch) < 3 or not isinstance(k, int) or q.get('spr'):
        return False
    L = [len(c) for c in ch]
    others = [l for j, l in enumerate(L) if j != k]
    return L[k] > 1.3 * max(others)


ABS = re.compile(r"\b(never|always|only|all|none|every|no one|nothing|completely|entirely|guarantee[sd]?)\b", re.I)


def abscue(q):
    ch, k = q.get('choices') or [], q.get('answer')
    if len(ch) < 3 or not isinstance(k, int) or ABS.search(ch[k]):
        return False
    return all(ABS.search(c) for j, c in enumerate(ch) if j != k)


def scenario(q):
    s = q['q'].strip()
    return len(s) >= 90 and bool(SENT.search(s)) or bool(q.get('p'))


def stats(path):
    d = json.load(open(path))
    qs = d.get('questions') or []
    if not qs:
        return None
    return {'n': len(qs), 'long': round(100 * sum(map(giveaway, qs)) / len(qs), 1),
            'scen': round(100 * sum(map(scenario, qs)) / len(qs), 1),
            'abs': round(100 * sum(map(abscue, qs)) / len(qs), 1)}


def main():
    base = json.load(open(BASE)) if os.path.exists(BASE) else {}
    errs, rows = [], []
    for path in sorted(glob.glob(os.path.join(ROOT, 'learn', 'courses', '*.json'))):
        cid = os.path.basename(path)[:-5]
        if '.' in cid:
            continue
        s = stats(path)
        if not s:
            continue
        b = base.get(cid, {})
        limit = b.get('long', TARGET)
        rows.append((cid, s, b))
        if s['long'] > limit + 0.05:
            errs.append(f"{cid}: {s['long']}% of questions give the answer away by length (allowed {limit}%). "
                        f"Make the wrong choices as long and as believable as the right one.")
        if s['abs'] > b.get('abs', 0.0) + 0.05:
            errs.append(f"{cid}: {s['abs']}% of questions have absolute words (never, always, only...) in every wrong "
                        f"choice and none in the answer (allowed {b.get('abs', 0.0)}%). Write wrong choices that are "
                        f"plausible without absolutes.")
        if 'scen' in b and s['scen'] + 0.05 < b['scen']:
            errs.append(f"{cid}: scenario questions fell to {s['scen']}% (recorded {b['scen']}%).")
    if '--report' in sys.argv or errs:
        print('course | questions | longest-answer giveaway % | scenario stems % | absolute-word cue %')
        for cid, s, b in rows:
            flag = '' if s['long'] <= TARGET else '  (over the 25% aim)'
            print(f"{cid} | {s['n']} | {s['long']} | {s['scen']} | {s['abs']}{flag}")
    if errs:
        print('\n'.join(errs))
        sys.exit(1)
    print('answer balance: OK (%d courses)' % len(rows))


if __name__ == '__main__':
    main()
