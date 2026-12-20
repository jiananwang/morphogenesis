import json, sys, unittest
import hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'experiments/ms008d'))
import audit_scoring as audit
import resume_loop

class AdapterAwareScoringTests(unittest.TestCase):
    def test_reordered_columns_map_by_header(self):
        text='''| Case | OpenCSV 5.12.0 | Apache Commons CSV 1.14.1 |\n| --- | --- | --- |\n| N1 | FAIL | UNKNOWN |\n| N2 | PASS | PASS |\n'''
        mapping,table,header=audit.parse_verdict_table(text)
        self.assertEqual(list(mapping),['opencsv_5_12_0','commons_csv_1_14_1'])
        self.assertEqual(table['N1']['opencsv_5_12_0'],'FAIL')
        self.assertEqual(table['N1']['commons_csv_1_14_1'],'UNKNOWN')

    def test_duplicate_adapter_headers_rejected(self):
        text='''| Case | Commons CSV 1.14.1 | Apache Commons CSV 1.14.1 | OpenCSV 5.12.0 |\n| --- | --- | --- | --- |\n| N1 | PASS | FAIL | PASS |\n'''
        with self.assertRaises(audit.AmbiguousAdapterMapping): audit.parse_verdict_table(text)

    def test_incomplete_adapter_mapping_rejected(self):
        text='''| Case | Commons CSV 1.14.1 |\n| --- | --- |\n| N1 | PASS |\n'''
        with self.assertRaises(audit.AmbiguousAdapterMapping): audit.parse_verdict_table(text)

    def test_ms007c_arm_b_additive_correction(self):
        d=json.loads((ROOT/'experiments/ms008d/corrected_scores.json').read_text())
        b=d['prediction']['B']
        self.assertEqual((b['correct'],b['unknown'],b['incorrect'],b['denominator']),(8,8,0,16))
        for arm,row in d['post_execution_review_recomputed'].items():
            self.assertEqual((row['correct'],row['unknown'],row['incorrect'],row['denominator']),(16,0,0,16),arm)
        old=json.loads((ROOT/'experiments/ms007c/gemini-resume/scores.json').read_text())
        self.assertEqual((old['prediction']['B']['correct'],old['prediction']['B']['incorrect']),(7,1))

    def test_all_ms007c_predictions_and_reviews_audited(self):
        d=json.loads((ROOT/'experiments/ms008d/mapping_audit.json').read_text())
        self.assertEqual(len(d['mappings']),10)
        b=[x for x in d['mappings'] if x['arm']=='B' and x['phase']=='prediction'][0]
        self.assertEqual(b['adapter_column_order'],['opencsv_5_12_0','commons_csv_1_14_1'])

    def test_feedback_corpus_evidence_digests(self):
        d=json.loads((ROOT/'experiments/ms008d/feedback_corpus.json').read_text())
        for row in d['records']:
            self.assertEqual(set(row['evidence']),set(row['evidence_sha256']))
            for ref,digest in row['evidence_sha256'].items():
                self.assertEqual(hashlib.sha256((ROOT/ref).read_bytes()).hexdigest(),digest,ref)

    def test_protocol_v3_lock_and_budget_amendment(self):
        base=ROOT/'experiments/ms008d/protocol-v3'
        lock=json.loads((base/'lock.json').read_text())
        for rel,digest in lock['files'].items():
            self.assertEqual(hashlib.sha256((base/rel).read_bytes()).hexdigest(),digest,rel)
        cfg=json.loads((base/'budget_config.json').read_text())
        self.assertEqual(cfg['max_output_tokens_per_generation_request'],55000)
        self.assertEqual(cfg['approved_total_jpy'],500)
        self.assertEqual(cfg['rate_based_fuse_jpy'],400)

    def test_worker_payload_extracts_only_declared_entries(self):
        response='''Decision text with internal ledger KE-HYP-001.\n```json\n{\"published_worker_entries\":[{\"id\":\"KE-CSV-001\",\"claim\":\"bounded\"}],\"excluded_from_worker_payload\":[\"KE-HYP-001\"]}\n```'''
        payload=resume_loop.worker_payload(response)
        self.assertIn('KE-CSV-001',payload)
        self.assertNotIn('KE-HYP-001',payload)

    def test_worker_payload_rejects_unstructured_proposal(self):
        with self.assertRaises(ValueError): resume_loop.worker_payload('No worker payload here')

    def test_continuation_decision_formats(self):
        text='''Expected value of another cycle: High.\nExisting public evidence path: `experiments/ms007c/gemini-resume/runs/0001/java/raw.jsonl`\nExpected check: Compare N1 escaped input and exception with E1-1.\nFinal decision: CONTINUE'''
        self.assertEqual(resume_loop.final_disposition(text),'CONTINUE')
        expected,path=resume_loop.continuation_fields(text)
        self.assertEqual(expected,'Compare N1 escaped input and exception with E1-1.')
        self.assertEqual(path,'experiments/ms007c/gemini-resume/runs/0001/java/raw.jsonl')
        markdown='- **Existing public evidence path:** `experiments/ms007c/gemini-resume/runs/0001/java/raw.jsonl`\n- **Expected check:** Inspect raw N1.\nFinal decision: CONTINUE'
        self.assertEqual(resume_loop.continuation_fields(markdown),('Inspect raw N1.','experiments/ms007c/gemini-resume/runs/0001/java/raw.jsonl'))

if __name__=='__main__':unittest.main()
