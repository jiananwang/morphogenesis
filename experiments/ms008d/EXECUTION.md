# Execution runbook — pending authorization

1. Confirm owner approval of the ¥500 total experiment cap, Gemini Helium HIGH model, call/output limits and estimate in `budget.md`.
2. Verify only that the existing secret is available to the process; never print it, save it, or place it in a request archive. API requests must redact auth headers before archival.
3. Freeze task files, prompts and SHA256 before first generation. Do not read MS008B/C evaluation materials.
4. For each call, create a unique append-only attempt directory before network access; store exact redacted request, token count result, budget reservation, raw response, parsed result, cost estimate and exit/error record. Never overwrite. A missing exit status remains `INTERRUPTED`.
5. Record API-reported usage: prompt tokens, cached prompt tokens if present, thoughts, candidate output; retain estimates separately from actual billing. Human attention is timed by role/task and unknown when unrecorded.
6. Run Java twice for each frozen exploratory task, preserve both stdout/stderr and exit codes, and compare bytes. Never modify outputs to conform to a model prediction.
7. Complete worker reflection, evolution proposal, separate introspection and candidate regression check. Publish immutable child knowledge only if the cycle disposition is PUBLISH and regression gates pass.
8. Start a fresh worker context on the next task with the published version (or previous version if candidate rejected). Record observable retrieval/application and next feedback. Complete at least two boundaries if the hard budget and stopping rules permit.
9. Stop on cap, model/config mismatch, failed evidence identity, interrupted attempts requiring unavailable recovery, invariant regression, two zero-gain cycles, or unavailable evidence. Preserve partial evidence.

Runbook is preparation only. No model calls or task outcomes are included in this milestone.
