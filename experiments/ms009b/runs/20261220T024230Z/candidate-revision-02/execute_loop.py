"""Two-boundary MS008D loop. Does not run without an explicit CLI cap.

Network use occurs only when invoked after owner approval; never logs API keys.
Each attempt writes with exclusive creation to preserve failures.
"""
import argparse, csv, hashlib, json, os, re, subprocess, time, urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
REPO=HERE.parents[1]
MODEL="gemini-helium"
INPUT_RATE=1.50
OUTPUT_RATE=7.50
FX=200
CAP_USD=2.50
FUSE_USD=2.00
MAX_OUTPUT=55000
MAX_GENERATIONS=16

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args): return None

def write_new(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('x',encoding='utf-8') as f: json.dump(value,f,ensure_ascii=False,indent=2);f.write('\n')

def post(method,body,key):
    req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:{method}",
        data=json.dumps(body,ensure_ascii=False).encode(),
        headers={"x-goog-api-key":key,"Content-Type":"application/json"})
    opener=urllib.request.build_opener(NoRedirect)
    with opener.open(req,timeout=240) as resp: return json.load(resp)

def response_text(data):
    c=(data.get('candidates') or [{}])[0]
    return ''.join(p.get('text','') for p in c.get('content',{}).get('parts',[]) if not p.get('thought'))

