# MOR-MS008D — Feedback and recursive introspection

This package adds a column-aware correction to MS007C and prepares a bounded feedback loop. Historical MS007 and MS008A records are preserved. MS008B and MS008C remain pending; no independent holdout material is opened or consumed.

## State

- Offline score correction: complete and reproducible.
- MS007C Arm B corrected prediction: 8/16 correct, 8/16 UNKNOWN, 0 incorrect. The original score file remains unchanged.
- Feedback loop: the first attempt is preserved as setup-incomplete. The v2 attempt supplied C0 and adapter identities, completed E1 worker/Java work, then hit `MAX_TOKENS` in evolution; its introspection request was interrupted before a response. No knowledge has been published yet.
- Provider: Gemini Helium / HIGH generated seven completed responses, plus one request with unknown completion. Actual billing is UNKNOWN; rate-based estimate for completed responses is USD 0.405900 (JPY 81.18); the interrupted request retains a USD 0.110081 worst-case reservation.
- Budget: owner authorized ¥500 total. The ¥400 rate fuse carries estimates and open reservations across attempts. A single continuation with a 55,000-token ceiling is prepared; no smaller-cap retry will be made.

## Reproduce offline audit

From the repository root:

```sh
python3 -B experiments/ms008d/audit_scoring.py
python3 -m unittest discover -s tests -p 'test_ms008d*.py'
python3 -B experiments/ms008a/validate.py
```

`audit_scoring.py` reads saved responses and deterministic Java output only. It fails closed when adapter columns cannot be mapped uniquely. It writes `mapping_audit.json`, `corrected_scores.json`, and `cost_reconciliation.json`; it never edits historical files. The first run and v2 amendment are preserved under `runs/`.

See [CORRECTION.md](CORRECTION.md), [feedback_loop_protocol.md](feedback_loop_protocol.md), prompts and [budget.md](budget.md). Continue only with the frozen `protocol-v2/lock.json`; the original incomplete run is not a valid performance boundary.
