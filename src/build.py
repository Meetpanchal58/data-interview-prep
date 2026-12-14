import json, sqlite3, io, contextlib, math, sys, re, time
bad_plan=0
import pandas as pd, numpy as np
from content import TABLES, TOPICS, QUESTIONS

def norm_val(v):
    if v is None: return None
    if isinstance(v,float):
        if math.isnan(v): return None
        return round(v,2)
    if isinstance(v,(np.integer,)): return int(v)
    if isinstance(v,(np.floating,)):
        v=float(v); return None if math.isnan(v) else round(v,2)
    if isinstance(v,pd.Timestamp): return v.strftime('%Y-%m-%d')
    return v
def norm_rows(rows, ordered):
    r=[[norm_val(x) for x in row] for row in rows]
    return r if ordered else sorted(r,key=lambda x: json.dumps(x))


def norm_full(v):
    v=norm_val(v) if not isinstance(v,(float,np.floating)) else (None if math.isnan(float(v)) else round(float(v),9))
    return v
def norm6(rows, ordered):
    r=[[None if x is None else (round(float(x),6) if isinstance(x,(float,np.floating)) else (x.strftime('%Y-%m-%d') if isinstance(x,pd.Timestamp) else (int(x) if isinstance(x,np.integer) else x))) for x in row] for row in rows]
    return r if ordered else sorted(r,key=lambda x: json.dumps(x))
def tol_of(q):
    ds=[]
    for k in ('sql','pandas'):
        v=q.get(k) or ''
        ds+= [int(m) for m in re.findall(r'ROUND\((?:[^()]|\([^()]*\))*,\s*(\d)\s*\)',v,flags=re.I)]
        ds+= [int(m) for m in re.findall(r'\.round\((\d)\)',v)]
        ds+= [int(m) for m in re.findall(r'(?<![\w.])round\((?:[^()]|\([^()]*\))*,\s*(\d)\s*\)',v)]
    return (0.5*10**-min(ds)+1e-9) if ds else 1e-6
