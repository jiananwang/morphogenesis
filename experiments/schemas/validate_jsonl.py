#!/usr/bin/env python3
"""Validate UTF-8 JSON Lines against a Draft 2020-12 JSON Schema."""

import argparse
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError


def reject_constant(value):
    raise ValueError(f"Invalid JSON constant: {value}")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key!r}")
        result[key] = value
    return result


def parse_json(text):
    return json.loads(text, parse_constant=reject_constant,
                      object_pairs_hook=unique_object)


def required_formats():
    checker = FormatChecker()
    if "date-time" not in checker.checkers:
        raise RuntimeError("Missing date-time validator. Install jsonschema[format]==4.26.0")
    return checker


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schema", type=Path, help="Draft 2020-12 schema file")
    parser.add_argument("jsonl", type=Path, help="JSON Lines file")
    args = parser.parse_args(argv)

    try:
        schema = parse_json(args.schema.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=required_formats())
    except (OSError, ValueError, SchemaError, RuntimeError) as exc:
        print(f"{args.schema}: schema error: {exc}", file=sys.stderr)
        return 2

    count = 0
    failed = False
    try:
        with args.jsonl.open("rb") as source:
            for line_number, raw in enumerate(source, 1):
                count += 1
                try:
                    record = parse_json(raw.decode("utf-8"))
                except (UnicodeError, ValueError) as exc:
                    print(f"{args.jsonl}:{line_number}: $: invalid JSON: {exc}",
                          file=sys.stderr)
                    failed = True
                    continue
                for error in validator.iter_errors(record):
                    print(f"{args.jsonl}:{line_number}: {error.json_path}: {error.message}",
                          file=sys.stderr)
                    failed = True
    except OSError as exc:
        print(f"{args.jsonl}: {exc}", file=sys.stderr)
        return 2

    if failed:
        return 1
    print(f"OK: {args.jsonl} ({count} records)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
