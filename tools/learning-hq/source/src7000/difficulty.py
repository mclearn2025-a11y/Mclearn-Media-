# WorkKeys level tag (3 to 7) for every bank question, read from the LEVELS map in each bank file.
# These are McLearn Media's own estimates from ACT's published skill descriptions, not ACT ratings.
# The app stores the tag as q.d and uses it for the per-level results and level estimate after a timed exam.
import glob, importlib.util, os

STEM_LEVELS = {}
for _path in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bank*.py'))):
    _spec = importlib.util.spec_from_file_location('lv_' + os.path.basename(_path)[:-3], _path)
    _m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
    STEM_LEVELS.update(getattr(_m, 'LEVELS', {}))


def level(i, q):
    assert q['q'] in STEM_LEVELS, 'no level tag for: ' + q['q'][:80]
    return STEM_LEVELS[q['q']]
