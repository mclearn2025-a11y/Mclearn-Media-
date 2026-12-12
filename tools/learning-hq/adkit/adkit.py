"""McLearn ad kit: social banners drawn from the same live numbers as the front page.

  python3 -I tools/learning-hq/adkit/adkit.py /tmp/ads        writes one HTML file per banner and sizes.json
  node tools/learning-hq/adkit/shoot.js /tmp/ads learn/brand   turns them into JPG files (needs Playwright)

Numbers (courses, questions) and the price label come from the course files and prices.js through welcome.py,
so rerun both commands after courses or prices change. Rules: no reviews, ratings or results that are not real;
exam ads always carry the not-affiliated line.
"""
import importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'source')
LEARN = os.path.join(HERE, '..', '..', '..', 'learn')
spec = importlib.util.spec_from_file_location('welcome', os.path.join(SRC, 'welcome.py'))
W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)

URL = 'mclearn-media.pages.dev/learn'
courses = W.load_courses()
price, asof, prep = W.load_prices()
NC, NQ = len(courses), W.num(sum(len(c['questions']) for c in courses.values()))
NL = W.num(sum(len(c['_lessons']) for c in courses.values()))
FREE = price.strip().lower() == 'free'
CTA = 'Start learning free' if FREE else 'Start learning'
LOGO = open(os.path.join(LEARN, 'icon.svg'), encoding='utf-8').read()
FONTS = os.path.abspath(os.path.join(LEARN, 'fonts'))
NOTE_PRAXIS = 'Independent prep, not affiliated with or endorsed by ETS. Praxis is a registered trademark of ETS.'
NOTE_ACT = 'Independent prep, not affiliated with or endorsed by ACT or College Board.'

