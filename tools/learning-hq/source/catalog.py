"""Generated catalog statistics for Learning HQ.

Every count the app shows for a complete course (lessons, questions, media, distractor rationales, outline
coverage) is computed here from the course files in learn/courses/, so no count is ever typed by hand.
buildpage.py writes the result into the app as `const CATALOG = {...}`; check_build.py fails if the built
app disagrees with the course files.

The only hand-kept course data is COURSE_VERSIONS in app.js (bump a version only when lessons change in a
way that should reset learners' lesson progress).
"""
import glob, json, os


def has_full_rationale(q):
    """True when the item explains why every wrong choice is wrong (structured whyNot field)."""
    wn = q.get('whyNot') or []
    wrong = [c for k, c in enumerate(q.get('choices', [])) if k != q.get('answer')]
    covered = {c for c, why in wn if str(why).strip()}
    return bool(wrong) and all(c in covered for c in wrong)


def course_stats(d, media):
    units = d.get('units', [])
    lessons = [l for u in units for l in u.get('lessons', [])]
    qs = d.get('questions', [])
    rows = (d.get('crosswalk') or {}).get('rows', [])
    topics = [t for r in rows for t in r.get('topics', [])]
    lesson_media = sum(1 for l in lessons if l.get('video') or l.get('audio'))
    extra_media = sum(1 for k, m in (media or {}).items() if k != 'intro' and isinstance(m, dict) and (m.get('yt') or m.get('mp4') or m.get('audio')))
    return {
        'file': 'courses/%s.json' % d['id'],
        **({'format': 'career-primer'} if d.get('format') == 'career-primer' else {}),
        'units': len(units),
        'lessons': len(lessons),
        'questions': len(qs),
        'quickChecks': sum(len(l.get('quiz') or []) for l in lessons),
        'passageSets': len(d.get('passages') or {}),
        'listening': sum(1 for q in qs if q.get('audio')),
        'workedSolutions': sum(1 for q in qs if q.get('steps')),
        'media': lesson_media + extra_media,
        'rationales': sum(1 for q in qs if has_full_rationale(q)),
        'categoryTagged': sum(1 for q in qs if q.get('category')),
        'topics': len(topics),
        'topicsCovered': sum(1 for t in topics if t.get('lessons') and t.get('q', 0) > 0),
        'topicsNoLesson': sum(1 for t in topics if not t.get('lessons')),
        'sources': sum(len(l.get('sources') or []) for l in lessons) + len(d.get('refs') or []),
        'written': len(d.get('written') or []),
    }


import datetime, re
DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
PREVIEW, REVIEWED, VERIFIED = 'Preview', 'Reviewed', 'Verified Alignment'


def _date_ok(s):
    if not isinstance(s, str) or not DATE.match(s):
        return False
    try:
        return datetime.date.fromisoformat(s) <= datetime.date.today() + datetime.timedelta(days=1)
    except ValueError:
        return False


def documented(r):
    """A review counts only when it is dated and names who did it and what they reviewed."""
    return isinstance(r, dict) and _date_ok(r.get('date')) and bool(str(r.get('by', '')).strip()) and bool(str(r.get('scope', '')).strip())


def qualified(r):
    return documented(r) and bool(str(r.get('credential', '')).strip())


def status(stats, ev, official):
    """Course status from evidence alone. Returns {level, missing: [what the next level still needs]}.
    official: the course is prep for an official exam/outline (it has a crosswalk)."""
    ev = ev or {}
    reviews = ev.get('reviews') or []
    sc = ev.get('specCompared') or {}
    need_reviewed = [] if any(documented(r) for r in reviews) else ['A dated, documented content review that names the reviewer']
    need_verified = []
    if official:
        if not (_date_ok(sc.get('date')) and str(sc.get('document', '')).strip() and str(sc.get('by', '')).strip()):
            need_verified.append('The official specification compared line by line, with the date, document and who compared it')
        if not any(r.get('kind') == 'subject' and qualified(r) for r in reviews):
            need_verified.append('A subject-matter review by a named, qualified reviewer (name and credential)')
        if not any(r.get('kind') == 'assessment' and qualified(r) for r in reviews):
            need_verified.append('An assessment review of the question bank by a named, qualified reviewer')
        if not stats['topics'] or stats['topicsNoLesson']:
            need_verified.append('A crosswalk in which every official topic maps to a lesson')
        if stats['topics'] and stats['topicsCovered'] < stats['topics']:
            need_verified.append('Practice questions tagged to every official topic (%d of %d covered)' % (stats['topicsCovered'], stats['topics']))
        if stats['rationales'] < stats['questions']:
            need_verified.append('A why-not explanation for every wrong choice (%d of %d questions done)' % (stats['rationales'], stats['questions']))
    if need_reviewed:
        return {'level': PREVIEW, 'missing': need_reviewed + need_verified}
    if official and not need_verified:
        return {'level': VERIFIED, 'missing': []}
    return {'level': REVIEWED, 'missing': need_verified}


def build(learn_dir, evidence=None):
    """{course id: stats} for every English course file, sorted by id. With evidence (evidence.json), each
    entry also carries its evidence and its derived status."""
    try:
        media = json.load(open(os.path.join(learn_dir, 'media.json'), encoding='utf-8'))
    except (OSError, ValueError):
        media = {}
    out = {}
    for f in sorted(glob.glob(os.path.join(learn_dir, 'courses', '*.json'))):
        if f.endswith('.es.json'):
            continue
        d = json.load(open(f, encoding='utf-8'))
        assert d.get('id') == os.path.basename(f)[:-5], f + ': id does not match the file name'
        st = course_stats(d, media.get(d['id']) if isinstance(media, dict) else None)
        if evidence is not None:
            official = bool((d.get('crosswalk') or {}).get('source'))
            ev = (evidence.get('courses') or {}).get(d['id']) or (evidence.get('foundation') if d.get('format') == 'career-primer' else evidence.get('original') if not official else None)
            st['official'] = official
            st['evidence'] = ev
            st['status'] = status(st, ev, official)
        if os.path.exists(os.path.join(learn_dir, 'steps', d['id'] + '.json')): st['steps'] = 'steps/%s.json' % d['id']
        out[d['id']] = st
    return out


def load_evidence(src_dir):
    return json.load(open(os.path.join(src_dir, 'evidence.json'), encoding='utf-8'))


def js(learn_dir, src_dir):
    ev = load_evidence(src_dir)
    files = [{'file': os.path.relpath(f, learn_dir).replace(os.sep, '/'), 'bytes': os.path.getsize(f)} for group in ('courses', 'languages', 'steps') for f in sorted(glob.glob(os.path.join(learn_dir, group, '*.json')))]
    return ('const CATALOG = ' + json.dumps(build(learn_dir, ev), separators=(',', ':'), sort_keys=True, ensure_ascii=False) + ';\n'
            + 'const OFFLINE_CONTENT = ' + json.dumps(files, separators=(',', ':')) + ';\n'
            + 'const EVIDENCE_NEXT_MONTHS = %d;\n' % ev.get('defaultNextMonths', 6))
