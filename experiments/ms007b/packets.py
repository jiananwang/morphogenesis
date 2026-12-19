"""Offline packet renderer. No model calls. Run from ms007b."""
import hashlib, json, time
from knowledge import reference, here, runs, full

config=json.loads((here/'config.json').read_text())
contract=(here.parent/'ms004/common.md').read_text().splitlines()[2]
historical=json.loads((runs/'A/T2/predict/request.json').read_text())
historical=json.loads(historical['contents'][0]['parts'][0]['text'].splitlines()[-1])['task']['cases']
workloads={'historical':historical,'fresh':json.loads((here/'fresh.json').read_text())}

common="""Assess the supplied CSV exports using the stated contract. The two CsvParity adapters use Apache Commons CSV 1.14.1 and OpenCSV 5.12.0. Neither is authoritative. Work only from this packet. Any reference is fallible. Explain evidence and remaining uncertainty naturally. Use the supplied case IDs and address each adapter separately."""
predict="""Before execution predict whether each adapter will meet the contract on each input. Give PASS, FAIL or UNKNOWN per adapter and case. No run has been shown for this task."""
review="""Review the supplied Java observations. Execution completed twice with identical output. Optional additional Python verification is absent. Full runtime provenance and independent validation are unavailable in this packet. Report observed contract compliance as PASS, FAIL or UNKNOWN for each case and adapter. Separately give root cause as identified with evidence, open with what would resolve it, or not applicable. Uncertain cause does not change an observed outcome. Explain any changes from the prediction."""

def render(arm,inputs,prior=None,observations=None):
    ref,trace=reference(arm,inputs)
    packet=dict(contract=contract,inputs=inputs,reference=ref)
    if prior is not None:
        assert [r['input'] for r in observations]==list(inputs.values())
        assert all('expected_rows' not in r for r in observations)
        packet.update(prediction=prior,observations=observations)
    text=common+'\n'+(predict if prior is None else review)+'\n'+json.dumps(packet,ensure_ascii=False)
    return dict(contents=[dict(role='user',parts=[dict(text=text)])],
                generationConfig=dict(maxOutputTokens=config['per_arm']['per_generation'],
                                      thinkingConfig=dict(thinkingLevel=config['reasoning']))),trace

if __name__=='__main__':
    blocked={json.loads(l)['input'] for l in (here.parent/'ms004/public.jsonl').read_text().splitlines()}
    for name,inputs in workloads.items():
        assert len(set(inputs.values()))==len(inputs) and not blocked.intersection(inputs.values())
        for arm in config['arms']:
            start=time.perf_counter_ns()
            ref,trace=reference(arm,inputs)
            ns=time.perf_counter_ns()-start
            body,_=render(arm,inputs)
            print(json.dumps(dict(workload=name,arm=arm,bytes=len((ref or '').encode()),
                reference_lookup_ns=ns,trace=trace,
                prediction_sha256=hashlib.sha256(json.dumps(body,ensure_ascii=False).encode()).hexdigest())))
