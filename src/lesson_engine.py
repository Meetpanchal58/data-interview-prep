import sqlite3, io, ast, contextlib, math, traceback
import pandas as pd, numpy as np
LS = {}
def lesson(id, t, idea, tables=None, sql=None, py=None, cls=None, bad=None, kind='sqlpd', where=None):
    LS[id] = dict(id=id, t=t, idea=idea, tables=tables or {}, sql=sql or [], py=py or [], cls=cls, bad=bad or [], kind=kind, where=where or '')

def fmt_rows(cols, rows):
    def f(v):
        if v is None or (isinstance(v,float) and math.isnan(v)): return 'NULL'
        if isinstance(v,float): return ('%.4f'%v).rstrip('0').rstrip('.')
        return str(v)
    R=[[f(v) for v in r] for r in rows]; w=[max([len(str(c))]+[len(r[i]) for r in R]) for i,c in enumerate(cols)]
    line=lambda r:'  '.join(x.ljust(w[i]) for i,x in enumerate(r)).rstrip()
    return '\n'.join([line([str(c) for c in cols]),line(['-'*x for x in w])]+[line(r) for r in R])

def mkdb(tables):
    c=sqlite3.connect(':memory:')
    for n,(cols,rows) in tables.items():
        c.execute(f'create table {n}({",".join(cols)})')
        c.executemany(f'insert into {n} values({",".join("?"*len(cols))})',rows)
    return c
def run_sql(tables, code):
    c=mkdb(tables); cur=None
    for s in [x for x in code.split(';\n') if x.strip()] if ';\n' in code else [code]:
        cur=c.execute(s.strip().rstrip(';'))
    if cur.description is None: return None,None
    cols=[d[0] for d in cur.description]; return cols,[list(r) for r in cur.fetchall()]
def norm(v):
    if v is None: return None
    if isinstance(v,(float,np.floating)):
        return None if math.isnan(v) else round(float(v),4)
    if isinstance(v,(int,np.integer)): return round(float(v),4)
    if isinstance(v,(pd.Timestamp,)): return str(v)
    return v
def run_pd(tables, code):
    ns={'pd':pd,'np':np}
    for n,(cols,rows) in tables.items(): ns[n]=pd.DataFrame(rows,columns=cols)
    tree=ast.parse(code); last=None
    if tree.body and isinstance(tree.body[-1],ast.Expr):
        last=ast.Expression(tree.body.pop().value)
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(tree,'<l>','exec'),ns)
        val=eval(compile(last,'<l>','eval'),ns) if last else None
    return ns,val,buf.getvalue()
def pd_to_rows(val):
    if isinstance(val,pd.Series): val=val.reset_index() if val.index.name or isinstance(val.index,pd.MultiIndex) or not isinstance(val.index,pd.RangeIndex) else val.to_frame()
    if isinstance(val,pd.DataFrame):
        return [str(c) for c in val.columns],[[norm(x) for x in r] for r in val.itertuples(index=False)]
    return ['value'],[[norm(val)]]
def show_pd(val,out):
    if val is None: return out.rstrip()
    if isinstance(val,(pd.DataFrame,pd.Series)):
        cols,rows=pd_to_rows(val); return fmt_rows(cols,rows)
    s=out.rstrip()+('\n' if out.strip() else '')+repr(val.item() if hasattr(val,'item') else val)
    return s.strip()
def clean(v):
    if isinstance(v,np.generic): return v.item()
    if isinstance(v,tuple): return tuple(clean(x) for x in v)
    if isinstance(v,list): return [clean(x) for x in v]
    if isinstance(v,dict): return {clean(k):clean(x) for k,x in v.items()}
    return v
def run_py(ns,code):
    tree=ast.parse(code); last=None
    if tree.body and isinstance(tree.body[-1],ast.Expr): last=ast.Expression(tree.body.pop().value)
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(tree,'<l>','exec'),ns)
        val=eval(compile(last,'<l>','eval'),ns) if last is not None else None
    s=buf.getvalue().rstrip()
    if val is not None: s=(s+'\n' if s else '')+repr(clean(val))
    return s

def process(l):
    o=dict(id=l['id'],t=l['t'],idea=l['idea'],bad=l['bad'],kind=l['kind'],where=l['where'])
    o['tables']=[dict(name=n,cols=c,rows=r) for n,(c,r) in l['tables'].items()]
    T=l['tables']
    if l['kind']=='sqlpd':
        o['sql']=[]; o['py']=[]
        for cap,code in l['sql']:
            if cap.startswith('~'): o['sql'].append(dict(cap=cap[1:],code=code,out='')); continue
            try: cols,rows=run_sql(T,code)
            except Exception as e: raise SystemExit(f"LESSON {l['id']} SQL fail: {code}\n{e}")
            o['sql'].append(dict(cap=cap,code=code,out=fmt_rows(cols,rows) if cols else ''))
        for cap,code in l['py']:
            if cap.startswith('~'): o['py'].append(dict(cap=cap[1:],code=code,out='')); continue
            try: ns,val,out=run_pd(T,code)
            except Exception as e: raise SystemExit(f"LESSON {l['id']} PD fail: {code}\n{traceback.format_exc()}")
            o['py'].append(dict(cap=cap,code=code,out=show_pd(val,out)))
        c=l['cls']
        cols,rows=run_sql(T,c['sql']); ns,val,out=run_pd(T,c['py']); pc,pr=pd_to_rows(val)
        a=sorted(map(str,[[norm(x) for x in r] for r in rows])); b=sorted(map(str,pr))
        if a!=b: raise SystemExit(f"LESSON {l['id']} class SQL!=pandas\n{a}\n{b}")
        o['cls']=dict(problem=c['problem'],sql=c['sql'],py=c['py'],walk=c['walk'],out=fmt_rows(cols,rows),tables=c.get('tables'))
    else:
        ns={'pd':pd,'np':np}; o['py']=[]
        for cap,code in l['py']:
            if cap.startswith('~'): o['py'].append(dict(cap=cap[1:],code=code,out='')); continue
            try: out=run_py(ns,code)
            except Exception as e: raise SystemExit(f"LESSON {l['id']} PY fail: {code}\n{traceback.format_exc()}")
            o['py'].append(dict(cap=cap,code=code,out=out))
        c=l['cls']; ns2={'pd':pd,'np':np}
        out=run_py(ns2,c['py']); o['cls']=dict(problem=c['problem'],py=c['py'],walk=c['walk'],out=out)
    return o
def build_all():
    return {k:process(v) for k,v in LS.items()}