import random as _rnd
def perturb(name, seed):
    """Deterministic hidden rows: the visible rows plus new rows with NULLs, ties, duplicates and boundary values."""
    t=TABLES[name]; R=[list(r) for r in t['rows']]
    if not R: return None
    rnd=_rnd.Random(seed); cols=t['cols']
    keyed = cols[0]['type'].upper().startswith('INT') and len({r[0] for r in R})==len(R)
    mx = max(r[0] for r in R) if keyed else 0
    new=[]
    for i in range(max(4,min(12,len(R)//2+2))):
        base=rnd.choice(R); row=list(base)
        if rnd.random()<0.15 and not keyed: new.append(list(base)); continue
        for j in range(len(cols)):
            if j==0 and keyed: row[0]=mx+i+1; continue
            u=rnd.random()
            if u<0.35: row[j]=rnd.choice(R)[j]
            elif u<0.45 and j>0: row[j]=None
            elif u<0.52 and cols[j]['type'].upper() in ('INTEGER','REAL','INT'): row[j]=0
        new.append(row)
    return R+new

def mkdb(tables, over=None):
    c=sqlite3.connect(':memory:')
    for n,t in TABLES.items():
        if t.get('gen_sql') and n not in tables: continue
        c.execute(f"create table {n}({', '.join(col['name']+' '+col['type'] for col in t['cols'])})")
        if t.get('gen_sql'): c.execute(t['gen_sql'])
        else: c.executemany(f"insert into {n} values({','.join('?'*len(t['cols']))})", (over or {}).get(n, t['rows']))
    return c
def run_sql(q, over=None):
    c=mkdb(q['tables'], over)
    if q.get('perf'):
        pf=q['perf']
        if q.get('setup_sql'): c.execute(q['setup_sql'])
        stm=[s.strip() for s in q['sql'].split(';') if s.strip()]
        if pf['mode']=='fixed':
            cur=c.execute(pf['query']); res=([d[0] for d in cur.description], cur.fetchall())
            for s in stm: c.execute(s)
            tgt=pf['query']
        else:
            for s in stm[:-1]: c.execute(s)
            cur=c.execute(stm[-1]); res=([d[0] for d in cur.description], cur.fetchall()); tgt=stm[-1]
        plan='\n'.join(r[3] for r in c.execute('EXPLAIN QUERY PLAN '+tgt))
        if not re.search(pf['must'],plan) or re.search(pf['forbid'],plan): print('PLANFAIL',q['id'],plan); global bad_plan; bad_plan+=1
        return res
    cur=c.execute(q['sql'] if isinstance(q,dict) else q); return [d[0] for d in cur.description], cur.fetchall()

def run_pd(code, tables, over=None):
    ns={'pd':pd,'np':np}
    for n in tables:
        t=TABLES[n]
        if t.get('gen_py'): exec(t['gen_py'],ns)
        else: ns[n]=pd.DataFrame((over or {}).get(n, t['rows']),columns=[c['name'] for c in t['cols']])
    t0=time.time(); exec(code,ns); global last_secs; last_secs=time.time()-t0; r=ns['result']
    if isinstance(r,pd.Series): r=r.to_frame()
    r=r.reset_index() if (r.index.name is not None or isinstance(r.index,pd.MultiIndex)) else r.reset_index(drop=True)
    return list(r.columns), r.astype(object).where(r.notna(),None).values.tolist()

out=[]; bad=0
NAMEBAD=[]; HID=[]; SAME=[]; HIDSKIP=[]
for q in QUESTIONS:
    q=dict(q); q['kind']=q.get('kind','sql' if q['part']=='A' else 'python')
    if q['part']=='D':
        c=q['case']; q['lessons']=[]; q['plan']=[f"{a}: {b}" for a,b in c['framework']]; q['check']='Your answer covers each rubric point in the answer key.'
        q['expected']={'cols':[],'rows':[]}
        if q.get('sql'):
            cols,rows=run_sql(q); pc,pr=run_pd(q['pandas'],q['tables'])
            e=norm_rows(rows,q['ordered']); p=norm_rows(pr,q['ordered'])
            if e!=p or len(cols)!=len(pc): bad+=1; print('MISMATCH',q['id'],'\n sql',e,'\n pd ',p)
            q['expected']={'cols':cols,'rows':[[norm_val(x) for x in r] for r in rows]}; q['expected_sorted']=e
        out.append(q); continue
    if q['part'] in 'AO' or (q['part']=='W' and q['kind']=='sql'):
        if q['part']=='O': q['kind']='predict'
        cols,rows=run_sql(q) if q['sql'] else (None,None)
        last_secs=0
        pc,pr=run_pd(q['pandas'],q['tables']) if q['pandas'] else (cols,rows)
        if cols is None: cols,rows=pc,pr
        if q.get('max_secs') and last_secs>q['max_secs']*0.5: bad+=1; print('SLOWREF',q['id'],last_secs)
        e=norm6(rows,q['ordered']); p=norm6(pr,q['ordered'])
        ok = e==p and len(cols)==len(pc)
        if not ok:
            bad+=1; print('MISMATCH',q['id'],'\n sql',e,'\n pd ',p)
        if q['part']!='O' and q['sql'] and q['pandas'] and [str(c).lower() for c in cols]!=[str(c).lower() for c in pc]: print('NAMES',q['id'],cols,pc); NAMEBAD.append(q['id'])
        q['expected']={'cols':cols,'rows':[[norm_full(x) for x in r] for r in rows]}
        q['expected_sorted']=[[norm_full(x) for x in r] for r in (rows if q['ordered'] else sorted(rows,key=lambda r: json.dumps([norm_full(x) for x in r])))]
        q['tol']=max(tol_of(q),0.01) if q['part']=='O' else tol_of(q)
        q['alias_free']= q['part']=='O' or not all(f'`{c}`' in q['prompt'] for c in cols)
        # hidden dataset: same reference, new seeded rows with NULLs, ties, duplicates and boundary values
        if q['part']!='O' and q['sql'] and q['pandas'] and not q.get('perf') and not q.get('max_secs') and q['tables'] and all(not TABLES[n].get('gen_sql') and not TABLES[n].get('gen_py') for n in q['tables']):
            for attempt in range(6):
                try:
                    ov={n:perturb(n,f"{q['id']}|{n}|{attempt}") for n in q['tables']}
                    hc,hr=run_sql(q,ov); hpc,hpr=run_pd(q['pandas'],q['tables'],ov)
                except Exception as ex: HIDSKIP.append((q['id'],repr(ex)[:80])); break
                if not (norm6(hr,q['ordered'])==norm6(hpr,q['ordered']) and len(hc)==len(hpc)):
                    if attempt==5: HIDSKIP.append((q['id'],'sql!=pandas on hidden'))
                    continue
                if norm6(hr,q['ordered'])==e:   # a hidden set that gives the same answer proves nothing: reseed
                    if attempt==5: SAME.append(q['id'])
                    continue
                q['hidden']={'tables':ov,'expected':{'cols':hc,'rows':[[norm_full(x) for x in r] for r in hr]}}; HID.append(q['id']); break
        q['tables']=q['tables']
    else:
        ns={}
        buf=io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                if not q.get('needs'): exec(q['ref'],ns); exec(q['tests'],ns)
        except Exception as ex:
            bad+=1; print('PYFAIL',q['id'],repr(ex))
        # starter must NOT pass
        ns2={}
        try:
            exec(q['starter'],ns2); exec(q['tests'],ns2); bad+=1; print('STARTER PASSES',q['id'])
        except Exception: pass
    out.append(q)
from scale import S as SCALE
import random as _r2
def _unit():
    best=9
    for _ in range(3):
        t=time.perf_counter(); s=0
        for i in range(500000): s+=i
        best=min(best,time.perf_counter()-t)
    return best
UNIT=_unit(); SCALEBAD=0
for q in out:
    sp=SCALE.get(q['id'])
    if not sp or q['part']!='B': continue
    ns={}; exec(q['ref'],ns); exec('import random\nr=random.Random(7)\nN=%d\n'%sp['N']+sp['setup'],ns)
    t=time.perf_counter(); o=eval(sp['call'],ns); dt=time.perf_counter()-t
    val=eval(sp['norm'],{'out':o,'N':sp['N']}); ratio=dt/UNIT
    fac=sp['factor'] if sp['factor']<1 else max(sp["factor"],math.ceil(ratio*10))
    q['scale']=dict(sp,factor=fac,expected=json.dumps(val),ref_ratio=round(ratio,2))
    if fac>400: SCALEBAD+=1; print('SCALESLOW',q['id'],round(ratio,2),'limit',fac)
print('SCALED',sum(1 for q in out if q.get('scale')),'of',sum(1 for q in out if q['part']=='B'),'unit ms',round(UNIT*1000,1),'SCALESLOW',SCALEBAD)
print('questions',len(out),'bad',bad+bad_plan)
print('HIDDEN',len(HID),'identical-to-visible',len(SAME),'skipped',len(HIDSKIP),'NAMEBAD',len(NAMEBAD))
for x in HIDSKIP[:40]: print('HIDSKIP',x)
print('ALIASFREE',sum(1 for q in out if q.get('alias_free') and q['part'] in 'AW'))
for q in out:
    if q['part'] in 'AO' and q['id'][:3] in ('A11','A12'): print(q['id'],q['expected']['cols'],len(q['expected']['rows']),q['expected']['rows'][:3])
import lessons_all
DMAP={'D1':['diagnose','pct'],'D2':['abtest','hyp'],'D3':['incrementality','abtest'],'D4':['abtest','unitecon'],'D5':['leak','regress'],'D6':['pct','groupby'],'D7':['unitecon','diagnose'],'D8':['didcausal','abtest'],'D9':['forecast'],'D10':['dashboard'],'D11':['ltvattr','incrementality'],'D13':['unitecon','diagnose'],'D12':['diagnose'],'D14':['diagnose'],'D15':['diagnose']}
from lesson_engine import build_all
L=build_all()
PL={}
for ln in open('plans.txt'):
    ln=ln.strip()
    if ln:
        a=[x.strip() for x in ln.split('|')]; PL[a[0]]=a
for q in out:
    if q['part']=='D':
        q['lessons']=DMAP.get(q['topic'],[]); continue
    a=PL[q['id']]; q['lessons']=[x.strip() for x in a[1].split(',')]; q['plan']=[s.strip() for s in a[2].split(' ; ')]; q['check']=a[3]
for n,t in TABLES.items():
    if t.get('gen_sql'):
        c=mkdb([n]); t['rows']=[list(r) for r in c.execute(f'select * from {n} limit 8')]
for q in out:
    if q['part'] in 'BC' and q.get('tests'):
        for ln in q['tests'].split('\n'):
            m=re.match(r'assert\s+(.+?)\s*==\s*(.+)$',ln.strip())
            if m and '(' in m.group(1) and len(m.group(1))<70: q['example']={'call':m.group(1),'out':m.group(2)}; break
from difficulty import relabel
relabel(out)
data={'lessons':L,'tables':TABLES,'topics':{k:{'part':v[0],'title':v[1],'total':sum(1 for q in out if q['topic']==k),'concepts':v[3],'gotchas':v[4]} for k,v in TOPICS.items()},'questions':out}
json.dump(data,open('data.json','w'),ensure_ascii=False)
if bad: sys.exit(1)
