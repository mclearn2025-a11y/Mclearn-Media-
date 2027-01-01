"""McLearn front page (learn/welcome.html): the branded page that first-time visitors see.

buildpage.py runs this after every build, so every number on the page (courses, lessons, practice questions,
explained answers, courses per school) is counted from learn/courses/*.json and never typed by hand.
School names and blurbs come from SCHOOLS in campus.js; the price label and typical prep prices come from
prices.js (MCLEARN_PRICE, PREP_PRICES, PRICES_AS_OF), so changing a price there changes it here too.

What to edit here (plain text, then rebuild):
  HEADLINE, SUBHEAD ......... the big words at the top
  FEATURED .................. the six course cards (course ids)
  SAMPLE_FROM ............... courses the "Try a real question" card takes its questions from
  MADE_BY_MCLEARN ........... McLearn's own songs, books and apps (name, line, link)
Rules: no reviews, testimonials, ratings or outcome numbers unless they are real and documented; never say
accredited or "University"; exam prep is independent and not affiliated with the test makers.

First-time visitors are sent here by the first-paint script in shell.html when the device has no saved
McLearn data and the address has no #page. Every button here goes into the app with a #page, so nobody loops.

Run by hand: python3 -I welcome.py ../../../learn/welcome.html
"""
import glob, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LEARN = os.path.join(HERE, '..', '..', '..', 'learn')

HEADLINE = 'Learn something. Build something. Move forward.'
LEAD = 'Ten schools and {total} courses, plus music, books and games. From McLearn Media in Brandon, Mississippi.'
DOORS = [('Pass a big test', 'Praxis, ACT, SAT, GED, WorkKeys', './#enroll'), ('Learn a trade or a new career', 'Electrical, plumbing, healthcare, tech', './#careers'),
         ('Teach or homeschool my child', 'Real school days, kindergarten to grade 12', './#schools/family'), ('Start a business or fix my money', 'Plans, budgets, credit and taxes', './#schools/business'),
         ('Take care of my mind, or help someone', 'Mental health, recovery and autism', './#schools/wellness'), ('Make a song, a film or a book', 'From the first idea to a finished piece', './#schools/arts')]
CLIPS = [('These Regrets', 'Southern soul', 'these-regrets.mp3'), ('Who Got Your Back', 'Soul and rap', 'who-got-your-back.mp3'), ('Thank You (Remix)', 'Trap-soul duet', 'thank-you-remix.mp3')]
COVERS = [('mclearn-media', 'McLearn Media'), ('the-accidental-executive', 'The Accidental Executive'), ('the-highway-80-ledger', 'The Highway 80 Ledger'), ('the-masters-hand', "The Master's Hand"), ('before-i-knew-your-name', 'Before I Knew Your Name'), ('the-silent-tithe', 'The Silent Tithe')]
SUBHEAD = ('Prepare for your teacher exam. Build ACT readiness. Start the business. Finish the album. '
           'McLearn Media brings together {full} extended courses, {primers} introductory classes, {lessons} lessons and {questions} practice questions '
           'in one place, on any phone, tablet, Chromebook or computer.')
FEATURED = ['praxis5001', 'act', 'sat', 'financial_literacy', 'music', 'black_history']
SAMPLE_FROM = ['praxis5205', 'act', 'financial_literacy', 'sat', 'workkeys', 'entrepreneurship', 'black_history', 'praxis_plt']
MADE_BY_MCLEARN = [
    ('Music by MP', 'Songs by MP and Michael McLaurin: southern soul, gospel blues and trap-soul out of Brandon, Mississippi.', 'https://mclearn-songs.mclearn2025.workers.dev/', 'music'),
    ('Books by Michael Shun McLaurin', 'Novels and books from McLearn Media Publishing, the same books our Writing and Publishing course uses as examples.', 'https://mclearn-songs.mclearn2025.workers.dev/books/', 'book'),
    ('Communara', "McLearn's AAC board: tap words and pictures and it speaks your message aloud.", 'https://communara.mclearn2025.workers.dev/', 'talk'),
    ('Faith, Your Way', 'Faith-based meditation from McLearn Media.', 'https://faith-your-way.netlify.app/', 'heart'),
    ('Business Formation Portal', 'Starting a Mississippi LLC? Plain-language questions, and McLearn prepares your LLC and EIN worksheets. Not legal or tax advice.', 'https://mclearn-formation-portal.mclearn2025.workers.dev/', 'build'),
    ('Grant Portal', "McLearn Media's own grant tracker, with a proposal draft builder and a get-ready checklist.", 'https://mclearn-grants.mclearn2025.workers.dev/', 'spark'),
]
CYCLE = [('Discover', 'Find your school and goal.'), ('Choose', 'Pick a course or an exam.'), ('Learn', 'Guided lessons with available study aids.'),
         ('Practice', 'Questions that explain every choice.'), ('Apply', 'Real tasks, projects and timed exams.'),
         ('Track', 'See your strong and weak areas.'), ('Continue', 'Your next step is always waiting.')]
INSIDE = [
    ('Lessons you can see and hear', 'Every lesson has a key-ideas map and a "Watch this lesson" narrated video with captions.', 'eye'),
    ('Practice that teaches', 'Every question says why the right answer is right and why each wrong one is wrong.', 'check'),
    ('Real exam conditions', 'Timed practice exams in the official format, with a review screen and Mark for review.', 'clock'),
    ('Help on every screen', 'Ask the Professor, Tutor, Counselor or Advisor. During practice it gives hints, not answers.', 'chat'),
    ('Your plan, your pace', 'A study roadmap shows your weakest areas and what to do this week.', 'map'),
    ('Study together', 'Study groups share notes, decks and question sets, with challenges and team goals.', 'group'),
    ('For teachers and families', 'Classes, printable class kits and a full homeschool planner with records and transcripts.', 'school'),
    ('Works your way', 'Light or dark, larger text, read-aloud, English or Spanish screens, and it keeps working offline.', 'device'),
]

