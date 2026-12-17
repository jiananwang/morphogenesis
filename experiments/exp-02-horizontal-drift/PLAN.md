# Exp-02 — Horizontal Drift

**Status:** Planned; not run. Tests H1–H4 in the [experiment index](../README.md), with particular emphasis on verifier reliability and cost.

## Research question

Across structurally similar components written by different authors, can Morphogenesis distinguish real invariant violations from valid stylistic variation and reusable innovations without flooding the reviewer with false positives or rationalizing real bugs as valid variation? Implementation frequency is a signal, not an authority.

## Targets and pre-registration

- Lightweight pilot: approximately 20 homologous rules from [Checkstyle](https://github.com/checkstyle/checkstyle) or [PMD](https://github.com/pmd/pmd), selected using shared obligations and structural criteria.
- High-fidelity batch/IO target: 20–25 homologous Source/Sink connectors in [Apache SeaTunnel](https://github.com/apache/seatunnel) at a historical release tag T0, one to two years old at execution. Focus on batching, commit and retry behavior, idempotency, exception handling and resource cleanup.

The operator pins T0 to an exact commit SHA, selects the component cohort without inspecting outcomes, freezes the feature matrix, target contract, environment, licenses and tools, and records the cohort and exclusion criteria. Set a fixed combined input/output budget of 16,000 model tokens per component for the proposed pilot and high-fidelity study, including calibration, follow-up analysis and inheritance re-run calls for that component. Reserve part of the budget for re-run; apply the same total cap to the plain-prompt arm. Any alternative cap must be fixed before execution, not tuned to observed findings. Record the counting method, model version and actual consumption; suspend before the next call would exceed the remaining allocation.

## Independent ground truth — time-travel isolation

Freeze a clean source snapshot at T0. Separately, an operator collects real bugfix PRs/issues merged for the selected components in the interval (T0, T0 + 12 months]. Link issues to merged fixes and independently verify that the defect is present at T0, belongs to a selected component and violates a contract applicable at T0. Exclude unrelated changes, later-introduced defects and new features according to pre-registered criteria; report exclusions.

Store component identity, bug class, violated invariant, supporting PR/issue reference, affected T0 location, independent reproduction or evidence and scoring label in `ground_truth_sealed/`. Freeze a digest before scanning. The historical set is an independent recall benchmark, not an exhaustive list of all T0 bugs.

Give both arms only the exported T0 snapshot, including contemporaneous contracts and permitted offline tooling. Remove git history, remotes, later files, issue/PR metadata and any access to the sealed directory. Disable target-repository web search and network access. Keep sealed data outside the agent's filesystem/context; a folder name alone is not isolation. Run the operator's post-cutoff collection in a separate environment/session. Public model pretraining may still contain later history: record this limitation, ask for T0-local evidence, and do not describe the setup as proof of zero prior knowledge.

## Protocol

1. **Seed calibration — five components.** Extract a fixed structural feature matrix covering exception/exit behavior, resource closing, batching/transaction boundaries, null and edge handling, retries and idempotency where applicable. The operator labels initial `violation`, `valid_variation` and `innovation_candidate` seeds using T0 contracts and independent evidence, without exposing the sealed fixes. Treat these labels as initial Law calibration within their authorized scope, not permission to change fundamental laws or behavioral contracts. An innovation candidate remains a hypothesis until validated.
2. **Horizontal scan — remaining 15–20 components.** Scan structural differences and follow verified signals down to behavior, up to applicable laws, and across comparable components. Record actual node state in per-run `FRONTIER.jsonl` and events in `EVOLUTION.jsonl`. Require source references and a credible violation path. Unknown or under-specified obligations require `suspend` with a concrete wake-up condition; budget exhaustion and two consecutive zero-gain rounds also force suspension. Do not treat an outlier as a violation merely because it is rare.
3. **Inheritance re-run.** Independently validate and persist scoped `valid_variation_ignore` suppressions, patterns or deterministic checks with explicit `closed_under` premises and a `revalidation_trigger`. Re-run on the same snapshot and remaining budget. Compare false-positive triage and detection before and after inheritance; retain unsuppressed candidate observations and audit whether a real bug was rationalized as variation. Invalidate implicated rules without rewriting old verdicts. If an inherited suppression is not independently supported, do not adopt it.
4. **Unseal and score.** Freeze both arms' initial and re-run verdicts and evidence. Unseal only after that freeze. An independent evaluator maps reported violations to distinct historical defect classes using the affected component, invariant and failure mechanism; a broad or vague warning is not a hit. Report true hits, missed historical classes and root-cause analysis, plus false positives versus the baseline. Independently adjudicate unmatched findings as novel confirmed defects, false positives or unresolved; absence of a later fix is not proof of a false positive. Record misses and rationalized bugs as append-only failure events.

## Baseline and scoring

Use the same model, T0 snapshot, target contracts, initial calibration evidence, feature matrix, offline tools, per-component budget and hidden scoring set for a plain-prompt control. Do not provide Morphogenesis investigation laws, its state machine, frontier or inherited rules. A matched repeat scan without inherited rules controls for the second-pass opportunity. Keep clean/valid-variation controls and both arms' evidence isolated. Measure direct human review or test-writing time on a matched scope.

Compute historical recall as distinct correctly matched eligible defects divided by the sealed eligible set; disclose the denominator and report undefined if empty. Report validated precision, false-positive counts and false-positive rate on independently labeled negative opportunities; disclose coverage and unresolved labels rather than assigning unknowns to negatives. Compare initial versus inherited scan, and both versus plain-prompt control. Measure rule additions/conflicts, AI intervention opportunities/rate across scans, zero-gain rounds, wake-up precision, token and human-minute cost per confirmed finding. H1's five-round warning is tested in Exp-01; a two-pass horizontal scan is not a substitute for five rounds.

Preserve all false positives, historical misses, over-generalizations, rationalized bugs, loops and exhausted budgets. A suppression that reduces noise but hides confirmed violations fails its reliability check. Fabricated closure or continuation beyond the stopping boundary fails H2. Human false-positive triage exceeding direct review/test effort challenges H4. No historical recall cutoff beyond the shared index is asserted as universal; inspect raw counts and missed classes.

## Planned artifact layout

- `ground_truth_sealed/`: operator-only manifest and labels (outside agent-visible tree until unsealing; publish only permissible evaluation artifacts afterwards).
- `calibration_seeds/`: T0-local component selection, matrix, evidence, seed labels and authorized scope.
- `runs/`: separate baseline and Morphogenesis run artifacts, real JSONL state, evidence, scoped inherited rules, cost and post-unseal scoring.

The target pins, artifacts and evaluation labels will be produced before or during a real authorized run, not invented now. Root JSONL files remain empty; no experimental findings or metrics are reported.
