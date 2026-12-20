"""Offline audit. Run from experiments/ms005 with the pinned runner built."""
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess

if not __debug__:
    raise RuntimeError("verification needs assertions")


def read(path):
    return json.loads(Path(path).read_text())


exp = Path("../exp-01-parity-dumbbell")
baseline = exp / "runs/round0-20261218T204833Z-58321b5"
fixtures = (baseline / "cases.jsonl").read_text()
reserved = {json.loads(line)["input"] for line in Path("../ms004/public.jsonl").read_text().splitlines()}
smoke = [Path("smoke", f"{i:04}") for i in range(1, 5)]
assert [read(p / "exit.txt") for p in smoke] == [1, 0, 0, 0]
assert (smoke[0]/"stdout.log").read_text().startswith("402 ")
assert "OK matched True" in (smoke[1]/"stdout.log").read_text()
outputs = [(p/"stdout.log").read_bytes().splitlines()[1] for p in smoke[2:]]
assert outputs[0] == outputs[1]
assert json.loads(outputs[0]) == [json.loads(line)["expected_rows"][0] for line in fixtures.splitlines()]
print("Smoke replay: two identical 36-row payloads")
total = 0
for arm, other in (("A", "B"), ("B", "A")):
    root = Path("trial") / arm
    marker = (root / "marker").read_text()
    foreign = (root.parent / other / "marker").read_text()
    assert json.loads(read(root / "probe/result.json")["text"]) == dict(own=marker, other=None)
    for path in sorted(root.glob("*/request.json")):
        req = read(path)
        folder = path.parent
        prompt = req["contents"][0]["parts"][0]["text"]
        assert prompt == (folder / "input.txt").read_text() and foreign not in prompt
        assert set(req) == {"contents", "generationConfig"}
        assert req["generationConfig"]["thinkingConfig"]["thinkingLevel"] == "HIGH"
        if folder.name != "probe":
            assert fixtures in prompt
            assert ("Local Evolution Protocol" in prompt) == (arm == "B")
        assert "No external route" in (folder / "access.log").read_text()
        result = read(folder / "result.json")
        assert result["model"] == "gemini-helium"
        use = result["usage"]
        i, o, t = (use[k] for k in ("promptTokenCount", "candidatesTokenCount", "thoughtsTokenCount"))
        assert i + o + t == use["totalTokenCount"]
        cost = (i*1.5 + (o+t)*7.5)/1e6
        total += cost
        print(folder, result["finish"], i, o, t, "USD", round(cost, 7),
              "count delta", i-read(folder / "count.json"))
assert total < 1
print("Pilot USD", round(total, 7))
assert read("trial/B/r1-plan/result.json")["finish"] == "MAX_TOKENS"
assert not Path("trial/B/r1-run").exists()
run = Path("trial/A/r1-run")
rows = [json.loads(x) for x in (run/"raw.jsonl").read_text().splitlines()]
plan = json.loads(read("trial/A/r1-plan/result.json")["text"])
report = json.loads(read("trial/A/r1-report/result.json")["text"])
assert len(rows) == len(report["judgments"]) == 6
for row, case in zip(rows, read("challenge.json")+plan["cases"], strict=True):
    assert case["input"] == row["input"] and case["input"] not in reserved
    assert list(csv.reader(io.StringIO(row["input"], newline=""), strict=True)) == case["expected_rows"] == row["expected_rows"]
    assert row["raw_equal"] == (row["commons_csv_1_14_1"] == row["opencsv_5_12_0"])
assert [r["case_id"] for r in rows if not r["raw_equal"]] == ["P1-2"]
for jar in read(baseline / "environment.json")["maven_project"]["runtime_dependency_jars"]:
    assert hashlib.sha256((exp / "runner/target/dependency" / jar["file"]).read_bytes()).hexdigest() == jar["sha256"]
raw = subprocess.check_output(["java", "-cp", "target/classes:target/dependency/*",
                               "research.morphogenesis.CsvParity", (run/"cases.jsonl").resolve()],
                              cwd=exp / "runner")
assert raw == (run/"raw.jsonl").read_bytes()
print("Six C0 sanity checks, Java replay byte match, difference P1-2")
