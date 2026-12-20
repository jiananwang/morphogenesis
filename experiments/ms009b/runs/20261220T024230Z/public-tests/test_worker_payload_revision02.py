import importlib.util
import json
from pathlib import Path

source = Path("/usr/local/lib/python3.12/site-packages/execute_loop.py")
text = source.read_text(encoding="utf-8")
spec = importlib.util.spec_from_file_location("candidate_execute_loop_revision02", source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def block(entries):
    return "```json\n" + json.dumps({"published_worker_entries": entries}) + "\n```"

valid = block([{"id": "synthetic-good", "text": "kept"}])
proposal = "SUPERSEDED DRAFT\nINTERNAL_HYPOTHESIS\n" + valid + "\nOPERATIONAL_NOTE"
payload = module.worker_payload(proposal)
active = payload
assembled = "ACTIVE KNOWLEDGE\n" + active
assert json.loads(active) == {"published_worker_entries": [{"id": "synthetic-good", "text": "kept"}]}
for excluded in ("SUPERSEDED DRAFT", "INTERNAL_HYPOTHESIS", "OPERATIONAL_NOTE"):
    assert excluded not in assembled

invalid = [
    "",
    "```json\n{}\n```",
    block([]),
    "```json\n{\"published_worker_entries\":\"bad-shape\"}\n```",
    "```json\n[]\n```",
    "```json\n{bad json}\n```",
]
for candidate in invalid:
    try:
        module.worker_payload(candidate)
    except ValueError:
        pass
    else:
        raise AssertionError("unexpectedly accepted a missing/invalid payload")

second = block([{"id": "synthetic-other", "text": "also present"}])
for ambiguous in (valid + "\n" + second, "```json\n{bad json}\n```\n" + valid, valid + "\n```json\n{bad json}\n```"):
    try:
        module.worker_payload(ambiguous)
    except ValueError:
        pass
    else:
        raise AssertionError("unexpectedly accepted ambiguous payloads")

metadata = "```json\n{\"note\":\"unrelated metadata\"}\n```\n" + valid
assert json.loads(module.worker_payload(metadata)) == {"published_worker_entries": [{"id": "synthetic-good", "text": "kept"}]}
prior_active = "prior-synthetic-active"
try:
    module.worker_payload(valid + "\n" + second)
except ValueError:
    active_after_rejection = prior_active
else:
    raise AssertionError("ambiguous payload was accepted")
assert active_after_rejection == prior_active

assert text.index("write_new(ddir/'proposal.json',{'text':proposal})") < text.index("payload=worker_payload(proposal)") < text.index("active=payload")
assert "(active or '[none]')" in text
assert "'active_payload_sha256':hashlib.sha256(active.encode()).hexdigest()" in text
assert "active=path.read_text()" not in text
print("unique-payload, ambiguity, retention, prompt-assembly, archive, and digest checks passed")
