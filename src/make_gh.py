import json, shutil, os
SRC='/tmp/pyo/pyodide/'; PUB='/home/claude/prepapp/pub/'; OUT='/home/claude/data-interview-prep/'
for f in ('index.html',): shutil.copy(PUB+f, OUT+f)
os.makedirs(OUT+'py',exist_ok=True)
for f in os.listdir(PUB+'py'): shutil.copy(PUB+'py/'+f, OUT+'py/'+f)
lock=json.load(open(PUB+'py/pyodide-lock.json')); full=json.load(open(SRC+'pyodide-lock.json'))['packages']
for k in ('scikit-learn','scipy','joblib','threadpoolctl','openblas'):
    p=dict(full[k]); fn=p['file_name']; shutil.copy(SRC+fn, OUT+'py/'+fn+'.wasm'); p['file_name']=fn+'.wasm'; lock['packages'][k]=p
json.dump(lock,open(OUT+'py/pyodide-lock.json','w'))
print(sorted(lock['packages']))
