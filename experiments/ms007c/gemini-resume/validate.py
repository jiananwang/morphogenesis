"""Offline structural checks for the archived Gemini continuation evidence."""
import json
from pathlib import Path

base = Path(__file__).resolve().parent
run = base / "runs/0001"
arms = ("A", "B", "C1", "C2", "C3")
cost_sum = 0.0
for phase in ("predict", "review"):
    for arm in arms:
        folder = run / phase / arm
        result = json.loads((folder / "result.json").read_text())
        cost = json.loads((folder / "cost.json").read_text())
        assert result["finish_reason"] == "STOP"
        assert result["model"] == "gemini-helium"
        assert result["usage"]["promptTokenCount"] > 0
        assert cost["estimated_usd"] >= 0
        cost_sum += cost["estimated_usd"]
raw = (run / "java/raw.jsonl").read_bytes()
repeat = (run / "java/repeat.jsonl").read_bytes()
assert raw == repeat
rows = [json.loads(x) for x in raw.splitlines()]
assert len(rows) == 8
assert sum(row["raw_equal"] for row in rows) == 7
ledger = json.loads((run / "budget-ledger.json").read_text())
assert abs(ledger["new_usage_estimated_usd"] - cost_sum) < 1e-9
assert ledger["prior_ms007b_estimated_usd"] + cost_sum <= ledger["cap_usd"]
print("PASS: 10 completed generations, reproducible Java output, reconciled estimated spend within 500 JPY cap")
