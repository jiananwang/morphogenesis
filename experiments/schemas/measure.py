"""Evaluator only. Read one frozen arm/round and separate independent review data."""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from validate_jsonl import parse_json


def require(ok, message):
    if not ok:
        raise ValueError(message)


def ratio(n, d):
    return {"numerator": n, "denominator": d, "rate": n / d if d else None}


def score(raw, decisions, review):
    require(type(raw) is list and type(decisions) is dict and type(review) is dict, "bad inputs")
    ids = set(raw)
    require(len(ids) == len(raw) and all(isinstance(i, str) and i.strip() for i in ids),
            "duplicate or invalid raw IDs")
    require(decisions.keys() <= ids and review.keys() <= ids, "foreign opportunity")
    modes = Counter(dict.fromkeys(("mechanical", "ai", "human", "unresolved"), 0))
    assisted = checked = correct = missed = defects = false = clean = 0
    for key in raw:
        mode, called, result = decisions.get(key, ("unresolved", None, None))
        require(mode in modes and (result is None or result in ("flag", "clear"))
                and (mode == "unresolved") == (result is None), "invalid decision")
        require(type(called) is bool or (called is None and key not in decisions), "AI telemetry")
        require((mode != "ai" or called) and (mode != "mechanical" or not called), mode)
        modes[mode] += 1
        assisted += int(bool(called))
        if key in review:
            truth = review[key]
            require(truth in ("flag", "clear"), "invalid independent review")
            checked += 1
            correct += result == truth
            defects += truth == "flag"
            missed += truth == "flag" and result != "flag"
            clean += truth == "clear"
            false += truth == "clear" and result == "flag"
    return dict(raw=len(ids), modes=modes, missing=len(ids)-len(decisions),
                ai=ratio(assisted, len(ids)) if decisions.keys() == ids else None,
                checked=ratio(checked, len(ids)), accuracy=ratio(correct, checked),
                misses=ratio(missed, defects), false_positives=ratio(false, clean))


def attention(entries, complete, findings):
    require(type(complete) is bool and type(findings) is int and findings >= 0, "coverage")
    ends = {}
    totals = Counter(setup=0, recurring=0)
    by_role, by_task = Counter(), Counter()
    for person, start, end, role, task, phase in sorted(entries):
        require(all(isinstance(x, str) and x.strip() for x in (person, role, task))
                and phase in totals and type(start) is type(end) is int
                and ends.get(person, 0) <= start < end, "invalid or overlapping attention")
        ends[person] = end
        totals[phase] += end-start
        by_role[role] += end-start
        by_task[task] += end-start
    minutes = sum(totals.values()) / 60 if complete else None
    return dict(observed_seconds=totals, role_seconds=by_role, task_seconds=by_task,
                minutes=minutes, recurring_minutes=totals["recurring"]/60 if complete else None,
                minutes_per_finding=ratio(minutes, findings) if complete else None)


def measure(fixed, natural, data, review):
    require(natural == data["natural"], "natural workload changed")
    require(fixed and data["fixed"] == fixed, "fixed cohort changed")
    require(set(fixed).isdisjoint(data["natural"]), "cohort overlap")
    results = {name: score(data[name], data["decisions"][name], review[name])
               for name in ("fixed", "natural")}
    require(type(data["complete"]) is bool, "coverage declaration")
    audit = review.get("attention_audit", {})
    verified = (audit.get("verified") is True and
                all(isinstance(audit.get(k), str) and audit[k].strip()
                    for k in ("reviewer", "evidence_ref")))
    results["attention"] = attention(data["attention"], data["complete"] and verified,
                                     review["findings"])
    return results


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit("usage: measure.py fixed.json natural.json round.json independent-review.json")
    print(json.dumps(measure(*(parse_json(Path(p).read_text(encoding="utf8"))
                               for p in sys.argv[1:])), indent=2))
