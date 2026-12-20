import json
import hashlib
from pathlib import Path
import tempfile
import unittest
import sys

ROOT = Path(__file__).resolve().parents[1]
MS009A = ROOT / 'experiments/ms009a'
MS009B = ROOT / 'experiments/ms009b'


class MS009PreflightTests(unittest.TestCase):
    def test_baseline_freeze_points_to_requested_start(self):
        freeze = json.loads((MS009A / 'freeze.json').read_text())
        self.assertEqual(freeze['starting_commit'], '3c610e94952913e8b773488326fa879c6c53b9ff')
        self.assertFalse(freeze['ms008c_accessed'])
        self.assertTrue(freeze['private_materials_are_not_in_git'])

    def test_historical_source_inventory_excludes_reserved_material(self):
        manifest = json.loads((MS009A / 'source_manifest.json').read_text())
        paths = [row['path'] for row in manifest['files']]
        self.assertFalse(any(p.startswith('experiments/ms008c/') for p in paths))
        self.assertGreater(len(paths), 500)
        for row in manifest['files']:
            data = (ROOT / row['path']).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), row['sha256'], row['path'])

    def test_evidence_packet_is_hashed_and_contains_no_future_fixture_ids(self):
        packet_path = MS009A / 'evidence_packet.json'
        packet = json.loads(packet_path.read_text())
        freeze = json.loads((MS009A / 'freeze.json').read_text())
        self.assertEqual(hashlib.sha256(packet_path.read_bytes()).hexdigest(), freeze['history_evidence_packet']['sha256'])
        self.assertEqual(len(packet['records']), freeze['history_evidence_packet']['record_count'])
        self.assertGreaterEqual(len(packet['records']), 50)
        self.assertFalse(any('MS009-T1-' in row['content'] or 'MS009-T2-' in row['content'] for row in packet['records']))
        self.assertFalse(any(row['source'].startswith('experiments/ms008c/') for row in packet['records']))

    def test_resource_envelope_math_and_full_output_no_retry(self):
        budget = json.loads((MS009B / 'budget-proposal.json').read_text())
        b = budget['proposed_complete_pilot']
        output = b['max_total_output_tokens'] * 7.5 / 1_000_000 * 200
        inputs = b['max_total_counted_input_tokens_including_1024_per_call_overhead'] * 1.5 / 1_000_000 * 200
        self.assertEqual(output, 1155)
        self.assertEqual(inputs, 135)
        self.assertEqual(output + inputs, 1290)
        self.assertLessEqual(output + inputs, b['rate_fuse_jpy'])
        self.assertEqual(b['max_output_tokens_per_request'], 55000)
        self.assertEqual(budget['option_jpy_500']['max_generation_requests_if_full_output_reserved'], 4)
        self.assertIn('Never retry', budget['dispatch_rules'][4])

    def test_dispatch_fails_closed_without_owner_approval(self):
        code = (MS009B / 'dispatch.py').read_text()
        self.assertIn("OWNER_APPROVAL.json", code)
        self.assertIn("if not approval_path.is_file()", code)
        self.assertIn("no request sent", code)
        self.assertIn("automatic_retry", code)

    def test_amended_budget_preserves_failures_and_authorizes_append_only_continuation(self):
        approval = json.loads((MS009B / 'OWNER_APPROVAL.json').read_text())
        self.assertEqual(approval['approved_total_cap_jpy'], 2000)
        self.assertEqual(approval['approved_rate_fuse_jpy'], 1600)
        self.assertEqual(approval['maximum_generation_requests'], 14)
        self.assertEqual(approval['maximum_output_tokens_per_request'], 55000)
        self.assertEqual(approval['approved_model_alias'], 'gemini-helium')
        self.assertEqual(approval['reasoning'], 'HIGH')
        self.assertIn(approval['activation_status'], {
            'RESUMPTION_AUTHORIZED_PENDING_GATES', 'READY', 'SUSPENDED_AFTER_INCOMPLETE_REQUEST'})
        if approval['activation_status'] == 'SUSPENDED_AFTER_INCOMPLETE_REQUEST':
            self.assertIn('HTTP 503', approval['suspension_reason'])
        self.assertEqual(approval['max_total_counted_input_tokens_including_1024_per_call_overhead'], 450000)
        self.assertEqual(approval['max_per_arm_input_tokens'], 450000)
        self.assertIn('Custodian selected 450000', approval['input_limit_decision'])
        ledger = json.loads((MS009B / 'runs/budget-ledger.json').read_text())
        self.assertEqual(ledger['generation_calls_used'], 3)
        self.assertEqual(ledger['reserved_usd'], 1.9019475)
        self.assertEqual(ledger['actual_billed_cost'], 'UNKNOWN')
        amendment_path = MS009B / 'runs/20261219T205754Z/OWNER_RESUMPTION_AMENDMENT.json'
        amendment = json.loads(amendment_path.read_text())
        self.assertTrue(amendment['failed_attempt_handling']['preserve_as_failed'])
        self.assertTrue(amendment['failed_attempt_handling']['do_not_modify_or_overwrite'])
        self.assertEqual(amendment['failed_attempt_handling']['retain_full_reservation_usd'], 0.6339825)
        self.assertEqual(amendment['resumption_authorization']['additional_attempts_authorized'], 1)
        self.assertEqual(amendment['approved_budget_limits']['max_total_counted_input_tokens_including_1024_per_call_overhead'], 300000)
        self.assertEqual(amendment['approved_budget_limits']['max_per_arm_input_tokens'], 300000)
        latest_amendment = json.loads((ROOT / approval['resumption_amendment']).read_text())
        self.assertTrue(latest_amendment['new_attempt_authorization']['authorized'])
        self.assertEqual(latest_amendment['active_limits']['max_total_counted_input_tokens_including_1024_per_call_overhead'], 450000)
        attestation = approval['candidate_executor_attestation']
        for field in ('filesystem_isolated', 'network_disabled', 'credentials_absent',
                      'private_evaluation_absent'):
            self.assertIs(attestation[field], True, field)
        self.assertFalse(attestation['candidate_code_executed'])
        self.assertIsNone(attestation['candidate_source_snapshot_sha256'])
        self.assertTrue(attestation['evidence_references'])
        code = (MS009B / 'dispatch.py').read_text()
        self.assertIn("candidate executor isolation evidence is incomplete; no request sent", code)
        self.assertIn("private_evaluation_absent", code)

    def test_prompt_audit_rejects_private_fixture_and_allows_task_scoped_worker(self):
        sys.path.insert(0, str(MS009B))
        from audit_prompt import audit
        with tempfile.TemporaryDirectory() as tmp:
            private = Path(tmp)
            (private / 'task-inputs.json').write_text(json.dumps({
                'T1': {'cases': [{'case_id': 'synthetic-case-1', 'input': 'synthetic,input'}]},
                'T2': {'cases': [{'case_id': 'synthetic-case-2', 'input': 'other,input'}]}}))
            (private / 'mechanism-evaluation.json').write_text(json.dumps({'fixtures': []}))
            (private / 'expected-c0.json').write_text(json.dumps({'T1': [], 'T2': []}))
            fixture = {'case_id': 'synthetic-case-1', 'input': 'synthetic,input'}
            with self.assertRaises(ValueError):
                audit(f"Do this: {fixture['input']}", 'EVOLUTION', private_root=private)
            audit(f"Current task {fixture['case_id']}: {fixture['input']}", 'WORKING', 'T1',
                  private_root=private)
            with self.assertRaises(ValueError):
                audit(f"Current task {fixture['case_id']}: {fixture['input']}", 'WORKING', 'T2',
                      private_root=private)

    def test_public_material_manifest_preserves_prior_commitments(self):
        materials = MS009B / 'public-materials'
        manifest = {}
        for line in (materials / 'MANIFEST.sha256').read_text().splitlines():
            digest, name = line.split('  ', 1)
            manifest[name] = digest
            self.assertEqual(hashlib.sha256((materials / name).read_bytes()).hexdigest(), digest)
        old_commitment = {}
        for line in (materials / 'commitment.json').read_text().splitlines():
            digest, path = line.split('  ', 1)
            old_commitment[Path(path).name] = digest
        self.assertTrue(old_commitment)
        for name, digest in old_commitment.items():
            self.assertEqual(manifest[name], digest)
        public_note = (materials / 'README.md').read_text().lower()
        self.assertIn('not secret, sealed, blind', public_note)

    def test_dispatch_and_prompt_sources_are_syntax_valid(self):
        import py_compile
        for path in (MS009B / 'dispatch.py', MS009B / 'audit_prompt.py',
                     MS009A / 'build_evidence_packet.py'):
            py_compile.compile(str(path), doraise=True)


if __name__ == '__main__':
    unittest.main()
