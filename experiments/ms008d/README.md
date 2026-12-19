# MOR-MS008D — Feedback and recursive introspection

This package adds a column-aware correction to MS007C and prepares a bounded feedback loop. Historical MS007 and MS008A records are preserved. MS008B and MS008C remain pending; no independent holdout material is opened or consumed.

## State

- Offline score correction: complete and reproducible.
- MS007C Arm B corrected prediction: 8/16 correct, 8/16 UNKNOWN, 0 incorrect. The original score file remains unchanged.
- Feedback loop: prepared for execution, not yet run.
- Provider: existing Gemini Helium / HIGH path is documented. No API calls have been made in this milestone.
- Budget: proposed ¥500 hard cap for the complete exploratory run. Awaiting owner authorization before paid calls.

## Reproduce offline audit

From the repository root:

```sh
python3 -B experiments/ms008d/audit_scoring.py
python3 -m unittest discover -s tests -p 'test_ms008d*.py'
python3 -B experiments/ms008a/validate.py
```

`audit_scoring.py` reads saved responses and deterministic Java output only. It fails closed when adapter columns cannot be mapped uniquely. It writes `mapping_audit.json`, `corrected_scores.json`, and `cost_reconciliation.json`; it never edits historical files.

See [CORRECTION.md](CORRECTION.md), [feedback_loop_protocol.md](feedback_loop_protocol.md), prompts and [budget.md](budget.md). Runbook execution remains blocked until the ¥500 spend cap is approved.
