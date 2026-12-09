# Tags every SAT bank item with the College Board content domain it practices. Published weights: Reading and Writing
# Information and Ideas about 26% (12-14 Q), Craft and Structure about 28% (13-15), Expression of Ideas about 20% (8-12),
# Standard English Conventions about 26% (11-15); Math Algebra about 35% (13-15), Advanced Math about 35% (13-15),
# Problem-Solving and Data Analysis about 15% (5-7), Geometry and Trigonometry about 15% (5-7).
# Tags come from each item's text with keyword rules checked by hand on samples; a tag is McLearn's best fit.
import re

def has(t, *ks):
    return any(re.search(k, t) for k in ks)

def tag(item):
    c, q = item['category'], item['q'].lower()
    if c == 'Reading and Writing':
        if has(q, r'conventions of standard english', r'correctly punctuat'):
            return 'Reading and Writing: Standard English Conventions'
        if has(q, r'transition', r"student's notes|student’s notes|the student wants to|rhetorical", r'logical transition'):
            return 'Reading and Writing: Expression of Ideas'
        if has(q, r'most logical and precise word', r'most nearly means', r'as used in the text', r'text 1', r'text 2', r'structure', r'main purpose', r'function', r'overall', r'best describes how', r'mainly (serves|to)', r'suggests that'):
            return 'Reading and Writing: Craft and Structure'
        return 'Reading and Writing: Information and Ideas'
    if c == 'Math':
        if has(q, r'triangle', r'circle', r'angle', r'area', r'perimeter', r'volume', r'radius', r'diameter', r'sphere', r'cylinder', r'cone', r'cube\b', r'rectangle', r'square with', r'hypotenuse', r'\bsin\b|\bcos\b|\btan\b|sin\(|cos\(|tan\(', r'radian', r'polygon', r'arc\b|sector'):
            return 'Math: Geometry and Trigonometry'
        if has(q, r'probabilit', r'mean\b', r'median', r'mode\b', r'average', r'standard deviation', r'range of the data', r'data', r'survey', r'sample', r'margin of error', r'percent|%', r'ratio', r'rate\b', r'per (hour|minute|second|day|gallon)', r'mph', r'convert', r'scatterplot|table|histogram|bar graph|line of best fit', r'marbles|coin|dice'):
            return 'Math: Problem-Solving and Data Analysis'
        if has(q, r'²|\^2|squared|quadratic|parabola|vertex', r'\^\(|\^x|\^\w|exponential|half-life|grows \d+%|growth factor|decay', r'polynomial', r'radical|√', r'rational expression|undefined', r'nonlinear', r'x³|cubic', r'1/x', r'f\(.*\)\s*=.*x\s*\*?\s*x', r'equivalent'):
            return 'Math: Advanced Math'
        return 'Math: Algebra'
    return None
