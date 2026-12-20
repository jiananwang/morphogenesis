"""Supplementary adapter-aware rescoring of archived MS007 evidence.

Never edits MS007/MS008A records. Mapping is derived from visible response
table headers or explicit adapter cells; ambiguous tables fail closed.
"""
import json
import re
import csv
import io
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "experiments/ms007c/gemini-resume/runs/0001"
ARMS = ("A", "B", "C1", "C2", "C3")
ADAPTERS = ("commons_csv_1_14_1", "opencsv_5_12_0")
ALIASES = {
    "commons_csv_1_14_1": re.compile(r"(?:apache\s+)?commons\s+csv", re.I),
    "opencsv_5_12_0": re.compile(r"opencsv", re.I),
}
LABEL = re.compile(r"^(?:\*\*)?`?(PASS|FAIL|UNKNOWN)`?(?:\*\*)?$", re.I)
LABEL_SEARCH = re.compile(r"\b(PASS|FAIL|UNKNOWN)\b", re.I)
CASE = re.compile(r"^(?:\*\*)?`?(N[1-8]|T2-[1-4])`?(?:\*\*)?$", re.I)


class AmbiguousAdapterMapping(ValueError):
    pass


def cells(line):
    if not line.strip().startswith("|"):
        return None
    parts = [x.strip() for x in line.strip().strip("|").split("|")]
    return parts


def norm_adapter(text):
    found = [a for a, rx in ALIASES.items() if rx.search(text)]
    if len(found) != 1:
        raise AmbiguousAdapterMapping(f"expected one adapter in {text!r}; found {found}")
    return found[0]


def header_adapters(header):
    mapped = {}
    candidates = {a: [] for a in ADAPTERS}
    for idx, value in enumerate(header):
        hits = [a for a, rx in ALIASES.items() if rx.search(value)]
        if len(hits) > 1:
            raise AmbiguousAdapterMapping(f"multiple adapter identities in header cell {value!r}")
        if hits:
            candidates[hits[0]].append(idx)
    for adapter, positions in candidates.items():
        if len(positions) > 1:
            relevant = [i for i in positions if re.search(r"compliance|observed", header[i], re.I) and not re.search(r"root\s*cause", header[i], re.I)]
            if len(relevant) != 1:
                raise AmbiguousAdapterMapping(f"cannot uniquely select verdict column for {adapter}: {[header[i] for i in positions]}")
            positions = relevant
        if positions:
            mapped[adapter] = positions[0]
    return dict(sorted(mapped.items(), key=lambda item: item[1]))