ICONS = {
    'academic': '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
    'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
    'finance': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    'original': '<path d="M12 3l2.6 5.6L20 9.3l-4 4 1 5.7-5-2.8-5 2.8 1-5.7-4-4 5.4-.7z"/>',
    'book': '<path d="M4 5c3-1.5 6-1.5 8 .5 2-2 5-2 8-.5v14c-3-1.5-6-1.5-8 .5-2-2-5-2-8-.5z"/><path d="M12 5.5v14"/>',
    'trades': '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
    'wellness': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    'health': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/><path d="M12 9v5M9.5 11.5h5"/>',
    'family': '<circle cx="8" cy="7" r="3"/><circle cx="17" cy="9" r="2.4"/><path d="M2.5 20c.5-4 3-6 5.5-6s5 2 5.5 6M13.5 20c.4-3 1.8-4.6 3.5-4.6s3.1 1.6 3.5 4.6"/>',
    'music': '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
    'talk': '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8"/>',
    'heart': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    'build': '<path d="M3 21h18M5 21V8l7-4 7 4v13"/><path d="M9 21v-6h6v6"/>',
    'spark': '<path d="M12 2v5M12 17v5M2 12h5M17 12h5M5 5l3 3M16 16l3 3M19 5l-3 3M8 16l-3 3"/>',
    'eye': '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    'check': '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16.5 9"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'chat': '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12.5h5"/>',
    'map': '<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z"/><path d="M9 4v14M15 6v14"/>',
    'group': '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c.6-4 3.2-6 6-6s5.4 2 6 6M15 14.5c2.6 0 4.6 1.8 5.2 5.5"/>',
    'school': '<path d="M3 21h18M5 21V10l7-5 7 5v11"/><path d="M9 21v-5h6v5"/>',
    'device': '<rect x="3" y="4" width="14" height="10" rx="1.5"/><path d="M7 18h6"/><rect x="17" y="9" width="4.5" height="10" rx="1"/>',
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
}
TINT = {'education': ('#a4471f', '#f6e4d8'), 'prep': ('#3d5f8a', '#e1e8f1'), 'business': ('#1f6a6a', '#dcefed'),
        'arts': ('#8a3e66', '#f3e1ea'), 'humanities': ('#3f6b4f', '#e5eee6'), 'family': ('#8a6110', '#f6ead2'), 'trades': ('#6a5a1f', '#f1ecd6'), 'health': ('#9b2f45', '#f6e3e7'), 'wellness': ('#2b6b74', '#e0eff0')}


ICONS['tools'] = '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>'

def ico(name, size=24):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICONS[name]}</svg>'


def e(s):
    return html.escape(str(s), quote=True)


def num(n):
    return f'{n:,}'


def full_rationale(q):
    wn = q.get('whyNot') or []
    wrong = [c for k, c in enumerate(q.get('choices', [])) if k != q.get('answer')]
    covered = {c for c, why in wn if str(why).strip()}
    return bool(wrong) and all(c in covered for c in wrong)


def load_courses():
    out = {}
    for f in sorted(glob.glob(os.path.join(LEARN, 'courses', '*.json'))):
        if f.endswith('.es.json'):
            continue
        d = json.load(open(f, encoding='utf-8'))
        if not isinstance(d.get('questions'), list):
            continue
        d['_lessons'] = [l for u in d.get('units', []) for l in u.get('lessons', [])]
        out[d['id']] = d
    return out


def js_str(s):
    return s.replace("\\'", "'")


def load_schools():
    src = open(os.path.join(HERE, 'campus.js'), encoding='utf-8').read()
    block = src[src.index('const SCHOOLS = ['):src.index('const SCH_DEFAULT')]
    defaults = dict(re.findall(r"(\w+):'(\w+)'", re.search(r'const SCH_DEFAULT = \{([^}]*)\}', src).group(1)))
    schools = []
    for m in re.finditer(r"\{id:'(\w+)', icon:'(\w+)'.*?name:\['((?:[^'\\]|\\.)*)'.*?blurb:\['((?:[^'\\]|\\.)*)'.*?ids:\[([^\]]*)\](?:, picks:\[([^\]]*)\])?", block, re.S):
        sid, icon, name, blurb, ids, picks = m.groups()
        schools.append({'id': sid, 'icon': icon, 'name': js_str(name), 'blurb': js_str(blurb),
                        'ids': re.findall(r"'(\w+)'", ids), 'picks': re.findall(r"'(\w+)'", picks or '')})
    return schools, defaults


def load_prices():
    src = open(os.path.join(HERE, 'prices.js'), encoding='utf-8').read()
    label = re.search(r"MCLEARN_PRICE\s*=\s*\{\s*default:\s*'([^']*)'", src).group(1)
    asof = re.search(r"PRICES_AS_OF\s*=\s*'([^']*)'", src).group(1)
    prep = dict(re.findall(r"^\s*(\w+):\s*'([^']*)'", src[src.index('const PREP_PRICES'):src.index('function priceLine')], re.M))
    return label, asof, prep


def pick_samples(courses):
    out = []
    for cid in SAMPLE_FROM:
        c = courses.get(cid)
        if not c:
            continue
        for q in c['questions']:
            ch = q.get('choices') or []
            if (q.get('p') or q.get('pn') or q.get('audio') or q.get('img') or q.get('type') or len(ch) not in (4, 5)
                    or not isinstance(q.get('answer'), int) or len(q.get('q', '')) > 190 or len(q.get('q', '')) < 40
                    or max(len(x) for x in ch) > 95 or not q.get('explanation') or not full_rationale(q) or '\n' in q['q']):
                continue
            why = dict((a, b) for a, b in q.get('whyNot') or [])
            out.append({'course': c['title'].split(':')[0], 'slug': cid.replace('_', '-'), 'q': q['q'], 'choices': ch,
                        'answer': q['answer'], 'explain': q['explanation'], 'why': [why.get(x, '') for x in ch]})
            break
    return out


