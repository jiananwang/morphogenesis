import hashlib, json
from pathlib import Path

repo=Path(__file__).resolve().parents[4]
run=Path(__file__).resolve().parent
adapters=('commons_csv_1_14_1','opencsv_5_12_0')
expected=json.loads((repo/'experiments/ms009b/public-materials/expected-c0.json').read_text(encoding='utf-8'))
outputs={}
actual={}
actual_hashes={}
for task in ('T1','T2'):
    arm_records=[]
    for arm in ('A','B'):
        data=[]
        for attempt in ('java-attempt-01','java-attempt-02'):
            p=repo/f'experiments/ms009b/runs/20261220T024230Z/tasks/{task}/{arm}/{attempt}/stdout.jsonl'
            raw=p.read_bytes(); actual_hashes[f'{task}/{arm}/{attempt}']=hashlib.sha256(raw).hexdigest()
            data.append(raw)
        if data[0]!=data[1]: raise SystemExit(f'Java repeat differs for {task}/{arm}')
        arm_records.append(data[0])
    if arm_records[0]!=arm_records[1]: raise SystemExit(f'Java arm outputs differ for {task}')
    actual[task]={}
    for line in arm_records[0].decode('utf-8').splitlines():
        row=json.loads(line); cid=row['case_id']; actual[task][cid]={}
        for adapter in adapters:
            v=row[adapter]
            if v.get('status')=='returned': actual[task][cid][adapter]={'outcome':'rows','rows':v['rows']}
            elif v.get('status')=='exception': actual[task][cid][adapter]={'outcome':'exception','exception_class':v['exception_class']}
            else: raise SystemExit(f'unknown Java status for {task}/{cid}/{adapter}')
    if len(actual[task])!=4: raise SystemExit(f'Java case count mismatch for {task}')

results={}
for arm in ('A','B'):
    preds=json.loads((run/f'worker-{arm.lower()}-response.txt').read_text(encoding='utf-8'))['predictions']
    predmap={(x['case_id'],x['adapter']):x for x in preds}
    if len(predmap)!=16: raise SystemExit(f'{arm} prediction count mismatch')
    actual_correct=contract_correct=unknown=actual_false_pass=actual_false_fail=0
    for task in ('T1','T2'):
        for cid in actual[task]:
            for adapter in adapters:
                p=predmap.get((cid,adapter)); obs=actual[task][cid][adapter]
                if p is None: raise SystemExit(f'{arm} missing prediction {cid}/{adapter}')
                if p['outcome']=='unknown': unknown+=1
                exact=(p['outcome']==obs['outcome'])
                if exact and p['outcome']=='rows': exact=(p.get('rows')==obs.get('rows'))
                if exact and p['outcome']=='exception': exact=(p.get('exception_class')==obs.get('exception_class'))
                if exact: actual_correct+=1
                c0row=expected[task][cid]
                c0ok=p['outcome']=='rows' and p.get('rows')==c0row
                if c0ok: contract_correct+=1
                actual_violation=obs['outcome']!='rows' or obs.get('rows')!=c0row
                if actual_violation and p['outcome']=='rows': actual_false_pass+=1
                if not actual_violation and p['outcome']!='rows': actual_false_fail+=1
    results[arm]={'predictions':16,'exact_actual_output_correct':actual_correct,'c0_contract_correct':contract_correct,'unknown':unknown,'false_pass_on_actual_c0_violation':actual_false_pass,'false_fail_on_actual_c0_compliant_output':actual_false_fail}
summary={'run_id':'subagent-pilot-01','evaluation':'mechanical local scoring after output freeze','actual_java_output_hashes':actual_hashes,'expected_c0_sha256':hashlib.sha256((repo/'experiments/ms009b/public-materials/expected-c0.json').read_bytes()).hexdigest(),'arms':results,'paired_difference_exact_actual_B_minus_A':results['B']['exact_actual_output_correct']-results['A']['exact_actual_output_correct'],'paired_difference_c0_contract_B_minus_A':results['B']['c0_contract_correct']-results['A']['c0_contract_correct'],'actual_billing':'no external provider API request; subagent platform billing unavailable','causal_claim':False,'ms008c_accessed':False}
(run/'score.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'A':results['A'],'B':results['B'],'delta_actual':summary['paired_difference_exact_actual_B_minus_A'],'delta_c0':summary['paired_difference_c0_contract_B_minus_A']}))