def worker_payload(candidate_text):
    """Extract exactly one explicit worker-facing payload from fenced JSON."""
    payloads=[]
    malformed_json=False
    for block in re.findall(r'(?s)```json\s*(.*?)\s*```',candidate_text):
        try:
            obj=json.loads(block)
        except json.JSONDecodeError:
            malformed_json=True
            continue
        if not isinstance(obj,dict) or 'published_worker_entries' not in obj:
            continue
        entries=obj['published_worker_entries']
        if not isinstance(entries,list) or not entries:
            raise ValueError('worker-entry payload is empty or has an invalid shape')
        payloads.append(entries)
    if malformed_json:
        raise ValueError('malformed fenced JSON makes worker payload ambiguous')
    if len(payloads)!=1:
        raise ValueError('expected exactly one non-empty published_worker_entries payload')
    return json.dumps({'published_worker_entries':payloads[0]},ensure_ascii=False,indent=2)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--approved-cap-jpy',type=int,required=True)
    ap.add_argument('--run-id',default=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'))
    ap.add_argument('--protocol-dir',default='protocol-v2')
    args=ap.parse_args()
    if args.approved_cap_jpy!=500:
        raise SystemExit('This frozen proposal requires explicit approval of exactly JPY 500; no calls made.')
    key=os.environ.get('GEMINI_API_KEY','').strip()
    if not key: raise SystemExit('Existing GEMINI_API_KEY unavailable; no calls made.')
    protocol=HERE/args.protocol_dir
    lock=json.loads((protocol/'lock.json').read_text())
    for rel,digest in lock['files'].items():
        if hashlib.sha256((protocol/rel).read_bytes()).hexdigest()!=digest:
            raise SystemExit(f'Frozen protocol digest mismatch: {rel}; no calls made.')
    global_budget_path=HERE/'runs/budget-ledger.json'
    global_budget=json.loads(global_budget_path.read_text()) if global_budget_path.exists() else {
        'approved_cap_jpy':500,'planning_fx_jpy_per_usd':FX,'rate_fuse_jpy':400,
        'max_generate_calls_total':MAX_GENERATIONS,'generate_calls_used':0,'rate_based_estimated_usd':0.0}
    if global_budget['generate_calls_used']>=MAX_GENERATIONS: raise SystemExit('Global generation-call ceiling reached; no calls made.')
    run=HERE/'runs'/args.run_id
    run.mkdir(parents=True,exist_ok=False)
    ledger={'cap_jpy':500,'fx_jpy_per_usd':FX,'cap_usd':CAP_USD,'rate_fuse_usd':FUSE_USD,
            'prior_estimated_usd':global_budget['rate_based_estimated_usd'],'estimated_usd':0.0,'estimated_jpy':0.0,'actual_billed_cost':None,
            'actual_billed_status':'UNKNOWN; requires billing evidence','human_attention':'UNKNOWN',
            'generation_calls':0,'model':MODEL,'reasoning':'HIGH'}
    write_new(run/'budget.json',ledger)
    write_new(run/'protocol-lock.json',lock)
    write_new(run/'run-config.json',{'protocol_dir':args.protocol_dir,'protocol_version':lock['protocol_version'],
        'protocol_lock_sha256':hashlib.sha256((protocol/'lock.json').read_bytes()).hexdigest(),
        'runner_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'budget_base_generation_calls':global_budget['generate_calls_used'],'budget_base_estimated_usd':global_budget['rate_based_estimated_usd']})
    tasks=json.loads((protocol/'tasks.json').read_text())['tasks']
    corpus=json.loads((protocol/'feedback_corpus.json').read_text())
    active=''
    call_index=0

    def gen(role,prompt):
        nonlocal call_index,ledger
        call_index+=1
        if global_budget['generate_calls_used']+call_index>MAX_GENERATIONS: raise RuntimeError('global hard generation-call ceiling reached')
        folder=run/f'calls/{call_index:02d}-{role}'
        folder.mkdir(parents=True,exist_ok=False)
        contents=[{'role':'user','parts':[{'text':prompt}]}]
        try:
            count=post('countTokens',{'contents':contents},key)
        except Exception as exc:
            write_new(folder/'count-error.json',{'type':type(exc).__name__,'message':str(exc),'exit_status':'FAILED_OR_INTERRUPTED'})
            with (HERE/'runs/budget-events.jsonl').open('a',encoding='utf-8') as ef:
                ef.write(json.dumps({'event_type':'countTokens-error','run_id':args.run_id,'role':role,'estimated_cost':'UNKNOWN','error_type':type(exc).__name__},ensure_ascii=False)+'\n')
            raise
        write_new(folder/'count.json',count)
        with (HERE/'runs/budget-events.jsonl').open('a',encoding='utf-8') as ef:
            ef.write(json.dumps({'event_type':'countTokens-success','run_id':args.run_id,'role':role,'counted_tokens':count.get('totalTokens'),'rate_based_generation_cost':0,'actual_billed_cost':'UNKNOWN'},ensure_ascii=False)+'\n')
        inp=count.get('totalTokens',0)
        input_reserve=inp*INPUT_RATE/1_000_000
        left=FUSE_USD-global_budget['rate_based_estimated_usd']-ledger['estimated_usd']-input_reserve
        full_cap_cost=MAX_OUTPUT*OUTPUT_RATE/1_000_000
        if left<full_cap_cost:
            write_new(folder/'budget-stop.json',{'remaining_estimate_usd':left,'full_output_ceiling_reserve_usd':full_cap_cost})
            raise RuntimeError('budget fuse stopped before generation rather than lowering output ceiling')
        out_cap=MAX_OUTPUT
        body={'contents':contents,'generationConfig':{'maxOutputTokens':out_cap,'thinkingConfig':{'thinkingLevel':'HIGH'}}}
        write_new(folder/'request.json',body)
        write_new(folder/'reservation.json',{'input_tokens_reserved':inp,'output_token_ceiling':out_cap,
            'rate_based_worst_case_usd':input_reserve+out_cap*OUTPUT_RATE/1_000_000,'remaining_fuse_usd_before_call':left})
        start=time.monotonic()
        try:
            data=post('generateContent',body,key)
            # Save provider response before any interpretation or validation.
            write_new(folder/'response.raw.json',data)
            u=data.get('usageMetadata',{})
            visible=u.get('candidatesTokenCount',0);reasoning=u.get('thoughtsTokenCount',0);cached=u.get('cachedContentTokenCount')
            estimated=(u.get('promptTokenCount',inp)*INPUT_RATE+(visible+reasoning)*OUTPUT_RATE)/1_000_000
            write_new(folder/'usage.json',{'input_tokens':u.get('promptTokenCount',inp),'cached_input_tokens':cached,
                'reasoning_tokens':reasoning,'visible_output_tokens':visible,'estimated_usd':estimated,
                'actual_billed_cost':None,'actual_billed_status':'UNKNOWN','elapsed_seconds':time.monotonic()-start,
                'model_version':data.get('modelVersion'),'response_id':data.get('responseId'),
                'finish_reason':(data.get('candidates') or [{}])[0].get('finishReason')})
            ledger['estimated_usd']+=estimated;ledger['estimated_jpy']=ledger['estimated_usd']*FX
            ledger['generation_calls']=call_index
            write_new(folder/'ledger-after.json',ledger)
            global_budget['generate_calls_used']+=1
            global_budget['rate_based_estimated_usd']+=estimated
            global_budget['rate_based_estimated_jpy']=global_budget['rate_based_estimated_usd']*FX
            global_budget['actual_billed_cost']='UNKNOWN'
            global_budget['latest_run_id']=args.run_id
            global_budget_path.write_text(json.dumps(global_budget,ensure_ascii=False,indent=2)+'\n')
            with (HERE/'runs/budget-events.jsonl').open('a',encoding='utf-8') as ef:
                ef.write(json.dumps({'run_id':args.run_id,'call_id':call_index,'role':role,'input_tokens':u.get('promptTokenCount',inp),
                    'cached_input_tokens':cached,'reasoning_tokens':reasoning,'visible_output_tokens':visible,
                    'rate_based_estimated_usd':estimated,'actual_billed_cost':'UNKNOWN'},ensure_ascii=False)+'\n')
            if global_budget['rate_based_estimated_usd']>FUSE_USD or global_budget['rate_based_estimated_usd']>CAP_USD:
                raise RuntimeError('post-call estimated budget ceiling exceeded; response preserved')
            return response_text(data),data
        except Exception as exc:
            # If response was already persisted, preserve it; interruption/error is separate.
            write_new(folder/'failure.json',{'type':type(exc).__name__,'message':str(exc),'elapsed_seconds':time.monotonic()-start,'exit_status':'FAILED_OR_INTERRUPTED'})
            raise

    runner=REPO/'experiments/exp-01-parity-dumbbell/runner'
    java_cmd=['java','-cp','target/classes:target/dependency/*','research.morphogenesis.CsvParity']
    feedback=[]
    for task in tasks:
        tid=task['task_id']
        predict_prompt=(protocol/'prompts/worker.md').read_text()+"\n\nTASK AND COMMON CONTRACT\n"+json.dumps(task,ensure_ascii=False)+"\n\nACTIVE KNOWLEDGE\n"+(active or '[none]')+"\n\nBefore execution, predict each adapter outcome and uncertainty. Return case and adapter labels with rationale and evidence. Do not run anything in this call."
        pred,_=gen('worker-predict',predict_prompt)
        tdir=run/f'tasks/{tid}'
        tdir.mkdir(parents=True,exist_ok=False)
        cases=tdir/'cases.jsonl'
        with cases.open('x',encoding='utf-8') as f:
            for cid,val in task['cases'].items(): f.write(json.dumps({'case_id':cid,'input':val},ensure_ascii=False)+'\n')
        observations=[]
        for label in ('raw','repeat'):
            out=tdir/f'{label}.jsonl';err=tdir/f'{label}.stderr.log'
            try:
                with out.open('xb') as stdout,err.open('xb') as stderr:
                    proc=subprocess.run(java_cmd+[str(cases.resolve())],cwd=runner,stdout=stdout,stderr=stderr,timeout=60)
            except subprocess.TimeoutExpired:
                write_new(tdir/f'{label}.interrupted.json',{'state':'INTERRUPTED','exit_code':'UNKNOWN; process timed out'})
                raise
            write_new(tdir/f'{label}.exit.json',{'code':proc.returncode})
            observations.append(out.read_bytes())
            if proc.returncode!=0: raise RuntimeError(f'{tid} Java {label} failed; evidence preserved')
        write_new(tdir/'raw.sha256',{'sha256':hashlib.sha256(observations[0]).hexdigest(),'repeat_sha256':hashlib.sha256(observations[1]).hexdigest()})
        if observations[0]!=observations[1]: raise RuntimeError(f'{tid} Java repeated output differs')
        observed=[json.loads(x) for x in observations[0].splitlines()]
        review_prompt=(protocol/'prompts/worker.md').read_text()+"\n\nTASK\n"+json.dumps(task,ensure_ascii=False)+"\n\nPREDICTION\n"+pred+"\n\nDETERMINISTIC JAVA OUTPUT\n"+json.dumps(observed,ensure_ascii=False)+"\n\nACTIVE KNOWLEDGE\n"+(active or '[none]')+"\n\nSeparate observed compliance, root cause, uncertainty, and provide the six requested feedback answers."
        review,_=gen('worker-review',review_prompt)
        write_new(tdir/'worker-record.json',{'task_id':tid,'prediction':pred,'feedback':review,'java_output':observed,'knowledge_version':'none' if not active else hashlib.sha256(active.encode()).hexdigest()})
        feedback.append({'task_id':tid,'prediction':pred,'feedback':review,'java_output':observed})
        prior_cycle=[]
        for depth in range(1,4):
            evolution_prompt=(protocol/'prompts/evolution.md').read_text()+"\n\nPUBLIC INITIAL FEEDBACK CORPUS\n"+json.dumps(corpus,ensure_ascii=False)+"\n\nCURRENT FEEDBACK BATCH\n"+json.dumps(feedback,ensure_ascii=False)+"\n\nCURRENT PUBLISHED WORKING KNOWLEDGE\n"+(active or '[none]')+"\n\nPRIOR RECURSIVE CYCLES\n"+json.dumps(prior_cycle,ensure_ascii=False)+"\n\nCYCLE\n"+str(depth)
            proposal,_=gen('knowledge-evolution',evolution_prompt)
            intro_prompt=(protocol/'prompts/introspection.md').read_text()+"\n\nEVOLUTION INPUT AND PROPOSAL\n"+evolution_prompt+"\n\nEVOLUTION MODEL RESPONSE\n"+proposal+"\n\nIf recommending CONTINUE, state `Expected information or verification: ...` and `Expected evidence path: experiments/...`. A next cycle will retrieve that existing public artifact; no new external result is assumed."
            decision,_=gen('evolution-introspection',intro_prompt)
            ddir=run/f'evolution/{tid}/cycle-{depth}';ddir.mkdir(parents=True,exist_ok=False)
            write_new(ddir/'proposal.json',{'text':proposal})
            write_new(ddir/'introspection.json',{'text':decision})
            disposition=re.search(r'(?im)^\s*(?:final\s+)?(?:decision|disposition)\s*:\s*(CONTINUE|PUBLISH|SUSPEND|DISCARD)\b',decision)
            status=disposition.group(1).upper() if disposition else 'SUSPEND'
            expected=re.search(r'(?im)^\s*expected\s+(?:new\s+)?(?:information|verification)[^:]*:\s*(.+)$',decision)
            evpath=re.search(r'(?im)^\s*expected\s+evidence\s+path\s*:\s*(experiments/[A-Za-z0-9_./-]+)',decision)
            record={'decision':status,'cycle':depth,'expected_new_information_or_verification':expected.group(1).strip() if expected else None,'expected_evidence_path':evpath.group(1) if evpath else None}
            write_new(ddir/'disposition.json',record)
            if status=='SUSPEND': raise RuntimeError(f'{tid} evolution suspended; all records preserved')
            if status=='PUBLISH':
                refs=sorted(set(re.findall(r'experiments/[A-Za-z0-9_./-]+',proposal)))
                valid=bool(refs) and all((REPO/ref).exists() and not ref.startswith(('experiments/ms008b/holdout','experiments/ms008c/holdout')) for ref in refs)
                write_new(ddir/'candidate-validation.json',{'status':'PASS' if valid else 'REJECTED','source_references':refs,'scope':'mechanical provenance/path check only; semantic truth remains unvalidated'})
                if valid:
                    try:
                        payload=worker_payload(proposal)
                    except ValueError as exc:
                        write_new(ddir/'publication-disposition.json',{
                            'decision':'DISCARD','reason':'Candidate lacked a valid, non-empty published_worker_entries payload; previous publication retained.',
                            'previous_knowledge_retained':bool(active),'extraction_error':str(exc)})
                    else:
                        version=f"published-v{len(list(run.glob('published-v*')))+1:02d}.md"
                        path=run/version
                        with path.open('x',encoding='utf-8') as f: f.write('# Exploratory worker-facing knowledge — development evidence only\n\n'+payload+'\n')
                        active=payload
                        write_new(ddir/'publication-disposition.json',{
                            'decision':'PUBLISH','knowledge_version':version,
                            'validation':'provenance/path only; not semantic validation',
                            'worker_payload':'explicit published_worker_entries only',
                            'active_payload_sha256':hashlib.sha256(active.encode()).hexdigest()})
                else:
                    record['decision']='DISCARD'
                    record['reason']='Candidate failed mechanical evidence-reference gate; previous publication retained.'
                    write_new(ddir/'publication-disposition.json',{'decision':'DISCARD','reason':record['reason'],'previous_knowledge_retained':bool(active)})
                break
            if status=='DISCARD':
                write_new(ddir/'publication-disposition.json',{'decision':'DISCARD','previous_knowledge_retained':bool(active)})
                break
            if status=='CONTINUE':
                if not expected or not evpath:
                    record['decision']='SUSPEND'
                    record['reason']='CONTINUE omitted an expected verification or retrievable evidence path; recursion stopped.'
                    raise RuntimeError(f'{tid} requested CONTINUE without expected new information/verification')
                ref=evpath.group(1)
                if ref.startswith(('experiments/ms008b/','experiments/ms008c/')) or not (REPO/ref).is_file():
                    record['decision']='SUSPEND';record['reason']='Expected evidence path unavailable or reserved.'
                    raise RuntimeError(f'{tid} CONTINUE evidence path unavailable/reserved: {ref}')
                raw=(REPO/ref).read_text(errors='replace')
                prior_cycle.append({'cycle':depth,'proposal':proposal,'introspection':decision,'expected_check':expected.group(1).strip(),
                    'retrieved_evidence':{'path':ref,'sha256':hashlib.sha256((REPO/ref).read_bytes()).hexdigest(),'text':raw[:20000]}})
                if depth==3: break
    write_new(run/'completion.json',{'status':'TWO_FEEDBACK_BOUNDARIES_COMPLETE','generation_calls':call_index,
        'rate_based_estimated_usd':ledger['estimated_usd'],'rate_based_estimated_jpy':ledger['estimated_jpy'],
        'actual_billed_cost':'UNKNOWN','human_attention':'UNKNOWN','claims':'exploratory observations only; no independent causal evaluation'})
    print(f'Completed {len(tasks)} feedback boundaries in {call_index} calls; this run estimated JPY {ledger["estimated_jpy"]:.2f}; cumulative estimated JPY {global_budget["rate_based_estimated_jpy"]:.2f}; actual billed cost UNKNOWN')

if __name__=='__main__': main()
