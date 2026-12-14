"""Flag references that compare a computed value to a decimal literal with < <= > >=.
Float boundaries (0.85-0.05 vs 0.8) make such tests pass or fail by accident."""
import json, re, sys
d = json.load(open('data.json'))
PAT = re.compile(r'(?<![=!<>])(<=|>=|<|>)\s*-?\d*\.\d+|-?\d*\.\d+\s*(<=|>=|<|>)(?![=>])')
hits = 0
for q in d['questions']:
    for k in ('sql', 'pandas', 'python_ref', 'ref'):
        v = q.get(k)
        if not isinstance(v, str): continue
        for line in v.split('\n'):
            if 'random()' in line: continue   # a random draw, not a computed boundary
            m = PAT.search(line)
            if m:
                hits += 1; print(f"{q['id']:8} {k:7} {line.strip()[:140]}")
print('float-compare hits:', hits)
sys.exit(1 if hits else 0)
