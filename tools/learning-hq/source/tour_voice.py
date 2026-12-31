"""Records the campus tour. Usage: python tour_voice.py <folder with kokoro-v1.0.onnx and voices-v1.0.bin> [learn folder]
Writes learn/tour/<stop>.<hash>.mp3, learn/tour/c-<course>.<hash>.mp3 and source/tour-voice.json (sentence times, in seconds).
Only what changed in tour-script.txt is recorded again. Voice: Kokoro af_heart (Apache 2.0), the same as the lessons."""
import sys, os, re, json, types, glob
sys.modules['spacy_curated_transformers'] = types.ModuleType('unused')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '..', 'voice')]
import numpy as np, lameenc
from misaki import en, espeak
from kokoro_onnx import Kokoro
from say import say
import tour_script
RATE = 24000; model = sys.argv[1]; out = os.path.join(sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, '..', '..', '..', 'learn'), 'tour'); os.makedirs(out, exist_ok=True)
g2p = en.G2P(trf=False, british=False, fallback=espeak.EspeakFallback(british=False)); kok = Kokoro(f'{model}/kokoro-v1.0.onnx', f'{model}/voices-v1.0.bin')
SPOKEN = [('P.E.', 'P E'), ('CompTIA', 'Comp teeah'), ('ESOL', 'Eesol'), ('Praxis 5001', 'Praxis fifty oh one'), ('Tech+', 'Tech Plus'), ('OSHA 10 and OSHA 30', 'OSHA ten and OSHA thirty'), ('OSHA 10 and 30', 'OSHA ten and thirty'), ('EPA 608', 'EPA six oh eight'), ('N-400', 'N four hundred'), ('RN-to-BSN', 'RN to BSN')]
def wave(t):
    for a, b in SPOKEN: t = t.replace(a, b)
    a, _ = kok.create(g2p(say(t))[0].replace('❓', '').strip(), voice='af_heart', speed=.97, lang='en-us', is_phonemes=True)
    return a * min(4, .89 / max(1e-3, float(np.abs(a).max())))
def mp3(parts, name):
    a = np.concatenate(parts); e = lameenc.Encoder(); e.set_bit_rate(48); e.set_in_sample_rate(RATE); e.set_channels(1); e.set_quality(2); e.silence()
    open(os.path.join(out, name), 'wb').write(bytes(e.encode((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()) + e.flush())); return round(len(a) / RATE, 2)
J = os.path.join(HERE, 'tour-voice.json'); had = json.load(open(J)) if os.path.exists(J) else {'stops': {}, 'courses': {}}; new = {'stops': {}, 'courses': {}}
stops, courses = tour_script.read(); stops += tour_script.read(os.path.join(HERE, 'trades-script.txt'))[0]; gap = lambda s: np.zeros(int(RATE * s), np.float32)
for s in stops:
    f = f"{s['id']}.{tour_script.key([l['t'] for l in s['lines']])}.mp3"; h = had['stops'].get(s['id'])
    if h and h['f'] == f and os.path.exists(os.path.join(out, f)): new['stops'][s['id']] = h; continue
    parts, times, n = [gap(.15)], [], int(RATE * .15)
    for l in s['lines']:
        w = wave(l['t']); times.append([round(n / RATE, 2), round((n + len(w)) / RATE, 2)]); parts += [w, gap(.42)]; n += len(w) + int(RATE * .42)
    new['stops'][s['id']] = {'f': f, 'd': mp3(parts, f), 't': times}; print(s['id'], new['stops'][s['id']]['d'], flush=True)
for i, c in courses.items():
    f = f"c-{i}.{tour_script.key([c['n'], c['s']])}.mp3"; h = had['courses'].get(i)
    if h and h['f'] == f and os.path.exists(os.path.join(out, f)): new['courses'][i] = h; continue
    title = re.sub(r'\s*\([^)]*\)', '', c['n']).replace(':', ','); parts = [gap(.1), wave(title + '.'), gap(.25), wave(c['s']), gap(.2)]
    new['courses'][i] = {'f': f, 'd': mp3(parts, f)}; print(i, new['courses'][i]['d'], flush=True)
json.dump(new, open(J, 'w'), indent=0)
used = {x['f'] for g in new.values() for x in g.values()}
for p in glob.glob(os.path.join(out, '*.mp3')):
    if os.path.basename(p) not in used: os.remove(p)
print('DONE', round(sum(x['d'] for x in new['stops'].values()) / 60, 1), 'minutes of tour')
