"""One-request, append-only MS009 Gemini dispatcher. Never auto-retries."""
from __future__ import annotations
import argparse, hashlib, json, os, re, sys, time, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MODEL = 'gemini-helium'
MAX_OUTPUT = 55_000
IN_RATE = 1.5
OUT_RATE = 7.5
FX = 200


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def exclusive_json(path: Path, obj: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')


def request(method: str, body: dict, key: str) -> dict:
    req = urllib.request.Request(
        f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:{method}',
        data=json.dumps(body, ensure_ascii=False).encode(),
        headers={'x-goog-api-key': key, 'Content-Type': 'application/json'})
    with urllib.request.build_opener(NoRedirect).open(req, timeout=300) as response:
        return json.load(response)


def scrub_error(text: str) -> str:
    text = re.sub(r'AIza[0-9A-Za-z_-]{20,}', '[REDACTED]', text)
    return text[:4000]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--run-id', required=True)
    ap.add_argument('--call-id', required=True)
    ap.add_argument('--arm', choices=('A', 'B', 'PROCESS'), required=True)
    ap.add_argument('--role', required=True)
    ap.add_argument('--prompt-role', choices=('EVOLUTION','DEVELOPMENT','INTROSPECTION','WORKING'), required=True)
    ap.add_argument('--task-id', choices=('T1','T2'))
    ap.add_argument('--completed-task', choices=('T1','T2'), action='append', default=[])
    ap.add_argument('--prompt', type=Path, required=True)
    args = ap.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9._-]+', args.run_id) or not re.fullmatch(r'[A-Za-z0-9._-]+', args.call_id):
        raise SystemExit('unsafe run/call identifier; no request sent')
    approval_path = HERE / 'OWNER_APPROVAL.json'
    if not approval_path.is_file():
        raise SystemExit('owner approval record missing; no request sent')
    approval = json.loads(approval_path.read_text())
    budget = json.loads((HERE / 'budget-proposal.json').read_text())['proposed_complete_pilot']
    if approval.get('approved_total_cap_jpy') != budget['total_cap_jpy'] or approval.get('approved_rate_fuse_jpy') != budget['rate_fuse_jpy']:
        raise SystemExit('owner approval does not match the frozen proposed cap/fuse; no request sent')
    if (approval.get('approved_model_alias') != MODEL or approval.get('reasoning') != 'HIGH' or
            approval.get('maximum_generation_requests') != budget['max_generation_requests'] or
            approval.get('maximum_output_tokens_per_request') != MAX_OUTPUT):
        raise SystemExit('owner approval does not match the frozen model/resource configuration; no request sent')
    attestation = approval.get('candidate_executor_attestation')
    if approval.get('activation_status') != 'READY' or not isinstance(attestation, dict):
        raise SystemExit('candidate executor isolation is not attested; no request sent')
    required_isolation = ('filesystem_isolated', 'network_disabled', 'credentials_absent', 'private_evaluation_absent')
    if any(attestation.get(field) is not True for field in required_isolation) or not attestation.get('evidence_references'):
        raise SystemExit('candidate executor isolation evidence is incomplete; no request sent')
    key = os.environ.get('GEMINI_API_KEY', '').strip()
    if not key:
        raise SystemExit('existing provider key unavailable; no request sent')
    prompt = args.prompt.read_text()
    if 'GEMINI_API_KEY=' in prompt or re.search(r'AIza[0-9A-Za-z_-]{20,}', prompt):
        raise SystemExit('credential marker in prompt; no request sent')
    if args.completed_task not in ([], ['T1'], ['T1','T2']):
        raise SystemExit('completed tasks must be a sequential prefix; no request sent')
    from audit_prompt import audit as audit_prompt
    try:
        audit_prompt(prompt, args.prompt_role, args.task_id, set(args.completed_task))
    except Exception as exc:
        raise SystemExit(f'prompt leakage audit failed ({type(exc).__name__}); no request sent')
    run = HERE / 'runs' / args.run_id
    call = run / 'calls' / args.call_id
    call.mkdir(parents=True, exist_ok=False)
    exclusive_json(call / 'command.json', {'argv': sys.argv, 'api_key_value_included': False})
    exclusive_json(call / 'dispatch.json', {
        'arm': args.arm, 'role': args.role, 'model_alias_requested': MODEL,
        'reasoning': 'HIGH', 'output_ceiling': MAX_OUTPUT,
        'prompt_role': args.prompt_role, 'task_id': args.task_id,
        'completed_task_ids': args.completed_task,
        'prompt_sha256': hashlib.sha256(prompt.encode()).hexdigest(),
        'prompt_file': str(args.prompt.relative_to(ROOT)) if args.prompt.is_relative_to(ROOT) else 'private prompt',
        'actual_billing': 'UNKNOWN'})
    contents = [{'role': 'user', 'parts': [{'text': prompt}]}]
    try:
        counted = request('countTokens', {'contents': contents}, key)
        exclusive_json(call / 'count.json', counted)
    except Exception as exc:
        exclusive_json(call / 'count-error.json', {'error_type': type(exc).__name__,
            'error': scrub_error(str(exc)), 'exit_state': 'FAILED_OR_INTERRUPTED',
            'generation_request_sent': False})
        raise SystemExit('countTokens failed; no generation request sent')
    input_tokens = int(counted.get('totalTokens', 0))
    reserve_input = input_tokens + 1024
    reserve_usd = reserve_input * IN_RATE / 1_000_000 + MAX_OUTPUT * OUT_RATE / 1_000_000
    ledger_path = HERE / 'runs' / 'budget-ledger.json'
    ledger = json.loads(ledger_path.read_text()) if ledger_path.exists() else {
        'approved_total_cap_jpy': budget['total_cap_jpy'], 'rate_fuse_jpy': budget['rate_fuse_jpy'],
        'planning_fx_jpy_per_usd': FX, 'generation_calls_used': 0,
        'input_tokens_reserved': 0, 'output_tokens_reserved': 0,
        'estimated_usd': 0.0, 'reserved_usd': 0.0, 'actual_billed_cost': 'UNKNOWN',
        'calls': []}
    if ledger['generation_calls_used'] >= budget['max_generation_requests']:
        exclusive_json(call / 'budget-stop.json', {'reason': 'generation call ceiling', 'request_sent': False})
        raise SystemExit('generation ceiling reached; no request sent')
    if ledger['input_tokens_reserved'] + reserve_input > budget['max_total_counted_input_tokens_including_1024_per_call_overhead']:
        exclusive_json(call / 'budget-stop.json', {'reason': 'cumulative input ceiling', 'input_reservation': reserve_input, 'request_sent': False})
        raise SystemExit('input ceiling reached; no request sent')
    fuse_usd = budget['rate_fuse_jpy'] / FX
    charged_arm = 'B' if args.arm == 'PROCESS' else args.arm
    arm_ledger = ledger.setdefault('arms', {'A': {'calls': 0, 'input_tokens_reserved': 0, 'output_tokens_reserved': 0},
                                            'B': {'calls': 0, 'input_tokens_reserved': 0, 'output_tokens_reserved': 0}})
    arm = arm_ledger[charged_arm]
    if arm['calls'] >= budget['max_per_arm_generation_requests']:
        exclusive_json(call / 'budget-stop.json', {'reason': 'per-arm call ceiling', 'request_sent': False})
        raise SystemExit('per-arm generation ceiling reached; no request sent')
    if arm['input_tokens_reserved'] + reserve_input > budget['max_per_arm_input_tokens']:
        exclusive_json(call / 'budget-stop.json', {'reason': 'per-arm input ceiling', 'request_sent': False})
        raise SystemExit('per-arm input ceiling reached; no request sent')
    if arm['output_tokens_reserved'] + MAX_OUTPUT > budget['max_per_arm_output_tokens']:
        exclusive_json(call / 'budget-stop.json', {'reason': 'per-arm output ceiling', 'request_sent': False})
        raise SystemExit('per-arm output ceiling reached; no request sent')
    exposure = ledger['estimated_usd'] + ledger['reserved_usd'] + reserve_usd
    if exposure > fuse_usd:
        exclusive_json(call / 'budget-stop.json', {'reason': 'full 55k output reservation exceeds rate fuse',
            'exposure_usd': exposure, 'request_sent': False})
        raise SystemExit('rate fuse stopped dispatch; output ceiling not reduced')
    body = {'contents': contents, 'generationConfig': {
        'maxOutputTokens': MAX_OUTPUT, 'thinkingConfig': {'thinkingLevel': 'HIGH'}}}
    exclusive_json(call / 'request.json', body)
    exclusive_json(call / 'reservation.json', {'input_tokens': input_tokens,
        'input_overhead_tokens': 1024, 'output_ceiling': MAX_OUTPUT,
        'reserved_usd': reserve_usd, 'fuse_exposure_before_request_usd': exposure})
    ledger['generation_calls_used'] += 1
    ledger['input_tokens_reserved'] += reserve_input
    ledger['output_tokens_reserved'] += MAX_OUTPUT
    arm['calls'] += 1
    arm['input_tokens_reserved'] += reserve_input
    arm['output_tokens_reserved'] += MAX_OUTPUT
    ledger['reserved_usd'] += reserve_usd
    ledger['calls'].append({'call_id': args.call_id, 'arm': args.arm, 'role': args.role,
                            'status': 'RESERVED', 'actual_billed_cost': 'UNKNOWN'})
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + '\n')
    started = time.monotonic()
    try:
        response = request('generateContent', body, key)
        exclusive_json(call / 'response.raw.json', response)
    except Exception as exc:
        exclusive_json(call / 'request-error.json', {'error_type': type(exc).__name__,
            'error': scrub_error(str(exc)), 'provider_completion': 'UNKNOWN',
            'automatic_retry': False})
        raise SystemExit('generation failed or interrupted; preserved reservation; no retry')
    usage = response.get('usageMetadata', {})
    candidate = (response.get('candidates') or [{}])[0]
    visible = ''.join(part.get('text', '') for part in candidate.get('content', {}).get('parts', []) if not part.get('thought'))
    required_usage = ('promptTokenCount', 'candidatesTokenCount', 'thoughtsTokenCount')
    missing_usage = [key for key in required_usage if key not in usage]
    estimate = 'UNKNOWN' if missing_usage else (
        usage['promptTokenCount'] * IN_RATE +
        (usage['candidatesTokenCount'] + usage['thoughtsTokenCount']) * OUT_RATE) / 1_000_000
    result = {'input_tokens': usage.get('promptTokenCount', input_tokens),
        'cached_input_tokens': usage.get('cachedContentTokenCount'),
        'reasoning_tokens': usage.get('thoughtsTokenCount'),
        'visible_output_tokens': usage.get('candidatesTokenCount'),
        'rate_based_estimated_usd': estimate, 'actual_billed_cost': 'UNKNOWN',
        'missing_usage_fields': missing_usage,
        'model_version': response.get('modelVersion'), 'response_id': response.get('responseId'),
        'finish_reason': candidate.get('finishReason'), 'elapsed_seconds': time.monotonic() - started,
        'output_ceiling': MAX_OUTPUT}
    exclusive_json(call / 'usage.json', result)
    exclusive_json(call / 'visible.json', {'text': visible})
    if estimate == 'UNKNOWN':
        ledger['usage_integrity_status'] = 'UNKNOWN_STOP'
    else:
        ledger['reserved_usd'] = max(0, ledger['reserved_usd'] - reserve_usd)
        ledger['estimated_usd'] += estimate
    ledger['calls'][-1] = {'call_id': args.call_id, 'arm': args.arm, 'role': args.role,
                           'status': candidate.get('finishReason'), **result}
    ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + '\n')
    if missing_usage:
        exclusive_json(call / 'incomplete.json', {'reason': 'required usage metadata missing',
            'missing_fields': missing_usage, 'automatic_retry': False})
        raise SystemExit('usage incomplete; preserve and stop')
    if candidate.get('finishReason') != 'STOP':
        exclusive_json(call / 'incomplete.json', {'finish_reason': candidate.get('finishReason'),
            'automatic_retry': False, 'status': 'INCOMPLETE'})
        raise SystemExit('incomplete response preserved; no retry')
    print(json.dumps({'call_id': args.call_id, 'finish_reason': result['finish_reason'],
                      'estimated_usd': estimate, 'actual_billed_cost': 'UNKNOWN'}))


if __name__ == '__main__':
    main()
