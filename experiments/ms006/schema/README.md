# Timestamp validation incident

At 301a57214ea8b3153d50eb0f3fa9585a92467767 the default Python with
jsonschema 4.26.0 accepted yesterday (before/0001). Its FormatChecker
lacked date-time. Both entry points now require that checker before
reading any records. The first patch missed the helper definition.
Keep after/0001 and missing/0001 as failed development attempts.
With the helper in place the incomplete installation exits 2
(missing/0002). With the documented extras all 13 tests pass
(after/0002), including an explicit missing-checker regression.

From the repository root in a fresh virtual environment run

    python -m pip install 'jsonschema[format]==4.26.0'
    python -B -m unittest discover -s experiments/schemas -v

The archived MS005 failure still describes its original environment.
