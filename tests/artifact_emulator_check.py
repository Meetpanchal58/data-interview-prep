import json,subprocess,os,sys
from playwright.sync_api import sync_playwright
os.environ.setdefault("NO_PROXY","127.0.0.1,localhost")
for n in ("NODE_OPTIONS","NODE_PATH","NODE_COMPILE_CACHE","PLAYWRIGHT_NODEJS_PATH"): os.environ.pop(n,None)
sv=subprocess.Popen(["/usr/local/bin/frame-emulator","serve","/home/claude/prepapp/pub","--shell-dir","/opt/frame-emulator/sets/3db8b104e0016e55520dc8c7977302edffe941bdbd96c71ed4a09e76c936d518/shell","--runtime-dir","/opt/frame-emulator/sets/3db8b104e0016e55520dc8c7977302edffe941bdbd96c71ed4a09e76c936d518/runtime"],stdout=subprocess.PIPE,text=True)
try:
    ready=json.loads(sv.stdout.readline()); print(ready.get('error') or 'started')
    with sync_playwright() as pw:
        b=pw.chromium.connect_over_cdp(ready['cdp']); pg=b.contexts[0].new_page(); errs=[]
        pg.on('console',lambda m: m.type=='error' and errs.append(m.text[:900]))
        pg.on('pageerror',lambda e: errs.append('uncaught '+str(e)[:200]))
        pg.goto(ready['shellUrl']); pg.wait_for_timeout(4000)
        fr=next((f for f in pg.frames if f.url.startswith(ready['contentOrigin']+'/_f/')),None)
        print('frame',bool(fr))
        d=json.load(open('/home/claude/prepapp/data.json'))['questions']
        d=[q for q in d if q['kind']=='case' or q['id'].startswith('A13') or q['id'] in ('A1-1','A2-4','B1-1','C1-4','W1-1','A11-50','A12-58','C8-2')]
        Qd={q['id']:q for q in d}
        def go(qid,mode,code,btn='#runBtn'):
            fr.click('#expAll'); fr.evaluate("id=>document.querySelector('.qi[data-id=\\\"'+id+'\\\"]').click()",qid); pg.wait_for_timeout(500)
            if mode: fr.click('button.mode[data-m=%s]'%mode); pg.wait_for_timeout(300)
            fr.fill('#ed',code); fr.click(btn)
            fr.wait_for_function("()=>{const r=document.querySelector('#result');return r&&r.innerText&&!/Running/.test(r.innerText)}",timeout=120000)
            return fr.inner_text('#result')[:160].replace('\n',' | ')
        r=[]; bad=[]
        for q in d:
            try:
                if q['kind']=='python': res=go(q['id'],None,q['ref'],'#chkBtn'); ok='All tests passed' in res
                elif q['kind']=='case':
                    fr.click('#expAll'); fr.evaluate("id=>document.querySelector('.qi[data-id=\\\"'+id+'\\\"]').click()",q['id']); pg.wait_for_timeout(400)
                    fr.click('[data-r=work]'); pg.wait_for_timeout(200); fr.click('[data-m=case]') if fr.locator('[data-m=case]').count() else None; fr.fill('#ed',' '.join(q['case']['model'])); pg.wait_for_timeout(200)
                    fr.click('[data-r=key]'); pg.wait_for_timeout(300)
                    fr.evaluate("()=>document.querySelectorAll('[data-rb]').forEach(c=>c.click())"); pg.wait_for_timeout(300)
                    res=fr.inner_text('#rbN')
                    if q.get('sql'):
                        r1=go(q['id'],'sql',q['sql'],'#chkBtn'); r2=go(q['id'],'pandas',q['pandas'],'#chkBtn')
                        if not(r1.startswith('Correct') and r2.startswith('Correct')): bad.append((q['id'],'case compute '+r1[:60]+' // '+r2[:60]))
                    fr.click('#expAll'); fr.evaluate("id=>document.querySelector('.qi[data-id=\\\"'+id+'\\\"]').click()",q['id']); pg.wait_for_timeout(400); fr.click('[data-r=key]'); pg.wait_for_timeout(300)
                    ok=('%d/%d'%(len(q['case']['rubric']),len(q['case']['rubric']))) in res and fr.evaluate("id=>document.querySelector('.qi[data-id=\\\"'+id+'\\\"] .tick').classList.contains('on')",q['id'])
                elif q['part'] in ('A','W'):
                    ms=q.get('modes') or ['sql','pandas']; ok=True; res=''
                    if 'sql' in ms:
                        res=go(q['id'],'sql' if len(ms)>1 else None,q['sql'],'#chkBtn'); ok=res.startswith('Correct')
                    if 'postgres' in ms:
                        res3=go(q['id'],'postgres',q['pg'],'#chkBtn'); ok=ok and res3.startswith('Correct'); res=res+' // '+res3
                    if 'pandas' in ms:
                        res2=go(q['id'],'pandas' if len(ms)>1 else None,q['pandas'],'#chkBtn'); ok=ok and res2.startswith('Correct'); res=res+' // '+res2
                else: continue
                if not ok: bad.append((q['id'],res[:150]))
            except Exception as e: bad.append((q['id'],'EXC '+str(e)[:100]))
        neg=[]
        t1=go('A11-51',None,'CREATE INDEX i2 ON big_orders(order_date, customer_id)','#chkBtn'); neg.append(t1[:90])
        t2=go('A12-57',None,"result = big_orders.assign(net=big_orders.apply(lambda r: r.amount-(r.amount*(15 if r.amount>=7000 else 10 if r.amount>=4000 else 0))//100, axis=1)).groupby('status',as_index=False).net.sum().rename(columns={'net':'net_revenue'})",'#chkBtn'); neg.append(t2[:90])
        t3=go('A11-53',None,"SELECT COUNT(*) AS orders, SUM(amount) AS revenue FROM big_orders WHERE strftime('%Y-%m', order_date) = '2023-03'",'#chkBtn'); neg.append(t3[:90])
        print('NEG',neg)
        r=bad or 'ALL OK'
        print(r); print([e for e in errs if 'webrtc' not in e][:3])
finally:
    sv.terminate()
