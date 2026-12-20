#!/usr/bin/env python3
"""Emit the public, deterministic Exp-01A Round 0 fixture JSONL to stdout."""
import itertools
import json
import sys

FIELDS = ("alpha", "001", "two words", "福岡", "café", "a-b_!")


def main():
    for index, (left, right) in enumerate(itertools.product(FIELDS, repeat=2), 1):
        case = {
            "case_id": f"R0-{index:03d}",
            "input": f"{left},{right}\n",
            "expected_rows": [[left, right]],
        }
        sys.stdout.buffer.write((json.dumps(case, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
