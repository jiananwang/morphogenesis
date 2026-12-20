import importlib.util
import json
from pathlib import Path

source = Path("/usr/local/lib/python3.12/site-packages/execute_loop.py")
spec = importlib.util.spec_from_file_location("candidate_execute_loop", source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

synthetic = """SUPERSEDED DRAFT\nINTERNAL_HYPOTHESIS: excluded\n```json\n{\"published_worker_entries\":[{\"id\":\"synthetic-1\",\"text\":\"kept\"}]}\n```\nOPERATIONAL_NOTE: excluded\n"""
payload = module.worker_payload(synthetic)
assert json.loads(payload) == {"published_worker_entries": [{"id": "synthetic-1", "text": "kept"}]}
for excluded in ("SUPERSEDED DRAFT", "INTERNAL_HYPOTHESIS", "OPERATIONAL_NOTE"):
    assert excluded not in payload

invalid = [
    "",
    "```json\n{}\n```",
    "```json\n{\"published_worker_entries\": []}\n```",
    "```json\n{\"published_worker_entries\": \"not-a-list\"}\n```",
    "```json\n[]\n```",
    "```json\n{not valid json}\n```",
]
for candidate in invalid:
    try:
        module.worker_payload(candidate)
    except ValueError:
        continue
    raise AssertionError("unexpectedly accepted: " + repr(candidate))
print("worker_payload public deterministic checks passed")


