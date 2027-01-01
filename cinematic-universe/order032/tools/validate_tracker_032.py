#!/usr/bin/env python3
"""McLearn Media production tracker validator (Order 032-D / 034 / Final Finishing Directive).

Corrects the earlier schema-only approach: passing the schema NEVER authorizes release.

Usage:
  validate_tracker_032.py TRACKER.csv [--root DIR] [--owner-release FILE.json] [--json OUT.json]

Tracker v2 columns = the 13 Order 032-D columns plus:
  frame_range, dependencies, producer, independent_reviewer, creative_approval, technical_verified,
  before_after_link, output_sha256, deliverable_path, next_action, owner_approval_ref,
  reported_complete, verified_complete
Boolean columns accept exactly "true" or "false" (lower case). Anything else is an error.

Row rules (errors):
  * shot_or_asset_id present and unique; status in APPROVED/REVIEW/PENDING/MISSING/BLOCKED/RECOVERED
  * sha256 / output_sha256, when present, are 64 lower-case hex
  * frame_range, when present, is "A-B" with integers 0 <= A <= B
  * verified_complete=true requires: deliverable_path that exists under --root, output_sha256 that equals the
    file's actual SHA-256, technical_verified=true, independent_reviewer present and different from producer
  * status=APPROVED (or final_approval_status=APPROVED) requires owner_approval_ref, creative_approval=true,
    technical_verified=true and verified_complete=true
  * reported_complete=true with verified_complete=false is allowed but listed as "reported, not verified"
Release gate (strict Boolean, default false):
  true only if there are zero errors, every row is verified_complete, creative_approval and APPROVED with an
  owner_approval_ref, AND --owner-release names a JSON record {"decision":"RELEASE","approved_by":...,
  "date":...,"tracker_sha256":<sha256 of this exact tracker file>}. Editing the tracker after the owner signs
  changes its hash and closes the gate.
A legacy 13-column tracker is checked for basic integrity only; its release gate is always false.
Exit code: 0 = no errors (release may still be false), 1 = errors, 2 = usage/file problem.
"""
import argparse, csv, hashlib, json, pathlib, re, sys

LEGACY = ['project','chapter','shot_or_asset_id','assigned_teammate','source_file','current_version','sha256',
          'status','remaining_deficiency','required_action','verification_evidence','final_approval_status','source_url']
EXTRA = ['frame_range','dependencies','producer','independent_reviewer','creative_approval','technical_verified',
         'before_after_link','output_sha256','deliverable_path','next_action','owner_approval_ref',
         'reported_complete','verified_complete']
BOOLS = ['creative_approval','technical_verified','reported_complete','verified_complete']
STATUSES = {'APPROVED','REVIEW','PENDING','MISSING','BLOCKED','RECOVERED'}
HEX = re.compile(r'^[0-9a-f]{64}$')
FR = re.compile(r'^(\d+)-(\d+)$')

def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

def parse_bool(v):
    if v == 'true': return True
    if v == 'false': return False
    return None

