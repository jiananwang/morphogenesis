import json, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'experiments/ms008a'))
sys.path.insert(0,str(ROOT/'experiments/ms008c'))
import reconstruct
from metrics import score, historical_regression, cost_per_correct

class MS008ARegressionTests(unittest.TestCase):
    def test_evidence_reconstruction_and_denominators(self):
        rows=reconstruct.build()
        self.assertEqual(len(rows),400)
        counts={}
        for r in rows: counts[r['experiment']]=counts.get(r['experiment'],0)+1
        self.assertEqual(counts,{'MS007B-historical':80,'MS007B-fresh':160,'MS007C-repeat':160})
    def test_c1_c3_case_level_comparison_is_exact(self):
        root=ROOT/'experiments/ms007c/gemini-resume/runs/0001'
        c1=reconstruct.verdict_rows(json.loads((root/'predict/C1/result.json').read_text())['text'],'predict','C1')
        c3=reconstruct.verdict_rows(json.loads((root/'predict/C3/result.json').read_text())['text'],'predict','C3')
        self.assertEqual(c1,c3)
        self.assertEqual(sum(v=='UNKNOWN' for v in c1.values()),6)
    def test_historical_scores_reconcile(self):
        codes=reconstruct.historical_codes()
        self.assertEqual(codes['A']['predict'],'PPPPPPPP')
        self.assertEqual(codes['B']['predict'],'PFP?PPPF')
        self.assertEqual(codes['C1']['predict'],'P?P???P?')
    def test_knowledge_ids_unique_and_source_exists(self):
        d=json.loads((ROOT/'experiments/ms008a/knowledge_units.json').read_text())
        ids=[u['knowledge_id'] for u in d['units']]
        self.assertEqual(len(ids),len(set(ids)))
        self.assertTrue(all((ROOT/u['source_artifact']).exists() for u in d['units']))
    def test_mutation_traceability(self):
        ids={u['knowledge_id'] for u in json.loads((ROOT/'experiments/ms008a/knowledge_units.json').read_text())['units']}
        ops=json.loads((ROOT/'experiments/ms008b/mutation_candidates.json').read_text())['operations']
        self.assertTrue(all(set(o['target_knowledge_ids'])<=ids for o in ops))
    def test_unknown_not_scored_correct_or_zero(self):
        r=score(['PASS','FAIL'],['UNKNOWN','FAIL'])
        self.assertEqual(r['denominator'],2)
        self.assertEqual(r['correct_autonomous_decisions'],1)
        self.assertEqual(r['unknown_count'],1)
        self.assertAlmostEqual(r['selective_accuracy'],1.0)
    def test_metrics_boundaries_and_zero_denominators(self):
        r=score(['PASS','FAIL'],['PASS','PASS'])
        self.assertEqual(r['false_pass_count'],1)
        self.assertIsNone(cost_per_correct(1.0,0))
        self.assertIsNone(score(['PASS'],['UNKNOWN'],[True])['selective_accuracy'])
        self.assertIsNone(historical_regression(['FAIL'],['FAIL'])['rate'])
    def test_historical_artifacts_immutable_by_manifest(self):
        for folder,manifest in [('experiments/ms007a','MANIFEST.sha256'),('experiments/ms007b','MANIFEST.sha256'),('experiments/ms007b','RESULTS.sha256')]:
            base=ROOT/folder
            for line in (base/manifest).read_text().splitlines():
                digest,name=line.split('  ',1)
                import hashlib
                self.assertEqual(hashlib.sha256((base/name).read_bytes()).hexdigest(),digest,name)
    def test_no_holdout_answers_in_prepared_protocol(self):
        c=ROOT/'experiments/ms008c'
        self.assertFalse(list(c.rglob('holdout*.json')))
        self.assertFalse(list(c.rglob('answer_key*')))

if __name__=='__main__': unittest.main()
