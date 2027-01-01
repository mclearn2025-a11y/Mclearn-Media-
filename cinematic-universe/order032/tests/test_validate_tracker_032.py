#!/usr/bin/env python3
"""Tests for validate_tracker_032.py: one valid tracker and deliberately defective ones.
Run: python3 -I tests/test_validate_tracker_032.py   (from the Order032_Claude folder)"""
import csv, hashlib, importlib.util, json, pathlib, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('v', HERE.parent / 'scripts' / 'validate_tracker_032.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
COLS = v.LEGACY + v.EXTRA
passed = failed = 0

def check(name, cond, detail=''):
    global passed, failed
    if cond: passed += 1; print('PASS', name)
    else: failed += 1; print('FAIL', name, detail)

def make(tmp, rows, name='tracker.csv'):
    p = tmp / name
    with p.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLS); w.writeheader(); [w.writerow(r) for r in rows]
    return p

def good_row(tmp, rid='4-01-16x9'):
    out = tmp / 'renders' / f'{rid}.mp4'; out.parent.mkdir(exist_ok=True); out.write_bytes(b'fake media ' + rid.encode())
    return {'project': 'The Weight of Truth', 'chapter': '04', 'shot_or_asset_id': rid, 'assigned_teammate': 'Gemini Pro',
            'source_file': 'src.png', 'current_version': 'v1', 'sha256': hashlib.sha256(b'src').hexdigest(),
            'status': 'APPROVED', 'remaining_deficiency': 'none', 'required_action': 'none', 'verification_evidence': 'qa.txt',
            'final_approval_status': 'APPROVED', 'source_url': '', 'frame_range': '0-179', 'dependencies': 'REF-01',
            'producer': 'Gemini Pro', 'independent_reviewer': 'Claude Pro', 'creative_approval': 'true',
            'technical_verified': 'true', 'before_after_link': 'QA/4-01.jpg',
            'output_sha256': hashlib.sha256(out.read_bytes()).hexdigest(), 'deliverable_path': f'renders/{rid}.mp4',
            'next_action': 'none', 'owner_approval_ref': 'owner chat 2026-12-31', 'reported_complete': 'true',
            'verified_complete': 'true'}

def owner_record(tmp, tracker, **over):
    rec = {'decision': 'RELEASE', 'approved_by': 'Michael McLaurin', 'date': '2026-12-31',
           'tracker_sha256': hashlib.sha256(tracker.read_bytes()).hexdigest()}; rec.update(over)
    p = tmp / f'owner_{len(list(tmp.glob("owner_*")))}.json'; p.write_text(json.dumps(rec)); return p

def case(mutate, expect_substr, name):
    with tempfile.TemporaryDirectory() as d:
        tmp = pathlib.Path(d); rows = [good_row(tmp), good_row(tmp, '4-02-16x9')]
        mutate(tmp, rows); t = make(tmp, rows); r = v.validate(t, tmp, owner_record(tmp, t))
        check(name, any(expect_substr in e for e in r['errors']) and r['release_gate'] is False,
              json.dumps(r['errors'])[:300])

# 1. valid tracker, no owner record -> no errors, gate closed
with tempfile.TemporaryDirectory() as d:
    tmp = pathlib.Path(d); t = make(tmp, [good_row(tmp), good_row(tmp, '4-02-16x9')])
    r = v.validate(t, tmp)
    check('valid tracker: zero errors', r['errors'] == [], r['errors'])
    check('valid tracker without owner record: release_gate is False', r['release_gate'] is False)
    check('release_gate is a real Boolean', isinstance(r['release_gate'], bool))
    r2 = v.validate(t, tmp, owner_record(tmp, t))
    check('valid tracker + matching owner record: release_gate True', r2['release_gate'] is True, r2)
    r3 = v.validate(t, tmp, owner_record(tmp, t, decision='HOLD'))
    check('owner record with decision HOLD keeps gate closed', r3['release_gate'] is False)
    t.write_text(t.read_text(encoding='utf-8') + '\n', encoding='utf-8')
    rec = tmp / 'owner_0.json'
    r4 = v.validate(t, tmp, rec)
    check('tracker edited after owner signed: gate closes (hash mismatch)', r4['release_gate'] is False and 'hash mismatch' in r4['owner_release_record'])

# 2. deliberately defective records
case(lambda tmp, rows: rows[0].update(creative_approval='yes'), 'must be exactly true or false', 'boolean "yes" rejected')
case(lambda tmp, rows: rows[0].update(verified_complete='True'), 'must be exactly true or false', 'boolean "True" rejected')
case(lambda tmp, rows: rows[0].update(owner_approval_ref=''), 'APPROVED without owner_approval_ref', 'approved without owner approval')
case(lambda tmp, rows: rows[0].update(independent_reviewer='Gemini Pro'), 'not independent', 'reviewer equals producer')
case(lambda tmp, rows: rows[0].update(independent_reviewer=''), 'without independent_reviewer', 'missing reviewer')
case(lambda tmp, rows: rows[0].update(output_sha256='0' * 64), 'does not match the actual file', 'checksum mismatch')
case(lambda tmp, rows: rows[0].update(deliverable_path='renders/nope.mp4'), 'not found', 'missing deliverable file')
case(lambda tmp, rows: rows[0].update(deliverable_path='../../etc/passwd'), 'escapes root', 'path escape')
case(lambda tmp, rows: rows[0].update(frame_range='300-10'), 'bad frame_range', 'reversed frame range')
case(lambda tmp, rows: rows[1].update(shot_or_asset_id='4-01-16x9'), 'duplicate', 'duplicate shot id')
case(lambda tmp, rows: rows[0].update(sha256='ABC'), 'not 64 lower-case hex', 'malformed sha256')
case(lambda tmp, rows: rows[0].update(status='DONE'), 'not in', 'unknown status')
case(lambda tmp, rows: rows[0].update(technical_verified='false'), 'technical_verified=false', 'verified without technical check')

# 3. reported-but-unverified is tracked separately and blocks release
with tempfile.TemporaryDirectory() as d:
    tmp = pathlib.Path(d); rows = [good_row(tmp)]
    rows[0].update(status='REVIEW', final_approval_status='PENDING', verified_complete='false', reported_complete='true')
    t = make(tmp, rows); r = v.validate(t, tmp, owner_record(tmp, t))
    check('reported-not-verified listed, gate closed', r['reported_not_verified'] == ['4-01-16x9'] and r['release_gate'] is False, r)

# 4. the real Order 032-D tracker (legacy 13 columns): checked, gate always closed
real = pathlib.Path('production_tracker.csv')
if real.exists():
    r = v.validate(real)
    check('real 032-D tracker: legacy mode, release_gate False', r['mode'] == 'legacy' and r['release_gate'] is False, r)
    print('  real tracker errors:', len(r['errors']), r['errors'][:3])

print(f'{passed} passed, {failed} failed'); sys.exit(1 if failed else 0)
