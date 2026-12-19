"""Offline structural, provenance and history checks. No network access."""
import csv, hashlib, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE));sys.path.insert(0,str(ROOT/'experiments/ms008c'))
import reconstruct
from metrics import score, historical_regression, cost_per_correct

def check_manifest(folder, manifest):
    for line in (folder/manifest).read_text().splitlines():
        digest,rel=line.split('  ',1)
        assert hashlib.sha256((folder/rel).read_bytes()).hexdigest()==digest,rel

def main():
    rows=reconstruct.build()
    assert len(rows)==400
    grouped={}
    for r in rows: grouped.setdefault((r['experiment'],r['arm'],r['phase']),[]).append(r)
    expected={'MS007B-historical':8,'MS007B-fresh':16,'MS007C-repeat':16}
    for (exp,arm,phase),group in grouped.items(): assert len(group)==expected[exp]
    units=json.loads((HERE/'knowledge_units.json').read_text())['units']
    ids=[u['knowledge_id'] for u in units]
    assert len(ids)==len(set(ids))
    for u in units:
        source=ROOT/u['source_artifact']
        assert source.exists(),u['knowledge_id']
        assert u['original_text']
        assert isinstance(u.get('supporting_evidence'),list)
    known=set(ids)
    deliveries=json.loads((HERE/'knowledge_deliveries.json').read_text())
    for d in deliveries:
        if d['status']!='DELIVERED': continue
        req=ROOT/d['request_artifact']; assert req.exists()
        packet=json.loads(json.loads(req.read_text())['contents'][0]['parts'][0]['text'].splitlines()[-1])
        payload=packet.get('reference')
        digest=hashlib.sha256(json.dumps(payload,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
        assert digest==d['payload_sha256']
        assert set(d['knowledge_ids'])<=known
    attribution=list(csv.DictReader((HERE/'attribution_matrix.csv').open(encoding='utf-8')))
    assert attribution
    for a in attribution:
        assert a['knowledge_id'] in known
        for ref in a['evidence_reference'].split('; '): assert (ROOT/ref).exists(),ref
    ops=json.loads((ROOT/'experiments/ms008b/mutation_candidates.json').read_text())['operations']
    for op in ops:
        assert op['target_knowledge_ids']
        assert set(op['target_knowledge_ids']) <= known,op['operation_id']
        assert op['operation_type'] in {'KEEP','REFINE','SPLIT','MERGE','DEMOTE','RETIRE'}
        for field in ('evidence','rationale','proposed_change','expected_benefit','potential_harm','validation_requirement','rollback_condition'):
            assert op[field]
    # All phase labels preserve UNKNOWN/NOT_RUN distinct from truth.
    assert any(r['judgment']=='UNKNOWN' for r in rows)
    assert any(r['judgment']=='NOT_RUN' for r in rows)
    assert any(r['attempt_status']=='PARTIAL_MAX_TOKENS' for r in rows)
    # Ensure the holdout is only a protocol, with no hidden case or label file.
    cdir=ROOT/'experiments/ms008c'
    assert not list(cdir.rglob('holdout*.json')) and not list(cdir.rglob('answer_key*'))
    assert 'No API calls or holdout cases have been created' in (cdir/'PREREGISTRATION.md').read_text()
    # Check archived manifests for MS007 artifacts; do not rewrite them.
    check_manifest(ROOT/'experiments/ms007a','MANIFEST.sha256')
    check_manifest(ROOT/'experiments/ms007b','MANIFEST.sha256')
    check_manifest(ROOT/'experiments/ms007b','RESULTS.sha256')
    # Formula tests: UNKNOWN stays out of correct count and inside opportunity count.
    m=score(['PASS','FAIL','PASS'],['PASS','UNKNOWN','FAIL'],[None,True,False])
    assert m['denominator']==3 and m['correct_autonomous_decisions']==1
    assert m['unknown_count']==1 and m['false_pass_count']==0 and m['false_fail_count']==1
    assert m['justified_unknown_count']==1 and cost_per_correct(1.0,0) is None
    assert historical_regression(['PASS','PASS'],['PASS','UNKNOWN'])['rate']==0.5
    print('PASS: reconstruction rows, denominators, knowledge IDs/provenance, mutations, UNKNOWN, no-leak protocol and historical manifests')

if __name__=='__main__': main()