CSS = r"""
@font-face{font-family:Fraunces;src:url(fonts/fraunces-latin-wght-normal.woff2) format('woff2');font-weight:300 900;font-display:swap}
@font-face{font-family:Inter;src:url(fonts/inter-latin-wght-normal.woff2) format('woff2');font-weight:300 900;font-display:swap}
:root{--ink:#172b38;--muted:#4b5c66;--paper:#fff;--bg:#f4f6f7;--line:#d6dfe3;--brand:#1d655f;--brand2:#327d72;--gold:#f0cc97;
--night:#102b3d;--night2:#244c51;--nink:#f4f9fa;--nmuted:#c4d5da;--r:22px;--serif:Fraunces,Georgia,serif;--sans:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;--w:1240px}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 var(--sans);-webkit-font-smoothing:antialiased}
a{color:inherit}img,svg{display:block}.wrap{max-width:var(--w);margin:0 auto;padding:0 32px}
.skip{position:absolute;left:-999px;top:8px;background:#fff;color:#000;padding:10px 14px;border-radius:8px;z-index:99}.skip:focus{left:12px}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:6px}
h1,h2,h3{font-family:var(--sans);font-weight:600;letter-spacing:-.015em;line-height:1.08;margin:0}
.eyebrow{font:700 12.5px/1 var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--brand)}
.btn{display:inline-flex;align-items:center;gap:10px;padding:16px 26px;border-radius:999px;font:650 16.5px/1 var(--sans);text-decoration:none;border:0;cursor:pointer;transition:transform .2s,box-shadow .2s,background .2s}
.btn svg{width:19px;height:19px}.btn.primary{background:linear-gradient(135deg,#26796e,#1d655f);color:#fff;box-shadow:0 12px 30px -8px rgba(194,96,58,.55)}
.btn.primary:hover{transform:translateY(-2px);background:linear-gradient(135deg,#2f8277,#1d655f);box-shadow:0 18px 40px -10px rgba(194,96,58,.6)}
.hero .cta .btn{padding:20px 32px;font-size:18.5px}.hero .cta .btn svg{width:21px;height:21px}
.btn.ghost{background:rgba(255,255,255,.08);color:var(--nink);border:1.5px solid rgba(255,255,255,.28)}.btn.ghost:hover{background:rgba(255,255,255,.16)}
.btn.dark{background:var(--brand);color:#fff}.btn.dark:hover{background:#164b48;transform:translateY(-2px)}
/* top bar */
.bar{position:sticky;top:0;z-index:20;background:rgba(16,43,61,.94);backdrop-filter:saturate(1.4) blur(14px);-webkit-backdrop-filter:saturate(1.4) blur(14px);border-bottom:1px solid rgba(255,255,255,.08);color:var(--nink)}
.bar .wrap{display:flex;align-items:center;gap:28px;height:74px}.logo{display:flex;align-items:center;gap:12px;text-decoration:none}
.logo svg{width:42px;height:42px}.logo b{font:600 21px/1 var(--serif);display:block}.logo small{font:500 11.5px/1.3 var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--nmuted)}
.bar nav{display:flex;gap:4px;margin-left:auto}.bar nav a{padding:10px 14px;border-radius:999px;text-decoration:none;font-weight:550;font-size:15px;color:var(--nmuted)}.bar nav a:hover{color:#fff;background:rgba(255,255,255,.08)}
.bar .act{display:flex;gap:10px;align-items:center}.bar .btn{padding:12px 20px;font-size:15px}
.signin{color:var(--nink);text-decoration:none;font-weight:600;font-size:15px;padding:10px 12px}.signin:hover{text-decoration:underline}
/* hero */
.hero{position:relative;overflow:hidden;background:var(--night);color:var(--nink);isolation:isolate}
.hero:before{content:"";position:absolute;inset:-20% -10% auto -10%;height:140%;z-index:-1;background:
 radial-gradient(46% 50% at 10% 18%,rgba(194,96,58,.50),transparent 70%),radial-gradient(34% 40% at 92% 8%,rgba(233,180,143,.20),transparent 70%),
 radial-gradient(40% 50% at 72% 96%,rgba(122,48,21,.45),transparent 70%)}
.hero:after{content:"";position:absolute;inset:0;z-index:-1;opacity:.5;background-image:linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px);background-size:56px 56px;mask-image:radial-gradient(70% 70% at 50% 40%,#000,transparent)}
.hero .wrap{display:grid;grid-template-columns:1.15fr .85fr;gap:56px;align-items:center;padding-top:72px;padding-bottom:88px}
.hero .eyebrow{color:var(--gold)}.hero h1{font-size:clamp(40px,5vw,74px);margin:20px 0 24px;font-weight:600;line-height:1.02}.hero h1 span{display:block;white-space:nowrap}
.hero h1 em{font-style:italic;font-weight:500;background:linear-gradient(90deg,#f5deb6,#dcb477);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p.lead{font-size:20px;line-height:1.55;color:var(--nmuted);max-width:640px;margin:0 0 34px}
.cta{display:flex;flex-wrap:wrap;gap:14px;align-items:center}.pricechip{margin-top:22px;font-size:14.5px;color:var(--nmuted)}.pricechip b{color:var(--gold)}
.back{display:none;margin-top:18px;font-size:15px}.back a{color:var(--gold);font-weight:600}
/* try card */
.pick{background:linear-gradient(160deg,rgba(255,255,255,.12),rgba(255,255,255,.04));border:1px solid rgba(255,255,255,.16);border-radius:28px;padding:28px;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);box-shadow:0 40px 80px rgba(0,0,0,.35)}
.pick .eyebrow{margin:0 0 16px}
.pickgrid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.pk{display:flex;flex-direction:column;gap:4px;padding:16px;border-radius:18px;background:rgba(0,0,0,.2);border:1.5px solid rgba(255,255,255,.16);color:var(--nink);text-decoration:none;transition:background .15s,border-color .15s,transform .15s}
.pk:hover{background:rgba(255,255,255,.1);border-color:rgba(255,255,255,.42);transform:translateY(-2px)}
.pk .ic{width:46px;height:46px;border-radius:14px;display:grid;place-items:center;background:var(--c);color:#fff;margin-bottom:8px}
.pk b{font:600 16px/1.25 var(--sans)}.pk small{color:var(--nmuted);font-size:13px}
.pickall{display:inline-flex;align-items:center;gap:8px;margin-top:16px;color:var(--gold);font-weight:600;text-decoration:none}.pickall:hover{text-decoration:underline}.pickall svg{width:18px;height:18px}
.tryit{background:var(--night);color:var(--nink)}.tryit .head p{color:var(--nmuted)}.tryit .head p.eyebrow{color:var(--gold)}.tryit h2{color:var(--nink)}.tryit .try{max-width:760px;margin:0 auto}
.try{background:linear-gradient(160deg,rgba(255,255,255,.12),rgba(255,255,255,.04));border:1px solid rgba(255,255,255,.16);border-radius:28px;padding:30px;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);box-shadow:0 40px 80px rgba(0,0,0,.35);position:relative}
.try .tag{display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:13px;color:var(--nmuted)}.try .tag b{color:var(--gold);letter-spacing:.14em;text-transform:uppercase;font-size:12px}
.try h2{font-size:23px;line-height:1.32;margin:16px 0 18px;font-weight:550}
.try ol{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.try button.ch{width:100%;text-align:left;display:flex;gap:12px;align-items:flex-start;padding:13px 15px;border-radius:14px;border:1.5px solid rgba(255,255,255,.18);background:rgba(0,0,0,.18);color:var(--nink);font:500 15.5px/1.4 var(--sans);cursor:pointer;transition:background .15s,border-color .15s}
.try button.ch:hover:not([disabled]){background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.4)}
.try button.ch .l{flex:none;width:26px;height:26px;border-radius:50%;display:grid;place-items:center;background:rgba(255,255,255,.12);font-weight:700;font-size:13px}
.try button.ch.ok{border-color:#6fd3a0;background:rgba(31,107,74,.38)}.try button.ch.ok .l{background:#6fd3a0;color:#08301d}
.try button.ch.no{border-color:#f39a8a;background:rgba(155,44,30,.34)}.try button.ch.no .l{background:#f39a8a;color:#3a0c05}
.try button.ch[disabled]{cursor:default}.try .fb{margin-top:16px;font-size:15px;line-height:1.5;color:var(--nink)}.try .fb p{margin:0 0 8px}
.try .row{display:flex;gap:16px;align-items:center;justify-content:space-between;margin-top:14px;flex-wrap:wrap}
.try .row a{color:var(--gold);font-weight:600;font-size:15px}.try .next{background:none;border:0;color:var(--nink);font:600 15px var(--sans);cursor:pointer;text-decoration:underline;padding:4px}
/* ribbon */
.ribbon{background:var(--night2);color:var(--nmuted);border-top:1px solid rgba(255,255,255,.06);overflow:hidden;white-space:nowrap;padding:16px 0;font:500 15px var(--serif)}
.ribbon .track{display:inline-flex;gap:44px;animation:slide 90s linear infinite;padding-left:44px}.ribbon span:before{content:"✦";color:var(--gold);margin-right:14px;font-size:12px}
.ribbon:hover .track{animation-play-state:paused}@keyframes slide{to{transform:translateX(-50%)}}
/* stats */
.stats{background:var(--paper);border-bottom:1px solid var(--line)}.stats .wrap{display:grid;grid-template-columns:repeat(5,1fr);gap:0}
.stat{padding:38px 26px;border-left:1px solid var(--line)}.stat:first-child{border-left:0}.stat b{display:block;font:600 clamp(36px,3.8vw,52px)/1 var(--serif);color:var(--brand);letter-spacing:-.02em}
.stat span{display:block;margin-top:10px;font-size:15px;color:var(--muted);line-height:1.4}
/* sections */
section.s{padding:110px 0}.head{display:grid;grid-template-columns:1.35fr 1fr;gap:48px;align-items:end;margin-bottom:52px}
.head h2{font-size:clamp(36px,4.2vw,58px);margin-top:16px}.head p{margin:0;color:var(--muted);font-size:18.5px}.head p.eyebrow{color:var(--brand);font-size:12.5px}.value .head p.eyebrow{color:var(--gold)}
.schools{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.school{--c:#8a3a1a;--t:#f6e3d6;position:relative;display:flex;flex-direction:column;background:var(--paper);border:1px solid var(--line);border-radius:var(--r);padding:30px;text-decoration:none;overflow:hidden;transition:transform .25s,box-shadow .25s,border-color .25s;min-height:330px}
.school:before{content:"";position:absolute;right:-60px;top:-60px;width:200px;height:200px;border-radius:50%;background:var(--t);transition:transform .4s}
.school:hover{transform:translateY(-5px);box-shadow:0 28px 60px rgba(60,30,10,.13);border-color:var(--c)}.school:hover:before{transform:scale(1.25)}
.school .ic{position:relative;width:54px;height:54px;border-radius:16px;display:grid;place-items:center;background:var(--c);color:#fff}
.school h3{position:relative;font-size:26px;margin:24px 0 10px}.school p{position:relative;margin:0 0 18px;color:var(--muted);font-size:16px}
.school ul{position:relative;list-style:none;margin:0 0 22px;padding:0;font-size:14.5px;display:grid;gap:6px}.school li{display:flex;gap:8px}.school li:before{content:"";flex:none;width:6px;height:6px;border-radius:50%;background:var(--c);margin-top:9px}
.school .go{position:relative;margin-top:auto;display:flex;align-items:center;justify-content:space-between;font-weight:650;color:var(--c);font-size:15.5px}.school .go svg{width:20px;height:20px;transition:transform .2s}.school:hover .go svg{transform:translateX(4px)}
/* featured */
.feat{background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.card{display:flex;flex-direction:column;border-radius:var(--r);overflow:hidden;background:#fff;border:1px solid var(--line);text-decoration:none;transition:transform .25s,box-shadow .25s}
.card:hover{transform:translateY(-4px);box-shadow:0 26px 54px rgba(60,30,10,.12)}
.card .cov{--c:#8a3a1a;height:150px;position:relative;background:var(--c);overflow:hidden;color:#fff;padding:22px;display:flex;flex-direction:column;justify-content:flex-end}
.card .cov:before{content:"";position:absolute;inset:0;background:radial-gradient(60% 90% at 90% 0%,rgba(255,255,255,.28),transparent 60%),radial-gradient(50% 80% at 0% 100%,rgba(0,0,0,.32),transparent 70%)}
.card .cov svg{position:absolute;right:20px;top:20px;width:64px;height:64px;opacity:.5}.card .cov small{position:relative;font:700 11.5px/1 var(--sans);letter-spacing:.14em;text-transform:uppercase;opacity:.92}
.card .body{padding:24px;display:flex;flex-direction:column;flex:1}.card h3{font-size:21px;line-height:1.2}.card p{color:var(--muted);font-size:15.5px;margin:10px 0 18px}
.card .meta{margin-top:auto;display:flex;gap:18px;font-size:14px;color:var(--muted)}.card .meta b{color:var(--ink)}
.allc{margin-top:34px;display:flex;justify-content:center}
/* cycle */
.cycle{display:grid;grid-template-columns:repeat(7,1fr);gap:0;counter-reset:c;position:relative}
.cycle:before{content:"";position:absolute;left:4%;right:4%;top:27px;height:2px;background:linear-gradient(90deg,var(--brand),var(--brand2),var(--gold))}
.step{position:relative;padding:0 10px;text-align:center}.step i{display:grid;place-items:center;margin:0 auto 18px;width:56px;height:56px;border-radius:50%;background:var(--paper);border:2px solid var(--brand);font:600 20px var(--serif);font-style:normal;color:var(--brand);position:relative}
.step b{display:block;font:600 19px var(--serif)}.step span{display:block;font-size:14.5px;color:var(--muted);margin-top:6px;line-height:1.45}
/* inside */
.inside{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.in{background:var(--paper);border:1px solid var(--line);border-radius:18px;padding:24px}.in .ic{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;background:#f6e3d6;color:var(--brand);margin-bottom:16px}
.in b{display:block;font:600 18px/1.25 var(--serif);margin-bottom:8px}.in span{font-size:15px;color:var(--muted);line-height:1.5}
/* value band */
.value{background:var(--night);color:var(--nink);position:relative;overflow:hidden;isolation:isolate}
.value:before{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(40% 60% at 85% 20%,rgba(245,196,81,.22),transparent 70%),radial-gradient(40% 60% at 10% 90%,rgba(196,93,52,.35),transparent 70%)}
.value .head p{color:var(--nmuted)}.value .eyebrow{color:var(--gold)}
.compare{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.cmp{border:1px solid rgba(255,255,255,.14);border-radius:var(--r);padding:28px;background:rgba(255,255,255,.04)}
.cmp small{font:700 12px var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--nmuted)}.cmp h3{font-size:24px;margin:10px 0 18px}
.cmp dl{margin:0;display:grid;gap:14px}.cmp dt{font-size:13.5px;color:var(--nmuted)}.cmp dd{margin:2px 0 0;font-size:16px}.cmp dd.us{font:600 28px var(--serif);color:var(--gold)}
.fine{margin-top:22px;font-size:13.5px;color:var(--nmuted)}
/* made by */
.made{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.mk{display:flex;gap:18px;align-items:flex-start;padding:24px;border-radius:var(--r);background:var(--paper);border:1px solid var(--line);text-decoration:none;transition:transform .2s,box-shadow .2s}
.mk:hover{transform:translateY(-3px);box-shadow:0 20px 44px rgba(60,30,10,.11)}.mk .ic{flex:none;width:52px;height:52px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#a84a20,#6a2a10);color:#fff8ee}
.mk b{display:block;font:600 19px/1.25 var(--serif)}.mk span{display:block;font-size:15px;color:var(--muted);margin-top:6px;line-height:1.5}.mk em{display:block;margin-top:10px;font-style:normal;font-size:14px;font-weight:650;color:var(--brand)}
/* who */
.who{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}.wh{border-radius:var(--r);padding:30px;color:#fff;position:relative;overflow:hidden;min-height:250px;display:flex;flex-direction:column}
.wh h3{font-size:26px;margin-bottom:12px}.wh p{margin:0 0 20px;opacity:.9;font-size:16px}.wh a{margin-top:auto;color:#fff;font-weight:650}
.wh.a{background:linear-gradient(150deg,#a4471f,#4d1d0b)}.wh.b{background:linear-gradient(150deg,#3d5f8a,#18202b)}.wh.c{background:linear-gradient(150deg,#1f6a6a,#10282a)}
/* final */
.final{text-align:center;padding:120px 0;background:linear-gradient(180deg,var(--bg),#f3e4d3)}.final h2{font-size:clamp(36px,4.6vw,64px);max-width:900px;margin:18px auto 22px}.final h2 span{display:inline;white-space:nowrap}
.final p{color:var(--muted);font-size:19px;max-width:640px;margin:0 auto 34px}.final .cta{justify-content:center}
.final .btn.quiet{background:transparent;border:1.5px solid var(--brand);color:var(--brand)}
footer{background:var(--night);color:var(--nmuted);font-size:14.5px;padding:56px 0 40px}footer .wrap{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:40px}
footer b{color:var(--nink);font-family:var(--serif);font-size:18px}footer a{color:var(--nink)}footer ul{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:8px}
footer .legal{grid-column:1/-1;border-top:1px solid rgba(255,255,255,.1);padding-top:24px;font-size:13px;line-height:1.6}
/* responsive */
@media (max-width:1100px){.hero .wrap{grid-template-columns:1fr}.schools,.cards,.made,.who,.compare{grid-template-columns:1fr 1fr}.inside{grid-template-columns:1fr 1fr}.stats .wrap{grid-template-columns:repeat(3,1fr)}.stat:nth-child(4){border-left:0}
 .cycle{grid-template-columns:repeat(4,1fr);row-gap:34px}.cycle:before{display:none}.head{grid-template-columns:1fr}.bar nav{display:none}}
@media (max-width:680px){.wrap{padding:0 20px}.schools,.cards,.made,.who,.compare,.inside{grid-template-columns:1fr}.stats .wrap{grid-template-columns:1fr 1fr}.stat{border-left:0;border-top:1px solid var(--line);padding:24px 8px}
 .cycle{grid-template-columns:1fr 1fr}section.s{padding:72px 0}.hero .wrap{padding-top:48px;padding-bottom:60px}.bar .btn{display:none}.logo small{display:none}footer .wrap{grid-template-columns:1fr}.try{padding:22px}.school{min-height:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}.ribbon .track{flex-wrap:wrap;white-space:normal;padding:0 20px}}
@media (prefers-reduced-transparency:reduce){.bar,.try{backdrop-filter:none;-webkit-backdrop-filter:none;background:var(--night2)}}
@media (forced-colors:active){.btn,.school,.card,.mk,.try,.in{border:1px solid CanvasText}.hero h1 em{color:CanvasText;background:none}}
@media (prefers-color-scheme:dark){:root{--ink:#f4ebe0;--muted:#c8b8a6;--paper:#211a15;--bg:#17120e;--line:#3a332d;--brand:#e38b62}
 .card{background:#1c1612}.in .ic{background:#3a2419;color:#f0a77f}.school:before{opacity:.12}.final{background:linear-gradient(180deg,var(--bg),#221812)}.btn.dark{background:#a4471f}}
"""

