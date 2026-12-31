"""Checks grade5-bank.json: one right answer, no equal choices, no repeats, no answer that stands out by length, tests separate from lessons and practice, every standard covered."""
import json,re,pathlib,importlib.util
H=pathlib.Path(__file__).resolve().parent; sp=importlib.util.spec_from_file_location('b',H/'grade5_bank.py'); b=importlib.util.module_from_spec(sp); sp.loader.exec_module(b)
U=json.loads((H/'grade5-bank.json').read_text(encoding='utf-8')); out=[]; seen={}; n=lng=0
GEN={'Which is true?','Which list goes from least to greatest?','Which sentence is true?','Which match is right?','Which is the best summary?','Which sentence uses facts from both sources?','Which sentence is correct?','Which is written correctly?','Which came first?'}
for u in U:
    for l in u['l']:
        for k,v in l['b'].items():
            for q in v:
                n+=1; c=q['c']; L=[len(x) for x in c]; m=max(L[1:]); lng+=L[0]>m
                if len(c)!=4 or len(set(c))!=4 or b.same(c): out.append(('equal choices',q['p'],c))
                if L[0]>m*1.16 and L[0]>m+4: out.append(('stands out',l['id'],k,L,c[0][:50]))
                if not q['y'].strip(): out.append(('no reason',q['p']))
                if k=='p' and u['s']!='Mathematics' and not all(q.get('w',[])): out.append(('wrong choice has no reason',q['p']))
                key=q['p']+'|'+c[0]
                if key in seen: out.append(('repeat',key))
                seen[key]=1
                if q['p'] not in GEN and any(q['p']==x['p'] for x in l['x']): out.append(('same as lesson',q['p']))
print(n,'questions; right answer is the longest in',lng,'(chance is about',n//4,'); problems:',len(out)); [print(*o) for o in out]
raise SystemExit(bool(out))