def parse_verdict_table(text):
    """Return (mapping, case->adapter->label, source header) or fail closed."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        header = cells(line)
        if not header or not re.search(r"\bcase\b", header[0], re.I):
            continue
        mapping = header_adapters(header)
        if len(mapping) != 2:
            continue
        table = {}
        for rowline in lines[i + 1:]:
            row = cells(rowline)
            if not row:
                if table:
                    break
                continue
            if len(row) != len(header):
                if table:
                    break
                continue
            cm = CASE.fullmatch(row[0].replace("**", "").strip())
            if not cm:
                continue
            cid = cm.group(1)
            vals = {}
            for adapter, col in mapping.items():
                found = LABEL_SEARCH.findall(row[col])
                if not found:
                    raise AmbiguousAdapterMapping(f"non-verdict cell for {cid}/{adapter}: {row[col]!r}")
                vals[adapter] = found[0].upper()
            if cid in table:
                raise AmbiguousAdapterMapping(f"duplicate case row {cid}")
            table[cid] = vals
        if table:
            return mapping, table, header

    # C2 review presents one adapter per row, with adapter name in column 2.
    for i, line in enumerate(lines):
        header = cells(line)
        if not header or not re.search(r"\bcase\b", header[0], re.I) or not any("adapter" in h.lower() for h in header):
            continue
        adapter_col = next(j for j, h in enumerate(header) if "adapter" in h.lower())
        observed_cols = [j for j, h in enumerate(header) if "observed compliance" in h.lower()]
        if len(observed_cols) != 1:
            continue
        table = {}
        for rowline in lines[i + 1:]:
            row = cells(rowline)
            if not row:
                if table:
                    break
                continue
            if len(row) != len(header):
                if table:
                    break
                continue
            cm = CASE.fullmatch(row[0].replace("**", "").strip())
            if not cm:
                continue
            adapter = norm_adapter(row[adapter_col])
            lm = LABEL.fullmatch(row[observed_cols[0]].strip())
            if not lm:
                raise AmbiguousAdapterMapping(f"no unique observed verdict on {rowline!r}")
            cid = cm.group(1)
            if adapter in table.setdefault(cid, {}):
                raise AmbiguousAdapterMapping(f"duplicate explicit adapter row {cid}/{adapter}")
            table[cid][adapter] = lm.group(1).upper()
        if table:
            if any(set(v) != set(ADAPTERS) for v in table.values()):
                raise AmbiguousAdapterMapping("explicit adapter rows incomplete")
            return {"explicit-row": "adapter-labeled"}, table, header
    raise AmbiguousAdapterMapping("no uniquely labeled two-adapter verdict table")


def canonical_vector(table, case_ids):
    return [table[c][a] for c in case_ids for a in ADAPTERS]


def outcome(labels, truth):
    known = [(p, t) for p, t in zip(labels, truth) if p != "UNKNOWN"]
    return {
        "correct": sum(p == t for p, t in known),
        "unknown": sum(p == "UNKNOWN" for p in labels),
        "incorrect": sum(p != "UNKNOWN" and p != t for p, t in zip(labels, truth)),
        "false_pass": sum(p == "PASS" and t == "FAIL" for p, t in zip(labels, truth)),
        "false_fail": sum(p == "FAIL" and t == "PASS" for p, t in zip(labels, truth)),
        "denominator": len(labels),
        "vector": "".join({"PASS": "P", "FAIL": "F", "UNKNOWN": "U"}[x] for x in labels),
    }


def load_result(path):
    return json.loads(path.read_text())


def main():
    truth_rows = [json.loads(x) for x in (RUN / "java/raw.jsonl").read_text().splitlines() if x]
    cases = [r["case_id"] for r in truth_rows]
    expected = {r["case_id"]: list(csv.reader(io.StringIO(r["input"], newline=""), strict=True)) for r in truth_rows}
    truth = {r["case_id"]: {
        "commons_csv_1_14_1": "PASS" if r["commons_csv_1_14_1"].get("status") == "returned" and r["commons_csv_1_14_1"].get("rows") == expected[r["case_id"]] else "FAIL",
        "opencsv_5_12_0": "PASS" if r["opencsv_5_12_0"].get("status") == "returned" and r["opencsv_5_12_0"].get("rows") == expected[r["case_id"]] else "FAIL",
    } for r in truth_rows}
    audit = {"source": "MS007C saved raw responses and deterministic Java raw.jsonl", "mappings": [], "corrected_scores": {}, "recomputed_reviews": {}}
    # Account for earlier MS007B score sources as well. The legacy scorer's
    # vectors use case-major [Commons, OpenCSV]; A's prose has no verdict table.
    b7 = ROOT / "experiments/ms007b/pilot"
    prior = []
    for arm in ARMS:
        for phase in ("predict", "review"):
            p = b7 / "historical" / arm / phase / "result.json"
            if not p.exists():
                continue
            text = load_result(p)["text"]
            try:
                m, _t, h = parse_verdict_table(text)
                prior.append({"artifact": str(p.relative_to(ROOT)), "arm": arm, "phase": phase, "mapping": list(m), "header": h, "status": "parsed from response table"})
            except AmbiguousAdapterMapping:
                prior.append({"artifact": str(p.relative_to(ROOT)), "arm": arm, "phase": phase, "mapping": list(ADAPTERS), "header": None, "status": "no unambiguous adapter verdict table; prior manual vector assumes canonical [Commons, OpenCSV], retained as legacy coding"})
    for arm in ("C2", "C3"):
        p = b7 / "fresh" / arm / "predict" / "result.json"
        if p.exists():
            m, _t, h = parse_verdict_table(load_result(p)["text"])
            prior.append({"artifact": str(p.relative_to(ROOT)), "arm": arm, "phase": "predict", "mapping": list(m), "header": h, "status": "parsed from response table"})
    audit["ms007b_mapping_audit"] = prior
    for arm in ARMS:
        pred = load_result(RUN / f"predict/{arm}/result.json")["text"]
        mapping, table, header = parse_verdict_table(pred)
        labels = canonical_vector(table, cases)
        truths = [truth[c][a] for c in cases for a in ADAPTERS]
        audit["mappings"].append({"phase": "prediction", "arm": arm, "header": header, "adapter_column_order": list(mapping), "mapping_method": "header-derived" if "explicit-row" not in mapping else "explicit adapter row", "case_rows": len(table)})
        audit["corrected_scores"][arm] = outcome(labels, truths)
        review = load_result(RUN / f"review/{arm}/result.json")["text"]
        rmap, rtable, rheader = parse_verdict_table(review)
        audit["mappings"].append({"phase": "review", "arm": arm, "header": rheader, "adapter_column_order": list(rmap), "mapping_method": "header-derived" if "explicit-row" not in rmap else "explicit adapter row", "case_rows": len(rtable)})
        review_labels=canonical_vector(rtable,cases)
        audit["recomputed_reviews"][arm]=outcome(review_labels,truths)
    old = json.loads((ROOT / "experiments/ms007c/gemini-resume/scores.json").read_text())
    audit["historical_comparison"] = {
        "original_file": "experiments/ms007c/gemini-resume/scores.json (unchanged)",
        "original_B_prediction": old["prediction"]["B"],
        "corrected_B_prediction": audit["corrected_scores"]["B"],
        "discrepancy": "B prediction response table orders OpenCSV before Commons CSV. Historical score and MS008A reconstruction interpreted column positions in canonical Commons/Open order, causing one PASS/FAIL pair for N1 to be reversed.",
        "review_B_mapping": "header order is Commons then OpenCSV; no correction to post-execution review score.",
        "other_arms": "All other MS007C two-adapter prediction/review tables use Commons then OpenCSV; C2 review labels adapters per row and is parsed by explicit adapter name.",
    }
    out = Path(__file__).resolve().parent
    (out / "mapping_audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n")
    (out / "corrected_scores.json").write_text(json.dumps({"status": "additive correction; original preserved", "basis": audit["source"], "prediction": audit["corrected_scores"], "post_execution_review_recomputed": audit["recomputed_reviews"], "post_execution_review_original": old["post_execution_review"]}, ensure_ascii=False, indent=2) + "\n")
    costs = []
    for phase in ("predict", "review"):
        for arm in ARMS:
            folder = RUN / phase / arm
            response = load_result(folder / "result.json")
            usage = response.get("usage", {})
            estimate = json.loads((folder / "cost.json").read_text())
            costs.append({"arm": arm, "phase": phase,
                "input_tokens": usage.get("promptTokenCount"),
                "cached_input_tokens": usage.get("cachedContentTokenCount"),
                "reasoning_tokens": usage.get("thoughtsTokenCount"),
                "visible_output_tokens": usage.get("candidatesTokenCount"),
                "rate_based_estimated_usd": estimate.get("estimated_usd"),
                "actual_billed_cost": None, "actual_billed_cost_status": "UNKNOWN; no invoice/billing export in archived evidence",
                "human_attention": None, "human_attention_status": "UNKNOWN"})
    (out / "cost_reconciliation.json").write_text(json.dumps({"records": costs, "interpretation": "Token counts are resource-overhead measures. Estimated charges use archived rates and are not actual billing. Owner-reported lower charges are not independently verified; caching is only a hypothesis."}, ensure_ascii=False, indent=2) + "\n")
    print("B corrected:", audit["corrected_scores"]["B"])
    print("Wrote mapping_audit.json and corrected_scores.json")


if __name__ == "__main__":
    main()