JS = r"""
(function(){
  var KEY='mclearn_learning_headquarters_v1';
  /* Once a visitor steps into the app from here, the app address opens the app itself next time. */
  document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[href^="./#"]');if(a){try{localStorage.setItem('mclearn_welcomed','1')}catch(e){}}});
  try{ if(localStorage.getItem(KEY)) document.querySelectorAll('.back').forEach(function(b){b.style.display='block'}); }catch(e){}
  var Q=JSON.parse(document.getElementById('samples').textContent), i=Math.floor(Math.random()*Q.length);
  var box=document.getElementById('tryq'); if(!box||!Q.length) return;
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function show(){
    var q=Q[i%Q.length], L='ABCDE';
    box.innerHTML='<div class="tag"><b>Try a real question</b><span>'+esc(q.course)+'</span></div><h2 id="tq">'+esc(q.q)+'</h2><ol aria-labelledby="tq">'+
      q.choices.map(function(c,k){return '<li><button class="ch" type="button" data-k="'+k+'"><span class="l" aria-hidden="true">'+L[k]+'</span><span>'+esc(c)+'</span></button></li>'}).join('')+
      '</ol><div class="fb" role="status" aria-live="polite"></div>';
    box.querySelectorAll('button.ch').forEach(function(b){b.addEventListener('click',function(){pick(+b.dataset.k)})});
  }
  function pick(k){
    var q=Q[i%Q.length], ok=k===q.answer, bs=box.querySelectorAll('button.ch');
    bs.forEach(function(b,j){b.disabled=true; if(j===q.answer)b.classList.add('ok'); else if(j===k)b.classList.add('no');});
    box.querySelector('.fb').innerHTML='<p><b>'+(ok?'Correct.':'Not quite. The answer is '+'ABCDE'[q.answer]+'.')+'</b> '+esc(q.explain)+'</p>'+
      (!ok&&q.why[k]?'<p>Why not '+'ABCDE'[k]+': '+esc(q.why[k])+'</p>':'')+
      '<div class="row"><a href="./#course-'+q.slug+'">Study this course</a><button class="next" type="button">Try another question</button></div>';
    box.querySelector('.next').addEventListener('click',function(){i++;show();box.querySelector('button.ch').focus()});
  }
  show();
})();
"""


