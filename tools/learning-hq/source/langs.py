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
A course is built for every target in COURSES; it is taught in every OTHER language that has notes for it.
Learner records are keyed by lesson id and item position: never reorder or delete published items or lessons; add new
items at the END of a lesson and new lessons at the end of a unit.
"""
import importlib.util, json, os, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'languages')
OUT = os.path.join(HERE, '..', '..', '..', 'learn', 'languages')
LANGS = ['en', 'es']

def load(p):
    s = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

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
    for tgt, meta in course.COURSES.items():
        insts = [L for L in LANGS if L != tgt]
        units = []
        for u in course.UNITS:
            ul = [l for l in lessons if l['unit'] == u['id']]
            if not ul: continue
            out_ls = []
            for l in ul:
                items = []
                for it in l['items']:
                    en, es = it[0], it[1]; ex = it[2] if len(it) > 2 else {}
                    if ex.get('only') and ex['only'] != tgt: continue
                    row = {'en': en, 'es': es}
                    t = row[tgt].strip()
                    m = {L: ex.get(L + '_m', row[L]).strip() for L in insts}
                    if not t or not all(m.values()): errs.append(f"{l['id']}: empty item {it}")
                    items.append({'t': t, 'm': m})
                dialog = []
                for w, en, es in l['dialog']:
                    row = {'en': en, 'es': es}
                    dialog.append([w, row[tgt], {L: row[L] for L in insts}])
                note = l['notes'].get(tgt, {})
                for L in insts:
                    if not note.get(L, '').strip(): errs.append(f"{l['id']}: no note for {tgt} taught in {L}")
                for k in ('title', 'goal'):
                    for L in insts:
                        if not l[k].get(L): errs.append(f"{l['id']}: no {k} in {L}")
                if len(items) < 8: errs.append(f"{l['id']}: only {len(items)} items for {tgt}")
                if len(dialog) < 4: errs.append(f"{l['id']}: dialog too short")
                ts = [i['t'] for i in items]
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
