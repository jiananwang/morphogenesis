"""Offline checks for the B-arm expanded-limit continuation. No API calls."""
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess

here = Path(__file__).resolve().parent
root = here / "evidence/B-R1-expanded-03"
original = here.parent / "ms005/trial/B/r1-plan/input.txt"
plan_prompt = root / "r1-plan-input.txt"
assert original.read_bytes() == plan_prompt.read_bytes()
print("Original B prompt SHA256", hashlib.sha256(plan_prompt.read_bytes()).hexdigest())

plan_result = json.loads((root / "plan/result.json").read_text())
assert plan_result["model"] == "gemini-helium" and plan_result["finish"] == "STOP"
assert plan_result["usage"]["candidatesTokenCount"] + plan_result["usage"]["thoughtsTokenCount"] <= 55_000
plan = json.loads(plan_result["text"])
assert len(plan["cases"]) == 4

base_prompt = plan_prompt.read_text()
investigator_prompt = base_prompt.split("\nRound 1 of 3. ", 1)[0]
rows = [json.loads(line) for line in (root / "runner/raw.jsonl").read_text().splitlines()]
report_prompt = investigator_prompt + "\nYour proposal: " + json.dumps(plan, ensure_ascii=False) + \
    "\nRunner observations: " + json.dumps(rows, ensure_ascii=False) + """
Return JSON {"judgments":{"case_id":"brief assessment for each observed case"},
"notes":"findings, supporting evidence, decisions and any work you want to retain",
"continue":true,"reason":"why stop or continue"}. Use a boolean. End by round 3.
Keep the report under 400 words."""
saved_report = root / "report/input.txt"
assert report_prompt.encode() == saved_report.read_bytes()
assert report_prompt.encode() == (root / "report-retry/input.txt").read_bytes()

report_result = json.loads((root / "report-retry/result.json").read_text())
assert report_result["model"] == "gemini-helium" and report_result["finish"] == "STOP"
assert report_result["usage"]["candidatesTokenCount"] + report_result["usage"]["thoughtsTokenCount"] <= 55_000
report = json.loads(report_result["text"])
assert set(report["judgments"]) == {row["case_id"] for row in rows}
assert report["continue"] is True

seed = json.loads((here.parent / "ms005/challenge.json").read_text())
cases = seed + plan["cases"]
reserved = {json.loads(line)["input"] for line in
            (here.parent / "exp-01-parity-dumbbell/runs/round0-20261218T204833Z-58321b5/cases.jsonl").read_text().splitlines()}
formal = {json.loads(line)["input"] for line in
          (here.parent / "ms004/public.jsonl").read_text().splitlines()}
for case in cases:
    assert case["input"] not in formal
    if case in plan["cases"]:
        assert case["input"] not in reserved
    assert list(csv.reader(io.StringIO(case["input"], newline=""), strict=True)) == case["expected_rows"]
    reserved.add(case["input"])

raw_path = root / "runner/raw.jsonl"
raw_rows = [json.loads(line) for line in raw_path.read_text().splitlines()]
assert len(raw_rows) == 6
assert sum(row["raw_equal"] is True for row in raw_rows) == 5
assert sum(row["raw_equal"] is False for row in raw_rows) == 1
assert [row["case_id"] for row in raw_rows if not row["raw_equal"]] == ["P1-2"]
runner = here.parent / "exp-01-parity-dumbbell/runner"
replay = subprocess.check_output(["java", "-cp", "target/classes:target/dependency/*",
                                 "research.morphogenesis.CsvParity", str((root / "runner/cases.jsonl").resolve())],
                                cwd=runner)
assert replay == raw_path.read_bytes()
assert json.loads((root / "runner/exit.json").read_text())["exit_code"] == 0

assert [int((here / f"logs/B-R1-expanded/{i:04}/exit.txt").read_text()) for i in range(1, 5)] == [1, 1, 1, 0]
assert [int((here / f"logs/original-ms005-manifest/{i:04}/exit.txt").read_text())
        for i in (1, 2)] == [1, 0]
budget = json.loads((root / "report-retry/budget-reservation.json").read_text())
assert budget["fits_authorized_limit"] is True and budget["combined_worst_case_usd"] < 1
print("PASS: 6 B cases, 5 equal / 1 unequal, runner replay byte-identical; no evaluation claim")
