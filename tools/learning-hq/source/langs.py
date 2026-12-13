"""Build the World Languages course files: learn/languages/<id>.json.

Run from tools/learning-hq/source:  python3 -I langs.py

The source is ONE shared curriculum in source/languages/:
  course.py  COURSES = {target id: {title, tagline, about}}; each value is {teaching language: text}
             UNITS = [{id, cefr, title, summary}]
  u01.py ... LESSONS = [{id, unit, title, goal, scene, items, dialog, notes}]
    items:  (english, spanish) or (english, spanish, extras). extras may hold
            en_m / es_m: the meaning to SHOW when that language is the teaching language (e.g. "How are you? (formal)"),
            only: "es" or "en" (the item is used only when learning that language).
            Write gender pairs as "cansado / cansada": every form split by " / " is accepted.
    dialog: (speaker, english, spanish)
    notes:  {target id: {teaching language: text}}. Text markup: blank line = new paragraph, "- " = list,
            "| a | b |" lines = table (first row = header), *word* = a word in the language being learned.

OTHER LANGUAGES (French, Portuguese, ...) live in source/languages/<code>/: course.py (COURSE = {title, tagline,
about}, each {teaching language: text}) and u01.py ... with TR = {lesson id: {
    items:  {English text of the shared item: target text}  (or a dict {t, en, es, r} to override meanings or add a
            pronunciation line r); a shared item left out is skipped for this language,
    extra:  [(target text, english meaning, spanish meaning)] added after the shared items,
    dialog: [target text for each shared dialog line, in order] (or dicts {t, r, en, es} to change the meaning shown),
    notes:  {"en": ..., "es": ...}}}.
A course is built for every target in COURSES; it is taught in every OTHER language that has notes for it.
Learner records are keyed by lesson id and item position: never reorder or delete published items or lessons; add new
items at the END of a lesson and new lessons at the end of a unit.
"""
import re, importlib.util, json, os, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'languages')
OUT = os.path.join(HERE, '..', '..', '..', 'learn', 'languages')
LANGS = ['en', 'es']

def load(p):
    s = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

def cjk(t):
    # Full-width punctuation for Chinese and Japanese text (the source may use , ! ? : ; for ease of typing).
    return re.sub(r'(?<! )([,!?:;])', lambda m: {',': '，', '!': '！', '?': '？', ':': '：', ';': '；'}[m.group(1)], t)

def squash(it, meta):
    # Languages written without spaces (Chinese, Japanese): the source puts spaces between words so the
    # app can build word tiles (w) with their romanization (wr); the learner sees the text without spaces.
    if not meta.get('nospace'): return it
    t = it['t'] = cjk(it['t'])
    if ' / ' in t:
        it['t'] = ' / '.join(''.join(x.split()) for x in t.split(' / ')); return it
    words = t.split()
    it['t'] = ''.join(words)
    if len(words) > 1:
        it['w'] = words
        rw = it.get('r', '').split()
        if len(rw) == len(words): it['wr'] = rw
    return it

