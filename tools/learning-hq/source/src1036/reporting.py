# Tags every ACT bank item with the enhanced ACT reporting category it practices (ACT's published blueprint:
# English PoW 38-43%, KLA 18-23%, CSE 38-43%; Math PHM about 80% (N&Q, Algebra, Functions, Geometry, S&P) and IES
# about 20%; Reading KID 44-52%, CS 26-33%, IKI 19-26%; Science IOD 38-50%, SIN 18-32%, EMI 24-38%).
# Tags come from each item's text with keyword rules, checked by hand on samples; a tag is McLearn's best fit.
import re

def has(t, *ks):
    return any(re.search(k, t) for k in ks)

def tag(item):
    c, t = item['category'], (item['q'] + ' || ' + item['explanation']).lower()
    q = item['q'].lower()
    if c == 'English':
        if not has(q, r'writer', r'essay', r'paragraph', r'bracketed (portion|sentence)') and has(q, r'which choice is correct', r'correctly uses', r'correctly punctuat', r'formal writing'):
            return 'English: Conventions of Standard English'
        if has(q, r'concis', r'redundan', r'wordy', r'\btone\b', r'most precise', r'precise word', r'more precise', r'cautious'):
            return 'English: Knowledge of Language'
        if has(t, r'transition', r'add(ed|ing)? (the|this) sentence', r'should (the writer )?(add|delete|keep)', r'delet', r'main (idea|purpose)', r'purpose', r'logical (place|order|sequence)', r'placed', r'introduc', r'conclud', r'topic sentence', r'paragraph', r'organiz', r'relevan', r'goal', r'essay'):
            return 'English: Production of Writing'
        if has(t, r'concis', r'redundan', r'wordy', r'wordiness', r'tone', r'style', r'precise', r'formal', r'register', r'consisten', r'repetit', r'unnecessar'):
            return 'English: Knowledge of Language'
        return 'English: Conventions of Standard English'
    if c == 'Math':
        if has(q, r'i² = −1|i\^2|imaginary|complex number', r'least common multiple|greatest common', r'\birrational\b|\brational\b', r'\|\s*-?\d+\s*[−-]', r'\^\(\d+/\d+\)', r'\(\d+\^\d+\)\^', r'scientific notation', r'matri', r'vector', r'determinant'):
            return 'Math: Number and Quantity'
        if has(q, r'average speed', r'unit rate'):
            return 'Math: Integrating Essential Skills'
        if has(q, r'probabilit', r'mean\b', r'median', r'mode\b', r'average', r'standard deviation', r'data', r'survey', r'random', r'outcome', r'dice|die\b|coin|spinner|marbles', r'how many (different )?(ways|arrangements|combinations)', r'range of'):
            return 'Math: Statistics and Probability'
        if has(q, r'triangle', r'circle', r'angle', r'area', r'perimeter', r'volume', r'surface area', r'radius', r'diameter', r'polygon', r'rectangle', r'square\b.*side', r'\bsin\b|\bcos\b|\btan\b|sin θ|cos θ', r'hypotenuse', r'distance between', r'midpoint', r'parallel', r'perpendicular', r'cube\b', r'cylinder', r'sphere', r'cone', r'coordinate'):
            return 'Math: Geometry'
        if has(q, r'%|percent', r'ratio', r'rate\b', r'per hour|per minute|mph|miles|hours|minutes', r'\$|cost|price|pay|earn|wage|tax|tip|discount|budget', r'recipe|cups|gallons|feet|inches|meters|liters', r'how many (students|people|girls|boys|hours|minutes|miles|dollars|gallons|cups|pages|items|tickets)'):
            return 'Math: Integrating Essential Skills'
        if has(q, r'f\(|g\(|h\(', r'function', r'domain', r'range', r'graph of', r'slope', r'intercept', r'logarithm|log', r'exponential', r'sequence', r'term of', r'asymptote', r'vertex', r'transform', r'shift'):
            return 'Math: Functions'
        if has(q, r'\bi\b|imaginary|complex', r'√|radical|sqrt', r'matri', r'vector', r'scientific notation', r'prime\b', r'prime factor', r'gcf|lcm|greatest common|least common', r'integer', r'rational|irrational', r'absolute value of -?\d', r'x⁻|\^-|exponent', r'simplify \d'):
            return 'Math: Number and Quantity'
        return 'Math: Algebra'
    if c == 'Reading':
        if has(q, r'passage a', r'passage b', r'both passages', r'both authors', r'author of passage', r'compared? with', r'table|graph|chart|figure|diagram|photograph', r'evidence', r'claim', r'argument', r'support', r'weaken|strengthen', r'reasoning'):
            return 'Reading: Integration of Knowledge and Ideas'
        if has(q, r'as used in', r'most nearly means', r'word|phrase', r'in order to', r'function', r'purpose', r'tone', r'point of view', r'perspective', r'structure', r'organiz', r'mainly (serves|provides|to)', r'serves to', r'mention', r'illustrat', r'attitude', r'narrator', r'describe[sd]? .* as'):
            return 'Reading: Craft and Structure'
        return 'Reading: Key Ideas and Details'
    if c == 'Science':
        if has(q, r'scientist|student [12]|hypothesis|viewpoint|model\b|models|theory|explanation|best explain|consistent with|agree|disagree|conclusion|supports?|weaken|claim|predict(ed|ion)? by'):
            return 'Science: Evaluation of Scientific Arguments and Models with Evidence'
        if has(q, r'control', r'variable', r'design', r'procedure', r'method', r'why did', r'trial|repeated|average(d)? (results|across)', r'held constant', r'independent|dependent', r'tested|test whether|experiment', r'measure(d)? (by|with)', r'qualitative|quantitative', r'precision|error'):
            return 'Science: Scientific Investigation'
        return 'Science: Interpretation of Data'
    return None