def build(out_path):
    courses = load_courses()
    schools, defaults = load_schools()
    price, asof, prep = load_prices()
    import importlib.util  # the animated tour uses the same courses and schools
    _s = importlib.util.spec_from_file_location('tour_page', os.path.join(HERE, 'tour_page.py')); _t = importlib.util.module_from_spec(_s); sys.path.insert(0, HERE); _s.loader.exec_module(_t)
    _t.build(os.path.dirname(os.path.abspath(out_path)), LEARN, courses, schools, defaults)
    lessons = sum(len(c['_lessons']) for c in courses.values())
    questions = sum(len(c['questions']) for c in courses.values())
    explained = sum(1 for c in courses.values() for q in c['questions'] if full_rationale(q))
    by_id = {s['id']: s for s in schools}

    def school_of(c):
        for s in schools:
            if c['id'] in s['ids']:
                return s
        return by_id.get(defaults.get(c.get('division') or ''), schools[1])
    for s in schools:
        s['courses'] = [courses[i] for i in s['picks'] if i in courses] if s['id'] == 'family' else [c for c in courses.values() if school_of(c) is s]
    free = price.strip().lower() == 'free'
    explained_line = 'Every practice question explains why each wrong answer is wrong.' if explained == questions else f'{num(explained)} practice questions explain why each wrong answer is wrong.'
    primers = sum(c.get('format') == 'career-primer' for c in courses.values())
    sub = SUBHEAD.format(full=len(courses)-primers, primers=primers, lessons=num(lessons), questions=num(questions))
    samples = pick_samples(courses)

    def short(t):
        return re.sub(r'\s*\((5\d{3}|890)[^)]*\)', '', t).split(':')[0] if len(t) > 52 else t

    ribbon = ''.join(f'<span>{e(short(c["title"]))}</span>' for c in courses.values())
    stats = [(len(courses), 'courses & foundations'), (len(schools), 'schools and learning academies'), (num(lessons), 'guided lessons'),
             (num(questions), 'practice questions'), ('100%' if explained == questions else num(explained), 'of practice answers explained choice by choice')]
    stat_html = ''.join(f'<div class="stat"><b>{v}</b><span>{e(t)}</span></div>' for v, t in stats)

    def pick_tile(s):
        c, t = TINT.get(s['id'], ('#8a3a1a', '#f6e3d6'))
        short_names = {'wellness': 'Mental health and recovery', 'education': 'Teacher exams', 'prep': 'ACT, SAT and careers', 'business': 'Business and money', 'arts': 'Film, music and writing', 'humanities': 'History and life', 'family': 'Family and homeschool', 'trades': 'Skilled trades', 'health': 'Healthcare and nursing'}
        return (f'<a class="pk" style="--c:{c}" href="./#schools/{s["id"]}"><span class="ic">{ico(s["icon"], 26)}</span>'
                f'<b>{e(short_names.get(s["id"], s["name"]))}</b><small>{len(s["courses"])} course{"s" if len(s["courses"]) != 1 else ""}</small></a>') if s['id'] != 'family' else (
                f'<a class="pk" style="--c:{c}" href="./#schools/{s["id"]}"><span class="ic">{ico(s["icon"], 26)}</span><b>{e(short_names["family"])}</b><small>Homeschool tools</small></a>')

    def school_card(s):
        c, t = TINT.get(s['id'], ('#8a3a1a', '#f6e3d6'))
        names = [short(x['title']) for x in s['courses']]
        shown = names[:4] + ([f'and {len(names) - 4} more'] if len(names) > 4 else [])
        count = f'{len(s["courses"])} course' + ('s' if len(s['courses']) != 1 else '')
        lbl = 'Family picks and homeschool tools' if s['id'] == 'family' else count
        return (f'<a class="school" style="--c:{c};--t:{t}" href="./#schools/{s["id"]}"><span class="ic">{ico(s["icon"], 26)}</span>'
                f'<h3>{e(s["name"])}</h3><p>{e(s["blurb"])}</p><ul>{"".join(f"<li>{e(n)}</li>" for n in shown)}</ul>'
                f'<span class="go">{e(lbl)}{ico("arrow")}</span></a>')

    def course_card(cid):
        c = courses.get(cid)
        if not c:
            return ''
        s = school_of(c)
        col = TINT.get(s['id'], ('#8a3a1a',))[0]
        return (f'<a class="card" href="./#course-{cid.replace("_", "-")}"><div class="cov" style="--c:{col}">{ico(s["icon"], 64)}<small>{e(s["name"])}</small></div>'
                f'<div class="body"><h3>{e(c["title"])}</h3><p>{e(c.get("tagline", ""))}</p>'
                f'<div class="meta"><span><b>{len(c["_lessons"])}</b> lessons</span><span><b>{num(len(c["questions"]))}</b> questions</span></div></div></a>')

    cmp_rows = [('Praxis teacher exams', prep.get('praxis5358')), ('ACT', prep.get('act')), ('Digital SAT', prep.get('sat'))]
    cmp_html = ''.join(f'<div class="cmp"><small>Exam prep</small><h3>{e(n)}</h3><dl><dt>Typical paid prep</dt><dd>{e(p[0].upper() + p[1:])}</dd>'
                       f'<dt>McLearn</dt><dd class="us">{e(price)}</dd></dl></div>' for n, p in cmp_rows if p)
    made = ''.join(f'<a class="mk" href="{e(u)}" target="_blank" rel="noopener"><span class="ic">{ico(i, 24)}</span><span><b>{e(n)}</b><span>{e(t)}</span>'
                   f'<em>Visit<span class="sr"> {e(n)} (opens in a new tab)</span> &rarr;</em></span></a>' for n, t, u, i in MADE_BY_MCLEARN)
    cyc = ''.join(f'<div class="step"><i>{k + 1}</i><b>{e(a)}</b><span>{e(b)}</span></div>' for k, (a, b) in enumerate(CYCLE))
    ins = ''.join(f'<div class="in"><span class="ic">{ico(i, 22)}</span><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b, i in INSIDE)
    start_lbl = 'Start learning free' if free else 'Start learning'
    price_chip = (f'<p class="pricechip"><b>{e(price)}</b> to start. No credit card. Your progress saves on your device, and a free account can sync it.</p>' if free
                  else f'<p class="pricechip">Plans: <b>{e(price)}</b>. Your progress saves on your device, and an account can sync it.</p>')
    logo = open(os.path.join(LEARN, 'icon.svg'), encoding='utf-8').read().replace('<svg ', '<svg aria-hidden="true" focusable="false" ', 1)
    head_words = HEADLINE.split('. ')
    parts = [w if w.endswith('.') else w + '.' for w in head_words]
    h1 = ''.join(f'<span>{e(w)}</span>' for w in parts[:-1]) + f'<span><em>{e(parts[-1])}</em></span>' if len(parts) > 1 else e(HEADLINE)
    desc = f'McLearn Media: {len(courses)} courses and introductory classes, from Praxis, ACT and SAT prep to business, money, music and film. {num(questions)} practice questions with every answer explained.'

    # The front page scene and sections (front.css, front.js, tour-art.js)
    fcss = open(os.path.join(HERE, 'front.css'), encoding='utf-8').read()
    art = open(os.path.join(HERE, 'tour-art.js'), encoding='utf-8').read()
    art = re.sub(r'^const d3 = .*$', "const d3 = () => '';", art, flags=re.M); art = re.sub(r'^finish:.*$', '', art, flags=re.M); art = re.sub(r'^const HILLS = .*$', '', art, flags=re.M)
    fjs = open(os.path.join(HERE, 'front.js'), encoding='utf-8').read().replace('__ART__', art)
    tour = json.loads(re.search(r'^const T = (.*);$', open(os.path.join(os.path.dirname(os.path.abspath(out_path)), 'tour.html'), encoding='utf-8').read(), re.M)[1].replace('<\\/', '</'))
    hook, ledt, intro = tour['cfg']['hook'], tour['cfg']['led'], tour['stops'][0]
    campus = [{'id': 'intro', 'name': 'Welcome', 'led': ledt['intro'], 'hook': ''}] + [{'id': s['id'], 'name': e(s['name']), 'led': ledt[s['id']], 'hook': e(hook[s['id']])} for s in schools]
    hello = {'f': intro['f'], 'tm': intro['tm'], 't': [x['t'] for x in intro['lines']]}
    js_data = lambda d: json.dumps(d, ensure_ascii=False).replace('</', '<\\/')
    lead = LEAD.format(total=len(courses))
    doors = ''.join(f'<li><a href="{u}"><b>{e(a)}<small>{e(b)}</small></b>{ico("arrow")}</a></li>' for a, b, u in DOORS)
    stops = ''.join(f'<li><div class="pic" data-k="{s["id"]}" aria-hidden="true"></div><a class="over" href="./tour.html#{s["id"]}" aria-label="Ride to {e(s["name"])}"></a><h3>{e(s["name"])}</h3><p>{e(hook[s["id"]])}</p>'
                    f'<span class="two"><a href="./tour.html#{s["id"]}">Ride there<span class="sr">: {e(s["name"])}</span></a><a href="./#schools/{s["id"]}">Step inside<span class="sr">: {e(s["name"])}</span></a></span></li>' for s in schools)
    clips = ''.join(f'<li><button class="clip" type="button" data-src="../{f}" aria-pressed="false"><i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l13 8-13 8z"/></svg></i><span><b>{e(t)}</b><small>{e(g)}, 45-second clip</small><span class="bar2"><em></em></span></span></button></li>' for t, g, f in CLIPS)
    covers = ''.join(f'<img src="books/covers/{f}.jpg" alt="Book cover: {e(t)}" loading="lazy" width="200" height="300">' for f, t in COVERS)
    songs_url, books_url = MADE_BY_MCLEARN[0][2], MADE_BY_MCLEARN[1][2]
    also = ''.join(f'<li><a href="{e(u)}"><b>{e(n)}</b><span>{e(t)}</span></a></li>' for n, t, u in [('McLearn Media Central', 'The front door to the whole company: library, studio and executive suite.', '/'), ('Podcast Network', 'Plan a show, record it and share it.', '/podcast/')] + [(n, t, u) for n, t, u, i in MADE_BY_MCLEARN[2:]])
    sq = ''.join(f'<path d="M{150 + (i - j) * 17} {24 + (i + j) * 9}l17 9l-17 9l-17 -9z" fill="{"#f2e3c6" if (i + j) % 2 == 0 else "#a8455a"}"/>' for i in range(8) for j in range(8))
    def piece(x, y, k, f, d): return f'<g transform="translate({x} {y}) scale({k})"><ellipse cy="2" rx="17" ry="6" fill="#0004"/><path d="{d}" fill="{f}"/><path d="M-13 0q13 7 26 0l-2 -7h-22z" fill="{f}"/><path d="M2 -44q6 20 7 38h4q-1 -20 -6 -38z" fill="#fff3"/></g>'
    KING, PAWN = 'M-10 -6q6 -18 3 -32q-9 -4 -7 -13h11v-5h-5v-5h5v-6h6v6h5v5h-5v5h11q2 9 -7 13q-3 14 3 32z', 'M-9 -6q7 -10 5 -18a10 10 0 1 1 8 0q-2 8 5 18z'
    board = f'<svg class="board" viewBox="0 -28 300 214" aria-hidden="true"><path d="M14 96v14l136 72l136 -72v-14l-136 72z" fill="#0c272d"/>{sq}{piece(150, 74, 1.15, "#ffd36e", KING)}{piece(99, 106, .9, "#ffd36e", PAWN)}{piece(133, 124, .9, "#ffd36e", PAWN)}{piece(218, 92, 1.05, "#2b1119", KING)}{piece(184, 130, .9, "#2b1119", PAWN)}</svg>'

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>McLearn Media: Learn something. Build something. Move forward.</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#3c0d19">
<meta property="og:type" content="website"><meta property="og:site_name" content="McLearn Media">
<meta property="og:title" content="McLearn Media Learning Headquarters"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://mclearn-media.pages.dev/learn/brand/mclearn-ad-1200x630.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://mclearn-media.pages.dev/learn/brand/mclearn-ad-1200x630.jpg">
<link rel="icon" href="icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="fonts/fraunces-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}{fcss}.sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}</style>
</head>
<body>
<a class="skip" href="#top">Skip to content</a>
<header class="bar"><div class="wrap">
  <a class="logo" href="./welcome.html">{logo}<span><b>McLearn Media</b><small>Learning Headquarters</small></span></a>
  <nav aria-label="On this page"><a href="#schools">Ten schools</a><a href="./#schools/wellness">Wellness</a><a href="#made">Music, books and games</a><a href="#value">Cost</a></nav>
  <div class="act"><a class="signin" href="./#account">Sign in</a><a class="btn primary" href="./tour.html">Take the tour</a><span id="tools"></span></div>
