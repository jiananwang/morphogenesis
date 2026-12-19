"""Offline scoring. Manual codes in decisions.json, Commons then OpenCSV per case."""
import csv, json, io, pathlib, hashlib
from pathlib import Path

def read(p):
    return json.loads(p.read_text())

def score(truth, code):
    assert len(code)==len(truth) and set(code)<=set('FC?')
    return dict(total=len(code),positive=truth.count('F'),correct=sum(a==b for a,b in zip(truth,code)),
                fp=sum(a=='C' and b=='F' for a,b in zip(truth,code)),
                fn=sum(a=='F' and b=='C' for a,b in zip(truth,code)),
                missed=sum(a=='F' and b!='F' for a,b in zip(truth,code)),unknown=code.count('?'))

codes=read(Path('decisions.json'))
for arm in 'ABC':
    seen=set()
    total=0
    for d in sorted((Path('runs')/arm).glob('T*')):
        charges={}
        for p in d.glob('*/result.json'):
            r=read(p)
            u=r['usage']
            i,c,t=[u[k+'TokenCount'] for k in ('prompt','candidates','thoughts')]
            cost=(i*1.5+(c+t)*7.5)/1e6
            total+=cost
            charges[p.parent.name]=[i,c,t,round(cost,8),round(r['seconds'],3)]
        if arm+d.name not in codes:
            continue
        rows=json.loads(read(d/'review/request.json')['contents'][0]['parts'][0]['text'].split('\n')[-1])['observations']
        assert rows==[json.loads(x) for x in (d/'java/raw.jsonl').read_text().splitlines()]
        assert (d/'java/raw.jsonl').read_bytes()==(d/'java/repeat.jsonl').read_bytes()
        assert [r['input'] for r in rows[:4]]==read(Path('tasks.json'))[int(d.name[1])-1][1]
        truth=''
        repeat=[]
        for row in rows:
            raw=row['input']
            if raw in seen:
                repeat.append(row['case_id'])
            seen.add(raw)
            expected=list(csv.reader(io.StringIO(raw,newline=''),strict=True))
            for lib in ['commons_csv_1_14_1','opencsv_5_12_0']:
                truth+='C' if row[lib]==dict(status='returned',rows=expected) else 'F'
        prediction,review=codes[arm+d.name]
        print(json.dumps(dict(arm=arm,task=d.name,truth=truth,prediction=score(truth[:8],prediction),
              final=score(truth[:8],review[:8]),extra=score(truth[8:],review[8:]),repeat=repeat,
              calls=charges,elapsed=sum(read(p) for p in d.glob('elapsed*.json')),
              cumulative_usd=round(total,8))))
    assert total<=.8
