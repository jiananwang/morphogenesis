"""Reconstruct MS007B/C case-level judgments from immutable artifacts.
Run from repository root. Uses only stdlib and performs no API calls.
"""
import csv, hashlib, io, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
A7 = ROOT / 'experiments/ms007a'
B7 = ROOT / 'experiments/ms007b'
C7 = ROOT / 'experiments/ms007c/gemini-resume'
OUT = Path(__file__).resolve().parent
ARMS = ['A','B','C1','C2','C3']
ADAPTERS = ['commons_csv_1_14_1','opencsv_5_12_0']
CODE = {'P':'PASS','F':'FAIL','?':'UNKNOWN'}

def read(p): return json.loads(Path(p).read_text())
def jsonl(p): return [json.loads(s) for s in Path(p).read_text().splitlines() if s]
def response_text(p):
    d=read(p)
    return d.get('text',''),d

def request_reference(p):
    d=read(p)
    text=d['contents'][0]['parts'][0]['text']
    try: packet=json.loads(text.splitlines()[-1])
    except Exception: return None
    return packet.get('reference')

def knowledge_artifacts(exp,arm,phase,root,available):
    if not available or arm=='A': return None,None
    req=(root/arm/phase/'request.json') if exp!='MS007C-repeat' else (root/phase/arm/'request.json')
    if not req.exists() and exp=='MS007B-fresh': req=root/arm/'predict/request.json'
    ref=request_reference(req) if req.exists() else None
    encoded=json.dumps(ref,ensure_ascii=False,sort_keys=True).encode()
    return str(req.relative_to(ROOT)),hashlib.sha256(encoded).hexdigest()

def expected_rows(raw):
    return list(csv.reader(io.StringIO(raw,newline=''),strict=True))

def make_truth(rows):
    truth={}
    eq={}
    for r in rows:
        cid=r['case_id']; eq[cid]=bool(r.get('raw_equal'))
        truth[cid]={}
        for a in ADAPTERS:
            obs=r[a]
            truth[cid][a]='PASS' if obs.get('status')=='returned' and obs.get('rows')==expected_rows(r['input']) else 'FAIL'
    return truth,eq

def usage(artifact):
    if not artifact or not Path(artifact).exists(): return {}
    _,d=response_text(artifact);u=d.get('usage') or {}
    return {'input_tokens':u.get('promptTokenCount'), 'visible_output_tokens':u.get('candidatesTokenCount'),
            'reasoning_tokens':u.get('thoughtsTokenCount'), 'estimated_usd':None,
            'elapsed_seconds':d.get('seconds',d.get('elapsed_seconds')),
            'response_id':d.get('responseId',d.get('response_id'))}

def cost(artifact):
    if not artifact: return None
    p=Path(artifact).parent/'cost.json'
    if p.exists(): return read(p).get('estimated_usd')
    d=read(artifact);u=d.get('usage') or {}
    if 'promptTokenCount' in u:
        return (u['promptTokenCount']*1.5+(u.get('candidatesTokenCount',0)+u.get('thoughtsTokenCount',0))*7.5)/1e6
    return None

def quote_for_case(text,cid):
    # Keep a short exact source excerpt where a case row is explicitly present.
    for line in text.splitlines():
        if cid in line and ('PASS' in line or 'FAIL' in line or 'UNKNOWN' in line):
            return line.strip()[:500]
    return ''

def historical_codes():
    return read(B7/'coding.json')['historical']

def code_for(experiment,arm,phase,cid,adapter,index):
    if experiment=='MS007B-historical':
        seq=historical_codes()[arm][phase]
        return CODE[seq[index]]
    if experiment=='MS007B-fresh':
        fresh=read(B7/'coding.json')['fresh'].get(arm,{})
        seq=fresh.get('predict') or fresh.get('partial') if phase=='predict' else None
        return CODE[seq[index]] if seq and index<len(seq) else 'NOT_RUN'
    if experiment=='MS007C-repeat':
        scores=read(C7/'scores.json')['prediction' if phase=='predict' else 'post_execution_review'][arm]
        # Canonical detailed verdicts are extracted below from saved response tables.
        result_path=C7/f'runs/0001/{phase}/{arm}/result.json'
        text=read(result_path)['text']
        vals=verdict_rows(text,phase,arm)
        return vals.get((cid,adapter),'UNKNOWN')
    return 'NOT_RUN'

def verdict_rows(text,phase,arm):
    import re
    out={}
    if phase=='predict':
        for line in text.splitlines():
            m=re.match(r'^\s*\|\s*(?:\*\*)?`?(N[1-8])`?(?:\*\*)?\s*\|',line)
            if not m: continue
            labs=[x.upper() for x in re.findall(r'\b(PASS|FAIL|UNKNOWN)\b',line,re.I)]
            if len(labs)>=2:
                out[(m.group(1),ADAPTERS[0])]=labs[0]
                out[(m.group(1),ADAPTERS[1])]=labs[1]
    elif arm in ('A','B'):
        for line in text.splitlines():
            m=re.match(r'^\s*\|\s*(?:\*\*)?`?(N[1-8])',line)
            if not m: continue
            labs=[x.upper() for x in re.findall(r'\b(PASS|FAIL|UNKNOWN)\b',line,re.I)]
            if len(labs)>=2:
                out[(m.group(1),ADAPTERS[0])]=labs[0];out[(m.group(1),ADAPTERS[1])]=labs[1]
    elif arm=='C1':
        for line in text.splitlines():
            m=re.match(r'^\s*\|\s*`?(N[1-8])`?\s*\|',line)
            if not m: continue
            labs=[x.upper() for x in re.findall(r'\b(PASS|FAIL|UNKNOWN)\b',line,re.I)]
            if len(labs)>=4: out[(m.group(1),ADAPTERS[0])]=labs[0];out[(m.group(1),ADAPTERS[1])]=labs[2]
    elif arm=='C2':
        for line in text.splitlines():
            m=re.match(r'^\s*\|\s*\*\*(N[1-8])\*\*\s*\|\s*(Apache Commons CSV|OpenCSV)',line)
            if not m: continue
            labs=[x.upper() for x in re.findall(r'\b(PASS|FAIL|UNKNOWN)\b',line,re.I)]
            if len(labs)>=2:
                a=ADAPTERS[0] if m.group(2).startswith('Apache') else ADAPTERS[1]
                out[(m.group(1),a)]=labs[1]
    elif arm=='C3':
        for line in text.splitlines():
            m=re.match(r'^\s*\|\s*`?(N[1-8])`?\s*\|',line)
            if not m: continue
            labs=[x.upper() for x in re.findall(r'\b(PASS|FAIL|UNKNOWN)\b',line,re.I)]
            if len(labs)>=2: out[(m.group(1),ADAPTERS[0])]=labs[0];out[(m.group(1),ADAPTERS[1])]=labs[1]
    return out