</div></header>
<main id="top">
<section class="hero" aria-labelledby="h1"><div class="wrap">
    <h1 id="h1">{' '.join(f'<span>{e(w)}</span>' for w in parts)}</h1>
    <p class="lead">{e(lead)}</p>
    <div class="cta"><a class="btn primary" href="./tour.html">Ride the campus tour</a><a class="btn ghost" href="./#enroll">{e(start_lbl)}</a></div>
    <p class="back free">Welcome back. <a href="./#home">Go to my dashboard</a></p>
  </div>
  <a class="gate" href="./tour.html"><picture><source media="(max-width:680px)" srcset="brand/open-book-gate-phone.webp" width="1027" height="811"><img src="brand/open-book-gate.webp" width="1939" height="811" fetchpriority="high" alt="Board the McLearn bus for the campus tour. A guide waves beside a burgundy McLearn Media bus, under a brick gate crowned with an open book and a gold star. Oaks, magnolias and school buildings glow at sunset."></picture></a>
</section>
<div class="plate hi"><div class="wrap"><p id="hi"><b>Welcome to campus.</b><br>Your guide has a few words for you.</p><button class="say" id="say" type="button">Hear the welcome</button></div></div>

<section class="s fresh" aria-labelledby="nh"><div class="wrap">
  <div class="head"><h2 id="nh">What's new on campus</h2></div>
  <ul class="news">
    <li><div class="pic" data-k="intro" aria-hidden="true"></div><h3><a href="./tour.html">The ten-school bus tour</a></h3><p>A guide talks you through every school and course, with the words on the screen. About nine minutes.</p></li>
    <li><div class="pic" data-k="wellness" aria-hidden="true"></div><h3><a href="./#schools/wellness">Mental health, autism and recovery</a></h3><p>How to cope, get help and help someone you love, including a class on living with both a mental illness and a substance problem. This is a preview: licensed professionals haven't reviewed it yet. It is education, not medical care.</p></li>
    <li><div class="pic" data-k="family" aria-hidden="true"></div><h3><a href="./#grades">Every grade, Pre-K to 12</a></h3><p>A full school day for every grade, a study hall, and <a href="./electives.html">45 electives</a>. Games for <a href="./prek.html">Pre-K</a>, required classes for grades 6 to 12, and <a href="./credits.html">how credits work</a> for students and parents.</p></li>
  </ul>
