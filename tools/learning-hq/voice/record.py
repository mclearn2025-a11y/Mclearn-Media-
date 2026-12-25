"""Records the McLearn Voice for lessons.
Usage: python record.py <script.json> <model folder> <out folder> [--courses a,b] [--minutes 330] [--voice am_michael]
Reads the sentences collected by script.js, says each one with Kokoro (voice af_heart, Apache 2.0) and writes, per lesson,
<course>-<n>.<hash>.mp3 (short clips one after another) and per course <course>.json {"lessons":{"<n>":{"f":file,"k":{key:[start,length,id]}}}}.
A lesson whose words did not change keeps its file name, so browsers and the publish step can reuse it."""
import sys, os, json, time, types, warnings
warnings.filterwarnings('ignore')
sys.modules['spacy_curated_transformers'] = types.ModuleType('unused')  # only for a model we do not use
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, lameenc
from misaki import en, espeak
from kokoro_onnx import Kokoro
from say import say, clip_id, lesson_id

VOICE, SPEED, RATE, KBPS = 'af_heart', 0.95, 24000, 32  # change clip_id in say.py too
def arg(n, d): return sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
script, model, out = sys.argv[1:4]; VOICE = arg('--voice', VOICE)  # another voice is saved as <course>.<voice>
TAIL = '' if VOICE == 'af_heart' else '.' + VOICE; only = [x for x in arg('--courses', '').split(',') if x]; stop = time.time() + 60 * float(arg('--minutes', 330))
data = json.load(open(script, encoding='utf-8')); os.makedirs(out, exist_ok=True)
g2p = en.G2P(trf=False, british=False, fallback=espeak.EspeakFallback(british=False)); kok = Kokoro(f'{model}/kokoro-v1.0.onnx', f'{model}/voices-v1.0.bin')

def clip(text):
    ph = g2p(say(text))[0].replace('❓', '').strip()
    if not any(c.isalpha() for c in ph): return b''
    a, _ = kok.create(ph, voice=VOICE, speed=SPEED, lang='en-us', is_phonemes=True)
    a = np.concatenate([np.zeros(int(RATE * .04), np.float32), a * min(4, .89 / max(1e-3, float(np.abs(a).max()))), np.zeros(int(RATE * .22), np.float32)])
    e = lameenc.Encoder(); e.set_bit_rate(KBPS); e.set_in_sample_rate(RATE); e.set_channels(1); e.set_quality(2); e.silence()
    return bytes(e.encode((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()) + e.flush())

secs = bad = 0
for slug in only or data:
    idx = {'voice': VOICE, 'lessons': {}}; name = slug + TAIL; path = f'{out}/{name}.json'
    if os.path.exists(path): idx = json.load(open(path))
    for i, L in data[slug].items():
        f = f'{name}-{i}.{lesson_id(L, VOICE)}.mp3'
        if idx['lessons'].get(i, {}).get('f') == f and os.path.exists(f'{out}/{f}'): continue
        if time.time() > stop: print('time is up; run again to finish', slug, i); json.dump(idx, open(path, 'w'), separators=(',', ':')); sys.exit(0)
        old = idx['lessons'].pop(i, None); buf, ks, had = b'', {}, b''
        if old and os.path.exists(f"{out}/{old['f']}"): had = open(f"{out}/{old['f']}", 'rb').read()
        for k, t in L.items():
            o = had and old['k'].get(k); h = clip_id(t, VOICE)
            try: c = had[o[0]:o[0] + o[1]] if o and o[2] == h else clip(t)
            except Exception as e: print('SKIP', slug, i, repr(t[:80]), e); bad += 1; continue
            if c: ks[k] = [len(buf), len(c), h]; buf += c; secs += len(c) / (KBPS * 125)
        open(f'{out}/{f}', 'wb').write(buf); idx['lessons'][i] = {'f': f, 'k': ks}
        if old and old['f'] != f and os.path.exists(f"{out}/{old['f']}"): os.remove(f"{out}/{old['f']}")
        json.dump(idx, open(path, 'w'), separators=(',', ':'))
    print(name, len(idx['lessons']), 'lessons,', round(secs / 60), 'minutes so far', flush=True)
print('done; clips skipped:', bad)
