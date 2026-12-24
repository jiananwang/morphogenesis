# Scoring note

Frozen worker outputs were committed before this evaluation. The preregistration names exact predicted-output correctness and also reserves expected C0 rows for local scoring. To preserve both meanings without choosing a hidden interpretation after seeing outcomes, this scorer reports two separate measures.

- Exact forecast accuracy compares each prediction to the already-recorded deterministic Java observation for the same task and adapter. Returned rows must match exactly, and predicted exceptions must match the observed exception class.
- C0 contract accuracy compares a predicted returned row to the frozen C0 expected row. An exception prediction is a contract mismatch because every supplied input is within the stated C0 contract.

A/B actual Java outputs and repeats are checked for byte identity before scoring. Expected C0 values are read only now, after both worker outputs were frozen and hashed. This is a one-draw, public-material subagent pilot. It supports descriptive counts only and no significance or causal generalization.

Recorded at 2026-12-20T12:55:33Z before running the scorer.
