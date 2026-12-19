# MS008A plan and scope

## Question

What did each MS007B/MS007C arm receive, predict, observe and conclude, and which visible knowledge references can be linked to those judgments without inferring hidden reasoning?

## Frozen source set

- MS007A retrospective scoring protocol and audit.
- MS007B frozen workload, exact A/B/C1/C2/C3 requests, worker responses, Java observations, coded scores, knowledge renderer and C2 artifact.
- MS007C Gemini continuation request/response, Java replay, cost ledger and manual coding.
- MS006 B/T1 feedback note and C/T1 published knowledge as MS007B knowledge sources.

No MS006 T3–T5 or hidden MS004 materials are opened or used as evaluation knowledge. No source experiment result is changed.

## Method

Recompute contract outcomes from exact input strings with strict Python CSV parsing, then compare both Java adapter outputs exactly. Transcribe model verdicts from saved responses, cross-check existing score records, and preserve partial/not-run statuses. Record call-level token/cost metadata by reference on each matrix row. Split source artifacts into atomic or near-atomic units with exact source locations and provenance. Match visible citations and delivery traces to decisions; absence of a citation remains absence of observed application, not proof that knowledge was ignored.

## Outputs

The machine-readable artifacts are `judgment_matrix.csv`, `knowledge_deliveries.json`, `knowledge_units.json`, `attribution_matrix.csv`, `reconciliation.json`, `transformation_loss.md`, and `mutation_candidates.json`. `validate.py` and stdlib tests enforce identity, denominators, source paths, UNKNOWN handling, operation traceability, and historical manifest integrity.

## Limits

This is a retrospective operator analysis with access to every arm's artifacts and known outcomes. The operator is not an independent evaluator. No hidden reasoning, comprehension, or causal effect is observable here. The MS007C repeat reused an already exposed workload. UNKNOWN classifications remain judgments about evidence adequacy, not labels of correctness.
