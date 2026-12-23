"""Lists the courses whose recordings are missing or out of date, for the "Record lesson voice" workflow.
Usage: python plan.py <script.json> <folder with the published <course>.json files> [all]   Prints GitHub outputs short= and full=."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from say import lesson_id
data = json.load(open(sys.argv[1], encoding='utf-8')); todo = []
for slug, L in data.items():
    p = f'{sys.argv[2]}/{slug}.json'; have = json.load(open(p))['lessons'] if os.path.exists(p) else {}
    if len(sys.argv) > 3 and sys.argv[3] == 'all' or {i: f'{slug}-{i}.{lesson_id(x)}.mp3' for i, x in L.items()} != {i: x['f'] for i, x in have.items()}:
        todo.append((sum(len(t) for x in L.values() for t in x.values()), slug))
small = [s for n, s in sorted(todo) if n < 60000]; big = [s for n, s in sorted(todo, reverse=True) if n >= 60000]
print('short=' + json.dumps(small)); print('full=' + json.dumps(big))