def validate(tracker, root=None, owner_release=None):
    tracker = pathlib.Path(tracker)
    root = pathlib.Path(root).resolve() if root else tracker.parent.resolve()
    tracker_sha = sha_file(tracker)
    with tracker.open(encoding='utf-8', newline='') as f:
        rd = csv.DictReader(f)
        cols = rd.fieldnames or []
        rows = list(rd)
    errors, reported_only = [], []
    missing_legacy = [c for c in LEGACY if c not in cols]
    if missing_legacy:
        errors.append(f'missing columns: {missing_legacy}')
    mode = 'v2' if all(c in cols for c in EXTRA) else 'legacy'
    seen = set()
    for i, r in enumerate(rows, start=2):
        rid = (r.get('shot_or_asset_id') or '').strip()
        tag = f'row {i} [{rid or "?"}]'
        if not rid: errors.append(f'{tag}: empty shot_or_asset_id')
        elif rid in seen: errors.append(f'{tag}: duplicate shot_or_asset_id')
        seen.add(rid)
        st = (r.get('status') or '').strip()
        if st not in STATUSES: errors.append(f'{tag}: status "{st}" not in {sorted(STATUSES)}')
        for c in ('sha256', 'output_sha256'):
            v = (r.get(c) or '').strip()
            if v and not HEX.match(v): errors.append(f'{tag}: {c} is not 64 lower-case hex')
        if mode != 'v2':
            continue
        b = {}
        for c in BOOLS:
            b[c] = parse_bool((r.get(c) or '').strip())
            if b[c] is None: errors.append(f'{tag}: {c} must be exactly true or false, got "{r.get(c)}"')
        fr = (r.get('frame_range') or '').strip()
        if fr:
            m = FR.match(fr)
            if not m or int(m.group(1)) > int(m.group(2)): errors.append(f'{tag}: bad frame_range "{fr}"')
        producer = (r.get('producer') or '').strip()
        reviewer = (r.get('independent_reviewer') or '').strip()
        if b.get('verified_complete'):
            if not reviewer: errors.append(f'{tag}: verified_complete without independent_reviewer')
            elif reviewer.lower() == producer.lower(): errors.append(f'{tag}: reviewer is the producer (not independent)')
            if not b.get('technical_verified'): errors.append(f'{tag}: verified_complete but technical_verified=false')
            dp = (r.get('deliverable_path') or '').strip()
            osha = (r.get('output_sha256') or '').strip()
            if not dp: errors.append(f'{tag}: verified_complete without deliverable_path')
            else:
                p = (root / dp).resolve()
                if root not in p.parents and p != root: errors.append(f'{tag}: deliverable_path escapes root')
                elif not p.is_file(): errors.append(f'{tag}: deliverable_path not found: {dp}')
                elif not osha: errors.append(f'{tag}: verified_complete without output_sha256')
                elif sha_file(p) != osha: errors.append(f'{tag}: output_sha256 does not match the actual file')
        if b.get('reported_complete') and not b.get('verified_complete'):
            reported_only.append(rid)
        approved = st == 'APPROVED' or (r.get('final_approval_status') or '').strip() == 'APPROVED'
        if approved:
            if not (r.get('owner_approval_ref') or '').strip(): errors.append(f'{tag}: APPROVED without owner_approval_ref')
            if not b.get('creative_approval'): errors.append(f'{tag}: APPROVED without creative_approval=true')
            if not b.get('technical_verified'): errors.append(f'{tag}: APPROVED without technical_verified=true')
            if not b.get('verified_complete'): errors.append(f'{tag}: APPROVED without verified_complete=true')

    all_ready = (mode == 'v2' and bool(rows) and all(
        parse_bool((r.get('verified_complete') or '').strip()) is True and
        parse_bool((r.get('creative_approval') or '').strip()) is True and
        (r.get('status') or '').strip() == 'APPROVED' and (r.get('owner_approval_ref') or '').strip()
        for r in rows))
    owner_ok, owner_note = False, 'no owner release record supplied'
    if owner_release:
        try:
            rec = json.loads(pathlib.Path(owner_release).read_text(encoding='utf-8'))
            if rec.get('decision') != 'RELEASE': owner_note = 'owner record decision is not RELEASE'
            elif not rec.get('approved_by') or not rec.get('date'): owner_note = 'owner record lacks approved_by/date'
            elif rec.get('tracker_sha256') != tracker_sha: owner_note = 'owner record signs a different tracker (hash mismatch)'
            else: owner_ok, owner_note = True, 'owner release record matches this tracker'
        except Exception as e:
            owner_note = f'owner record unreadable: {e}'
    release_gate = bool(not errors and all_ready and owner_ok)
    return {
        'tracker': str(tracker), 'tracker_sha256': tracker_sha, 'mode': mode, 'rows': len(rows),
        'errors': errors, 'reported_not_verified': reported_only,
        'schema_valid': not missing_legacy, 'all_rows_release_ready': bool(all_ready),
        'owner_release_record': owner_note, 'release_gate': release_gate,
        'public_release': 'AUTHORIZED' if release_gate else 'HOLD',
        'note': 'Schema validity alone never opens the release gate.'}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tracker'); ap.add_argument('--root'); ap.add_argument('--owner-release'); ap.add_argument('--json')
    a = ap.parse_args()
    if not pathlib.Path(a.tracker).is_file():
        print(f'tracker not found: {a.tracker}', file=sys.stderr); sys.exit(2)
    res = validate(a.tracker, a.root, a.owner_release)
    out = json.dumps(res, indent=1)
    if a.json:
        p = pathlib.Path(a.json)
        if p.exists(): print(f'REFUSED: {p} exists', file=sys.stderr); sys.exit(2)
        p.write_text(out, encoding='utf-8')
    print(out)
    sys.exit(1 if res['errors'] else 0)

if __name__ == '__main__':
    main()
