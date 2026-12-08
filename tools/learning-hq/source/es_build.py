#!/usr/bin/env python3
"""Build a Spanish overlay for a course: learn/courses/<id>.es.json.

Usage (from tools/learning-hq/source): python3 -I es_build.py <course id> <TAG>
Sources live in src<TAG>/es/:
  meta.py   META = {title, tagline, description, objectives:[...], finalNote, reviewStatus, cats:{English category: Spanish}}
  unit1.py  UNIT = {title, summary, lessons:[{title, objective, content, example, terms:[{t, d}], apply,
                    quiz:[{q, choices:[...], explanation}], deeper, practice:[{task, answer}], legal}]}
  ...       one file per unit, same order and same number of lessons as the English course
  bank*.py  Q = [(question, [choices], explanation), ...] in the order of the BUILT English bank
            (learn/courses/<id>.json), with choices in the built order. Several bank files are joined by name.
The overlay never holds answer keys, sources or ids: those always come from the English course, so the
Spanish text can't change which answer is right. Anything missing falls back to English in the app.
Checks: same units, lessons, quiz questions, choices, terms and practice items as the English course.
"""
import glob, importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
COURSES = os.path.join(HERE, '..', '..', '..', 'learn', 'courses')


def load(folder, name):
    spec = importlib.util.spec_from_file_location('es_' + name, os.path.join(folder, name + '.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main(cid, tag):
    en = json.load(open(os.path.join(COURSES, cid + '.json'), encoding='utf-8'))
    folder = os.path.join(HERE, 'src' + tag, 'es')
    meta = load(folder, 'meta').META
    errs = []
    n = len(glob.glob(os.path.join(folder, 'unit*.py')))
    units = []
    for i in range(1, n + 1):
        u = load(folder, 'unit%d' % i).UNIT
        if i > len(en['units']):
            errs.append('unit%d.py has no English unit' % i); continue
        eu = en['units'][i - 1]
        if len(u['lessons']) != len(eu['lessons']):
            errs.append('unit %d: %d Spanish lessons, %d English' % (i, len(u['lessons']), len(eu['lessons'])))
        for k, (l, el) in enumerate(zip(u['lessons'], eu['lessons'])):
            where = 'unit %d lesson %d (%s)' % (i, k + 1, el['title'])
            for key in ('title', 'objective', 'content'):
                if not str(l.get(key, '')).strip():
                    errs.append(where + ': missing ' + key)
            for key in ('example', 'apply', 'deeper', 'legal'):
                if el.get(key) and not str(l.get(key, '')).strip():
                    errs.append(where + ': missing ' + key)
            for key in ('quiz', 'practice', 'terms'):
                if len(l.get(key, []) or []) != len(el.get(key, []) or []):
                    errs.append('%s: %s has %d items, English has %d' % (where, key, len(l.get(key, []) or []), len(el.get(key, []) or [])))
            for j, (q, eq) in enumerate(zip(l.get('quiz', []), el.get('quiz', []))):
                if len(q['choices']) != len(eq['choices']) or not q.get('q') or not q.get('explanation'):
                    errs.append('%s: quick-check %d does not match the English question' % (where, j + 1))
                if 'answer' in q:
                    errs.append('%s: quick-check %d must not set an answer key' % (where, j + 1))
            for j, p in enumerate(l.get('practice', []) or []):
                if not p.get('task') or not p.get('answer'):
                    errs.append('%s: practice %d needs task and answer' % (where, j + 1))
            for j, t in enumerate(l.get('terms', []) or []):
                if not t.get('t') or not t.get('d'):
                    errs.append('%s: term %d needs t and d' % (where, j + 1))
        units.append(u)
    if n != len(en['units']):
        errs.append('%d Spanish units, %d English' % (n, len(en['units'])))
    bank = []
    for path in sorted(glob.glob(os.path.join(folder, 'bank*.py'))):
        bank += load(folder, os.path.basename(path)[:-3]).Q
    if len(bank) > len(en['questions']):
        errs.append('%d Spanish bank questions, only %d English' % (len(bank), len(en['questions'])))
    qs = []
    for i, (item, eq) in enumerate(zip(bank, en['questions'])):
        q, choices, why = item
        if len(choices) != len(eq['choices']) or not q or not why:
            errs.append('bank question %d does not match the English question (%s)' % (i + 1, eq['q'][:60]))
        qs.append({'q': q, 'choices': list(choices), 'explanation': why})
    if errs:
        print('\n'.join(errs)); sys.exit(1)
    cats = meta.get('cats', {})
    out = {'lang': 'es', 'id': cid, 'status': 'draft', 'title': meta['title'], 'tagline': meta['tagline'], 'description': meta['description'],
           'objectives': meta['objectives'], 'finalNote': meta.get('finalNote', ''), 'reviewStatus': meta['reviewStatus'], 'cats': cats,
           'lessons': sum(len(u['lessons']) for u in units), 'questions': len(qs), 'units': units, 'bank': qs}
    path = os.path.join(COURSES, cid + '.es.json')
    json.dump(out, open(path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    words = sum(len(str(v).split()) for u in units for l in u['lessons'] for v in l.values())
    print('%s: %d units, %d lessons, %d of %d bank questions, about %d Spanish words -> %s' % (cid, len(units), out['lessons'], len(qs), len(en['questions']), words, os.path.relpath(path)))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
