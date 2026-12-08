#!/usr/bin/env python3
"""Assemble a complete course from src<ID>/ into out/courses/<id>.json.

Usage: python3 merge.py 5358
Each src folder holds meta.py (META), unit1.py..unitN.py (UNIT) and
bank*.py (CAT/Q and optional CAT2/Q2 ... CAT8/Q8).
"""
import importlib.util, json, os, random, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))


def load(folder, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(folder, name + '.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def build(tag):
    folder = os.path.join(HERE, 'src' + tag)
    meta = load(folder, 'meta').META
    n = len(glob.glob(os.path.join(folder, 'unit*.py')))
    units = [load(folder, 'unit%d' % i).UNIT for i in range(1, n + 1)]

    # Optional depth files deep*.py hold DEEP = {lesson title: {deeper, practice, sources}}.
    # They add a Go deeper section, exercises with model answers and cited sources.
    by_title = {l['title']: l for u in units for l in u['lessons']}
    for path in sorted(glob.glob(os.path.join(folder, 'deep*.py'))):
        deep = load(folder, os.path.basename(path)[:-3]).DEEP
        for title, extra in deep.items():
            assert title in by_title, 'deep file names an unknown lesson: ' + title
            for p in extra.get('practice', []):
                assert p.get('task') and p.get('answer'), title
            for s in extra.get('sources', []):
                assert len(s) == 2 and s[1].startswith('https://'), title
            by_title[title].update(extra)

    # Optional meta['legalNotice'] = {'date', 'text', 'lessons': [titles]} puts a dated legal accuracy
    # notice at the top of each named lesson.
    ln = meta.get('legalNotice')
    if ln:
        for title in ln['lessons']:
            assert title in by_title, 'legalNotice names an unknown lesson: ' + title
            by_title[title]['legal'] = ln['text'].replace('{date}', ln['date'])

    bank, passages = [], {}
    for path in sorted(glob.glob(os.path.join(folder, 'bank*.py'))):
        m = load(folder, os.path.basename(path)[:-3])
        # PASSAGES = [{id, title, cat, text, qs:[(q, choices, answer, why), ...]}] adds passage-based sets:
        # every question in a set shares one passage (stored once) and keeps its place in the set (pn).
        for ps in getattr(m, 'PASSAGES', []):
            assert ps['id'] not in passages, 'duplicate passage id ' + ps['id']
            passages[ps['id']] = {'title': ps['title'], 'text': ps['text'].strip()}
            for n, (q, choices, answer, why) in enumerate(ps['qs']):
                bank.append({'q': q, 'choices': list(choices), 'answer': answer, 'explanation': why,
                             'category': ps['cat'], 'p': ps['id'], 'pn': n})
        # LISTEN = [(category, recording, q, choices, answer, why)] adds listening items: the app reads the
        # recording aloud with the device's voice and offers a transcript.
        for cat, audio, q, choices, answer, why in getattr(m, 'LISTEN', []):
            bank.append({'q': q, 'choices': list(choices), 'answer': answer, 'explanation': why,
                         'category': cat, 'audio': audio})
        for suffix in ('', '2', '3', '4', '5', '6', '7', '8'):
            items = getattr(m, 'Q' + suffix, None)
            if not items:
                continue
            cat = getattr(m, 'CAT' + suffix, '')
            for q, choices, answer, why in items:
                bank.append({'q': q, 'choices': list(choices), 'answer': answer,
                             'explanation': why, 'category': cat})

    # Spread correct-answer positions evenly so the stored file carries no letter bias.
    for i, item in enumerate(bank):
        target = i % len(item['choices'])
        if target != item['answer']:
            ch = item['choices']
            ch[item['answer']], ch[target] = ch[target], ch[item['answer']]
            item['answer'] = target
    # Learner history is stored by question position, so positions must never move once published.
    # meta['bankSegments'] lists the bank size after each release, e.g. [162, 478]. The first segment is
    # shuffled exactly as before; each later segment is shuffled on its own and appended.
    segs = meta.get('bankSegments') or [len(bank)]
    assert segs[-1] == len(bank), 'bankSegments must end at the bank size (%d); add it to meta.py' % len(bank)
    out_bank, start = [], 0
    for k, end in enumerate(segs):
        part = bank[start:end]
        random.Random(int(tag) if k == 0 else int(tag) * 1000 + k).shuffle(part)
        out_bank += part
        start = end
    bank[:] = out_bank

    # Optional steps*.py hold STEPS = {exact question text: [step, step, ...]}: a worked, step-by-step
    # solution shown after the explanation. They match bank questions and lesson quick checks by text.
    step_map = {}
    for path in sorted(glob.glob(os.path.join(folder, 'steps*.py'))):
        step_map.update(load(folder, os.path.basename(path)[:-3]).STEPS)
    if step_map:
        used = set()
        for q in bank + [q for u in units for l in u['lessons'] for q in (l.get('quiz') or [])]:
            if q['q'] in step_map:
                q['steps'] = list(step_map[q['q']]); used.add(q['q'])
        missing = set(step_map) - used
        assert not missing, 'steps file names unknown questions: ' + '; '.join(sorted(missing))[:500]
        print('  worked solutions:', len(used))

    # Optional difficulty.py with level(position, item) -> 1, 2 or 3 tags items for adaptive exams.
    if os.path.exists(os.path.join(folder, 'difficulty.py')):
        lv = load(folder, 'difficulty').level
        for i, item in enumerate(bank):
            item['d'] = lv(i, item)
        print('  difficulty levels:', {k: sum(1 for b in bank if b['d'] == k) for k in (1, 2, 3)})

    course = dict(meta)
    course['units'] = units
    course['questions'] = bank
    if passages:
        course['passages'] = passages

    out = os.path.join(HERE, '..', '..', '..', 'learn', 'courses', meta['id'] + '.json')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w') as f:
        json.dump(course, f, ensure_ascii=False, separators=(',', ':'))

    lessons = sum(len(u['lessons']) for u in units)
    quick = sum(len(l.get('quiz', [])) for u in units for l in u['lessons'])
    words = sum(len(l['content'].split()) + len(l.get('example', '').split())
                + len(l.get('deeper', '').split())
                + sum(len((p['task'] + ' ' + p['answer']).split()) for p in l.get('practice', []))
                for u in units for l in u['lessons'])
    deep_n = sum(1 for u in units for l in u['lessons'] if l.get('practice'))
    srcs = sum(len(l.get('sources', [])) for u in units for l in u['lessons'])
    print('  deepened lessons %d, exercises %d, lesson sources %d' % (
        deep_n, sum(len(l.get('practice', [])) for u in units for l in u['lessons']), srcs))
    cats, pos, seen = {}, {}, set()
    dupes = 0
    for item in bank:
        cats[item['category']] = cats.get(item['category'], 0) + 1
        pos[item['answer']] = pos.get(item['answer'], 0) + 1
        if item['q'] in seen:
            dupes += 1
        seen.add(item['q'])
        assert 0 <= item['answer'] < len(item['choices']), item['q']
        assert item['explanation'] and len(item['choices']) >= 3, item['q']
    print('%s: units %d, lessons %d, words %d, quick checks %d, bank %d, dupes %d'
          % (meta['id'], len(units), lessons, words, quick, len(bank), dupes))
    print('  categories:', cats)
    if passages:
        pass
    if any(b.get('audio') for b in bank):
        print('  listening items %d' % sum(1 for b in bank if b.get('audio')))
    if passages:
        print('  passage sets %d, passage questions %d' % (len(passages), sum(1 for b in bank if b.get('p'))))
    print('  answer positions:', pos, '| bytes:', os.path.getsize(out))
    return meta['id'], lessons, len(bank)


if __name__ == '__main__':
    for tag in sys.argv[1:]:
        build(tag)
