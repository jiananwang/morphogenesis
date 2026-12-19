# MS009 initial evidence map — custodian synthesis

This map is an index and summary of existing public evidence, not new experimental data. Exact records are pinned in `source_manifest.json`. Raw prompts, responses, execution results and costs remain the sources of record. MS008C has not been opened or included.

## Prior outcomes and failure traces

| Evidence class | OBSERVED | Source of record |
|---|---|---|
| Successful baseline | MS005 Arm A completed six public cases; five parser pairs agreed and one quoted final-field CRLF case produced a Commons row and OpenCSV exception. The byte replay and dependency checks passed. | `experiments/ms005/trial/A/`, `experiments/ms005/README.md` |
| Incomplete attempts | MS005 B first response hit `MAX_TOKENS`; MS005B later used a larger cap and produced B-only observations. A/B ceilings differed, so no causal comparison. | `experiments/ms005/trial/B/`, `experiments/ms005b/` |
| Multi-task evolution | MS006 A/B/C completed T1/T2. C corrected probes during evolution; T2 C showed more abstentions than B and no demonstrated inheritance beyond one publication. A later evolution response hit its output ceiling; T3–T5 were not run. | `experiments/ms006/findings.md`, `scores.jsonl`, `calls.jsonl`, `runs/` |
| Scoring correction | MS007A distinguished prediction, post-execution compliance and cause attribution. It found optional Python receipt absence was not equivalent to missing Java output; it also documented ambiguous cases. | `experiments/ms007a/` |
| Consumption variability | MS007B/C compared A, B, C1, C2, C3. Prediction UNKNOWN and accuracy differed by representation; C1 and C3 matched case-level MS007C predictions. Historical scoring had adapter-order errors that MS008D corrected additively. | `experiments/ms007b/`, `experiments/ms007c/`, `experiments/ms008d/corrected_scores.json` |
| Prior mutation proposals | MS008B proposed C4 operations based on development evidence, explicitly not accepted. MS008A records transformation losses and limitations. These are inherited proposals, not independent MS009 discoveries. | `experiments/ms008a/`, `experiments/ms008b/` |
| MS008D working outcomes | E1 without knowledge predicted 3/4 adapter judgments correctly and made one false pass. E2 with a knowledge-labeled prompt predicted 4/4; both Java batches repeated byte-identically. | `experiments/ms008d/runs/20261219T100915Z-v2/feedback-boundaries.json`, `tasks/` |
| Publication mismatch | E2 request actually included full evolution/introspection text, internal hypothesis and operational notes though `knowledge_version` said `published-v01`. The candidate was not a clean isolated worker publication; correct E2 predictions are not attributable to that publication. | `experiments/ms008d/runs/20261219T100915Z-v2/publication-audit.json`, call 09 request and worker record |
| Resource/use failures | MS008D preserved output truncation, interrupted attempt, local parser failures and later 55k continuations. Sixteen generation calls exhausted the cap. Completed response rate estimate was USD 1.026657, plus a USD 0.1100805 open reservation; actual billing and human time UNKNOWN. | `experiments/ms008d/runs/budget-ledger.json`, `budget-events.jsonl`, run manifests |

## Prior interpretations and hypotheses (not findings)

- MS006 speculated that inherited caution may increase abstention; no counterfactual isolated it.
- MS007 and MS008A proposed that compressed, extractive or contextual knowledge can lose evidence or scope; the measured pilots are small and partly repeated.
- MS008B C4 is a development proposal, not validated knowledge.
- MS008D proposed that the worker package should be separated from evolution history. A subsequent MS008D introspection proposed packaging controls; the custodian then added `worker_payload()` extraction and unit tests in the starting tree. The exact source is `experiments/ms008d/resume_loop.py` at the freeze commit. This is custodian-authored implementation, not an AI-developed MS009 candidate, and it was not exercised by a subsequent paid task before MS009.
- Whether a deterministic extraction helper is sufficient, whether any new mechanism should replace it, and whether the failure has other causes remain open.

## Prompt provenance and contamination controls

The Evolution prompt may receive this map plus an explicitly hashed selected corpus. It will not receive future fixtures, expected rows, evaluator code, or acceptance labels. The Development prompt receives only a selected proposal and baseline source files, not this private evaluation material. The Working prompts receive one task at a time and no answers. The post-run evaluation summary is withheld from Evolution until both arm responses for that boundary are frozen.

The custodian is aware of public history and of the private evaluator material. Therefore this design supports role-isolated, mechanical checks, not an independent external audit.
