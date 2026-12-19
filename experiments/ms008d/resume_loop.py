"""Continue MS008D-v2 without repeating already completed E1 worker calls.

Uses the saved truncated evolution answer as partial context, requests one
complete continuation with a 55k output ceiling, then proceeds to E2 if the
introspection disposition permits. The global budget is shared across runs.
"""
import argparse,csv,hashlib,json,os,re,subprocess,time,urllib.request
from pathlib import Path

HERE=Path(__file__).resolve().parent
REPO=HERE.parents[1]
MODEL='gemini-helium'; IN_RATE=1.5; OUT_RATE=7.5; FX=200; FUSE_USD=2.0; CAP_USD=2.5; MAX_OUTPUT=55000; MAX_CALLS=16
RUN_ID='20261219T100915Z-v2'

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args): return None

def write_new(p,value):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8') as f:json.dump(value,f,ensure_ascii=False,indent=2);f.write('\n')

def request(method,body,key):
    req=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:{method}',
        data=json.dumps(body,ensure_ascii=False).encode(),headers={'x-goog-api-key':key,'Content-Type':'application/json'})
    with urllib.request.build_opener(NoRedirect).open(req,timeout=300) as r:return json.load(r)

def visible(data):
    c=(data.get('candidates') or [{}])[0]
    return ''.join(x.get('text','') for x in c.get('content',{}).get('parts',[]) if not x.get('thought'))

def final_disposition(text):
    m=re.search(r'(?im)^\s*final\s+decision\s*:\s*(CONTINUE|PUBLISH|SUSPEND|DISCARD)\b',text)
    return m.group(1).upper() if m else 'SUSPEND'

def worker_payload(candidate_text):
    """Extract only explicit worker-facing entries from a fenced JSON candidate."""
    for block in re.findall(r'(?s)```json\s*(.*?)\s*```', candidate_text):
        try:
            obj=json.loads(block)
        except json.JSONDecodeError:
            continue
        entries=obj.get('published_worker_entries')
        if isinstance(entries,list) and entries:
            return json.dumps({'published_worker_entries':entries},ensure_ascii=False,indent=2)
    raise ValueError('no explicit published_worker_entries JSON payload found')

