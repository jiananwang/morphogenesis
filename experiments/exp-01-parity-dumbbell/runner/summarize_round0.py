#!/usr/bin/env python3
"""Validate paired Exp-01 Round 0 JSONL and write count-based summary JSON."""

import argparse
import csv
import hashlib
import json
from pathlib import Path


IMPLEMENTATIONS = ("commons_csv_1_14_1", "opencsv_5_12_0")


def read_jsonl(path):
    values = []
    with Path(path).open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                raise ValueError(f"{path}:{line_number}: blank JSONL line")
            values.append(json.loads(line))
    return values


def outcome_is_c0_compliant(outcome, expected_rows):
    return outcome.get("status") == "returned" and outcome.get("rows") == expected_rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", required=True)
    parser.add_argument("--repeat-cases", required=True)
    parser.add_argument("--observations", required=True)
    parser.add_argument("--repeat-observations", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--expected-count", type=int, default=36)
    parser.add_argument("--expected-cases-sha256", default="7a2089c8d36e6a94a5dc6c95b99a1d54719f7212300f81e21cbf1acbd90a93d8")
    parser.add_argument("--execution-exit-code", type=int, required=True)
    parser.add_argument("--repeat-exit-code", type=int, required=True)
    args = parser.parse_args()

    cases = read_jsonl(args.cases)
    raw = Path(args.observations).read_bytes()
    repeat_raw = Path(args.repeat_observations).read_bytes()
    observations = read_jsonl(args.observations)
    repeat = read_jsonl(args.repeat_observations)
    case_ids = [case.get("case_id") for case in cases]
    if any(not isinstance(case_id, str) or not case_id for case_id in case_ids):
        raise ValueError("Every case must have a nonempty textual case_id")
    if len(set(case_ids)) != len(case_ids):
        raise ValueError("Case IDs are not unique")
    cases_sha256 = hashlib.sha256(Path(args.cases).read_bytes()).hexdigest()
    cases_repeat_sha256 = hashlib.sha256(Path(args.repeat_cases).read_bytes()).hexdigest()
    if cases_sha256 != cases_repeat_sha256:
        raise ValueError("Repeated generator output is not byte-identical")

    if len(cases) != args.expected_count:
        raise ValueError(f"Expected {args.expected_count} cases, found {len(cases)}")
    if len(observations) != len(cases) or len(repeat) != len(cases):
        raise ValueError("Observation line count does not match case count")

    for rows in (observations, repeat):
        for case, row in zip(cases, rows):
            if any(row[key] != case[key] for key in ("case_id", "input", "expected_rows")):
                raise ValueError("Case order, input or expectation changed")
            if list(csv.reader([case["input"]], strict=True)) != case["expected_rows"]:
                raise ValueError("Fixture disagrees with independent CSV sanity check")
            for key in IMPLEMENTATIONS:
                outcome = row[key]
                if outcome["status"] == "exception":
                    if not outcome["exception_class"] or "message" not in outcome:
                        raise ValueError("Incomplete exception")
                elif outcome["status"] != "returned" or not isinstance(outcome["rows"], list):
                    raise ValueError("Invalid outcome")
            if row["raw_equal"] is not (row[IMPLEMENTATIONS[0]] == row[IMPLEMENTATIONS[1]]):
                raise ValueError("Incorrect raw_equal")
    case_by_id = {case["case_id"]: case for case in cases}
    observations_by_id = {row["case_id"]: row for row in observations}
    raw_equal_cases = 0
    raw_unequal_cases = 0
    per_implementation = {}
    for implementation in IMPLEMENTATIONS:
        exceptions = 0
        violations = 0
        for case_id, case in case_by_id.items():
            observation = observations_by_id[case_id]
            outcome = observation.get(implementation)
            expected_rows = case.get("expected_rows")
            if outcome is None or expected_rows is None:
                raise ValueError(f"Missing {implementation} observation or expected_rows for {case_id}")
            if outcome.get("status") == "exception":
                exceptions += 1
            if not outcome_is_c0_compliant(outcome, expected_rows):
                violations += 1
        per_implementation[implementation] = {
            "cases_with_observations": len(observations),
            "exceptions": exceptions,
            "c0_contract_violations": violations,
            "c0_contract_check_status": "PASS" if violations == 0 else "FAIL",
        }

    for case_id in case_ids:
        observation = observations_by_id[case_id]
        left = observation[IMPLEMENTATIONS[0]]
        right = observation[IMPLEMENTATIONS[1]]
        structurally_equal = left == right
        if observation.get("raw_equal") is not structurally_equal:
            raise ValueError(f"raw_equal field does not match raw structures for {case_id}")
        raw_equal_cases += int(structurally_equal)
        raw_unequal_cases += int(not structurally_equal)


    result = {
        "scope": "Exp-01A CSV parsing pilot, Round 0 public happy-path cohort only",
        "interpretation": "C0 checks compare each raw returned row set to independently supplied expected_rows. Parser agreement is a measurement, not proof of correctness.",
        "total_cases": len(cases),
        "distinct_case_ids": len(set(case_ids)),
        "successfully_executed_cases": len(observations),
        "execution_exit_code": args.execution_exit_code,
        "repeat_execution_exit_code": args.repeat_exit_code,
        "execution_status": "PASS" if args.execution_exit_code == 0 and len(observations) == len(cases) else "FAIL",
        "repeat_execution_status": "PASS" if args.repeat_exit_code == 0 and len(repeat) == len(cases) else "FAIL",
        "raw_equal_cases": raw_equal_cases,
        "raw_unequal_cases": raw_unequal_cases,
        "raw_equality_status": "PASS" if raw_unequal_cases == 0 else "FAIL",
        "fixture_sha256": cases_sha256,
        "expected_fixture_sha256": args.expected_cases_sha256,
        "fixture_digest_status": "PASS" if cases_sha256 == args.expected_cases_sha256 else "FAIL",
        "per_implementation": per_implementation,
        "reproducibility": {
            "generator_repeat_byte_identical": cases_sha256 == cases_repeat_sha256,
            "generator_repeat_sha256": cases_repeat_sha256,
            "repeat_case_count": len(repeat),
            "structural_observation_match_cases": sum(a == b for a, b in zip(observations, repeat)),
            "observations_byte_identical": raw == repeat_raw,
            "observations_sha256": hashlib.sha256(raw).hexdigest(),
            "repeat_sha256": hashlib.sha256(repeat_raw).hexdigest(),
            "status": "PASS" if raw == repeat_raw and cases_sha256 == cases_repeat_sha256 and args.execution_exit_code == args.repeat_exit_code == 0 and len(repeat) == len(cases) else "FAIL",
        },
        "controlled_evolution_rounds": {"status": "NOT_RUN"},
        "general_correctness_claim": {"status": "UNKNOWN"},
    }
    Path(args.output).write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
