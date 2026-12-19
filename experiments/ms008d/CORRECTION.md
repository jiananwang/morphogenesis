# Additive MS007C scoring correction

## Finding

The saved raw MS007C Arm B prediction table labels its columns **OpenCSV first, Commons CSV second**. The prior canonical coder and the MS008A reconstruction interpreted the first cell as Commons CSV. This reversed the N1 adapter pair: the raw prediction is OpenCSV `FAIL`, Commons `UNKNOWN`; the prior mapping treated it as Commons `FAIL`, OpenCSV `UNKNOWN`.

Deterministic Java output says OpenCSV N1 is the sole violation; Commons N1 passes. Correct mapping therefore removes one false fail and adds one correct decision. Arm B prediction changes from 7 correct / 8 UNKNOWN / 1 false fail to **8 correct / 8 UNKNOWN / 0 incorrect**, denominator 16. Its canonical vector is recorded in `corrected_scores.json`.

## Scope of adapter audit

The audit parses saved MS007C response table headers for every prediction and review arm. A, C1, C2, C3 and all five review tables map Commons then OpenCSV; C2 review states adapter names per row and is resolved by the explicit adapter label. B prediction maps OpenCSV then Commons. The scorer now uses header indices rather than assuming positions.

MS007B response tables were also inventoried. B/C1/C2/C3 prediction tables and all review tables identify Commons then OpenCSV; B/C2/C3 reviews label adapters explicitly per row. MS007B Arm A prediction has no uniquely parseable adapter verdict table; its archived manual vector remains explicitly marked as canonical-order legacy coding, not newly verified by this parser. No other reordered mapping was found in parseable response tables.

## Historical integrity

No changes were made to `experiments/ms007c/gemini-resume/scores.json`, MS007B `coding.json`, MS008A `judgment_matrix.csv`, `REPORT.md`, or its manifest. This correction is additive. `experiments/ms008d/mapping_audit.json` records each source header and mapping. `corrected_scores.json` includes all corrected MS007C prediction scores and retains the archived post-execution scores.

## Cost semantics

`cost_reconciliation.json` records prompt, cached prompt (if supplied), reasoning, visible output tokens, rate estimate, actual billing and human attention separately. No invoice was present in the archives, so actual billed cost and human attention are `UNKNOWN`. Token use is resource overhead, not billing. The owner reports lower actual charges; caching is possible but unverified. Archived rate-based estimates must not be presented as actual charges.
