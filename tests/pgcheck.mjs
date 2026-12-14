import {PGlite} from '@electric-sql/pglite';
import fs from 'fs';
const D=JSON.parse(fs.readFileSync('/home/claude/prepapp/data.json','utf8'));
const tpl=fs.readFileSync('/home/claude/prepapp/template.html','utf8');
const nv=eval('('+tpl.match(/function nv\([^\n]*\n?/)[0].replace(/^function nv/,'function')+')');
const norm=(rows)=>rows.map(r=>r.map(nv));
function conv(v){ if(v===null||v===undefined) return null; if(typeof v==='bigint') return Number(v); if(v instanceof Date){ const s=v.toISOString(); return s.endsWith('T00:00:00.000Z')?s.slice(0,10):s; } if(typeof v==='string'&&/^-?\d+(\.\d+)?$/.test(v)&&false) return Number(v); return v; }
const bad=[];
for(const q of D.questions){ if(!q.pg) continue;
  const db=new PGlite();
  for(const n of q.tables){ const t=D.tables[n]; await db.exec(`CREATE TABLE ${n} (${t.cols.map(c=>c.name+' '+c.type).join(', ')})`); for(const r of t.rows){ await db.query(`INSERT INTO ${n} VALUES (${t.cols.map((_,i)=>'$'+(i+1)).join(',')})`, r); } }
  const res=await db.query(q.pg,[],{rowMode:'array'});
  const got=norm(res.rows.map(r=>r.map(conv))), exp=norm(q.expected.rows);
  const a=JSON.stringify(q.ordered?got:got.sort()), b=JSON.stringify(q.ordered?exp:exp.sort());
  const types=res.fields.map(f=>f.dataTypeID).join(',');
  if(a!==b) bad.push([q.id,a.slice(0,160),b.slice(0,160),types]); else console.log('ok',q.id,types);
}
console.log('bad',JSON.stringify(bad,null,1));
