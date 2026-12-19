"""Build attribution and delivery analysis from saved prompts and outputs only."""
import csv, hashlib, json, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/ms007b'))
from packets import workloads, reference
from knowledge import full, notes
ARMS=['A','B','C1','C2','C3']; ADAPTERS=['commons_csv_1_14_1','opencsv_5_12_0']
B7=ROOT/'experiments/ms007b'; C7=ROOT/'experiments/ms007c/gemini-resume'; UNITS=json.loads((HERE/'knowledge_units.json').read_text())['units']
def read(p): return json.loads(Path(p).read_text())
def ref_from_request(p):
 t=read(p)['contents'][0]['parts'][0]['text']; return json.loads(t.splitlines()[-1]).get('reference')
def write_json(p,obj): Path(p).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

def deliveries():
 out=[]
 for exp, root, names in [('MS007B-historical',B7/'pilot', ['historical']),('MS007B-fresh',B7/'pilot',['fresh']),('MS007C-repeat',C7/'runs/0001',['fresh'])]:
  for workload in names:
   for arm in ARMS:
    phase='predict'
    if exp=='MS007B-historical': req=root/workload/arm/phase/'request.json'
    elif exp=='MS007B-fresh': req=root/workload/arm/phase/'request.json'
    else: req=root/phase/arm/'request.json'
    if not req.exists():
     out.append(dict(experiment=exp,workload=workload,arm=arm,status='NOT_RUN',request_artifact=None,knowledge_ids=[]));continue
    payload=ref_from_request(req)
    trace=None
    if arm=='C3':
     _,trace=reference('C3',workloads[workload])
    if arm=='A': ids=[]
    elif arm=='B': ids=[u['knowledge_id'] for u in UNITS if u['knowledge_id'].startswith('B-')]
    elif arm=='C1': ids=[u['knowledge_id'] for u in UNITS if u['knowledge_id'].startswith('C1-')]
    elif arm=='C2': ids=[u['knowledge_id'] for u in UNITS if u['knowledge_id'].startswith('C2-K')]
    else:
     lines=(trace or {}).get('lines',[])
     ids=[u['knowledge_id'] for u in UNITS if u['knowledge_id'].startswith('C1-') and any(int(x) in lines for x in re.findall(r'\d+',u['source_location']))]
    # C3 claims are exact selected C1 lines; retain the exact payload even where a unit is partial.
    raw=json.dumps(payload,ensure_ascii=False,sort_keys=True)
    out.append(dict(experiment=exp,workload=workload,arm=arm,status='DELIVERED',request_artifact=str(req.relative_to(ROOT)),
        payload_sha256=hashlib.sha256(raw.encode()).hexdigest(),payload_bytes=len((payload or '').encode()),knowledge_ids=ids,
        c3_trace=trace if arm=='C3' else None,exact_delivered_text=payload))
 write_json(HERE/'knowledge_deliveries.json',out)
 return out

def relevant(kid,cid,raw):
 if kid in ('C1-K13','C1-K14','C1-K15','C1-K16','C1-K18'): return False
 if kid in ('C1-K06','C1-K07','C1-K08','B-K03','C2-K02'):
  return ('\r\n' in raw and '"' in raw) or cid in ('T2-1','T2-2','T2-4','N1','N2')
 if kid in ('C1-K09','B-K02'):
  return '\\' in raw or '""' in raw or cid in ('T2-4','N4','N6')
 if kid in ('C1-K10',): return (',,' in raw or '""' in raw or raw.rstrip('\r\n').endswith(','))
 if kid in ('B-K01','C1-K01','C1-K02','C1-K03','C1-K04','C1-K05','C1-K11','C1-K12','C1-K17','C2-K01','C2-K03'): return True
 return False

def attribution(delivery_records):
 matrix=list(csv.DictReader((HERE/'judgment_matrix.csv').open(encoding='utf-8')))
 dmap={(x['experiment'],x['workload'],x['arm']):x for x in delivery_records}
 out=[]
 for row in matrix:
  if row['judgment'] in ('NOT_RUN',''): continue
  exp,arm,cid,adapter,phase=row['experiment'],row['arm'],row['case_id'],row['adapter'],row['phase']
  d=dmap.get((exp,'historical' if 'historical' in exp else 'fresh',arm),{})
  ids=d.get('knowledge_ids',[])
  if not ids: continue
  req=Path(row['knowledge_delivery_artifact'])
  ref=ref_from_request(ROOT/req) if not req.is_absolute() else ref_from_request(req)
  response_path=ROOT/row['response_artifact']
  text=read(response_path).get('text','')
  exact_quote=row['response_excerpt']
  for kid in ids:
   u=next(x for x in UNITS if x['knowledge_id']==kid)
   rel=relevant(kid,cid,json.loads(row['input_json_string']))
   if not rel: status='Not applicable'; evidence='Task feature does not match this unit scope.'
   elif row['judgment']=='UNKNOWN': status='UNKNOWN'; evidence=exact_quote or 'UNKNOWN label in cited response.'
   else:
    anchors=u.get('supporting_evidence',[])
    cited=[a for a in anchors if re.search(r'(?<![A-Za-z0-9])'+re.escape(a)+r'(?![A-Za-z0-9])',text)]
    tied=[line.strip() for line in text.splitlines() if cid in line and any(a in line for a in cited)]
    if tied: status='Strong evidence of application'; evidence=tied[0][:500]
    elif cited: status='Explicitly cited'; evidence=next((line.strip()[:500] for line in text.splitlines() if any(a in line for a in cited)),cited[0])
    else: status='Available but no observed application'; evidence='Delivered in request; no case-linked citation found in visible response. This does not show the model did not use it.'
   out.append({'experiment':exp,'arm':arm,'case_id':cid,'adapter':adapter,'phase':phase,'knowledge_id':kid,
      'attribution':status,'evidence_reference':row['knowledge_delivery_artifact']+'; '+row['response_artifact'],
      'observable_evidence':evidence,'causal_inference':'NOT_ESTABLISHED'})
 with (HERE/'attribution_matrix.csv').open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
 return out

if __name__=='__main__':
 d=deliveries();a=attribution(d);print('deliveries',len(d),'attribution rows',len(a))
