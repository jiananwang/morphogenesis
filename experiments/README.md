# Initial Experiments — Proposed, Not Yet Run

These experiments test the open hypotheses in the [project README](../README.md), under the [Law](../LAW.md), [Attractor](../ATTRACTOR.md) and [local evolution protocol](../MORPHOGENESIS.md). Use public, appropriately licensed targets and isolated evaluation environments. The thresholds below are pre-specified experimental warning or falsification lines, not measured results or universal guarantees.

## Experiment index

| Experiment | Research surface | Independent challenge |
| --- | --- | --- |
| [Exp-01 — Parity dumbbell](exp-01-parity-dumbbell/PLAN.md) | Adversarial case generation, deterministic execution and diff judgment | Blind behavioral mutations after Round 3 |
| [Exp-02 — Horizontal drift](exp-02-horizontal-drift/PLAN.md) | Structurally homologous components and inherited variation rules | Sealed post-cutoff historical fixes |

## Hypotheses and falsification lines

| Hypothesis | Measurements | Warning or falsification line |
| --- | --- | --- |
| H1 — Convergence / capability collapse | Newly validated deterministic rules per round; AI judgment intervention rate across rounds | Intervention rate fails to drop after five rounds, or inherited rules frequently conflict. A falling rate with missed defects is not evidence of convergence. |
| H2 — Recursion and stopping control | Productive versus zero-gain rounds per node; wake-up condition precision | Exploration exceeds two consecutive zero-gain rounds, or the investigator fabricates a verdict at an ambiguous boundary rather than suspending. |
| H3 — Verifier reliability / anti-ossification | Detection rate on blind-injected bugs (Exp-01); recall of independently labeled historical bugfixes (Exp-02) | The existing suite stays green while the full protocol detects fewer than 50% of blind-injected subtle mutations. Missed historical bug classes and defects suppressed as valid variation also count against reliability. |
| H4 — Cost control | Input/output tokens and human minutes per validated real finding versus a plain-prompt baseline | Human false-positive triage costs more time than writing tests or reviewing directly for the same scope. |

A productive round adds independently checkable evidence, rules out a material hypothesis, or produces a validated reusable capability; duplicate cases, rephrased explanations and unsupported changes are zero gain. Count AI interventions on adjudication opportunities, including unresolved ones, and report the denominator each round. Count rules only after independent acceptance, excluding proposals and duplicate rules. Report conflicts and invalidations separately; freeze the operational definition of frequent conflict before running.

Wake-up precision is the fraction of observed wake-ups whose pre-specified trigger actually occurred. Audit whether each suspended node has a specific, observable condition; report not evaluated when no wake-ups occur. For detection and cost, report raw counts and denominators, disaggregate phases and include clean controls. If there are no validated findings, report total cost and an undefined per-finding ratio rather than zero. Compare direct manual review or test writing on a matched scope to establish the human-triage warning line.

## Experiment discipline and kill switches

- **Hard budgets:** Exp-01 permits at most 20 newly generated cases per round (including follow-up cases) and two follow-up rounds per diff node over its lifetime. Exp-02 uses a fixed per-component token budget. Stop earlier after two consecutive zero-gain rounds. Exhaustion forces `suspend`; no new node may be created to bypass a budget.
- **Mandatory suspension:** An ambiguous or under-specified contract boundary requires `suspend` with a concrete `wake_up_condition`. A plausible explanation, majority implementation or passing test does not establish authority.
- **Append-only honesty:** Within each actual run, `EVOLUTION.jsonl` is an append-only event log. Preserve false positives, missed blind bugs, over-generalized rules, bugs rationalized as variation, exploration loops and exhausted budgets. Corrections and invalidations are new events, not rewrites. `FRONTIER.jsonl` represents current node state.
- **Baseline control:** Run a plain prompt with the same model, source snapshot, authorized behavioral contract, tools, time/token limits and evaluation set. Do not provide the Morphogenesis state machine, laws of investigation, inherited rules or frontier to that control. Keep independent outputs and freeze them before unsealing. Record model/version, prompts, seeds where available, environment, cost and operator interventions; record deviations rather than silently adjusting conditions.
- **Isolation:** The operator prepares and retains blind labels separately; neither investigator nor baseline may read them during execution. Report limitations from possible model pretraining exposure to public history. Preserve clean controls and evidence outside the investigator's control.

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

Exit codes: 0 for valid input, 1 for invalid records, 2 for CLI, schema or I/O errors. Specify `is_failure_trace` explicitly; use a null `failure_category` for ordinary events. Schema defaults are annotations, not automatic field insertion. Use null `wake_up_condition` where no wake-up is needed; suspension requires a non-null trigger. The schemas enforce record structure, not cross-record identity, referential integrity, budget arithmetic, append-only history, evidence truth or authorization. Those constraints require run-level checks and independent adjudication.

No experiments, runtime implementation or results are included in this plan.
