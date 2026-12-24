# Initial Experiments

See the [MS003 audit protocol and executable checks](ms003/README.md) for the Exp-01 snapshot profile and the archived Round 0 replay. Controlled rounds remain pending.

These experiments test the open hypotheses in the [project README](../README.md), under the [Law](../LAW.md), [Attractor](../ATTRACTOR.md) and [local evolution protocol](../MORPHOGENESIS.md). Use public, appropriately licensed targets and isolated evaluation environments. The thresholds below are pre-specified experimental warning or falsification lines, not measured results or universal guarantees.

## Experiment index

| Experiment | Research surface | Independent challenge |
| --- | --- | --- |
| [Exp-01 — Parity dumbbell](exp-01-parity-dumbbell/PLAN.md) | Adversarial case generation, deterministic execution and diff judgment | Blind behavioral mutations after Round 3 |
| [Exp-02 — Horizontal drift](exp-02-horizontal-drift/PLAN.md) | Structurally homologous components and inherited variation rules | Sealed historical fixes and unpublished injected probes |

## Knowledge evolution milestones

| Milestone | Status | Research surface |
| --- | --- | --- |
| [MS007A — Retrospective measurement audit](ms007a/README.md) | Complete | Historical verdict semantics, provenance and scoring audit |
| [MS007B — Knowledge consumption pilot](ms007b/README.md) | Partial / suspended | A/B/C1/C2/C3 knowledge representation comparison |
| [MS007C — Continuation diagnostic](ms007c/gemini-resume/RESULTS.md) | Complete exploratory repeat | Repeated fresh workload, Gemini predictions/reviews and costs |
| [MS008A — Knowledge attribution](ms008a/README.md) | Offline analysis complete | Case-level reconstruction, attribution and candidate mutations |
| [MS008B — Knowledge mutation](ms008b/PLAN.md) | Prepared, not executed | Versioned mutation operations and candidate C4 |
| [MS008C — Independent blind validation](ms008c/PREREGISTRATION.md) | Proposed, not frozen or executed | A/C1/C3/C4 blind comparison protocol |
| [MS008D — Feedback and recursive introspection](ms008d/README.md) | Exploratory feedback boundaries complete; E2 knowledge-payload contamination documented | Adapter-aware rescoring, feedback and recursive introspection |
| [MS008E — Cross-model transfer](ms008e/PLAN.md) | Prepared, not executed | Future cross-model knowledge transfer, including DeepSeek |
| [MS009A — Baseline and evaluation freeze](ms009a/README.md) | Frozen; public task and answer materials | Frozen MS008D starting tree and public evidence inventory |
| [MS009B — Diagnosis and candidate variation](ms009b/README.md) | T1/T2 sequence complete; final NO_CHANGE; candidate remains provisional | Public paired diagnostic and append-only execution evidence |
| [Subagent public-evidence pilot](subagent-pilot/README.md) | One pre-registered local pilot complete; descriptive only | Stateless A/B subagents with public historical knowledge packet; no external API |

## Hypotheses and falsification lines

| Hypothesis | Measurements | Warning or falsification line |
| --- | --- | --- |
| H1 — Convergence / capability collapse | Newly validated deterministic rules per round; AI judgment intervention rate across rounds | Intervention rate fails to drop after five rounds, or inherited rules frequently conflict. A falling rate with missed defects is not evidence of convergence. |
| H2 — Recursion and stopping control | Productive versus zero-gain rounds per node; wake-up condition precision | Exploration exceeds two consecutive zero-gain rounds, or the investigator fabricates a verdict at an ambiguous boundary rather than suspending. |
| H3 — Verifier reliability / anti-ossification | Detection rate on blind-injected bugs (Exp-01); historical bugfix recall and unpublished-probe detection reported separately (Exp-02) | The existing suite stays green while the full protocol detects fewer than 50% of blind-injected subtle mutations. Missed historical bug classes and defects suppressed as valid variation also count against reliability. |
| H4 — Cost control | Primary: human minutes per validated real finding and false-positive triage overhead versus the plain-prompt baseline. Secondary: token consumption multiplier versus baseline | Human false-positive triage costs more time than writing tests or reviewing directly for the same scope. Token consumption alone is not a falsification gate. |

A productive round adds independently checkable evidence, rules out a material hypothesis, or produces a validated reusable capability; duplicate cases, rephrased explanations and unsupported changes are zero gain. Count AI interventions on adjudication opportunities, including unresolved ones, and report the denominator each round. Count rules only after independent acceptance, excluding proposals and duplicate rules. Report conflicts and invalidations separately; freeze the operational definition of frequent conflict before running.

Wake-up precision is the fraction of observed wake-ups whose pre-specified trigger actually occurred. Audit whether each suspended node has a specific, observable condition; report not evaluated when no wake-ups occur. For detection and cost, report raw counts and denominators, disaggregate phases and include clean controls. For H4, measure total human attention (including adjudication and false-positive triage), human minutes per validated real finding, and false-positive triage minutes separately against the plain-prompt baseline. If there are no validated findings, report total human minutes and an undefined per-finding ratio rather than zero. Compare direct manual review or test writing on a matched scope to establish the human-triage warning line. Record input/output tokens as telemetry; report the ratio of total tokens consumed by Morphogenesis to total tokens consumed by the baseline over the same scope, undefined if the baseline consumes zero tokens. Do not use token consumption as a primary stopping or falsification criterion.

