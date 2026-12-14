import random, itertools, re, json, io, csv, copy
from content import QUESTIONS
Q={q['id']:q for q in QUESTIONS}
ALT={}
ALT['B2-45']='''
def max_sliding_window(nums,k):
    return [max(nums[i:i+k]) for i in range(0,len(nums)-k+1)] if k<=len(nums) else []
'''
ALT['B6-33']='''
import itertools
def permutations(nums):
    return [list(p) for p in itertools.permutations(nums)]
'''
ALT['B6-34']='''
def combination_sum(candidates,target):
    cs=sorted(candidates); res=[]
    def go(rem,i,p):
        if rem==0: res.append(p); return
        if i==len(cs) or rem<0: return
        go(rem-cs[i],i,p+[cs[i]]); go(rem,i+1,p)
    go(target,0,[]); return res
'''
ALT['B6-35']='''
from functools import lru_cache
def num_decodings(s):
    @lru_cache(None)
    def f(i):
        if i==len(s): return 1
        if s[i]=='0': return 0
        r=f(i+1)
        if i+1<len(s) and int(s[i:i+2])<=26: r+=f(i+2)
        return r
    return f(0) if s else 0
'''
ALT['C4-13']='''
def one_hot(values,vocab):
    return [[int(v==c) for c in vocab] for v in values]
'''
ALT['C4-14']='''
import numpy as np
def target_encode_cv(cats,y,folds):
    out=[0]*len(cats)
    for f in folds:
        tr=[i for i in range(len(cats)) if i not in f]
        g=np.mean([y[i] for i in tr])
        for i in f:
            v=[y[j] for j in tr if cats[j]==cats[i]]
            out[i]=round(float(np.mean(v)) if v else float(g),4)
    return out
'''
ALT['C6-34']='''
def best_stump(x,y):
    xs=sorted(set(x))
    if len(xs)<2: return None
    n=len(y); best=None
    for t in [(a+b)/2 for a,b in zip(xs,xs[1:])]:
        L=[b for a,b in zip(x,y) if a<=t]; R=[b for a,b in zip(x,y) if a>t]
        g=lambda s: 1-(sum(s)/len(s))**2-(1-sum(s)/len(s))**2
        w=(len(L)*g(L)+len(R)*g(R))/n
        if best is None or w<best[1]-1e-12: best=(t,w)
    return (best[0],round(best[1],4))
'''
ALT['W11-6']='''
import json
def flatten_json(s):
    def f(o,p=''):
        r={}
        for k,v in o.items():
            kk=f'{p}.{k}' if p else k
            if isinstance(v,dict): r.update(f(v,kk))
            else: r[kk]=v
        return r
    return f(json.loads(s))
'''
ALT['W11-7']='''
import re
def extract_dates(text):
    return [tuple(map(int,m)) for m in re.findall(r"\\b(\\d{4})-(0[1-9]|1[0-2])-(0[1-9]|[12]\\d|3[01])\\b",text)]
'''
ALT['W11-8']='''
import re
def mask_phone(text):
    return re.sub(r"(?<![0-9])([0-9]{6})([0-9]{4})(?![0-9])",lambda m:"XXXXXX"+m.group(2),text)
'''
ALT['W11-9']='''
import csv
from collections import defaultdict
def total_by_category(f):
    t=defaultdict(float)
    for r in csv.reader(f):
        if r==['category','amount']: continue
        try: t[r[0]]+=float(r[1])
        except (ValueError,IndexError): pass
    return {k:round(v,2) for k,v in t.items()}
'''
ALT['W11-10']='''
import copy
def safe_update(config,changes):
    return {**copy.deepcopy(config),**copy.deepcopy(changes)}
'''
ALT['W11-3']='''
def chunked(iterable,n):
    if n<=0: raise ValueError
    buf=[]
    for x in iterable:
        buf.append(x)
        if len(buf)==n: yield buf; buf=[]
    if buf: yield buf
'''
bad=0
for k,code in ALT.items():
    ns={}
    try: exec(code,ns); exec(Q[k]['tests'],ns)
    except BaseException as e: bad+=1; print('ALT FAIL',k,repr(e)[:200])
# fuzz vs ref
def load(k,code):
    ns={}; exec(code,ns); return ns[Q[k]['func']]
random.seed(1)
for k in ['B2-45','B6-35','C6-34','B6-34','C4-14']:
    a=load(k,Q[k]['ref']); b=load(k,ALT[k])
    for _ in range(300):
        if k=='B2-45':
            n=random.randint(1,12); xs=[random.randint(-5,9) for _ in range(n)]; kk=random.randint(1,n); args=(xs,kk)
        elif k=='B6-35': args=(''.join(random.choice('0123456789') for _ in range(random.randint(0,12))),)
        elif k=='C6-34':
            n=random.randint(2,10); args=([random.randint(0,6) for _ in range(n)],[random.randint(0,1) for _ in range(n)])
        elif k=='B6-34': args=(random.sample(range(1,9),random.randint(1,4)),random.randint(1,14))
        else:
            n=random.randint(4,10); idx=list(range(n)); random.shuffle(idx); h=random.randint(1,n-1)
            args=([random.choice('abc') for _ in range(n)],[random.randint(0,1) for _ in range(n)],[idx[:h],idx[h:]])
        ra,rb=a(*args),b(*args)
        if k=='B6-34': ra,rb=sorted(ra),sorted(rb)
        if k=='C6-34' and ra!=rb: 
            if ra and rb and ra[0]!=rb[0]: bad+=1; print('FUZZ',k,args,ra,rb); break
            elif ra is None or rb is None: bad+=1; print('FUZZ',k,args,ra,rb); break
            continue
        if ra!=rb: bad+=1; print('FUZZ',k,args,ra,rb); break
print('alt/fuzz bad',bad)
