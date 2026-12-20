# MOR-MS009B

## Current state

The frozen T1/T2 diagnostic sequence is complete. Seventeen generation attempts are counted, including fourteen successful DeepSeek responses and three earlier Gemini HTTP 503 failures. The final Introspection disposition is `NO_CHANGE`.

Candidate revision 2 passed Docker synthetic helper and ambiguity checks. It remains provisional. No unambiguous worker payload was observed through the generic publication path, evaluator acceptance was not established, and A/B differences do not establish causal benefit because prompts were identical and neither arm received active knowledge.

## Resources and evidence

The approved envelope was JPY 2,000 total with a JPY 1,600 rate fuse and a 55,000-token output ceiling per request. Recorded rate-based exposure at run completion was about JPY 413.89. Actual billing is UNKNOWN.

The exact current status is in `RUN_STATUS.md`. The original frozen protocol and all failed, incomplete, and completed attempts remain preserved under `runs/`. Candidate execution used disposable network-disabled Docker containers with only candidate source and public synthetic tests mounted.

The task and answer files in `public-materials/` are public, so this is not blind evidence. Expected C0 rows were excluded from model prompts and candidate containers. MS008C was not accessed. PR #1 is merged on main at `a8d1bb3`; the MS009 continuation did not perform that merge.
