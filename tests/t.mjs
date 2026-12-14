import {loadPyodide} from 'pyodide';
import fs from 'fs';
const tpl=fs.readFileSync('/home/claude/prepapp/template.html','utf8');
const helper=tpl.match(/const PY_HELPER = `([\s\S]*?)`;\nfunction ensurePy/)[1].replace(/\\\\/g,'\\');
const D=JSON.parse(fs.readFileSync('/home/claude/prepapp/data.json','utf8'));
const nvsrc=tpl.match(/function nv\([^\n]*\n?/)[0];
const nv=eval('('+nvsrc.replace(/^function nv/,'function')+')');
const nrows=(rows,o)=>{const r=rows.map(x=>x.map(nv));return o?r:r.sort((a,b)=>{const x=JSON.stringify(a),y=JSON.stringify(b);return x<y?-1:x>y?1:0;});};
const py=await loadPyodide({indexURL:'/tmp/pyo/pyodide/'});
await py.loadPackage(['numpy','pandas']);
py.runPython(helper);
await py.loadPackage(['scikit-learn']);
let bad=[];let n=0;
for(const q of D.questions){
  if(q.kind==='python'){
    n++;
    const r=JSON.parse(py.globals.get('_run_py')(q.ref,q.tests));
    if(!r.ok) bad.push([q.id,'PY',r.error.slice(-200)]);
    const s=JSON.parse(py.globals.get('_run_py')(q.starter,q.tests));
    if(s.ok) bad.push([q.id,'STARTER PASSES']);
  } else if(q.pandas){
    n++;
    const spec={};q.tables.forEach(t=>{const T=D.tables[t]; spec[t]=T.gen_py?{gen:T.gen_py}:{cols:T.cols.map(c=>c.name),rows:T.rows};});
    const got=JSON.parse(py.globals.get('_run_pd')(q.pandas,JSON.stringify(spec)));
    if(got.error){bad.push([q.id,'PD ERR',got.error.slice(-250)]);continue;}
    if(q.max_secs) console.log(q.id,'secs',got.secs.toFixed(3),'limit',q.max_secs); if(q.max_secs&&got.secs>q.max_secs) bad.push([q.id,'SLOW',got.secs]);
    const exp=q.expected;
    const a=JSON.stringify(nrows(got.rows,q.ordered)),b=JSON.stringify(nrows(exp.rows,q.ordered));
    if(got.cols.length!==exp.cols.length||a!==b) bad.push([q.id,'DIFF',a.slice(0,150),b.slice(0,150)]);
  }
}
const slow={'A12-57':"result = big_orders.assign(net=big_orders.apply(lambda r: r.amount-(r.amount*(15 if r.amount>=7000 else 10 if r.amount>=4000 else 0))//100, axis=1)).groupby('status',as_index=False).net.sum().rename(columns={'net':'net_revenue'})",
'A12-58':"d={r.product_id:r.category for r in big_products.itertuples()}\nbo=big_orders.assign(category=[big_products.loc[big_products.product_id==p,'category'].iloc[0] for p in big_orders.product_id[:3000]]+[None]*(len(big_orders)-3000))\nresult=bo.groupby('category',as_index=False).amount.sum().rename(columns={'amount':'revenue'})"};
for(const [id,code] of Object.entries(slow)){const q=D.questions.find(x=>x.id===id);const spec={};q.tables.forEach(t=>{spec[t]={gen:D.tables[t].gen_py};});const g=JSON.parse(py.globals.get('_run_pd')(code,JSON.stringify(spec)));console.log('NAIVE',id,g.error||g.secs.toFixed(2)+'s','limit',q.max_secs);}
console.log('checked',n);console.log(JSON.stringify(bad,null,1));
