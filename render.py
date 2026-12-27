"""Render narration jobs with Kokoro. Usage: render.py SHARD TOTAL"""
import json,re,sys,os,multiprocessing as mp
import numpy as np, soundfile as sf
VOICE,SPEED='af_heart',0.77
K=None
def init():
    global K
    import onnxruntime as ort
    from kokoro_onnx import Kokoro
    so=ort.SessionOptions(); so.intra_op_num_threads=1; so.inter_op_num_threads=1
    K=Kokoro.from_session(ort.InferenceSession('kokoro-v1.0.onnx',so,providers=['CPUExecutionProvider']),'voices-v1.0.bin')
def render(job):
    parts=[p for p in re.split(r'(?<=[.?!])\s+(?=[A-Z0-9])',job['text']) if p.strip()]
    out=[]
    for n,p in enumerate(parts):
        a,sr=K.create(p,voice=VOICE,speed=SPEED,lang='en-us')
        nz=np.flatnonzero(np.abs(a)>0.008)
        if len(nz): a=a[max(0,nz[0]-int(.04*sr)):nz[-1]+int(.08*sr)]
        out.append(a)
        if n<len(parts)-1: out.append(np.zeros(int(.22*sr),dtype=a.dtype))
    sf.write(f"out/{job['key']}.ogg",np.concatenate(out),sr,format='OGG',subtype='OPUS')
if __name__=='__main__':
    shard,total=map(int,sys.argv[1:])
    jobs=json.load(open('jobs/jobs.json'))[shard::total]
    os.makedirs('out',exist_ok=True)
    with mp.Pool(os.cpu_count(),initializer=init) as pool:
        for _ in pool.imap_unordered(render,jobs): pass
    print('rendered',len(jobs))