def continuation_fields(text):
    expected=(re.search(r'(?im)^.*?expected\s+check\s*:?\*{0,2}\s*(.+)$',text)
              or re.search(r'(?im)^.*?expected\s+(?:new\s+)?(?:information|verification)[^:]*:?\*{0,2}\s*(.+)$',text)
              or re.search(r'(?im)^.*?expected\s+value\s+of\s+another\s+cycle\s*:?\*{0,2}\s*(.+)$',text))
    path=re.search(r'(?im)^.*?(?:expected\s+evidence\s+path|existing\s+public\s+evidence\s+path)\s*:?\*{0,2}\s*`?(experiments/[A-Za-z0-9_./-]+)',text)
    return (expected.group(1).strip() if expected else None,path.group(1) if path else None)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--approved-cap-jpy',type=int,required=True);args=ap.parse_args()
    if args.approved_cap_jpy!=500:raise SystemExit('Approved cap mismatch; no calls made.')
    key=os.environ.get('GEMINI_API_KEY','').strip()
    if not key:raise SystemExit('Existing provider key unavailable; no calls made.')
    run=HERE/'runs'/RUN_ID;protocol=HERE/'protocol-v3'
    lock=json.loads((protocol/'lock.json').read_text())
    for rel,digest in lock['files'].items():
        if hashlib.sha256((protocol/rel).read_bytes()).hexdigest()!=digest:raise SystemExit(f'protocol digest mismatch: {rel}')
    gp=HERE/'runs/budget-ledger.json';g=json.loads(gp.read_text());ledger={'calls':[]}
    folders=list((run/'calls').glob('[0-9][0-9]-*'))
    next_index=max(int(p.name[:2]) for p in folders)+1
    config={'protocol':'MS008D-v3','protocol_lock_sha256':hashlib.sha256((protocol/'lock.json').read_bytes()).hexdigest(),
        'starting_generate_calls_used':g['generate_calls_used'],'starting_estimated_usd':g['rate_based_estimated_usd'],
        'starting_reserved_usd':g.get('reserved_usd',0),'resume_code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    cfg_no=1
    while (run/f'resume-config-{cfg_no:02d}.json').exists():cfg_no+=1
    write_new(run/f'resume-config-{cfg_no:02d}.json',config)

    def gen(role,prompt):
        nonlocal next_index,g
        if g['generate_calls_used']>=MAX_CALLS:raise RuntimeError('global generation call limit reached')
        idx=next_index;next_index+=1;folder=run/f'calls/{idx:02d}-{role}';folder.mkdir(parents=True,exist_ok=False)
        contents=[{'role':'user','parts':[{'text':prompt}]}]
        try:
            count=request('countTokens',{'contents':contents},key);write_new(folder/'count.json',count)
            with (HERE/'runs/budget-events.jsonl').open('a') as f:f.write(json.dumps({'event_type':'countTokens-success','run_id':RUN_ID,'role':role,'counted_tokens':count.get('totalTokens'),'actual_billed_cost':'UNKNOWN'})+'\n')
        except Exception as exc:
            write_new(folder/'count-error.json',{'type':type(exc).__name__,'message':str(exc),'exit_status':'FAILED_OR_INTERRUPTED'});raise
        inp=count.get('totalTokens',0);input_usd=inp*IN_RATE/1e6
        reserve0=g['reserved_usd']
        available=FUSE_USD-g['rate_based_estimated_usd']-reserve0-input_usd
        full_cap_cost=MAX_OUTPUT*OUT_RATE/1e6
        if available<full_cap_cost:
            write_new(folder/'budget-stop.json',{'remaining_fuse_usd':available,'full_output_ceiling_reserve_usd':full_cap_cost})
            raise RuntimeError('rate fuse stopped before generation rather than lowering output ceiling')
        outcap=MAX_OUTPUT
        reservation=input_usd+outcap*OUT_RATE/1e6
        body={'contents':contents,'generationConfig':{'maxOutputTokens':outcap,'thinkingConfig':{'thinkingLevel':'HIGH'}}}
        write_new(folder/'request.json',body);write_new(folder/'reservation.json',{'input_tokens':inp,'output_token_ceiling':outcap,'worst_case_usd':reservation,'fuse_remaining_before_call':available})
        g['generate_calls_used']+=1;g['reserved_usd']=reserve0+reservation;g['reserved_jpy']=g['reserved_usd']*FX;g['latest_run_id']=RUN_ID;gp.write_text(json.dumps(g,ensure_ascii=False,indent=2)+'\n')
        with (HERE/'runs/budget-events.jsonl').open('a') as f:f.write(json.dumps({'event_type':'generateContent-reserved','run_id':RUN_ID,'call_id':idx,'role':role,'reservation_usd':reservation})+'\n')
        start=time.monotonic()
        try:
            data=request('generateContent',body,key);write_new(folder/'response.raw.json',data)
            c=(data.get('candidates') or [{}])[0];u=data.get('usageMetadata',{});v=u.get('candidatesTokenCount',0);th=u.get('thoughtsTokenCount',0)
            estimated=(u.get('promptTokenCount',inp)*IN_RATE+(v+th)*OUT_RATE)/1e6
            finish=c.get('finishReason');txt=visible(data)
            usage={'input_tokens':u.get('promptTokenCount',inp),'cached_input_tokens':u.get('cachedContentTokenCount'),
                'reasoning_tokens':th,'visible_output_tokens':v,'rate_based_estimated_usd':estimated,
                'actual_billed_cost':'UNKNOWN','elapsed_seconds':time.monotonic()-start,'model_version':data.get('modelVersion'),
                'response_id':data.get('responseId'),'finish_reason':finish,'output_ceiling':outcap}
            write_new(folder/'usage.json',usage);write_new(folder/'visible.txt',{'text':txt})
            g['reserved_usd']=max(0,g.get('reserved_usd',0)-reservation);g['reserved_jpy']=g['reserved_usd']*FX
            g['rate_based_estimated_usd']+=estimated;g['rate_based_estimated_jpy']=g['rate_based_estimated_usd']*FX;g['actual_billed_cost']='UNKNOWN';gp.write_text(json.dumps(g,ensure_ascii=False,indent=2)+'\n')
            event={'event_type':'generateContent-response','run_id':RUN_ID,'call_id':idx,'role':role,**usage}
            with (HERE/'runs/budget-events.jsonl').open('a') as f:f.write(json.dumps(event,ensure_ascii=False)+'\n')
            ledger['calls'].append({'call_id':idx,'role':role,**usage})
            if finish!='STOP':
                write_new(folder/'incomplete.json',{'finish_reason':finish,'note':'Preserved and excluded as a complete response; no automatic retry.'})
                raise RuntimeError(f'{role} response incomplete ({finish}); no retry made')
            return txt
        except Exception as exc:
            if not (folder/'failure.json').exists():write_new(folder/'failure.json',{'type':type(exc).__name__,'message':str(exc),'provider_completion':'UNKNOWN if raw response absent'})
            raise

    ctext=(protocol/'prompts/evolution.md').read_text()
    itext=(protocol/'prompts/introspection.md').read_text()
    corpus=json.loads((protocol/'feedback_corpus.json').read_text())
    w1=json.loads((run/'tasks/MS008D-E1/worker-record.json').read_text())
    java1=[json.loads(x) for x in (run/'tasks/MS008D-E1/raw.jsonl').read_text().splitlines()]
    partial_raw=json.loads((run/'calls/03-knowledge-evolution/response.raw.json').read_text())
    partial=visible(partial_raw)
    incomplete={'kind':'incomplete_attempt','evidence':'experiments/ms008d/runs/20261219T100915Z-v2/calls/03-knowledge-evolution/usage.json',
        'finish_reason':'MAX_TOKENS','complete':False,'do_not_treat_as_final_proposal':True}
    e1={'task_id':'MS008D-E1','worker':w1,'java_output':java1,'prior_partial_evolution':partial,'incomplete_attempt_record':incomplete}
    evolution_prompt=ctext+'\n\nPUBLIC DEVELOPMENT CORPUS\n'+json.dumps(corpus,ensure_ascii=False)+'\n\nVALID E1 WORKER FEEDBACK AND JAVA OUTPUT\n'+json.dumps({'worker':w1,'java_output':java1},ensure_ascii=False)+'\n\nPRIOR EVOLUTION RESPONSE (INCOMPLETE; DO NOT TREAT AS ACCEPTED)\n'+partial+'\n\nComplete this analysis without repeating prior sections. Return a compact complete candidate decision or no-change result, retain evidence scope and exceptions, and end with `Evolution disposition: CANDIDATE` or `NO_CHANGE`. Keep the visible response concise (target <=2500 tokens); no need to restate corpus.'
    ddir=run/'evolution/MS008D-E1/cycle-resume'
    if (ddir/'introspection.json').exists():
        continuation=json.loads((ddir/'continuation.json').read_text())['completed_continuation']
        decision=json.loads((ddir/'introspection.json').read_text())['text']
        status=json.loads((ddir/'disposition.json').read_text())['decision']
    else:
        continuation=gen('e1-evolution-continuation',evolution_prompt)
        ddir.mkdir(parents=True,exist_ok=False)
        write_new(ddir/'continuation.json',{'partial_response_status':'MAX_TOKENS','completed_continuation':continuation})
        intro_prompt=itext+'\n\nE1 OBSERVATIONS\n'+json.dumps({'worker':w1,'java':java1},ensure_ascii=False)+'\n\nTRUNCATED PRIOR DRAFT\n'+partial+'\n\nCOMPLETE EVOLUTION CONTINUATION\n'+continuation+'\n\nEvaluate the continuation, not the partial draft. End with `Final decision: CONTINUE|PUBLISH|SUSPEND|DISCARD`. For CONTINUE name one existing public evidence path and expected check. Keep response concise.'
        decision=gen('e1-evolution-introspection',intro_prompt)
        write_new(ddir/'introspection.json',{'text':decision})
        status=final_disposition(decision)
        write_new(ddir/'disposition.json',{'decision':status,'parser':'Final decision line only'})
    continuation_parts=[continuation]
    for depth in range(2,3):
        if status!='CONTINUE':break
        expected_text,ref=continuation_fields(decision)
        if not expected_text or not ref:raise RuntimeError('CONTINUE lacked expected verifiable information/path; suspend')
        if ref.startswith(('experiments/ms008b/','experiments/ms008c/')) or not (REPO/ref).is_file():raise RuntimeError('CONTINUE evidence path unavailable or reserved')
        evidence=(REPO/ref).read_text(errors='replace')
        nextdir=run/f'evolution/MS008D-E1/cycle-{depth}';nextdir.mkdir(parents=True,exist_ok=False)
        retrieval={'path':ref,'sha256':hashlib.sha256((REPO/ref).read_bytes()).hexdigest(),'text':evidence}
        write_new(nextdir/'retrieved-evidence.json',retrieval)
        remaining_calls=MAX_CALLS-g['generate_calls_used']
        next_prompt=ctext+'\n\nPUBLIC CORPUS\n'+json.dumps(corpus,ensure_ascii=False)+'\n\nE1 WORKER/JAVA RECORD\n'+json.dumps({'worker':w1,'java':java1},ensure_ascii=False)+'\n\nPRIOR EVOLUTION AND INTROSPECTION\n'+json.dumps({'proposal':'\n\n'.join(continuation_parts),'decision':decision},ensure_ascii=False)+'\n\nREQUESTED NEW CHECK\n'+expected_text+'\n\nRETRIEVED EVIDENCE '+ref+'\n'+evidence[:20000]+'\n\nRESOURCE STATUS\n'+json.dumps({'generation_attempts_remaining_before_this_cycle':remaining_calls,'this_cycle_calls':2,'after_this_cycle_calls':remaining_calls-2,'fresh_E2_boundary_calls_reserved':4,'total_rate_fuse_usd':FUSE_USD,'estimated_spend_usd':g['rate_based_estimated_usd'],'open_reservations_usd':g.get('reserved_usd',0)},ensure_ascii=False)+'\n\nReassess only the requested check, then give a compact disposition and candidate delta. Do not reprint the prior record. If more cycles would prevent the frozen E2 feedback boundary from completing within the cap, use PUBLISH, DISCARD, or SUSPEND rather than CONTINUE.'
        continuation=gen(f'e1-evolution-cycle-{depth}',next_prompt)
        continuation_parts.append(continuation)
        decision=gen(f'e1-introspection-cycle-{depth}',itext+'\n\nPrior evidence and operation\n'+json.dumps({'worker':w1,'java':java1,'proposal':continuation},ensure_ascii=False)+'\n\nResource status: '+str(MAX_CALLS-g['generate_calls_used'])+' generation attempts remain after this response; four are required for E2. End with Final decision: CONTINUE|PUBLISH|SUSPEND|DISCARD. If CONTINUE, name expected verification and an existing public path.')
        write_new(nextdir/'proposal.json',{'text':continuation});write_new(nextdir/'introspection.json',{'text':decision})
        status=final_disposition(decision)
        write_new(nextdir/'disposition.json',{'decision':status,'cycle':depth})
    if status=='CONTINUE':
        write_new(run/'evolution/MS008D-E1/resource-stop.json',{'decision':'SUSPEND_RESOURCE_LIMIT','reason':'A third E1 cycle would consume the generation calls reserved for the fresh E2 boundary. The requested E1 check and two bounded cycles are preserved.','generation_calls_remaining':MAX_CALLS-g['generate_calls_used']})
        raise RuntimeError('E1 requested another cycle, but remaining global call budget is reserved for the fresh E2 boundary')
    active=''
    if status=='SUSPEND':raise RuntimeError('E1 introspection suspended; preserve state and stop')
    if status=='PUBLISH':
        complete_candidate='\n\n'.join(continuation_parts)
        refs=sorted(set(re.findall(r'experiments/[A-Za-z0-9_./-]+',complete_candidate)))
        valid=bool(refs) and all((REPO/x).is_file() and not x.startswith(('experiments/ms008b/holdout','experiments/ms008c/holdout')) for x in refs)
        write_new(ddir/'candidate-validation.json',{'status':'PASS' if valid else 'REJECTED','references':refs,'scope':'path and provenance existence only; semantic evidence remains provisional'})
        if valid:
            active=worker_payload(continuation_parts[-1])
            p=run/'published-worker-entry-v02.md'
            with p.open('x') as f:f.write('# Exploratory worker-facing knowledge v0.2 (development only)\n\n'+active+'\n')
            write_new(ddir/'publication-disposition.json',{'decision':'PUBLISH','validation':'path/provenance only; explicit worker entries extracted from fenced JSON','active_payload_sha256':hashlib.sha256(active.encode()).hexdigest()})
        else:
            status='DISCARD';write_new(ddir/'publication-disposition.json',{'decision':'DISCARD','reason':'candidate reference gate failed','previous_knowledge_retained':False})
    elif status=='DISCARD':write_new(ddir/'publication-disposition.json',{'decision':'DISCARD','previous_knowledge_retained':False})

    task=json.loads((protocol/'tasks.json').read_text())['tasks'][1];tid=task['task_id'];tdir=run/f'tasks/{tid}';tdir.mkdir(parents=True,exist_ok=False)
    common=(protocol/'prompts/worker.md').read_text()
    pred=gen('e2-worker-predict',common+'\n\nTASK\n'+json.dumps(task,ensure_ascii=False)+'\n\nACTIVE EXPLORATORY KNOWLEDGE\n'+(active or '[none]')+'\n\nPredict before execution. Identify each adapter separately.')
    cases=tdir/'cases.jsonl'
    with cases.open('x') as f:
        for cid,val in task['cases'].items():f.write(json.dumps({'case_id':cid,'input':val},ensure_ascii=False)+'\n')
    runner=REPO/'experiments/exp-01-parity-dumbbell/runner';cmd=['java','-cp','target/classes:target/dependency/*','research.morphogenesis.CsvParity',str(cases.resolve())]
    outputs=[]
    for label in ('raw','repeat'):
        out=tdir/f'{label}.jsonl';err=tdir/f'{label}.stderr.log'
        try:
            with out.open('xb') as stdout,err.open('xb') as stderr:proc=subprocess.run(cmd,cwd=runner,stdout=stdout,stderr=stderr,timeout=60)
            write_new(tdir/f'{label}.exit.json',{'code':proc.returncode})
        except subprocess.TimeoutExpired:
            write_new(tdir/f'{label}.interrupted.json',{'state':'INTERRUPTED','exit_code':'UNKNOWN'});raise
        if proc.returncode:raise RuntimeError(f'{tid} Java run failed ({proc.returncode})')
        outputs.append(out.read_bytes())
    if outputs[0]!=outputs[1]:raise RuntimeError(f'{tid} deterministic replay differs')
    obs=[json.loads(x) for x in outputs[0].splitlines()]
    write_new(tdir/'raw.sha256',{'sha256':hashlib.sha256(outputs[0]).hexdigest(),'repeat_sha256':hashlib.sha256(outputs[1]).hexdigest()})
    review=gen('e2-worker-review',common+'\n\nTASK\n'+json.dumps(task,ensure_ascii=False)+'\n\nPREDICTION\n'+pred+'\n\nJAVA OUTPUT\n'+json.dumps(obs,ensure_ascii=False)+'\n\nACTIVE EXPLORATORY KNOWLEDGE\n'+(active or '[none]')+'\n\nReport observed contract outcome, root cause separately, uncertainty, and the six feedback questions.')
    w2={'task_id':tid,'prediction':pred,'feedback':review,'java_output':obs,'knowledge_version':'published-v01' if active else 'none'}
    write_new(tdir/'worker-record.json',w2)
    feedback=[e1,{'task_id':tid,'worker':w2,'java_output':obs}]
    evo2=gen('e2-knowledge-evolution',ctext+'\n\nPUBLIC CORPUS\n'+json.dumps(corpus,ensure_ascii=False)+'\n\nBATCHES E1 AND E2\n'+json.dumps(feedback,ensure_ascii=False)+'\n\nACTIVE KNOWLEDGE\n'+(active or '[none]')+'\n\nReturn a concise evidence-scoped decision/candidate; no tables or repeated corpus. End with Evolution disposition: CANDIDATE or NO_CHANGE.')
    intro2=gen('e2-evolution-introspection',itext+'\n\nE1/E2 WORKER AND JAVA EVIDENCE\n'+json.dumps(feedback,ensure_ascii=False)+'\n\nEVOLUTION RESPONSE\n'+evo2+'\n\nEnd with Final decision: CONTINUE|PUBLISH|SUSPEND|DISCARD. Be concise and state missing verification.')
    dm2=re.search(r'(?im)^\s*final\s+decision\s*:\s*(CONTINUE|PUBLISH|SUSPEND|DISCARD)\b',intro2)
    status2=dm2.group(1).upper() if dm2 else 'SUSPEND'
    if status2=='CONTINUE':
        expected2,ref2=continuation_fields(intro2)
        if g['generate_calls_used']+2>MAX_CALLS or not expected2 or not ref2 or ref2.startswith(('experiments/ms008b/','experiments/ms008c/')) or not (REPO/ref2).is_file():
            status2='SUSPEND'
        else:
            ev2=(REPO/ref2).read_text(errors='replace')
            evo3=gen('e2-evolution-cycle-2',ctext+'\n\nCORPUS\n'+json.dumps(corpus,ensure_ascii=False)+'\n\nE1/E2 FEEDBACK\n'+json.dumps(feedback,ensure_ascii=False)+'\n\nPRIOR E2 EVOLUTION\n'+evo2+'\n\nREQUESTED CHECK\n'+expected2+'\n\nEVIDENCE '+ref2+'\n'+ev2[:20000]+'\n\nReturn only findings about this check and candidate delta, compactly.')
            intro3=gen('e2-introspection-cycle-2',itext+'\n\nPrior E2 introspection\n'+intro2+'\n\nNew evidence and evolution check\n'+evo3+'\n\nEnd with Final decision: CONTINUE|PUBLISH|SUSPEND|DISCARD.')
            evo2+='\n\nRecursive check:\n'+evo3;intro2+='\n\nRecursive introspection:\n'+intro3
            dm3=re.search(r'(?im)^\s*final\s+decision\s*:\s*(CONTINUE|PUBLISH|SUSPEND|DISCARD)\b',intro3)
            status2=dm3.group(1).upper() if dm3 else 'SUSPEND'
    write_new(run/'evolution/MS008D-E2-result.json',{'proposal':evo2,'introspection':intro2,'decision':status2,
        'suspension_reason':'Insufficient global generation-call capacity for another complete E2 evolution/introspection cycle.' if status2=='SUSPEND' and 'CONTINUE' in intro2 else None,
        'post_cycle_action':'STOP after at most one further E2 cycle in this continuation; any additional cycle is subject to the hard global call cap.'})
    write_new(run/'resume-completion.json',{'feedback_boundaries_completed':1+(1 if w2 else 0),'generation_requests_this_resume':len(ledger['calls']),'rate_based_estimated_usd_this_resume':sum(x['rate_based_estimated_usd'] for x in ledger['calls']),'cumulative_estimated_usd':g['rate_based_estimated_usd'],'reserved_usd_unknown_completion':g.get('reserved_usd',0),'actual_billed_cost':'UNKNOWN','human_attention':'UNKNOWN','interpretation':'Exploratory only; inspect dispositions and do not claim causality or independent evaluation.'})
    print('Resume calls complete; cumulative estimated JPY',round(g['rate_based_estimated_usd']*FX,2),'reserved JPY',round(g.get('reserved_usd',0)*FX,2),'actual billing UNKNOWN')

if __name__=='__main__':main()
