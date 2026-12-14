"""Objective difficulty score: concepts used by the reference + edge cases + size. Labels come from rank within a part
(25% Easy / 45% Medium / 30% Hard; fundamentals W is 45/45/10), so the bank is not 64% Medium."""
import re
def _sql_pts(sql):
    u=' '+(sql or '').upper()+' '; p=[]
    c=lambda r: len(re.findall(r,u))
    if ' OVER ' in u or ' OVER(' in u: p.append(('window',2))
    if re.search(r'ROWS\s+BETWEEN|RANGE\s+BETWEEN',u): p.append(('frame',1))
    if re.search(r'\bWITH\b',u): p.append(('CTE',1))
    if 'RECURSIVE' in u: p.append(('recursive',3))
    j=c(r'\bJOIN\b')
    if j: p.append(('join',min(j,3)))
    if c(r'\(\s*SELECT')>=1: p.append(('subquery',1))
    if c(r'\(\s*SELECT')>=2: p.append(('nested',1))
    for k,r,w in [('group','\\bGROUP BY\\b',1),('having','\\bHAVING\\b',1),('case','\\bCASE\\b',1),('distinct','\\bDISTINCT\\b',1),('setop','\\b(UNION|INTERSECT|EXCEPT)\\b',1),
                  ('null','\\b(COALESCE|NULLIF|IS NULL|IS NOT NULL|IFNULL)\\b',1),('date','\\b(STRFTIME|JULIANDATE|JULIANDAY|DATE\\()',1),('string','\\b(SUBSTR|INSTR|REPLACE|LIKE|GROUP_CONCAT)\\b',1)]:
        if c(r)>0: p.append((k,w))
    return p
def _py_pts(code, tm):
    p=[]; code=code or ''
    loops=len(re.findall(r'^\s*(for|while)\b',code,flags=re.M)); depth=0
    for ln in code.split('\n'):
        if re.match(r'\s*(for|while)\b',ln): depth=max(depth,1+ (len(ln)-len(ln.lstrip()))//4 - 1 if False else 1)
    nested=bool(re.search(r'^\s{8,}(for|while)\b',code,flags=re.M))
    if loops: p.append(('loop',1))
    if nested: p.append(('nested loop',1))
    m=re.search(r'def (\w+)',code)
    if m and len(re.findall(r'\b'+m.group(1)+r'\(',code))>1: p.append(('recursion',2))
    for k in ('heapq','deque','bisect','defaultdict','Counter','lru_cache','itertools'):
        if k in code: p.append((k,1))
    t=(tm or '').lower()
    if re.search(r'n log|log n',t): p.append(('log factor',1))
    if re.search(r'n\^2|n \*|exponential|2\^n|n!|m \*',t): p.append(('quadratic or worse',1))
    if len(code.split('\n'))>14: p.append(('long',1))
    return p
def score(q):
    parts=[]; k=q.get('kind')
    if k=='case':
        c=q['case']; pts=len(c['rubric'])/3+len(c['framework'])/2+(2 if q.get('sql') else 0)+len(q.get('hints',[]))*0.3
        parts=[('rubric lines',len(c['rubric'])),('framework steps',len(c['framework']))]; s=pts
    elif k=='python':
        pp=_py_pts(q.get('ref'),q.get('time')); s=sum(w for _,w in pp)+len((q.get('tests') or '').split('\n'))*0.25+len(q.get('hints',[]))*0.3; parts=pp
    else:
        pp=_sql_pts(q.get('sql')); s=sum(w for _,w in pp)
        txt=((q.get('explain') or '')+' '+(q.get('prompt') or '')).lower()
        edge=sum(1 for w in ('tie','null','duplicate','empty','boundary','distinct','exactly','before') if w in txt)
        s+=edge*0.5+len(q.get('hints',[]))*0.3+len(q.get('sql') or '')/160
        if k=='predict': s*=0.9
        parts=pp+([('edge cases',edge)] if edge else [])
    return s,parts
def relabel(qs):
    by={}
    for q in qs: by.setdefault(q['part'],[]).append(q)
    rank={'E':0,'M':1,'A':2,'S':3}
    for part,L in by.items():
        sc={q['id']:score(q) for q in L}
        for q in L: q['level0']=q['level']; q['score']=round(sc[q['id']][0],2); q['why']=', '.join(f'{n}' for n,_ in sc[q['id']][1])[:80]
        L2=sorted(L,key=lambda q:(q['score'],rank.get(q['level0'],1),q['id']))
        e,mid=(0.45,0.90) if part=='W' else (0.25,0.70)
        n=len(L2)
        for i,q in enumerate(L2):
            r=i/max(1,n-1)
            q['level']='E' if r<e else ('M' if r<mid else 'A')

LC_LEVEL={121:'E',215:'M',347:'M',238:'M',11:'M',15:'M',3:'M',33:'M',34:'M',155:'M',322:'M',21:'E',153:'M',300:'M',1143:'M',39:'M'}
MANUAL={'C1-2':'E','A14-12':'M'}
for _i in range(1,25): MANUAL['A14-%d'%_i]='E' if _i in (1,2,5,7) else ('A' if _i in (8,13,20,21,22,24) else 'M')
_relabel0=relabel
def relabel(qs):
    _relabel0(qs)
    import re as _re
    for q in qs:
        m=_re.match(r'LC (\d+)',q.get('src','') or '')
        if q['part']=='B' and m and int(m.group(1)) in LC_LEVEL: q['level']=LC_LEVEL[int(m.group(1))]
        if q['id'] in MANUAL: q['level']=MANUAL[q['id']]
