"""Turns a sentence from a lesson into the way a teacher would say it out loud.
say(text) returns text for the misaki pronunciation engine: symbols become words and acronyms get their usual reading.
Fix a wrong pronunciation here (add the word to WORDS or RESPELL), then run the "Record lesson voice" workflow again
for the courses that use it."""
import re, json, hashlib

# Acronyms people say as a word. "word=/sounds/" gives the exact sounds; "word=spelling" uses the engine's own reading of the spelling.
WORDS = dict(x.split('=') for x in '''
NCLEX=/ˈɛnklˌɛks/|FAFSA=/fˈæfsə/|NIOSH=/nˈIɑʃ/|FERPA=/fˈɜɹpə/|HIPAA=/hˈɪpə/|OSHA=/ˈOʃə/|WIDA=/wˈidə/|COPPA=/kˈɑpə/|PIN=pin|PINs=pins|RAM=ram|ROM=rom|FICA=/fˈIkə/|VITA=/vˈitə/|FICO=/fˈIkO/|
BATNA=/bˈætnə/|MERV=/mˈɜɹv/|CISA=/sˈɪsə/|SLIFE=slife|TESOL=/tˈisɔl/|FAPE=/fˈAp/|PLAAFP=/plˈæf/|MIDI=/mˈɪdi/|LUFS=/lˈʌfs/|FINRA=/fˈɪnɹə/|SIPC=/sˈɪpɪk/|SETT=set|SIOP=/sˈIˌɑp/|BICS=bicks|CALP=/kˈælp/|LOTO=/lˈOtO/|
ASHRAE=/ˈæʃɹA/|NAS=/nˈæs/|AVG=average|MAX=max|MIN=min|SQL=/sˈikwəl/|JPEG=/ʤˈApˌɛɡ/|JSON=/ʤˈAsən/|SBAR=/ˈɛsbˌɑɹ/|NATO=/nˈAtO/|WIC=wick|TANF=/tˈænɪf/|TRIO=/tɹˈiO/|LEED=lead|BIOS=/bˈIɑs/|SKU=/skjˈu/|SKUs=/skjˈuz/|
EBITDA=/ˈibɪtdˌɑ/|GAAP=gap|DIBELS=/dˈɪbəlz/|GERD=/ɡˈɜɹd/|CABG=cabbage|MRSA=/mˈɜɹsə/|LASIK=/lˈAsɪk/|ANSI=/ˈænsi/|ASCAP=/ˈæskæp/|SESAC=/sˈisæk/|GUI=/ɡˈui/|YAML=/jˈæməl/|COVID=/kˈOvɪd/|CASEL=/kˈæsəl/|
NAACP=/ˌɛndˌʌbəlˌAsˌipˈi/|AAAS=/tɹˌɪpəlˌAˈɛs/|EDGAR=Edgar|ADKAR=/ˈædkɑɹ/|HELOC=/hˈilɑk/|HELOCs=/hˈilɑks/|LIHEAP=/lˈIhip/|ARFID=/ˈɑɹfɪd/|NHTSA=/nˈɪtsə/|PEMDAS=/pˈɛmdəs/|CEEDAR=cedar|PEERS=peers|STARS=stars|RACE=race|ASCII=/ˈæski/|
REITs=/ɹˈits/|CRAAP=/kɹˈæp/|HOMES=homes|SAMHSA=/sˈæmsə/|COUNTIF=count if|SUMIF=sum if|VLOOKUP=V look up|XLOOKUP=X look up|VARCHAR=var char|README=read me|USAJOBS=/jˌuˌɛsˌA ʤˈɑbz/|CEMAC=/sˈimæk/|AFTRA=/ˈæftɹə/|TIGTA=/tˈɪɡtə/|NIMAS=/nˈIməs/|
MOSFA=/mˈɑsfə/|NEEDED=needed|HOPING=hoping|SHOPING=shoping|CARES=cares|UNESCO=/junˈɛskO/|UNICEF=/jˈunɪsˌɛf/|STEAM=steam|HOPE=hope|CEFR=/sˌiˌiˌɛfˈɑɹ/|CSAT=/sˈisæt/|EPUB=/ˈipˌʌb/|SNAP=snap|NATE=nate|ELs=/ˌiˈɛlz/|EL=/ˌiˈɛl/|APIPA=/əpˈipə/|HTML5=/ˌAʧtˌiˌɛmˌɛl fˈIv/
'''.replace('\n', '').split('|'))
# Real English words that are letters when written in capitals here.
LETTERS = set('ACT IDEA SAT ID IT SAI SEC PRO AT OS GI DOR SEM DAW DOE AA ACCA LED ABS AD ELD COP OK SOP SOH ACE BCC IRE NET SI ISO NIC POW BOP US ER ALP EH ETA PA CPS SO TI PM ESS XI OPT PET UNIT ACH AM AS PUD EFTA IRA PSAT VAV SEP CRNA MM DIV PSI AC PT EMS EPA ARE MI HIS PHI IRI AHA POD MAC'.split()) - set('OK UNIT ARE HIS MAC PHI POW ACE POD PSI'.split())
SOUND = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'A bi si di i ɛf ʤi Aʧ I ʤA kA ɛl ɛm ɛn O pi kju ɑɹ ɛs ti ju vi dʌbəlju ɛks wI zi'.split()))
VOWEL = re.compile('[AIOWYiuɛɑʌɔəæ]')
try:
    import json, misaki, pathlib
    COMMON = {k for k in json.load(open(pathlib.Path(misaki.__file__).parent / 'data/us_gold.json')) if k.islower() and len(k) > 1}
