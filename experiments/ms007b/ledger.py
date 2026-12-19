"""Offline reconstruction of deliveries, call accounting and exposure."""
import json, re
from pathlib import Path
from packets import config, render, workloads, reference
from knowledge import compressed

def read(p):
    return json.loads(p.read_text())

def calls():
    for d in Path('pilot').glob('*/*/*/result.json'):
        stage,arm,name=d.parts[-2:-5:-1]
        folder=d.parent
        inputs=workloads[name]
        prior=rows=None
        if stage=='review':
            prior=read(folder.parent/'predict/result.json')['text']
            raw=(folder.parents[1]/'java/raw.jsonl').read_bytes()
            assert raw==(folder.parents[1]/'java/repeat.jsonl').read_bytes()
            rows=[json.loads(x) for x in raw.splitlines()]
        body,trace=render(arm,inputs,prior,rows)
        meta=read(folder/'delivery.json')
        assert body==read(folder/'request.json') and trace==meta['trace']
        result=read(d)
        u=result['usage']
        i,v,t=[u[k+'TokenCount'] for k in ('prompt','candidates','thoughts')]
        assert i+v+t==u['totalTokenCount']
        yield dict(workload=name,arm=arm,stage=stage,finish=result['finish'],
                   start=meta['start'],seconds=result['seconds'],lookup_ns=meta['lookup_ns'],
                   count=read(folder/'count.json')['totalTokens'],input=i,visible=v,thinking=t,
                   usd=(i*1.5+(v+t)*7.5)/1e6)

def units(name,arm):
    ref,trace=reference(arm,workloads[name])
    target={*range(4,12),*range(14,19),20,23,26,27,28,29,33,36,51,55,56,58,59}
    if name=='fresh':
        target.update([37,42,52,57])
    omitted=None
    if arm in ('C1','C3'):
        ids=set(trace['lines']) if trace else set(range(1,60))
        ids-={1,2,3,12,13,21,22,24,53,54}
        relevant=len(target & ids)
        omitted=sorted(target-ids)
        count=len(ids)
    elif arm=='C2':
        sentences=re.split(r'\.\s+',compressed.strip())
        count=len(sentences)
        relevant=sum('T1-X2' not in s and (name=='fresh' or 'Q3' not in s) for s in sentences)
    elif arm=='B':
        count,relevant=3,2 if name=='historical' else 3
    else:
        count=relevant=0
    return dict(bytes=len((ref or '').encode()),units=count,relevant=relevant,missing_lines=omitted)

if __name__=='__main__':
    rows=sorted(calls(),key=lambda r:r['start'])
    for arm in config['arms']:
        group=[r for r in rows if r['arm']==arm]
        assert len(group)<=4 and sum(r['input'] for r in group)<=40000
        assert sum(r['usd'] for r in group)<=.45000001
    for row in rows:
        print(json.dumps(dict(row,delivery=units(row['workload'],row['arm']))))
