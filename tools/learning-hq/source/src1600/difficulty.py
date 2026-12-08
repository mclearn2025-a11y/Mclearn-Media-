# Estimated difficulty for the adaptive practice exam: 1 easier, 2 medium, 3 harder.
# These are McLearn Media's own estimates, not College Board difficulty ratings.
# Math levels are hand-assigned by question position in the published bank (positions never move).
# Reading and Writing levels come from the question type and the vocabulary of the answer.
import glob, importlib.util, os, re

# Later bank files carry their own LEVELS = {question text: level}.
STEM_LEVELS = {}
for _path in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bank*.py'))):
    _spec = importlib.util.spec_from_file_location('lv_' + os.path.basename(_path)[:-3], _path)
    _m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
    STEM_LEVELS.update(getattr(_m, 'LEVELS', {}))

MATH_HARD = {4, 14, 30, 50, 64, 79, 83, 113, 118, 132, 139, 186, 194, 202, 219, 229, 234, 237, 247, 265,
             273, 283, 295, 300, 307, 318, 326, 332, 333, 344, 351, 353, 363, 374, 381, 388, 398, 402, 408,
             413, 418, 419, 422, 425, 435}
MATH_EASY = {8, 9, 10, 13, 20, 22, 39, 44, 45, 56, 57, 65, 75, 105, 111, 114, 115, 119, 129, 148, 155, 157,
             171, 173, 181, 201, 206, 210, 213, 220, 221, 226, 233, 243, 244, 245, 246, 255, 261, 276, 277,
             279, 290, 298, 312, 334, 341, 349, 350, 367, 385, 386, 387, 399, 403, 444, 446, 449, 450, 451,
             453, 455, 456, 460}

HARD_WORDS = {'equivocal', 'circumstantial', 'ambivalent', 'conciliatory', 'disparaged', 'incisive', 'premature',
              'tentative', 'nuanced', 'arbitrary', 'speculative', 'telling', 'negligible', 'mitigate',
              'corroborated', 'ineffectual', 'endemic', 'dormant', 'qualify', 'concision', 'scrutinizes',
              'ambiguous', 'spare', 'esteemed', 'alleviate', 'comprehensive', 'unremarkable', 'dependent'}
EASY_TRANSITIONS = {'for example', 'however', 'additionally', 'as a result', 'later', 'afterward', 'similarly',
                    'moreover', 'furthermore', 'for instance', 'consequently', 'subsequently', 'meanwhile'}


def level(i, q):
    if q['q'] in STEM_LEVELS:
        return STEM_LEVELS[q['q']]
    if q['category'] == 'Math':
        return 3 if i in MATH_HARD else 1 if i in MATH_EASY else 2
    stem, ans = q['q'], q['choices'][q['answer']].strip().lower().rstrip('.')
    if re.search(r'Text 2|weaken|flaw|most directly support|most strongly support|most strengthen|structure of the text|best describes the function|functions to|serves to|mainly intended', stem):
        return 3
    if 'precise word' in stem:
        return 3 if ans in HARD_WORDS else 2
    if 'most logically completes' in stem or 'most reasonably be inferred' in stem:
        return 3
    if 'logical transition' in stem:
        return 1 if ans in EASY_TRANSITIONS else 2
    if 'According to the text' in stem or 'best states the main idea' in stem or 'accurately describes the data' in stem:
        return 1
    if 'conventions of Standard English' in stem and ans in {'is', 'was', 'has', 'were', 'are', 'its', 'their', 'meets', 'show', 'explains', 'maintains', 'suggest', 'communicate'}:
        return 1
    return 2
