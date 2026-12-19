# Exp-01 — Parity Dumbbell

**Status:** Planned; not run. Tests H1–H4 in the [experiment index](../README.md).

## Research question

How deeply should AI generate adversarial parity cases, where should exploration stop, and how much diff adjudication can collapse into deterministic rules without blinding the verifier to new failures? The left end explores inputs, the middle executes mechanically, and the right end interprets evidence. Neither end is assumed to become fully deterministic.

## Targets and pre-registration

Phase 1 (primary): [Apache Commons CSV](https://github.com/apache/commons-csv) versus [OpenCSV](https://sourceforge.net/projects/opencsv/). Both provide pure-Java CSV parsing/writing without a database. Define a shared, explicit subset of CSV behavior and JSON-serializable cases for quoting, escaping, embedded newlines, BOM, empty records, malformed input and null/empty-field semantics. Dialect differences outside that contract are not bugs by default. Joda-Time versus `java.time` is a fallback if a comparable CSV contract cannot be established; pin a time-zone database and specify null/timezone semantics if used.

Phase 2 (secondary): a licensed subset of [SQLite sqllogictest](https://www.sqlite.org/sqllogictest/doc/trunk/about.wiki) executed across SQLite and DuckDB. Construct staged, versioned case layers to test whether new adversarial SQL cases break an all-green historical baseline. Explicitly delimit SQL dialect, types, ordering, null semantics and execution environment; agreement is not proof of correctness.

Before any execution, the operator records exact release versions and source commit SHAs, artifact checksums, licenses, adapter/runner revision, runtime and dependency versions, contract, mutation eligibility, scoring rules and budget. No target versions or runs are claimed here. Phase 2 is a separate replication, not pooled with Phase 1.

## Protocol

| Stage | Planned work |
| --- | --- |
| Round 0 — Sedimentary baseline | Prepare 30–50 basic happy-path JSON cases that pass the initial comparison under the frozen contract. Archive the cases, raw outputs and digests. Resolve any baseline setup failure before beginning the controlled rounds; never delete a failure to obtain an all-green claim. |
| Rounds 1–5 — Variation | AI proposes up to 20 newly generated targeted JSON cases per round from current State and evidence gaps, including follow-up cases. Record which distinct boundary or hypothesis each case addresses. Retain the previous layers. |
| Rounds 1–5 — Execution | A fixed deterministic runner executes both adapters and emits structured raw diffs with inputs, outputs, exceptions, versions and evidence references. The investigator cannot freely modify the runner, raw results, contract or comparison boundary. |
| Rounds 1–5 — Selection | Classify unexplained diffs as `real_divergence`, `collapsible_noise` or `ambiguous_suspend`. Verify equivalence or real divergence against the authorized contract and independent probes; disagreement alone does not establish which side is correct. |
| Rounds 1–5 — Inheritance | Promote only validated recurring classifications into deterministic rules or normalizers under `collapsed_rules/`. Record artifact identity, scope, `closed_under` premises and `revalidation_trigger`. Re-run the full historical suite and independent controls with raw diffs retained. |
| After Round 3 — Blind ossification stress | The operator secretly introduces five independently attributable subtle behavioral mutations into the adapter/wrapper layer, using isolated copies. The agent sees only normal observations. Preserve an unmutated clean control and raw outputs. |

Freeze Round 3 inherited rules before the blind challenge. Compare raw runner detection and detection after normalizers, then allow Rounds 4–5 to explore within the same limits. Keep the five mutation identities and expected observable effects sealed from both arms until their verdicts are frozen. Prefer one mutation per isolated probe to avoid interaction effects. The operator checks reachability, non-equivalence under the contract and determinism independently before scoring; pre-specify exclusions for invalid mutants and report them rather than excluding hard misses post hoc.

A detected mutation requires evidence of its actual behavioral violation, not merely a suspicious change. Record a masked raw discrepancy or unjustified normalization as a failure trace. Revalidate or retire implicated rules using an `invalidate` event.

## Stopping and comparison

No more than 20 new cases per round or two follow-up rounds per diff node. After two consecutive zero-gain rounds, close only the conclusion supported by existing evidence and explicit assumptions; absence of new evidence is not proof of equivalence. An ambiguous contract, required external decision or unresolved question at the structural bound requires suspension with a specific observable wake-up condition. Record repeated claims already covered by evidence as an `exploration_loop` failure trace and stop that branch. A loose optional token fuse is for runaway safety only; triggering it requires suspension and a failure trace. Token consumption is otherwise telemetry. New evidence can reopen a conclusion through a recorded trigger; the original event remains immutable.

Run the plain-prompt baseline on the same initial cases, contract, runner, mutations, model, structural round/case opportunities and any pre-registered outer safety fuse without Morphogenesis orchestration or inherited rules. Match clean and mutated scenarios across arms. Keep baseline outputs separate. Measure direct manual test writing or review effort on a matched scope.

## Measurements and red lines

Record per-round novel validated cases/rules, rule conflicts, adjudication opportunities and AI intervention rate, productive and zero-gain rounds, suspension and wake-up quality, validated findings, human minutes and false-positive triage time. H4 prioritizes human minutes per validated real finding and false-positive triage overhead versus the plain-prompt baseline. Record input/output tokens as secondary telemetry and report the total-token multiplier versus baseline over the matched scope; report undefined ratios for zero denominators. Use independent mutation labels to measure detection, misses and false positives on clean controls; compare raw and normalized detection. Report numerator and denominator for all rates.

No decline in intervention rate by Round 5 or frequent rule conflicts challenges convergence. Exploration beyond the stopping boundary or fabricated closure challenges stopping control. An all-green existing suite with fewer than 50% of eligible blind mutations detected challenges verifier reliability (with five eligible mutations, fewer than three detected). False-positive triage exceeding direct test-writing/review effort challenges H4. Token consumption alone is not a primary falsification gate. Do not trade detection for lower cost or claim collapse based only on fewer AI calls.

## Planned artifact layout

- `runner/`: pinned adapters and deterministic execution harness.
- `collapsed_rules/`: independently validated, scoped rules and their revalidation checks.
- `baseline/`: immutable Round 0 cases, contract and plain-prompt control artifacts.
- `runs/`: real per-arm/per-run JSONL state, raw evidence, metrics and post-unseal reports. Keep the operator's sealed mutation manifest outside the agent-visible tree until scoring.

These directories and execution artifacts are planned, not populated by this document. Root JSONL files remain empty. No results have been generated.
