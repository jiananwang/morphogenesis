"""Synthetic public counterexamples only. No experimental events are written."""
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from jsonschema import ValidationError

from attempt import capture, status
from check_run import check
from measure import measure
from validate_jsonl import parse_json, required_formats

STAMP = "2026-12-18T00:00:00Z"


class Integrity(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "proof").write_bytes(b"public")
        self.event = dict(schema_version="0.1", experiment_id="test", node_id="N-0001",
                          event_id="E-000001", timestamp=STAMP, round=1, primitive="selection",
                          judge_mode="human", gain="material", summary="single example only", action="close",
                          verdict="no_signal", is_failure_trace=False, failure_category=None,
                          cost=dict(model="test", tokens_in=1, tokens_out=2, human_minutes=1),
                          closure=dict(scope="one input", assumptions=["unchanged input"],
                                       tools="test v1", contract="C0", environment="test v1",
                                       invalidate_if="digest changes", reopen_when="new input"),
                          evidence_refs=[dict(kind="runner_diff", ref="proof",
                                              digest=hashlib.sha256(b"public").hexdigest())])
        self.node = dict(schema_version="0.1", experiment_id="test", node_id="N-0001",
                         track="parity_dumbbell", direction="downward", question="any signal?",
                         target=dict(repo="test", commit_sha="abcdef0", subject="fixture"),
                         budget=dict(max_rounds=3, rounds_used=1, max_units=20, units_used=0,
                                     consecutive_zero_gain_rounds=0),
                         status="closed", updated_at=STAMP, wake_up_condition=None,
                         last_event_id=self.event["event_id"])

    def verify(self, events=None, nodes=None, previous=b""):
        for name, rows in (("FRONTIER", nodes or [self.node]), ("EVOLUTION", events or [self.event])):
            (self.root / (name + ".jsonl")).write_text(
                "".join(json.dumps(row) + "\n" for row in rows))
        check(self.root, previous)

    def test_missing_format_dependency(self):
        with patch("validate_jsonl.FormatChecker") as factory:
            factory.return_value.checkers = {}
            with self.assertRaisesRegex(RuntimeError, "date-time"):
                required_formats()

    def test_schema(self):
        self.verify()
        self.verify([dict(self.event, is_failure_trace=True, failure_category="other")])
        for change in [dict(failure_category="other"), dict(is_failure_trace=True),
                       dict(is_failure_trace=True, failure_category="bogus"),
                       dict(timestamp="yesterday"), dict(verdict=None), dict(verdict="ambiguous_suspend"),
                       dict(closure=None), dict(evidence_refs=[]), dict(closure=dict(self.event["closure"], scope=" "))]:
            with self.subTest(change=change), self.assertRaises(ValidationError):
                self.verify([dict(self.event, **change)])
        with self.assertRaises(ValidationError):
            self.verify(nodes=[dict(self.node, status="suspended")])

    def test_validator(self):
        for text in ('{"a":1,"a":2}', 'NaN', ''):
            with self.assertRaises(ValueError):
                parse_json(text)
        script = Path(__file__).with_name("validate_jsonl.py")
        for value, code in [(b"", 0), (b"\n", 1), (b"\xff", 1), (b"{}", 1)]:
            data = self.root / "input"
            data.write_bytes(value)
            run = subprocess.run([sys.executable, script, script.with_name("frontier.schema.json"),
                                  data], capture_output=True)
            self.assertEqual(run.returncode, code)

    def test_identity(self):
        for change in [dict(experiment_id="other"), dict(node_id="N-9999")]:
            with self.assertRaises(ValueError):
                self.verify([dict(self.event, **change)])
        with self.assertRaises(ValueError):
            self.verify(nodes=[self.node]*2)
        with self.assertRaises(ValueError):
            self.verify([self.event]*2)
        for change in [dict(parent_node_id="N-0001"), dict(last_event_id="E-123456"),
                       dict(status="open")]:
            with self.assertRaises(ValueError):
                self.verify(nodes=[dict(self.node, **change)])

    def test_budget(self):
        b = self.node["budget"]
        b["units_used"] = 20
        self.event["new_cases"] = list(map(str, range(20)))
        self.verify()
        for change in [dict(rounds_used=0), dict(units_used=19), dict(tokens_used=2),
                       dict(max_tokens=3), dict(max_units=19)]:
            with self.assertRaises(ValueError):
                self.verify(nodes=[dict(self.node, budget=dict(b, **change))])
        b.update(units_used=21, max_units=21)
        self.event["new_cases"].append("extra")
        with self.assertRaises(ValueError):
            self.verify()

    def test_evidence(self):
        for ref in ["missing", "../outside", "/etc/os-release", "proof"]:
            self.event["evidence_refs"][0]["ref"] = ref
            (self.root / "proof").write_bytes(b"changed")
            with self.assertRaises(ValueError):
                self.verify()

    def test_reopen(self):
        self.verify()
        frozen = (self.root / "EVOLUTION.jsonl").read_bytes()
        self.node["budget"]["rounds_used"] = 2
        action = dict(self.event, round=2, action="invalidate", event_id="E-000002",
                      reopens="E-000001", summary="new input", verdict=None)
        del action["closure"]
        self.node.update(status="open", last_event_id="E-000002")
        self.verify([self.event, action], previous=frozen)
        for change in [dict(reopens="E-000002"), dict(action="wake_up")]:
            with self.assertRaises(ValueError):
                self.verify([self.event, dict(action, **change)])
        with self.assertRaises(ValueError):
            self.verify([dict(self.event, summary="rewrite"), action], previous=frozen)
        self.event.pop("closure")
        self.event.update(action="suspend", verdict="ambiguous_suspend",
                          wake_up_condition=dict(trigger_type="contract_clarification",
                                                 condition="owner publishes C1"))
        self.verify([self.event, dict(action, action="wake_up")])

    def test_limits_and_corrections(self):
        event = dict(self.event, action="record_evidence", verdict=None,
                     is_failure_trace=True, failure_category="other")
        del event["closure"], event["gain"]
        second = dict(self.event, event_id="E-000002", corrects="E-000001")
        self.node["last_event_id"] = second["event_id"]
        self.verify([event, second])
        with self.assertRaises(ValueError):
            self.verify([event, dict(second, corrects="E-000002")])
        with self.assertRaises(ValueError):
            self.verify([event, dict(second, round=6)])
        with self.assertRaises(ValueError):
            self.verify([dict(event, new_cases=["same"]), dict(second, new_cases=["same"])])
        with self.assertRaises(ValueError):
            self.verify([dict(event, new_cases=["n"+str(i) for i in range(20)]),
                         dict(second, new_cases=["one more"])])

    def test_gain_history(self):
        first = dict(self.event, action="record_evidence", verdict=None, gain="zero")
        del first["closure"]
        second = dict(self.event, event_id="E-000002", round=2, gain="zero")
        self.node.update(last_event_id="E-000002")
        budget = self.node["budget"]
        budget["rounds_used"] = 2
        with self.assertRaisesRegex(ValueError, "gain count"):
            self.verify([first, second])
        self.verify([first, dict(second, gain="material")])
        budget["consecutive_zero_gain_rounds"] = 2
        self.verify([first, second])
        with self.assertRaisesRegex(ValueError, "unknown gain"):
            self.verify([first, dict(second, gain="unknown")])
        with self.assertRaisesRegex(ValueError, "missing round judgment"):
            self.verify([dict(first, evidence_refs=[]), second])
        self.node["status"] = "open"
        with self.assertRaisesRegex(ValueError, "stop required"):
            self.verify([first, dict(first, round=2, event_id="E-000002")])

    def test_historical_stop(self):
        events = [dict(self.event, gain="zero", round=i, event_id=f"E-{i:06}")
                  for i in range(1, 4)]
        for e in events[:2]:
            del e["closure"]
            e.update(action="record_evidence", verdict=None)
        events[-1]["gain"] = "material"
        self.node.update(last_event_id="E-000003")
        self.node["budget"]["rounds_used"] = 3
        with self.assertRaisesRegex(ValueError, "stop required"):
            self.verify(events)

    def test_interruption(self):
        path = self.root / "0001"
        path.mkdir()
        (path / "stdout.log").write_bytes(b"partial")
        self.assertEqual(status(path), "INCOMPLETE")
        capture(self.root, [sys.executable, "-c", "pass"])
        self.assertEqual(status(self.root / "0002"), "SUCCESS")
        self.assertFalse((path / "exit.txt").exists())
        self.assertEqual((path / "stdout.log").read_bytes(), b"partial")
        (path / "exit.txt").write_bytes(b"0")
        self.assertEqual(status(path), "INCOMPLETE")
        self.assertEqual(capture(self.root, [str(self.root / "absent")]), 127)
        self.assertFalse((self.root / "0003/exit.txt").exists())
        self.assertEqual(status(self.root / "0003"), "INCOMPLETE")

    def test_retry(self):
        capture(self.root, [sys.executable, "-c", "import sys; print('failed',file=sys.stderr); sys.exit(7)"])
        capture(self.root, [sys.executable, "-c", "print('ok')"])
        self.assertEqual(status(self.root / "0001"), "FAILED")
        self.assertEqual((self.root / "0001/exit.txt").read_text(), "7\n")
        self.assertEqual((self.root / "0001/stderr.log").read_text(), "failed\n")
        self.assertEqual((self.root / "0002/exit.txt").read_text(), "0\n")
        self.assertEqual(json.loads((self.root / "0002/command.json").read_text())["previous_attempt"], "0001")

    def test_measurement(self):
        fixed = ["a", "b"]
        data = dict(fixed=fixed, natural=["c"], complete=True,
                    decisions=dict(fixed={"a": ["ai", True, "clear"]},
                                   natural={"c": ["human", True, "flag"]}),
                    attention=[["p", 0, 60, "operator", "prepare", "setup"],
                               ["p", 60, 180, "evaluator", "triage", "recurring"]])
        review = dict(fixed={"a": "clear", "b": "flag"}, natural={"c": "clear"}, findings=0)
        self.assertIsNone(measure(fixed, ["c"], data, review)["attention"]["minutes"])
        review["attention_audit"] = dict(verified=True, reviewer="test")
        self.assertIsNone(measure(fixed, ["c"], data, review)["attention"]["minutes"])
        review["attention_audit"]["evidence_ref"] = "test ledger"
        result = measure(fixed, ["c"], data, review)
        self.assertEqual(result["fixed"]["misses"]["rate"], 1)
        self.assertEqual(result["fixed"]["accuracy"]["rate"], .5)
        self.assertIsNone(result["fixed"]["ai"])
        self.assertEqual(result["natural"]["false_positives"]["rate"], 1)
        self.assertEqual(result["attention"]["minutes"], 3)
        self.assertIsNone(result["attention"]["minutes_per_finding"]["rate"])
        data["decisions"]["fixed"]["b"] = ["mechanical", False, "clear"]
        data["complete"] = False
        result = measure(fixed, ["c"], data, review)
        self.assertEqual(result["fixed"]["ai"]["rate"], .5)
        self.assertEqual(result["fixed"]["misses"]["rate"], 1)
        self.assertIsNone(result["attention"]["minutes"])
        with self.assertRaises(ValueError):
            measure(fixed, [], data, review)
        for change in [dict(fixed=["a"]), dict(natural=["a"]), dict(natural=["c","c"]),
                       dict(attention=data["attention"]*2)]:
            with self.assertRaises(ValueError):
                measure(fixed, ["c"], dict(data, **change), review)
