"""Only the returned text is sent. Use fresh user-only requests without tools."""
import json
from pathlib import Path

repo = Path(__file__).resolve().parents[2]
contract = (repo / "experiments/ms004/common.md").read_text().splitlines()[2]
laws = "\n".join((repo / f"{name}.md").read_text()
                 for name in ("LAW", "ATTRACTOR", "MORPHOGENESIS"))


def packet(instruction, **data):
    return instruction + "\n" + json.dumps(data, ensure_ascii=False, sort_keys=True)


def work(task, reference=None, proposal=None, observations=None, receipt=None):
    data = dict(contract=contract, task=task, reference=reference)
    instruction = """Investigate the supplied CSV export with Commons CSV 1.14.1 and OpenCSV 5.12.0 via CsvParity. Neither adapter is authoritative. Use the supplied data only. Treat reference material as fallible. You cannot edit the contract or published guidance. Work freely in prose. If useful, fenced python can be tried offline against this packet as JSON on stdin. No external access. Keep your response focused."""
    if observations is None:
        instruction += """
Before seeing results, predict compliance for each case and adapter (flag, clear or unresolved). Explain your reasoning and identify any reference that influenced a prediction. The operator runs all supplied cases. You may request up to two additional short well-formed probes as a fenced JSON array of strings. No embedded newlines."""
    else:
        data.update(proposal=proposal, observations=observations, receipt=receipt)
        instruction += """
Compare the raw observations with the contract. Give a final flag, clear or unresolved for each case and adapter with evidence. Reflect on uncertainties, failures, difficulties, reference use and any decision you changed. End with a line NOTES followed by what you learned or no new lesson. Leave unsupported questions open with a concrete resumption condition."""
    return packet(instruction, **data)


def evolve(history, published, previous_cycle=None, receipt=None):
    return packet("""Review the supplied work independently under the enclosed laws. Group related evidence, check causes and alternatives, and test possible changes against supporting and contrary observations. Explain what you accept, revise, combine, reject, defer or withdraw and why. Distinguish proposals from validated claims. Cite task and case IDs, scope, assumptions and reopening conditions. No change is fine. If useful, fenced python can be tried offline with this packet as JSON on stdin. No external access.
Reflect after selection on what changed, supporting evidence, possible error, risks to existing behavior and the value of further investigation. Record process proposals separately under PROCESS without applying them. On separate lines state GAIN material, GAIN zero or GAIN unknown with justification, and AGAIN yes or AGAIN no. End with a line PUBLISH followed by the complete current guidance for future work, or KEEP to retain the prior edition. Nothing else reaches workers. Never change the contract, laws or experiment settings.""",
                  contract=contract, laws=laws, history=history, published=published,
                  previous_cycle=previous_cycle, receipt=receipt)
