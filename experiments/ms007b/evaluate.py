"""Offline scoring of the operator's manual verdict transcriptions."""
import csv, io, json
from ledger import read, calls, Path, workloads, config

codes=read(Path('coding.json'))
ledger=list(calls())

def compare(code, truth):
    assert len(code)==len(truth) and set(code)<=set('PF?')
    pairs=list(zip(code,truth))
    return dict(correct=sum(a==b for a,b in pairs),total=len(truth),
                false_positive=pairs.count(('F','P')),compliant=truth.count('P'),
                false_negative=pairs.count(('P','F')),violations=truth.count('F'),
                abstain=code.count('?'))

for name,inputs in workloads.items():
    path=Path('pilot')/name/'java/raw.jsonl'
    if not path.exists():
        continue
    truth=''
    for line in path.read_text().splitlines():
        r=json.loads(line)
        assert inputs[r['case_id']]==r['input']
        expected=list(csv.reader(io.StringIO(r['input'],newline=''),strict=True))
        for lib in ['commons_csv_1_14_1','opencsv_5_12_0']:
            truth+='P' if r[lib]==dict(status='returned',rows=expected) else 'F'
    for arm in config['arms']:
        rr=[r for r in ledger if r['workload']==name and r['arm']==arm]
        result=dict(workload=name,arm=arm,truth=truth,calls=len(rr))
        for stage in ('predict','review'):
            code=codes[name][arm].get(stage)
            result[stage]=compare(code,truth) if code else None
        for field in ('input','visible','thinking','usd','seconds','lookup_ns'):
            result[field]=round(sum(r[field] for r in rr),8)
        print(json.dumps(result))
