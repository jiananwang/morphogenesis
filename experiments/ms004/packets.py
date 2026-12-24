"""Operator only. Stage public inputs into a new directory outside investigator access."""
import hashlib
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
repo = here.parents[1]
exp = here.parent / "exp-01-parity-dumbbell"
baseline = exp / "runs/round0-20261218T204833Z-58321b5"


def stage(out):
    config = json.loads((here / "arms.json").read_text())
    out.mkdir()
    for arm, spec in config["arms"].items():
        root = out / spec["workspace"]
        root.mkdir()
        for src in [baseline / "cases.jsonl", baseline / "raw-observations.jsonl",
                    here / "public.jsonl", *(repo / name for name in spec["extra"])]:
            (root / src.name).write_bytes(src.read_bytes())
        prompt = (here / "common.md").read_text() + "\n" + (here / spec["prompt"]).read_text()
        (root / "prompt.md").write_text(prompt)
        (root / "limits.json").write_text(json.dumps(config["shared"], indent=2))
        for path in sorted(root.iterdir()):
            print(arm, path.name, hashlib.sha256(path.read_bytes()).hexdigest())


if __name__ == "__main__":
    stage(Path(sys.argv[1]))
