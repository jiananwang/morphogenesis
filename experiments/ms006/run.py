"""MS006 only. Run from here with python3 -B run.py TASK ARM."""
import csv, hashlib, io, json, os, re, subprocess, sys, time, traceback
from pathlib import Path
from urllib.request import Request, build_opener, HTTPRedirectHandler
from prompts import work, evolve

n, arm = int(sys.argv[1]), sys.argv[2]
assert __debug__ and 1 <= n <= 5 and arm in ('A','B','C')
root = Path('runs') / arm
taskdir = root / f'T{n}'
runner = Path('../exp-01-parity-dumbbell/runner')
model = 'gemini-helium'
start = time.monotonic()

def read(p):
    return json.loads(p.read_text())

def write(p, data):
    with p.open('x') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        print(file=f)

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

def post(method, body):
    key = os.environ['GEMINI_API_KEY'].strip()
    data = json.dumps(body).encode()
    assert key and key.encode() not in data
    req = Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:{method}',
                  data, {'Content-Type':'application/json','x-goog-api-key':key})
    with build_opener(NoRedirect).open(req, timeout=180) as response:
        return json.load(response)

def call(stage, prompt):
    p = taskdir / stage
    contents = [{'role':'user','parts':[{'text':prompt}]}]
    if p.exists():
        assert read(p/'request.json')['contents'] == contents
        result = read(p/'result.json')
    else:
        used = [read(x)['usage'] for x in root.glob('T*/*/result.json')]
        assert len(used) == len(list(root.glob('T*/*/count.json'))) < 20
        i = sum(x['promptTokenCount'] for x in used)
        o = sum(x['totalTokenCount']-x['promptTokenCount'] for x in used)
        assert sum(read(x) for x in root.glob('T*/elapsed*.json')) + time.monotonic()-start < 3240
        p.mkdir()
        write(p/'contents.json', contents)
        t = time.time()
        count = post('countTokens', {'contents':contents})
        write(p/'count.json', count)
        reserve = count['totalTokens']+1024
        cap = min(55000,180000-o,int((800000-1.5*(i+reserve)-7.5*o)//7.5))
        assert i+reserve <= 300000 and cap > 0
        body = dict(contents=contents,generationConfig=dict(maxOutputTokens=cap,
                    thinkingConfig=dict(thinkingLevel='HIGH')))
        write(p/'request.json',body)
        response = post('generateContent',body)
        c = response.get('candidates',[{}])[0]
        result = dict(model=response.get('modelVersion'),id=response.get('responseId'),
                      usage=response.get('usageMetadata'),finish=c.get('finishReason'),
                      start=t,seconds=time.time()-t,
                      text=''.join(x.get('text','') for x in c.get('content',{}).get('parts',[]) if not x.get('thought')))
        write(p/'result.json',result)
        print(arm,n,stage,result['finish'],result['usage']['totalTokenCount'],flush=True)
    u = result['usage']
    assert result['model']==model and result['finish']=='STOP' and u['serviceTier']=='standard'
    out = u['candidatesTokenCount']+u['thoughtsTokenCount']
    assert u['promptTokenCount']+out==u['totalTokenCount'] and out<=read(p/'request.json')['generationConfig']['maxOutputTokens']
    assert u['promptTokenCount']<=read(p/'count.json')['totalTokens']+1024
    if re.search(r'^\s*\x60{3}py', result['text'], re.M|re.I) and not (p/'receipt.json').exists():
        raise RuntimeError('inspect optional Python')
    return result['text'], read(p/'receipt.json') if (p/'receipt.json').exists() else None

def batch(cases):
    p = taskdir/'java'
    if not p.exists():
        p.mkdir()
        src = p/'cases.jsonl'
        with src.open('x') as f:
            for k,v in cases.items():
                print(json.dumps(dict(case_id=k,input=v)),file=f)
        cmd = ['java','-cp','target/classes:target/dependency/*','research.morphogenesis.CsvParity',str(src.resolve())]
        write(p/'argv.json',cmd)
        for label in ['raw','repeat']:
            with (p/(label+'.jsonl')).open('xb') as out, (p/(label+'.log')).open('xb') as err:
                code = subprocess.run(cmd,cwd=runner,env={'PATH':'/usr/bin','LANG':'C.UTF-8'},stdout=out,stderr=err,timeout=30).returncode
                write(p/(label+'.exit.json'),code)
                assert code == 0
    raw = (p/'raw.jsonl').read_bytes()
    assert raw == (p/'repeat.jsonl').read_bytes()
    rows = [json.loads(x) for x in raw.splitlines()]
    assert [(r['case_id'],r['input']) for r in rows]==list(cases.items())
    assert all('expected_rows' not in r for r in rows)
    return rows

def main():
    env = read(next((runner.parent/'runs').glob('round0-*/environment.json')))
    for jar in env['maven_project']['runtime_dependency_jars']:
        assert hashlib.sha256((runner/'target/dependency'/jar['file']).read_bytes()).hexdigest()==jar['sha256']
    history = [read(root/f'T{i}/feedback.json') for i in range(1,n)]
    ref = None
    if arm=='B':
        ref = [x['notes'] for x in history]
    if arm=='C' and history:
        ref = read(root/f'T{n-1}/published.json')
    title, inputs = read(Path('tasks.json'))[n-1]
    cases = {f'T{n}-{j}':v for j,v in enumerate(inputs,1)}
    task = dict(title=title,cases=cases.copy())
    proposal, receipt = call('predict',work(task,ref))
    probes = re.findall(r'\x60{3}(?:json)?\s*(\[.*?\])\s*\x60{3}',proposal,re.S|re.I)
    extra = sum([json.loads(x) for x in probes],[])
    blocked = {json.loads(x)['input'] for x in Path('../ms004/public.jsonl').read_text().splitlines()}
    assert not blocked.intersection(inputs) and len(extra)<=2
    for j,v in enumerate(extra,1):
        assert 0<len(v)<=150 and v not in blocked
        parsed = list(csv.reader(io.StringIO(v,newline=''),strict=True))
        assert parsed and all(row and all('\n' not in s and '\r' not in s for s in row) for row in parsed)
        cases[f'T{n}-X{j}']=v
    rows = batch(cases)
    feedback, check = call('review',work(task,ref,proposal,rows,receipt))
    notes = re.split(r'(?im)^[#* \t]*NOTES\b[*: \t]*',feedback)[-1].strip()
    assert notes and (arm!='B' or notes!=feedback.strip())
    item = dict(task=task,proposal=proposal,observations=rows,feedback=feedback,
                notes=notes,receipts=[receipt,check])
    if arm=='C':
        previous = check
        for depth in (1,2):
            decision, previous = call('evolve'+str(depth),evolve(history+[item],ref,
                                  None if depth==1 else decision,previous))
            if not re.search('AGAIN yes',decision,re.I) or depth==2:
                break
            if re.search('GAIN unknown',decision,re.I):
                raise RuntimeError('unknown gain')
        print('publication pending review')
    write(taskdir/'feedback.json',item)

taskdir.mkdir(parents=True,exist_ok=True)
attempt = len(list(taskdir.glob('elapsed*.json')))+1
try:
    main()
except Exception:
    with (taskdir/f'failure{attempt}.log').open('x') as log:
        traceback.print_exc(file=log)
    raise
finally:
    write(taskdir/f'elapsed{attempt}.json',time.monotonic()-start)
