# MOR-MS008D — Feedback and recursive introspection

This package adds a column-aware correction to MS007C and prepares a bounded feedback loop. Historical MS007 and MS008A records are preserved. MS008B and MS008C remain pending; no independent holdout material is opened or consumed.

## State

- Offline score correction: complete and reproducible.
- MS007C Arm B corrected prediction: 8/16 correct, 8/16 UNKNOWN, 0 incorrect. The original score file remains unchanged.
- Feedback loop: first paid attempt is preserved but suspended after one setup-incomplete boundary; protocol v2 supplies C0 and adapter identities and is frozen for continuation.
- Provider: Gemini Helium / HIGH generated four responses. Actual billing is UNKNOWN; rate-based estimate is USD 0.2414085 (JPY 48.2817 planning conversion).
- Budget: owner authorized ¥500 total. Global rate-based fuse is ¥400; the ledger carries prior use forward. More than one feedback boundary remains pending.

## Reproduce offline audit

From the repository root:

```sh
python3 -B experiments/ms008d/audit_scoring.py
python3 -m unittest discover -s tests -p 'test_ms008d*.py'
python3 -B experiments/ms008a/validate.py
```

`audit_scoring.py` reads saved responses and deterministic Java output only. It fails closed when adapter columns cannot be mapped uniquely. It writes `mapping_audit.json`, `corrected_scores.json`, and `cost_reconciliation.json`; it never edits historical files. The first run and v2 amendment are preserved under `runs/`.

See [CORRECTION.md](CORRECTION.md), [feedback_loop_protocol.md](feedback_loop_protocol.md), prompts and [budget.md](budget.md). Continue only with the frozen `protocol-v2/lock.json`; the original incomplete run is not a valid performance boundary.
