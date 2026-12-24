"""Public staging dry run. No model calls, CSV submissions or private data."""
import json
import subprocess
import tempfile
from pathlib import Path

from packets import baseline, exp, here, repo, stage

subprocess.run(["sha256sum", "-c", "MANIFEST.sha256"], cwd=baseline, check=True)
for commit, files in [
    ("985333f5fda79e8f04ab942963cfb7ec71a3e17f",
     ["LICENSE", "LICENSE-CC-BY-4.0", "CITATION.cff", "NOTICE", "README.md"]),
    ("13c239eb75557d3ea5b82ec932471b994393ceaf",
     ["experiments/exp-01-parity-dumbbell", "experiments/ms003", "LAW.md",
      "ATTRACTOR.md", "MORPHOGENESIS.md", "EVOLUTION.jsonl", "FRONTIER.jsonl"])
]:
    subprocess.run(["git", "diff", "--exit-code", commit, "--", *files], cwd=repo, check=True)
    print("Matched", commit, *files)

if not __debug__:
    raise RuntimeError("Run without -O")
assert (here / "common.md").read_text().splitlines()[2] in (exp / "PRE_REGISTRATION.md").read_text().splitlines()
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / "packets"
    stage(out)
    a, b = out / "ordinary", out / "guided"
    shared = {"cases.jsonl", "raw-observations.jsonl", "limits.json", "public.jsonl"}
    assert {p.name for p in a.iterdir()} == shared | {"prompt.md"}
    assert {p.name for p in b.iterdir()} == shared | {"prompt.md", "LAW.md", "ATTRACTOR.md", "MORPHOGENESIS.md"}
    for name in shared:
        assert (a/name).read_bytes() == (b/name).read_bytes()
        assert not (a/name).samefile(b/name)
    for root, arm in ((a, "A"), (b, "B")):
        assert (root/"prompt.md").read_text().endswith((here/(arm+".md")).read_text())
    public = [json.loads(line) for line in (a/"public.jsonl").read_text().splitlines()]
    assert all(set(row) == {"case_id", "input"} for row in public)
    assert len({row["case_id"] for row in public}) == len({row["input"] for row in public}) == len(public) == 8
    assert not {row["input"] for row in public} & {json.loads(line)["input"] for line in (a/"cases.jsonl").read_text().splitlines()}
    print("PASS public packet separation and fixed input inventory only")
