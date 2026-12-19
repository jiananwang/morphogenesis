"""Offline index of submitted editions, optional changes, and metered calls."""
from pathlib import Path
import json, hashlib, re

def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()

for p in sorted(Path('runs').glob('*/*/*/request.json')):
    req=json.loads(p.read_text())
    arm,task,role=p.parts[1:4]
    assert set(req)=={'contents','generationConfig'} and len(req['contents'])==1
    data=json.loads(req['contents'][0]['parts'][0]['text'].split('\n')[-1])
    if role in ('predict','review'):
        n=int(task[1:])
        ref=None
        if arm=='B':
            ref=[json.loads((Path('runs/B')/f'T{i}/feedback.json').read_text())['notes'] for i in range(1,n)]
        if arm=='C' and n>1:
            ref=json.loads((Path('runs/C')/f'T{n-1}/published.json').read_text())
        assert data['reference']==ref
    r=json.loads(p.with_name('result.json').read_text())
    u=r['usage']
    cost=(u['promptTokenCount']*1.5+(u['totalTokenCount']-u['promptTokenCount'])*7.5)/1e6
    row=dict(arm=arm,task=task,role=role,request=str(p),sha256=digest(p.read_text()),
             seconds=r['seconds'],usage=u,finish=r['finish'],usd=cost,
             maxOutputTokens=req['generationConfig']['maxOutputTokens'])
    if role.startswith('evolve'):
        s=r['text']
        row['process_proposals_only']=re.split('GAIN ',s.split('PROCESS')[-1])[0] if 'PROCESS' in s else None
        row['reflection']=[x for x in s.splitlines() if x.startswith(('AGAIN ','GAIN '))]
    print(json.dumps(row,ensure_ascii=False))
