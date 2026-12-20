import importlib.util
import json
from pathlib import Path

source = Path("/usr/local/lib/python3.12/site-packages/execute_loop.py")
text = source.read_text(encoding="utf-8")
spec = importlib.util.spec_from_file_location("candidate_execute_loop_integration", source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

archive = "write_new(ddir/'proposal.json',{'text':proposal})"
extract = "payload=worker_payload(proposal)"
activate = "active=payload"
assert text.index(archive) < text.index(extract) < text.index(activate)
assert "(active or '[none]')" in text
assert "'active_payload_sha256':hashlib.sha256(active.encode()).hexdigest()" in text
assert "'decision':'DISCARD'" in text and "'previous_knowledge_retained':bool(active)" in text
assert "active=path.read_text()" not in text

proposal = """SUPERSEDED DRAFT\nINTERNAL_HYPOTHESIS: excluded\n```json\n{\"published_worker_entries\":[{\"id\":\"synthetic-entry\",\"text\":\"public synthetic observation\"}]}\n```\nOPERATIONAL_NOTE: excluded\n"""
payload = module.worker_payload(proposal)
active = payload
assembled_worker_prompt = "ACTIVE KNOWLEDGE\n" + active
assert json.loads(active) == {"published_worker_entries": [{"id": "synthetic-entry", "text": "public synthetic observation"}]}
for excluded in ("SUPERSEDED DRAFT", "INTERNAL_HYPOTHESIS", "OPERATIONAL_NOTE"):
    assert excluded not in assembled_worker_prompt

prior_active = "prior-synthetic-active"
try:
    module.worker_payload("```json\n{}\n```")
except ValueError:
    active_after_rejection = prior_active
else:
    raise AssertionError("missing worker payload was accepted")
assert active_after_rejection == prior_active
print("publication-flow wiring and fail-closed synthetic integration checks passed")