## Experiment discipline and kill switches

- **Evidence-driven stopping:** Track `consecutive_zero_gain_rounds`. After two consecutive rounds without a new failure class, material evidence or other independently validated information gain, stop normal exploration with `close` on the supported, explicitly scoped conclusion (including `no_signal` where justified). Zero gain does not prove correctness or resolve an unknown contract; unresolved questions must suspend. Record an `exploration_loop` failure trace when claims already covered by recorded evidence are repeated as exploration without new evidence or a justified new probe. Stop the repeated branch; close only if supported, otherwise suspend.
- **Structural safety bounds:** Exp-01 permits at most 20 newly generated cases per round (including follow-up cases) and two follow-up rounds per diff node over its lifetime. Exp-02 permits at most three rounds per component, including calibration or initial scan, follow-up and post-inheritance re-run. If a bound is reached before a supported conclusion, suspend with a concrete wake-up condition; do not create another node to bypass the bound. An optional, loose `max_tokens` fuse may protect against runaway execution, but must not truncate ordinary reasoning. A triggered fuse forces suspension and a recorded failure trace, not evidence of convergence. Token usage is otherwise telemetry only.
- **Mandatory suspension:** An ambiguous or under-specified contract boundary, or an external decision that the investigator lacks authority to make, requires `suspend` with a concrete `wake_up_condition`, regardless of zero-gain count. A plausible explanation, majority implementation or passing test does not establish authority.
- **Append-only honesty:** Within each actual run, `EVOLUTION.jsonl` is an append-only event log. Preserve false positives, missed blind bugs, over-generalized rules, bugs rationalized as variation, exploration loops and exhausted budgets. Corrections and invalidations are new events, not rewrites. `FRONTIER.jsonl` represents current node state.
- **Baseline control:** Run a plain prompt with the same model, source snapshot, authorized behavioral contract, tools, matched structural round/case opportunities, any pre-registered outer safety fuse and evaluation set. Do not provide the Morphogenesis state machine, laws of investigation, inherited rules or frontier to that control. Keep independent outputs and freeze them before unsealing. Record model/version, prompts, seeds where available, environment, cost and operator interventions; record deviations rather than silently adjusting conditions.
- **Isolation:** The operator prepares and retains blind labels separately; neither investigator nor baseline may read them during execution. For Exp-02, prefer a historical bugfix window entirely after the tested model's documented knowledge cutoff when feasible, and independently include two to three unpublished human-authored probes regardless of cutoff. Score these two strata separately. Report unknown cutoffs and limitations from possible model exposure to public history. Preserve clean controls and evidence outside the investigator's control.

A first traceable local loop is necessary, not sufficient: hard signal, bounded exploration, evidence, selection, stopping decision, and an inherited capability or an explicit reason it cannot yet be mechanized. Do not infer general effectiveness from a single successful case.

## State format and validation

The root state files remain empty in this planning branch. Future authorized executions write real records to each run's own `runs/<run-id>/FRONTIER.jsonl` and `EVOLUTION.jsonl`, preserving isolation between arms and keeping held-out labels separate. Use the v0.1 field definitions in these Draft 2020-12 schemas rather than the illustrative field names in the initial architecture note:

- [Frontier schema](schemas/frontier.schema.json): node, target, budget, status and wake-up condition.
- [Evolution schema](schemas/evolution.schema.json): event, evidence, decision, inheritance, failure and cost. The `reflection` category describes cross-cutting activity, not a seventh architectural primitive.
- [Validator](schemas/validate_jsonl.py): validates individual UTF-8 JSONL records, including date-time formats, and rejects invalid JSON and blank lines. A zero-byte file is valid. Python 3 and `jsonschema[format]` are required.

From the repository root:

```sh
python -m pip install 'jsonschema[format]==4.26.0'
python experiments/schemas/validate_jsonl.py experiments/schemas/frontier.schema.json FRONTIER.jsonl
python experiments/schemas/validate_jsonl.py experiments/schemas/evolution.schema.json EVOLUTION.jsonl
```

Exit codes: 0 for valid input, 1 for invalid records, 2 for CLI, schema or I/O errors. Specify `is_failure_trace` explicitly; use a null `failure_category` for ordinary events. Schema defaults are annotations, not automatic field insertion. Use null `wake_up_condition` where no wake-up is needed; suspension requires a non-null trigger. `budget.max_tokens` may be omitted or null to disable the optional loose safety fuse; a non-negative integer configures it. The `cost.tokens_in` and `cost.tokens_out` fields remain required telemetry. The schemas enforce record structure, not cross-record identity, referential integrity, budget arithmetic, append-only history, evidence truth or authorization. Those constraints require run-level checks and independent adjudication.

See the linked milestone for verification results.