def main():
    course = load(os.path.join(SRC, 'course.py'))
    lessons = []
    for p in sorted(glob.glob(os.path.join(SRC, 'u[0-9][0-9].py'))):
        lessons += load(p).LESSONS
    errs = []
    ids = [l['id'] for l in lessons]
    if len(ids) != len(set(ids)): errs.append('duplicate lesson ids')
    os.makedirs(OUT, exist_ok=True)
    summary = []
    targets = [(t, m, None) for t, m in course.COURSES.items()]
    for d in sorted(glob.glob(os.path.join(SRC, '*', 'course.py'))):
        code = os.path.basename(os.path.dirname(d)); tr = {}
        for p in sorted(glob.glob(os.path.join(os.path.dirname(d), 'u[0-9][0-9].py'))): tr.update(load(p).TR)
        targets.append((code, load(d).COURSE, tr))
    for tgt, meta, tr in targets:
        insts = [L for L in LANGS if L != tgt]
        units = []
        for u in course.UNITS:
            ul = [l for l in lessons if l['unit'] == u['id']]
            if not ul: continue
            out_ls = []
            for l in ul:
                T = tr.get(l['id']) if tr is not None else None
                if tr is not None and T is None: errs.append(f"{tgt}: no translation for {l['id']}"); continue
                items = []
                used = set()
                for it in l['items']:
                    en, es = it[0], it[1]; ex = it[2] if len(it) > 2 else {}
                    row = {'en': en, 'es': es}
                    if T is None:
                        if ex.get('only') and ex['only'] != tgt: continue
                        t, r = row[tgt].strip(), ''
                        m = {L: ex.get(L + '_m', row[L]).strip() for L in insts}
                    else:
                        v = T['items'].get(en)
                        if v is None: continue
                        used.add(en)
                        if isinstance(v, str): v = {'t': v}
                        t, r = v['t'].strip(), v.get('r', '')
                        m = {L: v.get(L, ex.get(L + '_m', row[L])).strip() for L in insts}
                    if not t or not all(m.values()): errs.append(f"{tgt} {l['id']}: empty item {it}")
                    items.append(squash({'t': t, 'm': m, **({'r': r} if r else {})}, meta))
                if T is not None:
                    for k in T['items']:
                        if k not in used: errs.append(f"{tgt} {l['id']}: translation key matches no item: {k!r}")
                    for x in T.get('extra', []):
                        items.append(squash({'t': x[0], 'm': {'en': x[1], 'es': x[2]}, **({'r': x[3]} if len(x) > 3 else {})}, meta))
                dialog = []
                if T is not None and len(T['dialog']) != len(l['dialog']): errs.append(f"{tgt} {l['id']}: dialog has {len(T['dialog'])} lines, needs {len(l['dialog'])}")
                for k, (w, en, es) in enumerate(l['dialog']):
                    row = {'en': en, 'es': es}
                    if T is None: line, r = row[tgt], ''
                    else:
                        v = T['dialog'][k] if k < len(T['dialog']) else ''
                        if isinstance(v, str): v = {'t': v}
                        line, r = v['t'], v.get('r', '')
                    mm = {L: (v.get(L) if T is not None and v.get(L) else row[L]) for L in insts}
                    if meta.get('nospace'): line = ' / '.join(''.join(x.split()) for x in cjk(line).split(' / '))
                    dialog.append([w, line, mm] + ([r] if r else []))
                note = (T or {}).get('notes') if T is not None else l['notes'].get(tgt, {})
                note = note or {}
                for L in insts:
                    if not note.get(L, '').strip(): errs.append(f"{l['id']}: no note for {tgt} taught in {L}")
                for k in ('title', 'goal'):
                    for L in insts:
                        if not l[k].get(L): errs.append(f"{l['id']}: no {k} in {L}")
                if len(items) < 8: errs.append(f"{tgt} {l['id']}: only {len(items)} items")
                if len(dialog) < 4: errs.append(f"{l['id']}: dialog too short")
                out_ls.append({'id': l['id'], 'title': {L: l['title'][L] for L in insts}, 'goal': {L: l['goal'][L] for L in insts},
                               'scene': {L: l.get('scene', {}).get(L, '') for L in insts}, 'items': items, 'dialog': dialog,
                               'note': {L: note.get(L, '') for L in insts}})
            units.append({'id': u['id'], 'cefr': u['cefr'], 'title': {L: u['title'][L] for L in insts},
                          'summary': {L: u['summary'][L] for L in insts}, 'lessons': out_ls})
        d = {'id': tgt, 'schema': 1, 'title': {L: meta['title'][L] for L in insts}, 'tagline': {L: meta['tagline'][L] for L in insts},
             'about': {L: meta['about'][L] for L in insts}, 'teach': insts, 'units': units}
        n_items = sum(len(l['items']) for u in units for l in u['lessons'])
        n_less = sum(len(u['lessons']) for u in units)
        summary.append(f'{tgt}: {len(units)} units, {n_less} lessons, {n_items} words and phrases, taught in {", ".join(insts)}')
        if not errs:
            with open(os.path.join(OUT, tgt + '.json'), 'w', encoding='utf-8') as f:
                json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
    if errs:
        print('\n'.join(errs)); sys.exit(1)
    print('\n'.join(summary))

if __name__ == '__main__':
    main()