except ImportError: COMMON = set()

def spell(w, tail=''):
    """IRS -> the letters I, R, S said as one name, with the weight on the last letter."""
    ls = list(w); out = ''.join(VOWEL.sub(lambda m, last=(k == len(ls) - 1): ('ˈ' if last else 'ˌ') + m[0], SOUND[c], count=1) for k, c in enumerate(ls))
    if tail: out += 'ɪz' if ls[-1] in 'SXCZ' and out[-1] in 'szʃʧʤ' else 's' if out[-1] in 'fkpt' else 'z'
    return f'[{w}](/{out}/)'
ROMAN = {'II': 'two', 'III': 'three', 'IV': 'four', 'VI': 'six', 'VII': 'seven', 'VIII': 'eight', 'IX': 'nine', 'XI': 'eleven', 'XII': 'twelve', 'XIII': 'thirteen', 'XIV': 'fourteen', 'XV': 'fifteen', 'XVI': 'sixteen'}
FRAC = {'½': '1/2', '¼': '1/4', '¾': '3/4', '⅓': '1/3', '⅔': '2/3', '⅛': '1/8', '⅜': '3/8', '⅝': '5/8', '⅞': '7/8'}
DEN = {2: 'half', 3: 'third', 4: 'quarter', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth', 9: 'ninth', 10: 'tenth', 12: 'twelfth', 16: 'sixteenth', 20: 'twentieth', 32: 'thirty-second', 100: 'hundredth'}
UNITS = {'ft': 'feet', 'lb': 'pounds', 'lbs': 'pounds', 'oz': 'ounces', 'kg': 'kilograms', 'mg': 'milligrams', 'mcg': 'micrograms', 'mL': 'milliliters', 'ml': 'milliliters', 'cm': 'centimeters', 'mm': 'millimeters', 'km': 'kilometers', 'mph': 'miles per hour', 'Hz': 'hertz', 'kHz': 'kilohertz', 'MHz': 'megahertz', 'GHz': 'gigahertz', 'kW': 'kilowatts', 'kWh': 'kilowatt hours', 'psi': 'P S I', 'dB': 'decibels', 'sq': 'square', 'mmHg': 'millimeters of mercury', 'GB': 'gigabytes', 'MB': 'megabytes', 'TB': 'terabytes', 'KB': 'kilobytes', 'hr': 'hours', 'min': 'minutes', 'yd': 'yards'}
MARK = {'×': ' times ', '÷': ' divided by ', '=': ' equals ', '≈': ' is about ', '≤': ' is at most ', '≥': ' is at least ', '≠': ' is not equal to ', '→': ', then ', '⟶': ', then ', '←': ' from ', '↑': ' up ', '↓': ' down ',
        '√': ' the square root of ', 'π': ' pie ', 'θ': ' theta ', 'Ω': ' ohms ', 'µ': ' micro ', 'μ': ' micro ', 'Δ': ' change in ', '±': ' plus or minus ', '°': ' degrees ', '²': ' squared ', '³': ' cubed ', '·': ', ', '…': '... ',
        '§': ' section ', '®': '', '™': '', '©': ' copyright ', '℗': ' P in a circle ', '✓': ' check ', '%': ' percent ', '&': ' and ', '@': ' at ', '|': ', ', '~': ' about ', '⟨': ' ', '⟩': ' ', '♂': ' male ', '♀': ' female ', '\\': ' backslash '}
SUBS = str.maketrans('₀₁₂₃₄₅₆₇₈₉', '0123456789'); SUPS = str.maketrans('⁰¹⁴⁵⁶⁷⁸⁹⁻ⁿ', '0145678' + '9-n')
DIG = 'zero one two three four five six seven eight nine'.split()

def frac(m):
    a, b = int(m[1]), int(m[2])
    if a == b: return f'{a} {b}'
    if b in DEN and 0 < a < 100 and m.string[m.end():m.end() + 5] in ('-inch', ' inch'): return f"{'one' if a == 1 else a} {DEN[b]}"
    if b in DEN and 0 < a <= 4 * b:
        d = DEN[b]; return f"{a} {('halves' if b == 2 else d + 's') if a != 1 else d}".replace('1 ', 'one ', 1) if a == 1 else f"{a} {'halves' if b == 2 else d + 's'}"
    return f'{a} over {b}'

def word(m):
    w, tail = m[1], m[2] or ''
    if w + tail in WORDS: w, tail = w + tail, ''
    if w in WORDS:
        v = WORDS[w]; return (f'[{w}]({v})' if v[0] == '/' else v) + ("'s" if tail else '')
    if w in ROMAN and re.search(r'(Title|Part|Class|Type|War|Level|Phase|Article|Chapter|Unit|Stage|Section|Schedule|Quadrant|Algebra|Clause|Henry|Act|Amendment|Factor|Nerve|Kingdom|Category|Medicaid|Appendix|Volume|Strand)s? $', m.string[:m.start()]): return ROMAN[w]
    n = re.fullmatch(r'([A-Z]+)(\d+)', w)
    if n: return spell(n[1]) + ' ' + n[2] + ("'s" if tail else '')
    if not w.isalpha(): return m[0]
    if w not in LETTERS and w.lower() in COMMON and len(w) > 1 or len(w) > 6: return w.lower() + ("'s" if tail else '')
    return spell(w, tail)

BIBLE = re.compile(r'\b(Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|Samuel|Kings|Chronicles|Ezra|Nehemiah|Esther|Job|Psalms?|Proverbs|Ecclesiastes|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|Corinthians|Galatians|Ephesians|Philippians|Colossians|Thessalonians|Timothy|Titus|Philemon|Hebrews|James|Peter|Jude|Revelation) \d')
ELEC = {'kVA': 'kilovolt amps', 'VA': 'volt amps', 'mA': 'milliamps', 'kV': 'kilovolts', 'V': 'volts', 'W': 'watts', 'A': 'amps'}
def math(t):
    """Formulas the way a math or shop teacher reads them: P(A or B), n!/(n - r)!, 7/x, 3:2, 0.0012, 120 V."""
    eq = '=' in t
    t = re.sub(r'(?<=[\d%)]) x (?=[\d$(.])', ' times ', t)
    t = re.sub(r'\by/o\b', 'year old', t); t = re.sub(r'\bc/o\b', 'complaining of', t); t = re.sub(r'\bs/p\b', 'S P', t)
    if eq: t = t.replace('·', ' times '); t = re.sub(r'(?<=[\w²³!)Ω]) / (?=[\w($])', ' divided by ', t)
    t = re.sub(r'(?<=\)) / (?=\()', ' divided by ', t); t = re.sub(r'(?<![\w])([a-z]) - (?=[a-z\d]\b)', r'\1 minus ', t)
    if eq: t = re.sub(r'(?<=\)) - (?=[A-Za-z]?\()', ' minus ', t)
    prob = re.search(r'\bP\([A-Z]\b|\bP\(not', t)
    for _ in range(3):
        t = re.sub(r'\b([fghpPCENV])\(([^()]{1,30})\)(?!!)', lambda m: f"{m[1]} times {m[2]}" if re.match(r'\d+\s?[+−-]', m[2]) else f"{m[1]} of {m[2]}", t)
    t = re.sub(r'(?<![\w.])([a-z]|\d+)\((?=[^()]*\s[+−-]\s)', r'\1 times (', t)
    t = re.sub(r'\b([nrkx]|\d+)!(?=[\s/)=,.×(]|$)(?! [A-Z])', r'\1 factorial', t); t = re.sub(r'factorial\(', 'factorial times (', t); t = re.sub(r'\)!', ') factorial', t)
    t = re.sub(r'(?<=[)l])/(?=\()|(?<=factorial)/', ' over ', t); t = re.sub(r'(?<![\w/])((?!f/)[a-zπ]|\d+)/([a-z]|\d+|(?=\())(?![\w/])', lambda m: m[0] if m[1].isdigit() and m[2].isdigit() or not eq and not (m[1] + m[2]).strip('abcdefghijklmnopqrstuvwyz') else f'{m[1]} over {m[2]}', t)
    if prob: t = re.sub(r'\bA\b', '[A](/ˈA/)', t).replace('[A](/ˈA/)', ' QZA ')
    t = re.sub(r'(?<![\d:.])(?<![A-Z][a-z]{2} )(\d{1,3}):(\d)(?![\d:]|[-–,]\s?\d)', r'\1 to \2', t) if not BIBLE.search(t) else t
    if not BIBLE.search(t) and re.search(r'\b([Rr]atio|slope|scale|dilut|[Pp]itch|[Aa]spect|proportion)', t): t = re.sub(r'(?<![\d:.])(\d{1,3}):(\d{1,4})(?![\d:]| ?[ap]\.?m)', r'\1 to \2', t)
    if re.search(r'\b(volts?|voltage|amps?|amperes?|ampacity|breakers?|circuits?|ohms?|current|fuses?|conductors?|AWG|NEC|phase|watts?|GFCI|wire|load|motor)\b|\d\s?(VA|kVA|mA|kV)\b|Ω', t):
        t = re.sub(r'(?<=\d)[\s-]?(kVA|VA|mA|kV|V|W|A)\b(?!-)', lambda m: ' ' + (ELEC[m[1]].rstrip('s') if m[0][0] == '-' or re.search(r'(?<![\d.,])1$', m.string[:m.start()]) else ELEC[m[1]]), t)
    t = re.sub(r'(?<![\d$.])0?\.(0\d+)\b', lambda m: 'zero point ' + ' '.join(DIG[int(d)] for d in m[1]), t)
    return t

def say(t):
    keep = []
    def snd(m): keep.append(f"[sound](/{m[1].replace('ː', '').replace('ɒ', 'ɑ').replace('r', 'ɹ')}/)"); return f' QZ{len(keep) - 1}QZ '
    t = re.sub(r'/([ɪəʃʒθðŋæʌʊɔɛiuɒɑ]ː?|[bdfgkhlmnprstvwz])/', snd, t)
    t = t.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    t = re.sub(r'https?://\S+', ' the web address shown ', t)
    t = re.sub(r'\b([a-z][\w-]*)\.(gov|com|org|edu|net)\b(/[\w/-]+)?', lambda m: f"{m[1]} dot {dict(gov='gov', com='com', org='org', edu='E D U', net='net')[m[2]]}", t, flags=re.I)
    for k, v in FRAC.items(): t = re.sub(r'(\d)' + k, r'\1 and ' + ('a half' if v == '1/2' else 'a quarter' if v == '1/4' else v), t).replace(k, v)
    t = math(t); t = re.sub(r'(?<=[A-Za-z])~(?=[A-Za-z])', ' ', t)
    t = re.sub(r'_{2,}', ' blank ', t)
    t = re.sub(r'(\w)([⁰¹⁴⁵⁶⁷⁸⁹⁻ⁿ]+)', lambda m: f"{m[1]} to the power of {m[2].translate(SUPS).replace('-', 'negative ')}", t).translate(SUBS).translate(SUPS)
    t = re.sub(r'\^\(?(-?\w+)\)?', lambda m: {'2': ' squared', '3': ' cubed'}.get(m[1], ' to the power of ' + m[1].replace('-', 'negative ')), t)
    t = re.sub(r'°\s?([FC])\b', lambda m: ' degrees ' + {'F': 'Fahrenheit', 'C': 'Celsius'}[m[1]], t)
    t = re.sub(r'\b401\(k\)', 'four oh one K', t).replace('403(b)', 'four oh three B'); t = re.sub(r'\b(\d{3})\(([a-z])\)', r'\1 \2', t)
    t = re.sub(r'\b504\b', 'five oh four', t)
    t = re.sub(r'(?<=Praxis )(\d\d)(\d\d)\b', lambda m: f"{m[1]} {m[2] if m[2][0] != '0' else 'oh ' + m[2][1]}", t)
    t = re.sub(r'\b9-?1-?1\b', 'nine one one', t); t = re.sub(r'\b988\b', 'nine eight eight', t)
    t = re.sub(r'\b(\d{3})-(\d{3})-(\d{4})\b', lambda m: ', '.join(' '.join(DIG[int(d)] for d in g) for g in m.groups()), t)
    t = re.sub(r'(?<=\d)x\b(?=\s*(?:[-+−=<>)²³^/]|and y|is|$))', ' x', t) if re.search(r'[=<>]|equation|slope|solve|[Pp]olynomial|factor', t) else re.sub(r'(?<=\d)x\b', ' times', t)
    t = re.sub(r'(?<=[\d%)]) x (?=[\d$(])', ' times ', t); t = re.sub(r'(?<=[\d)]) ?/ (?=[\d$(])|(?<=\))/(?=\d)', ' divided by ', t)
    t = re.sub(r'\b([a-z]{3,})/([aeiouy])\b(?=:|,|\.|\s|$)', r'\1 \2', t); t = re.sub(r' / ', ', or ', t)
    t = re.sub(r'(?<![\d-])(\d{1,4})-(\d{1,4})(?![\d-])', lambda m: f'{m[1]} to {m[2]}' if int(m[1]) < int(m[2]) <= max(30, 6 * int(m[1])) and not (len(m[1]) == 3 and len(m[2]) == 4) and not re.search(r'[A-Za-z]$', m.string[:m.start()]) else m[0], t)
    t = re.sub(r'\$\s?([\d,.]*\d)\s?(million|billion|trillion|K|M)\b', lambda m: f"{m[1]} {dict(K='thousand', M='million').get(m[2], m[2])} dollars", t)
    t = re.sub(r'\$([\d,]*\d(?:\.\d\d)?)(?:/| per )(\w+)', lambda m: f"${m[1]} per {dict(hr='hour', mo='month', yr='year', wk='week').get(m[2], m[2])}", t)
    t = re.sub(r'(\$?\d[\d,.]*%?)\s?[–-]\s?(\$?\d[\d,.]*\d|\d)(?![\d-])', lambda m: m[0] if '-' in m[0] and re.search(r'\d-\d+-', m.string[m.start():m.end() + 2]) else f'{m[1]} to {m[2]}' if '–' in m[0] else m[0], t)
    t = re.sub(r'(?<![\d/$])(\d{1,3})/(\d{1,3})(?![\d/])', frac, t)
    t = re.sub(r'(?<=\d)\s?(' + '|'.join(UNITS) + r')\b(?!\.\w)', lambda m: ' ' + UNITS[m[1]], t)
    t = re.sub(r'\bBTU/h\b', 'B T U per hour', t); t = re.sub(r'\bkm/h\b', 'kilometers per hour', t); t = re.sub(r'\bm/s\b', 'meters per second', t)
    t = re.sub(r'(?<=[\d)a-zA-Z%²³])− ?|(?<=\s)− ', ' minus ', t).replace('−', ' negative ')
    t = re.sub(r'(?<=[\d)]) - (?=[\d($])', ' minus ', t); t = re.sub(r'(?<![\w)])-(?=\d)', 'negative ', t)
    t = re.sub(r'\+(?!\w*@)', ' plus ', t); t = re.sub(r'(?<=\d) \* (?=\d)', ' times ', t); t = re.sub(r'#(?=\d)', 'number ', t)
    t = re.sub(r'(?<=[\d\w)]) > (?=[\d$\w(])', ' is greater than ', t); t = re.sub(r'(?<=[\d\w)]) < (?=[\d$\w(])', ' is less than ', t); t = re.sub(r'<(/?)(\w+)>', lambda m: (' closing ' if m[1] else ' ') + m[2] + ' tag ', t)
    for k, v in MARK.items(): t = t.replace(k, v)
    t = re.sub(r'\b[Ee]\.g\.,?', 'for example,', t); t = re.sub(r'\b[Ii]ncl\.', 'including', t); t = re.sub(r'\b[Aa]pprox\.', 'about', t); t = re.sub(r'\b[Ii]\.e\.,?', 'that is,', t); t = re.sub(r'\bvs\.?(?=\s)', 'versus', t); t = re.sub(r'\betc\.', 'et cetera.', t)
    t = re.sub(r'\bw/(?=\s)', 'with', t); t = re.sub(r'(?<=[A-Za-z])/(?=[A-Za-z])', ' or ', t).replace('/', ' ')
    t = re.sub(r'\b([Mm])c[Ll]earn\b', 'McLearn', t)
    t = re.sub(r'[\[\]{}<>*_#^`"]', ' ', t).replace('—', ', ').replace('–', ' to ')
    t = re.sub(r'\s+([,.;:!?])', r'\1', t); t = re.sub(r'([,:;?!])[,:;.]+', r'\1', t)
    t = re.sub(r"\b(?!QZ\d|QZA\b)([A-Z][A-Z0-9]+)('?s)?\b", word, t)
    t = re.sub(r'\bid\b', spell('ID'), t); t = re.sub(r'\bQZA\b', '[A](/ˈA/)', t); t = re.sub(r'QZ(\d+)QZ', lambda m: keep[int(m[1])], t)
    return re.sub(r'\s+', ' ', t).strip()

def clip_id(t, voice='af_heart'):
    """Changes only when the spoken words change, so an unchanged sentence is never recorded twice."""
    return hashlib.sha1((voice + ' 0.95 32 v1 ' + say(t)).encode()).hexdigest()[:5]
def lesson_id(L, voice='af_heart'): return hashlib.sha1(json.dumps([[k, clip_id(t, voice)] for k, t in L.items()]).encode()).hexdigest()[:10]

if __name__ == '__main__':
    import sys
    for l in sys.stdin: print(say(l.rstrip('\n')))