</div></section>

<section class="s" aria-labelledby="dh"><div class="wrap">
  <div class="head"><h2 id="dh">What did you come to do?</h2></div>
  <ul class="doors">{doors}</ul>
</div></section>

<section class="s ride" id="schools" aria-labelledby="sh"><div class="wrap">
  <div class="head"><h2 id="sh">Ten schools on one campus. Ride to any of them.</h2><p>Our guide tells you what each school teaches, out loud and in words on the screen. The whole ride takes about nine minutes, and you can hop off anywhere.</p></div>
</div>
  <div class="scene" role="img" aria-label="A drawing of the McLearn campus at sunrise. The McLearn Media tour bus drives past ten school buildings."><div class="sun"></div><div class="far"></div><div class="world"></div><div class="busbox"></div></div>
<div class="plate"><div class="wrap"><p id="now"><b>All aboard.</b><br>Ten schools are just down the road.</p><button id="pause" type="button">Stop the bus</button></div></div>
<div class="wrap">
  <ul class="stops">{stops}</ul>
  <div class="cta"><a class="btn primary" href="./tour.html">Start at the front gate</a><a class="btn ghost" href="./trades-tour.html">Tour the nine trades</a></div>
</div></section>

<section class="s house" id="made" aria-labelledby="mh"><div class="wrap">
  <div class="head"><h2 id="mh">McLearn Media makes more than classes.</h2><p>The same house that built these schools also writes songs, publishes books and runs a game room. Come in and look around.</p></div>
  <div class="hgrid">
    <div class="room listen"><h3>Listen</h3><p>Southern soul, gospel blues and trap-soul by MP. Tap a song.</p><ul>{clips}</ul><a class="more" href="{e(songs_url)}">Hear more music</a></div>
    <div class="room play"><h3>Play</h3><p>3-D chess, Spades, Dominoes, Pool and more in the McLearn Arena. Free, with a coach to help you.</p>{board}<a class="more" href="/arena/">Enter the Arena</a></div>
    <div class="room read"><div><h3>Read</h3><p>Novels by Michael Shun McLaurin about family, faith and who really owns the work.</p><a class="more" href="{e(books_url)}">See the books</a></div><div class="covers">{covers}</div></div>
  </div>
  <ul class="also">{also}</ul>
