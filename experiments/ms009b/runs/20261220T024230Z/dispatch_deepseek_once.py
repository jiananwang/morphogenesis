from __future__ import annotations
import argparse, hashlib, json, os, re, sys, time, urllib.error, urllib.request
from datetime import datetime, timezone
from pathlib import Path

MODEL = 'deepseek-flash'
URL = 'https://api.deepseek.com/chat/completions'
MAX_OUTPUT = 55_000
CONTEXT = 1_000_000
INPUT_RATE = 0.30
OUTPUT_RATE = 1.20
FX = 200
TOTAL_CAP_JPY = 2_000
FUSE_JPY = 1_600
TOTAL_CALLS = 17
ARM_LIMITS = {'A': 4, 'B': 13}
RESERVE_USD = ((CONTEXT + 1024) * INPUT_RATE + MAX_OUTPUT * OUTPUT_RATE) / 1_000_000

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

def write_new(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8', newline='\n') as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write('\n')

def append_event(path: Path, value: dict) -> None:
    with path.open('a', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(value, ensure_ascii=False, separators=(',', ':')) + '\n')

def main() -> int:
    ap=argparse.ArgumentParser()
    ap.add_argument('--run-root', required=True, type=Path)
    ap.add_argument('--call-id', required=True)
    ap.add_argument('--arm', choices=('A','B'), required=True)
    ap.add_argument('--role', required=True)
    ap.add_argument('--prompt-role', choices=('WORKING','EVOLUTION','INTROSPECTION'), required=True)
    ap.add_argument('--task-id', choices=('T1','T2'))
    ap.add_argument('--completed-task', choices=('T1','T2'), action='append', default=[])
    ap.add_argument('--prompt', required=True, type=Path)
    args=ap.parse_args()
    run=args.run_root.resolve()
    if not re.fullmatch(r'\d\d-[a-z0-9-]+',args.call_id):
        print('unsafe call identifier; no request sent', file=sys.stderr); return 2
    prompt=args.prompt.read_text(encoding='utf-8')
    if len(prompt.encode('utf-8')) > 2_000_000:
        print('prompt byte safety limit exceeded; no request sent',file=sys.stderr); return 2
    if 'DEEPSEEK_API_KEY' in prompt or 'GEMINI_API_KEY' in prompt or re.search(r'sk-[A-Za-z0-9]{16,}',prompt):
        print('credential-like prompt content; no request sent',file=sys.stderr); return 2
    if args.prompt_role=='WORKING' and not args.task_id:
        print('working prompt missing task ID; no request sent',file=sys.stderr); return 2
    if args.completed_task not in ([],['T1'],['T1','T2']):
        print('completed task order invalid; no request sent',file=sys.stderr); return 2
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
    from audit_prompt import audit
    try:
        audit(prompt,args.prompt_role,args.task_id,set(args.completed_task),private_root=Path(os.environ['MS009_MATERIALS_DIR']))
    except Exception as exc:
        print(f'prompt audit failed ({type(exc).__name__}); no request sent',file=sys.stderr); return 2
    key=os.environ.get('DEEPSEEK_API_KEY','').strip()
    if not key:
        print('provider key unavailable; no request sent',file=sys.stderr); return 2
    ledger_path=run/'budget-ledger.json'
    ledger=json.loads(ledger_path.read_text(encoding='utf-8'))
    if ledger['generation_requests_used'] >= TOTAL_CALLS:
        print('generation request limit reached; no request sent',file=sys.stderr); return 2
    arm_calls=ledger['arm_calls']
    if arm_calls[args.arm] >= ARM_LIMITS[args.arm]:
        print('arm request limit reached; no request sent',file=sys.stderr); return 2
    exposure=ledger['rate_based_exposure_usd']+RESERVE_USD
    if exposure*FX > min(TOTAL_CAP_JPY,FUSE_JPY):
        print('full-context reservation exceeds monetary gate; no request sent',file=sys.stderr); return 2
    call=run/'calls'/args.call_id
    call.mkdir(parents=True,exist_ok=False)
    prompt_bytes=prompt.encode('utf-8')
    body={'model':MODEL,'messages':[{'role':'user','content':prompt}],'max_tokens':MAX_OUTPUT,'stream':False}
    body_bytes=json.dumps(body,ensure_ascii=False,separators=(',',':')).encode('utf-8')
    write_new(call/'command.json',{
        'command':['python','dispatch_deepseek_once.py','--run-root',str(run),'--call-id',args.call_id,'--arm',args.arm,'--role',args.role,'--prompt-role',args.prompt_role,'--task-id',args.task_id,'--prompt',str(args.prompt)],
        'endpoint':URL,'provider':'DeepSeek API','model':MODEL,'reasoning_mode':'provider default',
        'environment':{'DEEPSEEK_API_KEY':'PRESENT_VALUE_NOT_LOGGED','MS009_MATERIALS_DIR':'public-materials path; value recorded in run metadata'},
        'api_key_value_included':False,'output_ceiling':MAX_OUTPUT,'prompt_sha256':hashlib.sha256(prompt_bytes).hexdigest(),
        'request_body_sha256':hashlib.sha256(body_bytes).hexdigest(),'actual_billing':'UNKNOWN'})
    (call/'request.json').write_bytes(body_bytes+b'\n')
    write_new(call/'reservation.json',{'reservation_usd':RESERVE_USD,'input_tokens_reserved':CONTEXT+1024,
        'output_tokens_reserved':MAX_OUTPUT,'basis':'DeepSeek peak rates and full 1,000,000-token input context',
        'exposure_before_usd':ledger['rate_based_exposure_usd'],'projected_exposure_after_reservation_jpy':exposure*FX,
        'total_cap_jpy':TOTAL_CAP_JPY,'rate_fuse_jpy':FUSE_JPY,'actual_billing':'UNKNOWN'})
    ledger['generation_requests_used']+=1
    ledger['arm_calls'][args.arm]+=1
    ledger['open_reservations_usd']+=RESERVE_USD
    ledger['rate_based_exposure_usd']+=RESERVE_USD
    ledger['calls'].append({'call_id':args.call_id,'arm':args.arm,'role':args.role,'status':'RESERVED','actual_billing':'UNKNOWN'})
    ledger_path.write_text(json.dumps(ledger,indent=2)+'\n',encoding='utf-8',newline='\n')
    append_event(run/'budget-events.jsonl',{'event':'FULL_PROVIDER_RESERVATION','call_id':args.call_id,'reservation_usd':RESERVE_USD,'total_requests_used':ledger['generation_requests_used'],'recorded_at_utc':datetime.now(timezone.utc).isoformat()})
    req=urllib.request.Request(URL,data=body_bytes,headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'})
    started=time.monotonic()
    try:
        with urllib.request.build_opener(NoRedirect).open(req,timeout=300) as resp:
            raw=resp.read(); status=resp.status
    except urllib.error.HTTPError as exc:
        raw=exc.read(); status=exc.code
        if raw: (call/'response.raw.json').write_bytes(raw)
        write_new(call/'request-error.json',{'http_status':status,'error_type':'HTTPError','provider_completion':'UNKNOWN','automatic_retry':False,'actual_billing':'UNKNOWN'})
        ledger['calls'][-1]['status']='FAILED_PROVIDER_COMPLETION_UNKNOWN'
        ledger_path.write_text(json.dumps(ledger,indent=2)+'\n',encoding='utf-8',newline='\n')
        append_event(run/'budget-events.jsonl',{'event':'FAILED_PROVIDER_COMPLETION_UNKNOWN','call_id':args.call_id,'http_status':status,'automatic_retry':False})
        print(f'HTTP {status}; reservation retained; no retry',file=sys.stderr); return 1
    except Exception as exc:
        write_new(call/'request-error.json',{'error_type':type(exc).__name__,'provider_completion':'UNKNOWN','automatic_retry':False,'actual_billing':'UNKNOWN'})
        ledger['calls'][-1]['status']='FAILED_PROVIDER_COMPLETION_UNKNOWN'
        ledger_path.write_text(json.dumps(ledger,indent=2)+'\n',encoding='utf-8',newline='\n')
        append_event(run/'budget-events.jsonl',{'event':'FAILED_PROVIDER_COMPLETION_UNKNOWN','call_id':args.call_id,'error_type':type(exc).__name__,'automatic_retry':False})
        print(f'request failed ({type(exc).__name__}); reservation retained; no retry',file=sys.stderr); return 1
    (call/'response.raw.json').write_bytes(raw)
    try: data=json.loads(raw)
    except Exception:
        write_new(call/'incomplete.json',{'http_status':status,'reason':'response JSON parse failed','provider_completion':'UNKNOWN','automatic_retry':False})
        ledger['calls'][-1]['status']='INCOMPLETE_RESPONSE_UNKNOWN'
        ledger_path.write_text(json.dumps(ledger,indent=2)+'\n',encoding='utf-8',newline='\n')
        print('response parse failed; reservation retained; no retry',file=sys.stderr); return 1
    choices=data.get('choices') or []
    choice=choices[0] if choices else {}
    message=choice.get('message') or {}
    visible=message.get('content')
    if not isinstance(visible,str): visible=''
    usage=data.get('usage') or {}
    missing=[k for k in ('prompt_tokens','completion_tokens') if k not in usage]
    finish=choice.get('finish_reason')
    estimate='UNKNOWN' if missing else (usage['prompt_tokens']*INPUT_RATE+usage['completion_tokens']*OUTPUT_RATE)/1_000_000
    write_new(call/'result-summary.json',{'http_status':status,'model':data.get('model'),'finish_reason':finish,
        'prompt_tokens':usage.get('prompt_tokens'),'completion_tokens':usage.get('completion_tokens'),
        'total_tokens':usage.get('total_tokens'),'rate_estimate_usd':estimate,'actual_billed_cost':'UNKNOWN',
        'output_ceiling':MAX_OUTPUT,'response_seconds':time.monotonic()-started,'visible_output':visible,
        'prompt_sha256':hashlib.sha256(prompt_bytes).hexdigest()})
    write_new(call/'visible.json',{'text':visible})
    if status!=200 or missing or finish!='stop' or usage.get('prompt_tokens',CONTEXT+1)>CONTEXT:
        write_new(call/'incomplete.json',{'http_status':status,'missing_usage_fields':missing,'finish_reason':finish,
            'provider_context_limit_tokens':CONTEXT,'automatic_retry':False,'reservation_retained':True})
        ledger['calls'][-1]['status']='INCOMPLETE_OR_USAGE_UNKNOWN'
        ledger_path.write_text(json.dumps(ledger,indent=2)+'\n',encoding='utf-8',newline='\n')
        append_event(run/'budget-events.jsonl',{'event':'INCOMPLETE_OR_USAGE_UNKNOWN','call_id':args.call_id,'finish_reason':finish,'automatic_retry':False})
        print('response incomplete or usage missing; reservation retained; no retry',file=sys.stderr); return 1
    ledger['open_reservations_usd']-=RESERVE_USD
    ledger['rate_based_exposure_usd']-=RESERVE_USD
    ledger['completed_deepseek_rate_estimates_usd']+=estimate
    ledger['rate_based_exposure_usd']+=estimate
    ledger['calls'][-1].update({'status':'stop','prompt_tokens':usage['prompt_tokens'],'completion_tokens':usage['completion_tokens'],'rate_estimate_usd':estimate,'actual_billing':'UNKNOWN'})
    ledger_path.write_text(json.dumps(ledger,indent=2)+'\n',encoding='utf-8',newline='\n')
    append_event(run/'budget-events.jsonl',{'event':'COMPLETED_RATE_ESTIMATE','call_id':args.call_id,'rate_estimate_usd':estimate,'actual_billing':'UNKNOWN'})
    print(json.dumps({'call_id':args.call_id,'http_status':status,'finish_reason':finish,'prompt_tokens':usage['prompt_tokens'],'completion_tokens':usage['completion_tokens'],'rate_estimate_usd':estimate,'actual_billing':'UNKNOWN'}))
    return 0

if __name__=='__main__': raise SystemExit(main())