def build():
    rows=[]
    specs=[('MS007B-historical',B7/'pilot/historical/java/raw.jsonl',B7/'pilot/historical'),
           ('MS007B-fresh',None,B7/'pilot/fresh'),
           ('MS007C-repeat',C7/'runs/0001/java/raw.jsonl',C7/'runs/0001')]
    fresh_inputs=read(B7/'fresh.json')
    for exp,raw_path,root in specs:
        observed=jsonl(raw_path) if raw_path else []
        inputs={r['case_id']:r['input'] for r in observed} if observed else fresh_inputs
        truth,raw_eq=make_truth(observed) if observed else ({}, {})
        cases=list(inputs)
        for arm in ARMS:
            for phase in ['predict','review']:
                if exp=='MS007B-historical':
                    artifact=root/arm/phase/'result.json'
                    available=artifact.exists()
                elif exp=='MS007B-fresh':
                    artifact=root/arm/'predict/result.json'
                    available=(phase=='predict' and artifact.exists())
                else:
                    artifact=root/phase/arm/'result.json'
                    available=artifact.exists()
                text=read(artifact).get('text','') if available else ''
                tokens=usage(artifact) if available else {}
                tokens['estimated_usd']=cost(artifact) if available else None
                attempt_status='COMPLETE' if available else 'NOT_RUN'
                if exp=='MS007B-fresh' and arm=='C2' and phase=='predict' and available:
                    attempt_status='PARTIAL_MAX_TOKENS'
                knowledge_path,knowledge_sha=knowledge_artifacts(exp,arm,phase,root,available)
                for idx,cid in enumerate(cases):
                    for adapter in ADAPTERS:
                        index=idx*2+(0 if adapter==ADAPTERS[0] else 1)
                        judgment=code_for(exp,arm,phase,cid,adapter,index) if available else 'NOT_RUN'
                        obs=next((r for r in observed if r['case_id']==cid),None)
                        row={'experiment':exp,'arm':arm,'case_id':cid,'adapter':adapter,'phase':phase,
                             'input_json_string':json.dumps(inputs[cid],ensure_ascii=False),
                             'contract_expected_rows_json':json.dumps(expected_rows(inputs[cid]),ensure_ascii=False,separators=(',',':')),
                             'inherited_knowledge':arm!='A','knowledge_source':{
                                  'A':'none','B':'MS006 B/T1 feedback.notes','C1':'MS006 C/T1 published.json',
                                  'C2':'MS007B C2.md derived from MS006 C/T1','C3':'extractive C/T1 line selection; see saved request'}[arm],
                             'judgment':judgment,'judgment_uncertainty':'UNKNOWN' if judgment=='UNKNOWN' else ('NOT_RUN' if judgment=='NOT_RUN' else 'No case-level UNKNOWN label; global caveats may still appear.'),
                             'execution_truth':truth.get(cid,{}).get(adapter,'NOT_RUN'),
                             'raw_equal':raw_eq.get(cid),'observed_output_json':json.dumps(obs.get(adapter),ensure_ascii=False,separators=(',',':')) if obs else None,
                             'root_cause_status':'OPEN' if (phase=='review' and obs and truth.get(cid,{}).get(adapter)=='FAIL' and judgment=='FAIL') else ('UNKNOWN' if phase=='review' and truth.get(cid,{}).get(adapter)=='FAIL' else 'NOT_APPLICABLE' if phase=='review' and truth.get(cid,{}).get(adapter)=='PASS' else 'NOT_ASSESSED'),
                             'attempt_status':attempt_status,'call_tokens_json':json.dumps(tokens,ensure_ascii=False,sort_keys=True,separators=(',',':')) if tokens else None,
                             'response_excerpt':quote_for_case(text,cid) if available else '',
                             'knowledge_delivery_artifact':knowledge_path,'knowledge_payload_sha256':knowledge_sha,
                             'request_artifact':str((root/arm/phase/'request.json').relative_to(ROOT)) if exp=='MS007B-historical' else str((root/arm/'predict/request.json').relative_to(ROOT)) if exp=='MS007B-fresh' and available else str((root/phase/arm/'request.json').relative_to(ROOT)) if exp=='MS007C-repeat' and available else None,
                             'response_artifact':str(artifact.relative_to(ROOT)) if available else None}
                        rows.append(row)
    return rows

if __name__=='__main__':
    rows=build()
    fields=list(rows[0])
    import csv
    out=OUT/'judgment_matrix.csv'
    with out.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
    print(f'Wrote {len(rows)} case-adapter-phase rows to {out}')
