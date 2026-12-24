"""One authorized MS007B run. Exclusive output. No retry."""
import json, hashlib, os, time, subprocess, traceback
from pathlib import Path
from urllib.request import build_opener, HTTPRedirectHandler, Request
from packets import render, workloads, config, reference

root = Path('pilot')
runner = Path('../exp-01-parity-dumbbell/runner')
model = config['model']
limits = config['per_arm']
staged = [json.loads(x) for x in Path('staging.jsonl').read_text().splitlines()]

def save(p, data):
    with p.open('x') as f:
        json.dump(data,f,ensure_ascii=False,indent=2)
        print(file=f)

def read(p):
    return json.loads(p.read_text())

class Direct(HTTPRedirectHandler):
    def redirect_request(self,*args):
        return None

def post(method, body):
    key = os.environ['GEMINI_API_KEY'].strip()
    raw = json.dumps(body,ensure_ascii=False).encode()
    assert key and key.encode() not in raw
    req = Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:{method}',
                  raw,{'x-goog-api-key':key,'Content-Type':'application/json'})
    with build_opener(Direct).open(req,timeout=limits['timeout_seconds']) as r:
        return json.load(r)

def java(d, inputs):
    p=d/'java'
    p.mkdir()
    src=p/'cases.jsonl'
    with src.open('x') as f:
        for k,v in inputs.items():
            print(json.dumps(dict(case_id=k,input=v)),file=f)
    cmd=['java','-cp','target/classes:target/dependency/*','research.morphogenesis.CsvParity',str(src.resolve())]
    save(p/'command.json',dict(argv=cmd,cwd=str(runner.resolve())))
    for name in ['raw','repeat']:
        with (p/(name+'.jsonl')).open('xb') as out,(p/(name+'.log')).open('xb') as err:
            code=subprocess.run(cmd,cwd=runner,stdout=out,stderr=err,timeout=30,
                                env={'PATH':'/usr/bin','LANG':'C.UTF-8'}).returncode
        save(p/(name+'.exit.json'),code)
        assert code==0
    raw=(p/'raw.jsonl').read_bytes()
    assert raw==(p/'repeat.jsonl').read_bytes()
    rows=[json.loads(x) for x in raw.splitlines()]
    assert [(r['case_id'],r['input']) for r in rows]==list(inputs.items())
    return rows

def invoke(d, arm, stage, inputs, rows):
    p=d/arm/stage
    p.mkdir(parents=True)
    start=time.time()
    prior=read(d/arm/'predict/result.json')['text'] if rows else None
    t=time.perf_counter_ns()
    ref,trace=reference(arm,inputs)
    ns=time.perf_counter_ns()-t
    body,actual=render(arm,inputs,prior,rows)
    spec=next(x for x in staged if x['arm']==arm and x['workload']==d.name)
    assert actual==trace==spec['trace']
    if not rows:
        assert hashlib.sha256(json.dumps(body,ensure_ascii=False).encode()).hexdigest()==spec['prediction_sha256']
    save(p/'request.json',body)
    save(p/'delivery.json',dict(start=start,lookup_ns=ns,trace=trace,bytes=len((ref or '').encode())))
    used=[read(x) for x in root.glob(f'*/{arm}/*/result.json')]
    assert len(used)<4 and sum(x['seconds'] for x in used)+360<=1500
    count=post('countTokens',{'contents':body['contents']})
    save(p/'count.json',count)
    reserve=count['totalTokens']+1024
    assert reserve+sum(x['usage']['promptTokenCount'] for x in used)<=40000
    response=post('generateContent',body)
    c=(response.get('candidates') or [{}])[0]
    u=response.get('usageMetadata',{})
    value=''.join(x.get('text','') for x in c.get('content',{}).get('parts',[]) if not x.get('thought'))
    save(p/'result.json',dict(model=response.get('modelVersion'),responseId=response.get('responseId'),
         finish=c.get('finishReason'),usage=u,text=value,seconds=time.time()-start))
    print(d.name,arm,stage,c.get('finishReason'),u.get('totalTokenCount'),flush=True)
    assert c.get('finishReason')=='STOP' and value.strip() and response['modelVersion']==model
    assert u['serviceTier']=='standard' and u['promptTokenCount']<=reserve
    out=u['candidatesTokenCount']+u['thoughtsTokenCount']
    assert out<=13000 and u['totalTokenCount']==out+u['promptTokenCount']

def main():
    env=read(next((runner.parent/'runs').glob('round0-*/environment.json')))
    for jar in env['maven_project']['runtime_dependency_jars']:
        assert hashlib.sha256((runner/'target/dependency'/jar['file']).read_bytes()).hexdigest()==jar['sha256']
    for name,inputs in workloads.items():
        d=root/name
        for stage in ['predict','review']:
            rows=java(d,inputs) if stage=='review' else None
            for arm in config['arms'][::1 if name=='historical' else -1]:
                invoke(d,arm,stage,inputs,rows)
            subprocess.run(['git','add',str(d)],check=True)
            subprocess.run(['git','commit','-qm',f'Checkpoint MS007B {name} {stage}'],check=True)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    root.mkdir()
    try:
        main()
    except Exception:
        with (root/'failure.log').open('x') as log:
            traceback.print_exc(file=log)
        raise
