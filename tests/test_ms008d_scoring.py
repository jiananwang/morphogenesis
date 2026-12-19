import json, sys, unittest
import hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'experiments/ms008d'))
import audit_scoring as audit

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

if __name__=='__main__':unittest.main()
