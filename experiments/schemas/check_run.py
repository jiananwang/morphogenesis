"""Check one Exp-01 arm snapshot against its event log and an earlier frozen log."""
import argparse
import hashlib
from collections import Counter, defaultdict
from itertools import groupby
from pathlib import Path

from jsonschema import Draft202012Validator
from validate_jsonl import parse_json, required_formats


def require(condition, message):
    if not condition:
        raise ValueError(message)


def records(root, name):
    schema = Path(__file__).with_name(name.lower() + ".schema.json")
    validator = Draft202012Validator(parse_json(schema.read_text()), format_checker=required_formats())
    with (root / (name + ".jsonl")).open(encoding="utf-8") as stream:
        for line in stream:
            row = parse_json(line)
            validator.validate(row)
            yield row


def gain_streak(events):
    streak = 0
    for _, group in groupby(events, key=lambda event: event["round"]):
        *earlier, final = group
        require(not any("gain" in e for e in earlier), "premature gain decision")
        require("gain" in final and final["summary"].strip() and final["evidence_refs"],
                "missing round judgment, rationale or evidence")
        if final["gain"] == "unknown":
            require(final["action"] == "suspend", "unknown gain requires suspension")
        elif final["gain"] == "material":
            streak = 0
        else:
            streak += 1
        if streak >= 2:
            require(final["action"] in ("close", "suspend"), "stop required at boundary")
    return streak


def check(root, previous):
    log = (root / "EVOLUTION.jsonl").read_bytes()
    require(previous.endswith(b"\n") or not previous, "incomplete checkpoint")
    require(log.startswith(previous) and log.endswith(b"\n"), "history changed or incomplete")
    nodes = {}
    for node in records(root, "FRONTIER"):
        key = node["node_id"]
        require(key not in nodes and node["track"] == "parity_dumbbell", key)
        nodes[key] = node
    require(len({n["experiment_id"] for n in nodes.values()}) == 1, "expected one experiment")
    for key in nodes:
        seen = set()
        while key is not None:
            require(key in nodes and key not in seen, "missing or cyclic parent")
            seen.add(key)
            key = nodes[key].get("parent_node_id")

    ids, cases = set(), set()
    volume = Counter()
    history = defaultdict(list)
    last_round = 1
    for event in records(root, "EVOLUTION"):
        key, eid, rnd = event["node_id"], event["event_id"], event["round"]
        require(key in nodes and nodes[key]["experiment_id"] == event["experiment_id"], eid)
        require(eid not in ids and last_round <= rnd <= 5, eid)
        if "corrects" in event:
            require(any(e["event_id"] == event["corrects"] for e in history[key])
                    and event["evidence_refs"], "correction needs earlier event and evidence")
        ids.add(eid)
        last_round = rnd
        for ref in event["evidence_refs"]:
            path = (root / ref["ref"]).resolve()
            require(not Path(ref["ref"]).is_absolute() and path.is_relative_to(root.resolve())
                    and path.is_file() and path.stat().st_size, "missing evidence " + eid)
            require(hashlib.sha256(path.read_bytes()).hexdigest() == ref.get("digest"), eid)
        new = event.get("new_cases", [])
        require(cases.isdisjoint(new), "duplicate new case")
        cases.update(new)
        volume[rnd] += len(new)
        require(volume[rnd] <= 20, "round case cap")
        history[key].append(event)

    terminal = {"close": "closed", "suspend": "suspended",
                "transform": "transformed", "generalize": "generalized"}
    for key, node in nodes.items():
        events = history[key]
        require(events, "node without events")
        state, last = "open", None
        for event in events:
            action = event["action"]
            if action in ("invalidate", "wake_up"):
                expected = "closed" if action == "invalidate" else "suspended"
                require(state == expected and event["reopens"] == last["event_id"], "bad reopen")
                state = "open"
            else:
                require(state == "open", "inactive node " + key)
                state = terminal.get(action, "open")
            last = event
        require(node["status"] == state and node.get("last_event_id") == last["event_id"], key)
        wake = last.get("wake_up_condition") if state == "suspended" else None
        require(node["wake_up_condition"] == wake, "trigger mismatch")
        b = node["budget"]
        rounds = len({e["round"] for e in events})
        units = sum(len(e.get("new_cases", [])) for e in events)
        tokens = sum(e["cost"]["tokens_in"] + e["cost"]["tokens_out"] for e in events)
        require(rounds == b["rounds_used"] <= min(3, b["max_rounds"]), "round budget")
        require(units == b["units_used"] <= b["max_units"], "case budget")
        require(b["consecutive_zero_gain_rounds"] == gain_streak(events), "gain count")
        require(b.get("tokens_used", tokens) == tokens, "token accounting")
        if b.get("max_tokens") is not None and tokens >= b["max_tokens"]:
            require(state == "suspended" and last["failure_category"] == "budget_exhausted",
                    "token fuse requires failure and suspension")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("previous_log", type=Path)
    args = parser.parse_args()
    check(args.directory, args.previous_log.read_bytes())
    print("OK: snapshot structure and supplied history prefix")