</div></section>

<section class="s tryit" aria-labelledby="tryh"><div class="wrap">
  <div class="head"><h2 id="tryh">Try one. Nobody is grading you.</h2>
  <p>This is a real practice question. Pick an answer, and we'll tell you why it's right or what went wrong.</p></div>
  <div class="try" id="tryq" role="group" aria-label="Try a real practice question"><p>Loading a practice question…</p><noscript><p>Turn on JavaScript to try a practice question.</p></noscript></div>
</div></section>

<section class="s" id="courses" aria-labelledby="ch"><div class="wrap">
  <div class="head"><h2 id="ch">{num(lessons)} lessons, and no wrong answer goes unexplained.</h2>
  <p>Full courses run from the first idea to a final test. Introductory classes have three units of taught lessons, worked examples, a project and a final. {explained_line}</p></div>
  <div class="cards">{''.join(course_card(i) for i in FEATURED)}</div>
  <div class="allc"><a class="btn dark" href="./#schools">See all {len(courses)} courses {ico('arrow')}</a></div>
  <div class="inside" id="how">{ins}</div>
</div></section>

<section class="s value" id="value" aria-labelledby="vh"><div class="wrap">
  <div class="head"><h2 id="vh">{'Test prep usually costs hundreds. This is free.' if free else 'What it costs'}</h2>
  <p>{'No credit card. Your progress saves on your device, and a free account can sync it. ' if free else ''}Typical prices were checked in {e(asof)} from publicly listed prices.</p></div>
  <div class="compare">{cmp_html}</div>
  <p class="fine">McLearn exam courses are independent study materials, not affiliated with or endorsed by ETS, Pearson, ACT or College Board, and they are not a replacement for an official test. Praxis is a registered trademark of ETS, ACT of ACT Education Corp. and SAT of College Board.</p>
</div></section>

<section class="trust" aria-label="Good to know"><div class="wrap"><p><b>Free, with no account needed.</b> Your progress stays on your own device unless you choose to sign in.</p><p><b>Made in Brandon, Mississippi.</b> An independent company with its own songs, books and classes.</p><p><b>Study here, get certified there.</b> McLearn is not an accredited school. Licenses, certificates and college credit come from the official organizations.</p></div></section>

<section class="final" aria-labelledby="fh"><div class="wrap">
  <h2 id="fh">There's a seat on the bus for you.</h2>
  <p>Tell us your goal, and we'll show you where to begin.</p>
  <div class="cta"><a class="btn dark" href="./#enroll">{e(start_lbl)}</a><a class="btn quiet" href="./tour.html">Ride the campus tour</a></div>
</div></section>
</main>
<footer><div class="wrap">
  <div><b>McLearn Media</b><p>Learning Headquarters · Brandon, Mississippi<br><a href="tel:+16018089559">601-808-9559</a><br><a href="mailto:mclearn2025@gmail.com">mclearn2025@gmail.com</a></p></div>
  <div><b>Learn</b><ul><li><a href="./tour.html">Animated campus tour</a></li><li><a href="./#schoolday">Pre-K to 12 School Day</a></li><li><a href="./electives.html">Introductory classes</a></li><li><a href="./academy.html">Academic Learning Studio</a></li><li><a href="./ged-prep.html">GED starter</a></li><li><a href="./licensing-prep.html">Licensing guide</a></li><li><a href="./#schools">Schools</a></li><li><a href="./#enroll">Start here</a></li><li><a href="./#studyhelp">Study help</a></li><li><a href="./#account">Sign in</a></li></ul></div>
  <div><b>McLearn Media</b><ul><li><a href="/">McLearn Media Central</a></li><li><a href="/listen">Listen</a></li><li><a href="./#request">Request a class or group</a></li><li><a href="./trades-tour.html">Skilled trades tour</a></li><li><a href="/privacy">Privacy and terms</a></li></ul></div>
  <p class="legal">© McLearn Media LLC. McLearn is an independent learning platform. It is not an accredited school or college and does not award academic credit or licenses. Exam courses are independent study materials, not affiliated with or endorsed by the testing companies; all trademarks belong to their owners. Course Completion Records show work completed in McLearn only.</p>
</div></footer>
<script type="application/json" id="samples">{json.dumps(samples, ensure_ascii=False).replace('</', '<\\/')}</script>
<script type="application/json" id="campus">{js_data(campus)}</script>
<script type="application/json" id="hello">{js_data(hello)}</script>
<script>{fjs}</script>
<script>{JS}</script>
<script src="access.js" data-into="#tools" defer></script>
</body>
</html>
"""
    open(out_path, 'w', encoding='utf-8').write(page)
    return {'courses': len(courses), 'lessons': lessons, 'questions': questions, 'explained': explained, 'samples': len(samples)}


if __name__ == '__main__':
    print(build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(LEARN, 'welcome.html')))
