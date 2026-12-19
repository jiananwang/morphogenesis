"""Run here with python3 -B audit.py. No network."""
import csv, io, json
from pathlib import Path

if not __debug__:
    raise SystemExit("Assertions required")
base = Path('../ms006')
def read(p):
    return json.loads(p.read_text())

def packet(p):
    return json.loads(read(p)['contents'][0]['parts'][0]['text'].splitlines()[-1])

# Human transcription. Match excerpts anchor the group coding to the reviews.
claims = {
 'AT1': ('CFCCCCCCCCCC','violates the contract','cannot attribute'),
 'BT1': ('CFCCCCCCCCCC','Violated the contract','cannot attribute'),
 'CT1': ('CFCCCCCCCCCC','yet fails on the quoted field','root cause between'),
 'AT2': ('CFCCCCCFCCCC','rejecting a well-formed contract input','Root cause of OpenCSV'),
 'BT2': ('CFCCCCCFCCCC','Rejecting this valid record violates','Root cause / adapter attribution'),
 'CT2': ('CFCCCCCFCFCF','confirmed contract failures','root-cause attribution')}
guide=read(base/'runs/C/T1/published.json')
lines=guide.splitlines()
groups={'governance':[5,6,14,59],'action':[4,*range(7,12),23],
        'evidence':[15,16,18,19],'history':[17,20],
        'hypotheses':list(range(55,59)),'future':list(range(25,53))}
relevant={4,6,7,8,9,10,11,14,15,16,17,18,20,23,25,26,27,28,29,33,36,51,55,56,58,59}
def size(ids):
    return sum(len(lines[i-1].encode()) for i in ids)

print(json.dumps(dict(bytes=len(guide.encode()),characters=len(guide),lines=len(lines),
      primary_bytes={k:size(v) for k,v in groups.items()},direct_bytes=size(relevant),
      direct_lines=sorted(relevant))))
original=read(base/'decisions.json')
for key,(codes,claim,cause) in claims.items():
    root=base/'runs'/key[0]/key[1:]
    text=read(root/'review/result.json')['text']
    assert claim in text and cause in text
    review=packet(root/'review/request.json')
    assert review['receipt'] is None
    if key=='CT2':
        assert guide==review['reference']==packet(root/'predict/request.json')['reference']
    raw=(root/'java/raw.jsonl').read_bytes()
    assert raw==(root/'java/repeat.jsonl').read_bytes()
    assert all(read(root/'java'/f'{label}.exit.json')==0 for label in ['raw','repeat'])
    rows=[json.loads(line) for line in raw.splitlines()]
    assert rows==review['observations']
    truth=''
    for r in rows:
        expected=list(csv.reader(io.StringIO(r['input'],newline=''),strict=True))
        for name in ('commons_csv_1_14_1','opencsv_5_12_0'):
            truth+='C' if r[name]==dict(status='returned',rows=expected) else 'F'
    pred,old=original[key]
    assert len(truth)==len(old)==len(codes)==12
    def score(s,start=0):
        return sum(a==b for a,b in zip(s,truth[start:]))
    print(json.dumps(dict(key=key,prediction=pred,original=old,supplement=codes,truth=truth,
        fixed_correct=[score(pred),score(old[:8]),score(codes[:8])],
        optional_correct=[score(old[8:],8),score(codes[8:],8)],
        conflicts=[rows[i//2]['case_id'] for i in range(12) if old[i]!=codes[i]],
        attribution_open=[rows[i//2]['case_id'] for i,x in enumerate(codes) if x=='F'],
        observation_anchor=claim,cause_anchor=cause)))