BASE = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fraunces;src:url(file://%(f)s/fraunces-latin-wght-normal.woff2);font-weight:300 900}
@font-face{font-family:Inter;src:url(file://%(f)s/inter-latin-wght-normal.woff2);font-weight:300 900}
*{box-sizing:border-box;margin:0}html,body{width:%(w)dpx;height:%(h)dpx;overflow:hidden}
body{font-family:Inter,sans-serif;color:#fbf1e4;background:#17110d;position:relative;--u:%(u)fpx}
body:before{content:"";position:absolute;inset:-10%%;background:radial-gradient(45%% 55%% at 12%% 18%%,rgba(196,93,52,.62),transparent 70%%),radial-gradient(35%% 45%% at 92%% 8%%,rgba(245,196,81,.34),transparent 70%%),radial-gradient(45%% 55%% at 75%% 100%%,rgba(122,59,143,.5),transparent 70%%),radial-gradient(30%% 35%% at 35%% 75%%,rgba(31,95,139,.32),transparent 70%%)}
body:after{content:"";position:absolute;inset:0;opacity:.45;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:calc(var(--u)*4) calc(var(--u)*4);-webkit-mask-image:radial-gradient(70%% 70%% at 50%% 40%%,#000,transparent)}
.in{position:relative;z-index:1;height:100%%;display:flex;flex-direction:column;padding:calc(var(--u)*4.2)}
.brand{display:flex;align-items:center;gap:calc(var(--u)*1)}.brand svg{width:calc(var(--u)*3.4);height:calc(var(--u)*3.4)}
.brand b{font:600 calc(var(--u)*1.75)/1 Fraunces,serif;display:block}.brand small{font:600 calc(var(--u)*.78)/1.4 Inter;letter-spacing:.16em;text-transform:uppercase;color:#d5c3b0}
h1{font:600 calc(var(--u)*%(hs)f)/1.02 Fraunces,serif;letter-spacing:-.02em}h1 em{font-style:italic;font-weight:500;background:linear-gradient(90deg,#f8d77c,#f0a466);-webkit-background-clip:text;color:transparent}
p.sub{font-size:calc(var(--u)*1.35);line-height:1.45;color:#e2d2bf}
.eye{font:700 calc(var(--u)*.9)/1 Inter;letter-spacing:.18em;text-transform:uppercase;color:#f5c451}
.cta{display:inline-flex;align-items:center;gap:calc(var(--u)*.8);background:linear-gradient(135deg,#f6c856,#e9a93a);color:#2a1606;font:700 calc(var(--u)*1.3)/1 Inter;padding:calc(var(--u)*1.1) calc(var(--u)*1.9);border-radius:999px}
.url{font:600 calc(var(--u)*1.1)/1 Inter;color:#fbf1e4;opacity:.9}.note{font-size:calc(var(--u)*.72);color:#cbb9a6;line-height:1.4}
.chips{display:flex;flex-wrap:wrap;gap:calc(var(--u)*.7)}.chips span{border:1.5px solid rgba(255,255,255,.25);background:rgba(255,255,255,.07);border-radius:999px;padding:calc(var(--u)*.6) calc(var(--u)*1.1);font:600 calc(var(--u)*1)/1 Inter}
.stats{display:flex;gap:calc(var(--u)*2.6)}.stats b{display:block;font:600 calc(var(--u)*3.2)/1 Fraunces,serif;color:#f5c451}.stats span{font-size:calc(var(--u)*.95);color:#e2d2bf}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:calc(var(--u)*1.2)}.cmp div{border:1.5px solid rgba(255,255,255,.2);border-radius:calc(var(--u)*1.2);padding:calc(var(--u)*1.4);background:rgba(255,255,255,.05)}
.cmp small{display:block;font:700 calc(var(--u)*.8) Inter;letter-spacing:.14em;text-transform:uppercase;color:#d5c3b0;margin-bottom:calc(var(--u)*.6)}.cmp p{font-size:calc(var(--u)*1.25);line-height:1.35}.cmp .us{font:600 calc(var(--u)*3)/1 Fraunces,serif;color:#f5c451}
.grow{flex:1}.row{display:flex;align-items:center;justify-content:space-between;gap:calc(var(--u)*2)}.col{display:flex;flex-direction:column;gap:calc(var(--u)*1.6)}
</style></head><body><div class="in">%(body)s</div></body></html>"""


def brand():
    return f'<div class="brand">{LOGO}<span><b>McLearn Media</b><small>Learning Headquarters</small></span></div>'


H1 = 'Learn something.<br>Build something.<br><em>Move forward.</em>'
SUB = f'{NC} complete courses in six schools, from Praxis, ACT and SAT prep to business, money, music and film.'


def bottom(note=''):
    n = f'<p class="note">{W.e(note)}</p>' if note else ''
    return f'<div class="col">{n}<div class="row"><span class="cta">{W.e(CTA)} &rarr;</span><span class="url">{URL}</span></div></div>'


def header():
    # Profile photos cover the lower left of X and LinkedIn headers, so everything sits on the right.
    return (f'<div class="grow"></div><div class="row" style="justify-content:flex-end;gap:calc(var(--u)*5)"><h1>{H1}</h1>'
            f'<div class="col" style="align-items:flex-start">{brand()}<span class="url">{URL}</span><span class="cta">{W.e(CTA)} &rarr;</span></div></div><div class="grow"></div>')


def cmp(label, paid):
    return f'<div class="cmp"><div><small>Typical paid {W.e(label)} prep</small><p>{W.e(paid[0].upper() + paid[1:])}</p></div><div><small>McLearn</small><p class="us">{W.e(price)}</p></div></div>'


ADS = {
    # name: (width, height, unit, headline size in units, body)
    'mclearn-ad-1200x630': (1200, 630, 12.6, 5.2, lambda: f'{brand()}<div class="grow"></div><div class="row" style="align-items:flex-end"><div class="col" style="max-width:62%"><h1>{H1}</h1></div>'
                            f'<div class="col" style="max-width:34%"><p class="sub">{W.e(SUB)}</p></div></div><div class="grow"></div>{bottom()}'),
    'mclearn-ad-1080x1080': (1080, 1080, 18, 5.2, lambda: f'{brand()}<div class="grow"></div><p class="eye">Six schools. One campus.</p><div style="height:calc(var(--u)*1.2)"></div><h1>{H1}</h1>'
                             f'<div style="height:calc(var(--u)*1.6)"></div><p class="sub">{W.e(SUB)}</p><div class="grow"></div>{bottom()}'),
    'mclearn-story-1080x1920': (1080, 1920, 22, 4.3, lambda: f'{brand()}<div class="grow"></div><p class="eye">McLearn Media</p><div style="height:calc(var(--u)*1.4)"></div><h1>{H1}</h1>'
                                f'<div style="height:calc(var(--u)*2)"></div><p class="sub">{W.e(SUB)}</p><div style="height:calc(var(--u)*2.4)"></div>'
                                f'<div class="stats"><div><b>{NC}</b><span>courses</span></div><div><b>{NL}</b><span>lessons</span></div><div><b>{NQ}</b><span>practice questions</span></div></div>'
                                f'<div class="grow"></div>{bottom()}'),
    'mclearn-x-header-1500x500': (1500, 500, 10.5, 3.9, lambda: header()),
    'mclearn-linkedin-1584x396': (1584, 396, 9.6, 3.9, lambda: header()),
    'mclearn-schools-1080x1080': (1080, 1080, 18, 4.4, lambda: f'{brand()}<div class="grow"></div><p class="eye">Whatever you are working toward</p><div style="height:calc(var(--u)*1.2)"></div>'
                                  f'<h1>There is a school<br>for it at <em>McLearn.</em></h1><div style="height:calc(var(--u)*2)"></div><div class="chips">'
                                  + ''.join(f'<span>{n}</span>' for n in ['Education', 'College and Career Prep', 'Business and Money', 'Creative Arts', 'Humanities and Life', 'Family and Homeschool'])
                                  + f'</div><div class="grow"></div>{bottom()}'),
}
if prep.get('praxis5358'):
    ADS['mclearn-praxis-1080x1080'] = (1080, 1080, 18, 4.6, lambda: f'{brand()}<div class="grow"></div><p class="eye">Praxis and teacher exams</p><div style="height:calc(var(--u)*1.2)"></div>'
                                       f'<h1>Serious teacher-exam prep.<br><em>Without the price tag.</em></h1><div style="height:calc(var(--u)*2)"></div>{cmp("Praxis", prep["praxis5358"])}'
                                       f'<div class="grow"></div>{bottom(NOTE_PRAXIS + " Typical prices checked " + asof + ".")}')
if prep.get('act') and prep.get('sat'):
    ADS['mclearn-act-sat-1080x1080'] = (1080, 1080, 18, 4.6, lambda: f'{brand()}<div class="grow"></div><p class="eye">ACT and Digital SAT</p><div style="height:calc(var(--u)*1.2)"></div>'
                                        f'<h1>Timed practice tests.<br><em>Every answer explained.</em></h1><div style="height:calc(var(--u)*2)"></div>{cmp("ACT", prep["act"])}'
                                        f'<div class="grow"></div>{bottom(NOTE_ACT + " Typical ACT prep prices checked " + asof + ".")}')

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ads'
    os.makedirs(out, exist_ok=True)
    sizes = {}
    for name, (w, h, u, hs, body) in ADS.items():
        open(os.path.join(out, name + '.html'), 'w', encoding='utf-8').write(BASE % {'f': FONTS, 'w': w, 'h': h, 'u': u, 'hs': hs, 'body': body()})
        sizes[name] = [w, h]
    json.dump(sizes, open(os.path.join(out, 'sizes.json'), 'w'))
    print(len(sizes), 'banners ->', out)
