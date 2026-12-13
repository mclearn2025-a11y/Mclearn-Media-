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

    # Optional more*.py files hold MORE = {lesson title: text}: extra teaching added to the end of the lesson's
    # Go deeper section (added 2026-12-13 to bring short lessons up to the 600-word Teach me standard).
    # Same text rules as lessons: blank-line paragraphs, "- " list lines. Never invent figures or sources.
    for path in sorted(glob.glob(os.path.join(folder, 'more*.py'))):
        more = load(folder, os.path.basename(path)[:-3]).MORE
        for title, text in more.items():
            assert title in by_title, os.path.basename(path) + ' names an unknown lesson: ' + title
            assert len(text.split()) >= 25, os.path.basename(path) + ': too little text for ' + title
            l = by_title[title]
            l['deeper'] = (l.get('deeper', '').rstrip() + '\n\n' + text.strip()).strip()

    # Optional aids.py: AIDS = [{unit: 1-based unit number, table: {title, head: [..], rows: [[..]]},
    # anchors: [[memory cue, what it stands for]], videos: [search topic, ...]}, ...]: per-unit study aids
    # (a quick-reference table, memory anchors and video search ideas). Video entries are search topics, never
    # links to specific videos. Merge fails on an unknown unit, a ragged table row or an empty section.
    if os.path.exists(os.path.join(folder, 'aids.py')):
        aids = load(folder, 'aids').AIDS
        seen_u = set()
        for a in aids:
            k = a['unit']
            assert 1 <= k <= len(units) and k not in seen_u, 'aids.py: bad or repeated unit %r' % k
            seen_u.add(k)
            t = a['table']
            assert t['title'] and len(t['head']) >= 2 and len(t['rows']) >= 3, 'aids.py unit %d: table needs a title, 2+ columns, 3+ rows' % k
            assert all(len(r) == len(t['head']) and all(str(c).strip() for c in r) for r in t['rows']), 'aids.py unit %d: ragged or empty table row' % k
            assert len(a['anchors']) >= 2 and all(len(x) == 2 and x[0].strip() and x[1].strip() for x in a['anchors']), 'aids.py unit %d: anchors' % k
            assert len(a['videos']) >= 2 and all(v.strip() and '://' not in v for v in a['videos']), 'aids.py unit %d: videos are search topics, not links' % k
            units[k - 1]['aids'] = {'table': t, 'anchors': a['anchors'], 'videos': a['videos']}
        print('  study aids: %d of %d units' % (len(seen_u), len(units)))

    # Optional catalog.py: CASES = [{lesson: exact lesson title, kind, work, text, try, link (optional https), label (optional link text)}].
    # "From the McLearn catalog" case studies drawn from McLearn Media's own songs, books, apps and films.
    if os.path.exists(os.path.join(folder, 'catalog.py')):
        cases = load(folder, 'catalog').CASES
        for cs in cases:
            assert cs['lesson'] in by_title, 'catalog.py names an unknown lesson: ' + cs['lesson']
            assert cs['work'].strip() and cs['text'].strip() and cs['try'].strip(), 'catalog.py: empty field in ' + cs['lesson']
            assert not cs.get('link') or cs['link'].startswith('https://'), 'catalog.py: link must be https'
            by_title[cs['lesson']].setdefault('catalog', []).append({k: cs[k] for k in ('kind', 'work', 'text', 'try', 'link', 'label') if cs.get(k)})
        print('  McLearn catalog cases: %d' % len(cases))

    # Optional meta['legalNotice'] = {'date', 'text', 'lessons': [titles]} puts a dated legal accuracy
    # notice at the top of each named lesson.
    ln = meta.get('legalNotice')
    if ln:
        for title in ln['lessons']:
            assert title in by_title, 'legalNotice names an unknown lesson: ' + title
            by_title[title]['legal'] = ln['text'].replace('{date}', ln['date'])

    # Optional addenda.py: ADD = {exact lesson title: text}. The text is appended to that lesson's content as new
    # paragraphs (used to fill topics that an official outline lists and the lesson covered thinly).
    if os.path.exists(os.path.join(folder, 'addenda.py')):
        add = load(folder, 'addenda').ADD
        for title, text in add.items():
            assert title in by_title, 'addenda.py names an unknown lesson: ' + title
            by_title[title]['content'] = by_title[title]['content'].rstrip() + '\n\n' + text.strip()
        print('  addenda: %d lessons extended' % len(add))

    # Optional teach*.py: TEACH = {exact lesson title: {talk, example2, think: [[question, what a strong answer
    # includes], ...], decide: {q, choices, answer, why}, done: [criterion, ...], reflect, watch}}. The teaching
    # layer: a conversational opener, a second real-life example, open thinking questions, a "What would you do?"
    # situation, an Apply checklist and reflection, and a per-lesson video search phrase (never a link).
    tcount = 0
    for path in sorted(glob.glob(os.path.join(folder, 'teach*.py'))):
        teach = load(folder, os.path.basename(path)[:-3]).TEACH
        for title, t in teach.items():
            assert title in by_title, os.path.basename(path) + ' names an unknown lesson: ' + title
            assert 'teach' not in by_title[title], 'lesson taught twice: ' + title
            for k in ('talk', 'example2', 'reflect', 'watch'):
                assert str(t.get(k, '')).strip(), '%s: missing %s' % (title, k)
            assert '://' not in t['watch'], title + ': watch is a search phrase, not a link'
            assert len(t['think']) >= 2 and all(len(x) == 2 and x[0].strip().rstrip('"\'\u201d\u2019').endswith('?') and x[1].strip() for x in t['think']), title + ': think needs 2+ [question?, strong answer]'
            assert len(t['done']) >= 2 and all(str(x).strip() for x in t['done']), title + ': done needs 2+ criteria'
            d = t['decide']; ch = d['choices']
            assert d['q'].strip() and len(ch) in (3, 4) and 0 <= d['answer'] < len(ch) and d['why'].strip(), title + ': decide'
            assert len(set(ch)) == len(ch), title + ': decide has repeated choices'
            longest_wrong = max(len(c) for j, c in enumerate(ch) if j != d['answer'])
            assert len(ch[d['answer']]) <= 1.25 * longest_wrong + 5, title + ': decide key gives itself away by length'
            # Rotate the choices by a fixed amount per lesson so the best answer is not always in the same place.
            r = sum(map(ord, title)) % len(ch)
            order = list(range(len(ch)))[r:] + list(range(len(ch)))[:r]
            d = dict(d, choices=[ch[j] for j in order], answer=order.index(d['answer']))
            by_title[title]['teach'] = {k: t[k] for k in ('talk', 'example2', 'think', 'done', 'reflect', 'watch')}
            by_title[title]['teach']['decide'] = d
            tcount += 1
    if tcount:
        print('  teaching layer: %d of %d lessons' % (tcount, len(by_title)))

    bank, passages = [], {}
    # A bank file (or spr.py) may list SPR = [question text, ...]: student-produced response items (SAT "type your
    # answer"); the app shows an answer box and matches the typed number to the keyed choice. A bank file may also
    # give RC = {question text: official reporting category} to set an item's category by hand instead of by rule.
    spr_stems, rc_over = set(), {}
    if os.path.exists(os.path.join(folder, 'spr.py')):
        spr_stems.update(load(folder, 'spr').SPR)
    for path in sorted(glob.glob(os.path.join(folder, 'bank*.py'))):
        m = load(folder, os.path.basename(path)[:-3])
        spr_stems.update(getattr(m, 'SPR', []))
        rc_over.update(getattr(m, 'RC', {}))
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

    # Optional fix*.py hold FIX = [(old stem, new stem or None, new key text or None,
    #   [(wrong choice, why it is wrong), ...], new explanation or None), ...]: a rewrite of an existing bank item in
    # place (same position, same category), used to balance answer lengths and to turn recall items into classroom
    # scenarios. The key keeps its slot; the wrong choices fill the other slots in order. The item's old why-not
    # entry is replaced by the reasons given here, and reporting tags are still read from the original text so an
    # item never changes reporting category. Merge fails on an unknown or repeated stem or a duplicated new stem.
    fixes, fix_why, fix_orig = {}, {}, {}
    for path in sorted(glob.glob(os.path.join(folder, 'fix*.py'))):
        for row in load(folder, os.path.basename(path)[:-3]).FIX:
            old, new, key, wrong, expl = row
            assert old not in fixes, 'fix files: stem fixed twice: ' + old[:80]
            fixes[old] = row
    if fixes:
        by_stem = {}
        for item in bank:
            by_stem.setdefault(item['q'], []).append(item)
        bad = [s[:80] for s in fixes if len(by_stem.get(s, [])) != 1]
        assert not bad, 'fix files name unknown or repeated stems: ' + ' | '.join(bad)[:1500]
        for old, (o, new, key, wrong, expl) in fixes.items():
            item = by_stem[old][0]
            n = len(item['choices'])
            assert len(wrong) == n - 1 and all(w.strip() and y.strip() for w, y in wrong), 'fix needs %d wrong choices with reasons: %s' % (n - 1, old[:80])
            fix_orig[id(item)] = {'q': item['q'], 'choices': list(item['choices']), 'answer': item['answer'],
                                  'explanation': item['explanation'], 'category': item['category']}
            k = key or item['choices'][item['answer']]
            rest = iter([w for w, y in wrong])
            item['choices'] = [k if j == item['answer'] else next(rest) for j in range(n)]
            assert len(set(c.strip().lower() for c in item['choices'])) == n, 'fix repeats a choice: ' + old[:80]
            if new:
                item['q'] = new
            if expl:
                item['explanation'] = expl
            fix_why[item['q']] = {w: y for w, y in wrong}
        from collections import Counter
        dup = {s for s, c in Counter(b['q'] for b in bank).items() if c > 1 and s in fix_why}
        assert not dup, 'fixed stem duplicates another question: ' + ' | '.join(sorted(dup))[:500]
        print('  rewritten items (fix files): %d' % len(fixes))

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

    # Optional why*.py hold WHY = {exact question text: {wrong choice text: why it is wrong}}: a distractor
    # rationale for every wrong choice, shown after the explanation as q['whyNot'] = [[choice, why], ...]. Keyed by
    # text, so bank positions and answer shuffling never matter. Merge fails on an unknown question, a choice that
    # is not a wrong choice of that question, or a question that leaves any wrong choice unexplained.
    why_map = {}
    for path in sorted(glob.glob(os.path.join(folder, 'why*.py'))):
        w = load(folder, os.path.basename(path)[:-3]).WHY
        dup = set(w) & set(why_map)
        assert not dup, 'question explained in two why files: ' + '; '.join(sorted(dup))[:300]
        why_map.update(w)
    for old in fixes:
        why_map.pop(old, None)
    why_map.update(fix_why)
    if why_map:
        by_q = {}
        for item in bank:
            by_q.setdefault(item['q'], []).append(item)
        bad = []
        for stem, reasons in why_map.items():
            items = by_q.get(stem)
            if not items:
                bad.append('unknown question: ' + stem[:80]); continue
            if len(items) > 1:
                bad.append('question text is used more than once, so it cannot be matched: ' + stem[:80]); continue
            item = items[0]
            wrong = [c for k, c in enumerate(item['choices']) if k != item['answer']]
            extra = [c for c in reasons if c not in wrong]
            missing = [c for c in wrong if not str(reasons.get(c, '')).strip()]
            if extra: bad.append('not a wrong choice of "%s": %s' % (stem[:60], extra))
            if missing: bad.append('wrong choice left unexplained in "%s": %s' % (stem[:60], missing))
            item['whyNot'] = [[c, reasons[c].strip()] for c in item['choices'] if c in reasons]
        assert not bad, 'why files: ' + ' | '.join(bad)[:1500]
        print('  distractor rationales: %d of %d bank questions' % (len(why_map), len(bank)))

    # Optional rat*.py hold RAT = {exact question text: (fuller explanation or None, {wrong choice: why it is
    # wrong})}: longer teaching explanations and fuller why-nots that replace the short ones. Matched by the final
    # question text (after fix files). Merge fails on an unknown question or a wrong choice left unexplained.
    rat = {}
    for path in sorted(glob.glob(os.path.join(folder, 'rat*.py'))):
        d = load(folder, os.path.basename(path)[:-3]).RAT
        dup = set(d) & set(rat)
        assert not dup, 'question explained in two rat files: ' + '; '.join(sorted(dup))[:300]
        rat.update(d)
    if rat:
        by_q = {}
        for item in bank:
            by_q.setdefault(item['q'], []).append(item)
        bad = []
        for stem, (expl, reasons) in rat.items():
            items = by_q.get(stem)
            if not items or len(items) > 1:
                bad.append('unknown or repeated question: ' + stem[:80]); continue
            item = items[0]
            wrong = [c for k, c in enumerate(item['choices']) if k != item['answer']]
            if set(reasons) != set(wrong) or not all(str(y).strip() for y in reasons.values()):
                bad.append('rat why-nots must cover exactly the wrong choices of: ' + stem[:80]); continue
            if expl:
                item['explanation'] = expl.strip()
            item['whyNot'] = [[c, reasons[c].strip()] for c in item['choices'] if c in reasons]
        assert not bad, 'rat files: ' + ' | '.join(bad)[:1500]
        print('  fuller explanations (rat files): %d' % len(rat))

    # Optional difficulty.py with level(position, item) -> 1, 2 or 3 tags items for adaptive exams.
    if os.path.exists(os.path.join(folder, 'difficulty.py')):
        lv = load(folder, 'difficulty').level
        for i, item in enumerate(bank):
            item['d'] = lv(i, item)
        print('  difficulty levels:', {k: sum(1 for b in bank if b['d'] == k) for k in (1, 2, 3)})

    # Optional reporting.py with tag(item) -> official reporting category (or None). It tags every bank item
    # with item['rc'] so the app can score and count practice by the official reporting categories. If it also
    # defines RETAG = True, a returned value replaces item['category'] (used to fold a non-official category
    # into official ones). Tags come from the item's text, so bank positions never change.
    if os.path.exists(os.path.join(folder, 'reporting.py')):
        rep = load(folder, 'reporting')
        for item in bank:
            rc = rep.tag(fix_orig.get(id(item), item))
            if rc:
                if getattr(rep, 'RETAG', False):
                    item['category'] = rc
                else:
                    item['rc'] = rc
        if rc_over:
            names = {b.get('rc') for b in bank}
            hit = 0
            for item in bank:
                oq = fix_orig.get(id(item), item)['q']
                if oq in rc_over:
                    assert rc_over[oq] in names, 'RC names an unknown reporting category: ' + rc_over[oq]
                    item['rc'] = rc_over[oq]; hit += 1
            assert hit == len(rc_over), 'RC lists %d question(s) not in the bank' % (len(rc_over) - hit)
        if not getattr(rep, 'RETAG', False):
            counts = {}
            for item in bank:
                counts[item.get('rc', '(untagged)')] = counts.get(item.get('rc', '(untagged)'), 0) + 1
            assert '(untagged)' not in counts, 'reporting.py left items untagged'
            print('  reporting categories:', counts)

    if spr_stems:
        import re
        num = re.compile(r'^-?\d*\.?\d+(/\d*\.?\d+)?$')
        hit = 0
        for item in bank:
            if item['q'] in spr_stems:
                key = item['choices'][item['answer']].replace('\u2212', '-').replace(',', '').replace(' ', '')
                assert num.match(key), 'SPR item needs a plain number as its answer: ' + item['q'][:80]
                item['spr'] = 1; hit += 1
        assert hit == len(spr_stems), 'SPR lists %d question(s) not in the bank' % (len(spr_stems) - hit)
        print('  type-your-answer (SPR) items:', hit)

    course = dict(meta)
    course['units'] = units
    course['questions'] = bank
    if passages:
        course['passages'] = passages

    # Optional crosswalk.py: CROSSWALK = {'source', 'note', 'rows': [{'cat', 'weight', 'status', 'bank': [bank
    # category or reporting category names], 'topics': [[official topic (paraphrased), [keywords]], ...]}]}.
    # For each official topic, merge finds the lessons that teach it (keyword hits in the lesson text) and
    # the bank items that practice it, and fails if any topic has no lesson: that is a coverage gap.
    if os.path.exists(os.path.join(folder, 'crosswalk.py')):
        import re
        cw = load(folder, 'crosswalk').CROSSWALK
        flat = [l for u in units for l in u['lessons']]
        def ltext(l):
            return ' '.join([l['title'], l.get('objective', ''), l['content'], l.get('example', ''), l.get('deeper', ''),
                             ' '.join(t['t'] + ' ' + t['d'] for t in l.get('terms', []))]).lower()
        lt = [ltext(l) for l in flat]
        qt = [(b['q'] + ' ' + ' '.join(b['choices']) + ' ' + b['explanation']).lower() for b in bank]
        def hits(text, kws):
            return sum(len(re.findall(r'(?<![a-z])' + re.escape(k.lower()), text)) for k in kws)
        gaps = []
        for row in cw['rows']:
            names = [n.lower() for n in row.get('bank', [])]
            row['bankCount'] = sum(1 for b in bank if b['category'].lower() in names or b.get('rc', '').lower() in names)
            out_topics = []
            for topic in row['topics']:
                # A topic is [label, [keywords]] or [label, [keywords], {"level": n}]; with a level, its practice
                # items are the row's bank items tagged with that level (WorkKeys), not keyword matches.
                label, kws, opt = topic[0], topic[1], (topic[2] if len(topic) > 2 else {})
                # Test-strategy lessons mention everything; rank them last so a topic maps to the lesson that teaches it.
                prep = re.compile(r'preparing for|study plan|test-day|test day|how the .* (works|test works)|how praxis|test strategy')
                scored = sorted(((hits(t, kws) * (0.1 if prep.search(flat[i]['title'].lower()) else 1), i) for i, t in enumerate(lt)), reverse=True)
                ls = [i for h, i in scored if h >= 2][:3] or [i for h, i in scored if h > 0][:2]
                nq = (sum(1 for x in bank if x.get('d') == opt['level'] and x['category'].lower() in names) if 'level' in opt
                      else sum(1 for t in qt if hits(t, kws)))
                if not ls:
                    gaps.append(row['cat'] + ' / ' + label)
                out_topics.append({'t': label, 'lessons': ls, 'q': nq})
            row['topics'] = out_topics
        assert not gaps, 'crosswalk topics with no lesson: ' + ' | '.join(gaps)
        course['crosswalk'] = cw
        print('  crosswalk: %d categories, %d topics, all covered' % (len(cw['rows']), sum(len(r['topics']) for r in cw['rows'])))

    # Optional syllabus.py (original courses): SYLLABUS = {capstone, assessment, levels, rubric, note}.
    if os.path.exists(os.path.join(folder, 'syllabus.py')):
        syl = load(folder, 'syllabus').SYLLABUS
        assert all(len(r[1]) == len(syl['levels']) for r in syl['rubric']), 'each rubric row needs one descriptor per level'
        course['syllabus'] = syl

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
