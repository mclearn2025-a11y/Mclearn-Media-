"""Records the greeting and closing lines for the videos: python lines.py <model folder> <voice folder>"""
import sys, os, json, types, re
sys.modules['spacy_curated_transformers'] = types.ModuleType('unused')
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, '..', 'voice'))
import numpy as np, lameenc
from misaki import en, espeak
from kokoro_onnx import Kokoro
src = open(os.path.join(here, 'film-page.js'), encoding='utf8').read()
L = {'@hello': re.search(r'FILM_HI = "(.*?)";', src)[1], '@bye': re.search(r"FILM_BYE = '(.*?)';", src)[1]}
model, out = sys.argv[1:3]; g2p = en.G2P(trf=False, british=False, fallback=espeak.EspeakFallback(british=False)); kok = Kokoro(f'{model}/kokoro-v1.0.onnx', f'{model}/voices-v1.0.bin'); buf, ks = b'', {}
for k, t in L.items():
    a, _ = kok.create(g2p(t.replace('McLearn', 'Mick Learn'))[0], voice='af_heart', speed=.95, lang='en-us', is_phonemes=True); a = np.concatenate([np.zeros(960, np.float32), a * min(4, .89 / float(np.abs(a).max())), np.zeros(5280, np.float32)])
    e = lameenc.Encoder(); e.set_bit_rate(32); e.set_in_sample_rate(24000); e.set_channels(1); e.set_quality(2); e.silence(); c = bytes(e.encode((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()) + e.flush()); ks[k] = [len(buf), len(c)]; buf += c; print(k, t, round(len(a) / 24000, 1), 's')
open(f'{out}/extra.mp3', 'wb').write(buf); json.dump(ks, open(f'{out}/extra.json', 'w'))
