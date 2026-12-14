"""Regression harness: drives the REAL app (real graders, real engines) in headless Chromium.
 - every reference (sql, pandas, pg, python ref+tests, case compute parts) must be accepted
 - adversarial suite: hardcoded answers, wrong aliases, duplicate-row and float-boundary cases must be judged correctly
usage: python3 tools/verify.py [--site DIR] [--only PREFIX] [--no-adv] [--throttle N]"""
import json, sys, subprocess, time, os, argparse, threading, http.server, functools
from playwright.sync_api import sync_playwright
ap=argparse.ArgumentParser(); ap.add_argument('--site',default='pub'); ap.add_argument('--only',default=''); ap.add_argument('--no-adv',action='store_true'); ap.add_argument('--throttle',type=float,default=1); ap.add_argument('--show',action='store_true')
a=ap.parse_args()
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x,**k): pass
H=functools.partial(Q,directory=os.path.abspath(a.site))
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8777),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
D=json.load(open('data.json'))['questions']
bad=[]; n=0; t0=time.time()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1300,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.goto('http://127.0.0.1:8777/index.html'); pg.wait_for_timeout(1500)
    if a.throttle>1:
        c=pg.context.new_cdp_session(pg); c.send('Emulation.setCPUThrottlingRate',{'rate':a.throttle})
    def go(qid,mode,code,btn='#chkBtn'):
        pg.click('#expAll'); pg.evaluate("id=>document.querySelector('.qi[data-id=\"'+id+'\"]').click()",qid); pg.wait_for_timeout(250)
        if mode: pg.click('button.mode[data-m=%s]'%mode); pg.wait_for_timeout(200)
        pg.fill('#ed',code); pg.click(btn)
        pg.wait_for_function("()=>{const r=document.querySelector('#result');return r&&r.innerText&&!/Running/.test(r.innerText)}",timeout=180000)
        return pg.inner_text('#result')[:300].replace('\n',' | ')
    def expect(qid,mode,code,want_ok,why):
        # python-kind results start with 'All tests passed'
        global n; n+=1
        try:
            r=go(qid,mode,code)
            if a.show and not want_ok: print('NEG',qid,r[:170])
            ok=r.startswith('Correct') or r.startswith('All tests passed')
            if ok!=want_ok: bad.append((qid,why,r[:140]))
        except Exception as e: bad.append((qid,why,'EXC '+str(e)[:100]))
    for q in D:
        if a.only and not q['id'].startswith(a.only): continue
        k=q.get('kind')
        if k=='python':
            try:
                n+=1; r=go(q['id'],None,q['ref']); 
                if 'All tests passed' not in r and not (q.get('needs') and 'not available' in r): bad.append((q['id'],'python ref',r[:140]))
            except Exception as e: bad.append((q['id'],'python ref','EXC '+str(e)[:100]))
        elif k=='case' and q.get('sql'):
            expect(q['id'],'sql',q['sql'],True,'case sql ref'); expect(q['id'],'pandas',q['pandas'],True,'case pandas ref')
        elif q['part'] in ('A','W') and k!='predict':
            ms=q.get('modes') or ['sql','pandas']
            if 'sql' in ms: expect(q['id'],'sql' if len(ms)>1 else None,q['sql'],True,'sql ref')
            if 'pandas' in ms: expect(q['id'],'pandas' if len(ms)>1 else None,q['pandas'],True,'pandas ref')
            if 'postgres' in ms: expect(q['id'],'postgres',q['pg'],True,'pg ref')
    # ---- written cases: model answer + skeleton must count as solved; thin answers must not ----
    def case_flow(q, skel, ans, tick=True):
        pg.click('#expAll'); pg.evaluate("id=>document.querySelector('.qi[data-id=\"'+id+'\"]').click()",q['id']); pg.wait_for_timeout(200)
        pg.click('button.mode[data-m=case]'); pg.wait_for_timeout(150)
        pg.fill('#skel',skel); pg.fill('#ed',ans)
        pg.click('[data-r=key]'); pg.wait_for_timeout(150)
        if tick: pg.evaluate("()=>document.querySelectorAll('[data-rb]').forEach(c=>{ if(!c.checked) c.click(); })")
        pg.wait_for_timeout(150)
        return pg.evaluate("id=>document.querySelector('.qi[data-id=\"'+id+'\"] .tick').classList.contains('on')",q['id'])
    cases=[q for q in D if q.get('kind')=='case' and (not a.only or q['id'].startswith(a.only))]
    for k,q in enumerate(cases):
        n+=1
        try:
            pg.evaluate("()=>{localStorage.clear()}")
            heads=[f[0] for f in q['case']['framework']]
            ok=case_flow(q,'\n'.join(f'- {h}: what I would do here' for h in heads),' '.join(q['case']['model']))
            if not ok: bad.append((q['id'],'case model answer + skeleton must count as solved','not solved'))
            if k<12:
                pg.evaluate("()=>{localStorage.clear()}"); pg.reload(); pg.wait_for_timeout(700)
                if case_flow(q,'\n'.join(f'- {h}: what I would do here' for h in heads),'I think we should look at the data and decide soon.'): bad.append((q['id'],'ticking all rubric lines on a 12-word answer must NOT count','solved'))
                pg.evaluate("()=>{localStorage.clear()}"); pg.reload(); pg.wait_for_timeout(700)
                if case_flow(q,'- a\n- b','' + ' '.join(q['case']['model'])): bad.append((q['id'],'no real skeleton must NOT count','solved'))
        except Exception as e: bad.append((q['id'],'case flow','EXC '+str(e)[:100]))
        if k%10==9: pg.reload(); pg.wait_for_timeout(600)
    if not a.no_adv:
        # ---- adversarial suite ----
        lit=lambda v: 'NULL' if v is None else (repr(v) if not isinstance(v,str) else "'"+v.replace("'","''")+"'")
        sqlq=[q for q in D if q['part']=='A' and q.get('kind')=='sql' and q.get('sql') and not q.get('perf') and not q.get('max_secs') and (not a.only or q['id'].startswith(a.only))]
        md=lambda q:'sql' if len(q.get('modes') or [1,2])>1 else None
        # 1. hardcoded visible answer must FAIL (only questions that have a hidden dataset)
        for q in sqlq:
            e=q['expected']
            if q.get('hidden') and e['rows']:
                hard=' UNION ALL '.join('SELECT '+', '.join(f'{lit(v)} AS {c}' for v,c in zip(r,e['cols'])) for r in e['rows'])
                expect(q['id'],md(q),hard,False,'hardcoded visible answer must FAIL')
        # 2. wrong alias must FAIL where aliasing is not free
        named=[q for q in sqlq if not q.get('alias_free')]
        for q in named[:12]:
            cols=q['expected']['cols']
            ren="SELECT "+', '.join((f'{c} AS zz_{c}' if i==0 else c) for i,c in enumerate(cols))+f" FROM ({q['sql']}) AS _t"
            expect(q['id'],md(q),ren,False,'wrong alias must FAIL')
            expect(q['id'],md(q),f"SELECT * FROM ({q['sql']}) AS _t",True,'wrapped query with the same names must PASS')
        # 3. doubled rows must FAIL (rows are a multiset)
        for q in [x for x in sqlq if x['expected']['rows']][:8]:
            expect(q['id'],md(q),f"SELECT * FROM ({q['sql']}) UNION ALL SELECT * FROM ({q['sql']})",False,'duplicated rows must FAIL')
        # 4. float-boundary: A8-35 customer 4 sits at exactly 80%
        if not a.only or 'A8-35'.startswith(a.only):
            expect('A8-35','sql',"WITH c AS (SELECT customer_id, revenue, 1.0*SUM(revenue) OVER (ORDER BY revenue DESC) / SUM(revenue) OVER () AS cum FROM cust_rev) SELECT customer_id, revenue, ROUND(cum,2) AS cum_share FROM c WHERE cum - 1.0*revenue/(SELECT SUM(revenue) FROM cust_rev) < 0.80001",False,'including the customer at exactly 80% must FAIL')
            expect('A8-35','sql',"WITH c AS (SELECT customer_id, revenue, SUM(revenue) OVER (ORDER BY revenue DESC, customer_id) AS cum, SUM(revenue) OVER () AS t FROM cust_rev) SELECT customer_id, revenue, ROUND(1.0*cum/t,2) AS cum_share FROM c WHERE (cum-revenue)*10 < 8*t",True,'integer-boundary solution must PASS')
    if not a.no_adv and not a.only or a.only.startswith('B'):
        BRUTE={
         'B1-1':"def two_sum(nums, target):\n    for i in range(len(nums)):\n        for j in range(i+1, len(nums)):\n            if nums[i]+nums[j]==target: return [i,j]\n",
         'B2-1':"def max_profit(prices):\n    best=0\n    for i in range(len(prices)):\n        for j in range(i+1,len(prices)):\n            best=max(best,prices[j]-prices[i])\n    return best\n",
         'B2-7':"def max_subarray(nums):\n    best=nums[0]\n    for i in range(len(nums)):\n        s=0\n        for j in range(i,len(nums)):\n            s+=nums[j]; best=max(best,s)\n    return best\n",
         'B1-4':"def longest_consecutive(nums):\n    best=0\n    for x in nums:\n        if x-1 not in set(nums):\n            y=x\n            while y+1 in set(nums): y+=1\n            best=max(best,y-x+1)\n    return best\n",
         'B3-13':"def search_rotated(nums, target):\n    return nums.index(target) if target in nums else -1\n",
         'B4-19':"def daily_temperatures(t):\n    out=[]\n    for i in range(len(t)):\n        d=0\n        for j in range(i+1,len(t)):\n            if t[j]>t[i]: d=j-i; break\n        out.append(d)\n    return out\n",
         'B6-25':"def climb_stairs(n):\n    return n if n<=2 else climb_stairs(n-1)+climb_stairs(n-2)\n",
         'B6-29':"def length_of_lis(a):\n    d=[1]*len(a)\n    for i in range(len(a)):\n        for j in range(i):\n            if a[j]<a[i]: d[i]=max(d[i],d[j]+1)\n    return max(d) if d else 0\n",
        }
        for qid,code in BRUTE.items():
            if a.only and not qid.startswith(a.only): continue
            expect(qid,None,code,False,'brute force must FAIL the large-input check')
    b.close()
print(f'checked {n} submissions in {time.time()-t0:.0f}s; failures: {len(bad)}')
for x in bad: print(' ',x)
print('page errors:',[e for e in errs if 'webrtc' not in e][:3])
sys.exit(1 if bad else 0)
