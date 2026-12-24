# MOR-MS003 • Evidence integrity review

Base 79285c5751626d8364cc7674ad0d0107603a0da3. Read-only research context
81b5f65f5eeb453955320e3fb9554335c171c724, docs/research-hypotheses.md.
These checks implement a proposed Exp-01 audit protocol. They establish
structural properties only. Controlled execution remains suspended.

## Reproduce from the repository root

Use Python 3 with `jsonschema[format]==4.26.0` in a virtual environment.
Use the existing bootstrap exports for the last command. Choose fresh
scratch space outside the archive. Each operation gets its own directory.

```sh
scratch=$(mktemp -d)
python3 experiments/schemas/attempt.py "$scratch/tests" python3 -B -m unittest discover -s experiments/schemas -v
python3 experiments/schemas/attempt.py "$scratch/replay" experiments/exp-01-parity-dumbbell/runs/round0-20261218T204833Z-58321b5/commands.sh
```

[Tests](../schemas/test_integrity.py) are public synthetic examples. [Initial checks](tests/0001/stderr.log)
passed eight tests. [Final checks](tests/0002/stderr.log) passed nine after adding
independent natural IDs and correction checks. [Offline replay](replay/0001/stdout.log)
compiled, ran both 36-case passes and matched archived bytes and summary
(exit 0, JDK 21.0.13.1+2, Maven 3.9.9, Python 3.12.14). Maven has no Java
tests. The archive's own sha256sum -c MANIFEST.sha256 passed 20/20.

## Findings and scope of disposition

* R01 and R03 closed for the arithmetic in test_measurement. The old event
  recorded judge mode and a scalar cost. It could not distinguish two
  opportunities from one remaining after filtering, or one investigator
  minute from one plus two evaluator minutes. These are synthetic risks.
  No historical intervention or human duration was inferred.
* R02 and R04 closed for explicitly encoded decisions. Before editing,
  Draft202012Validator accepted the test event with empty evidence,
  absent verdict and absent closure, including variants with ambiguous_suspend
  or false plus other. True plus null was already rejected. The tightened
  [schema](../schemas/evolution.schema.json) enforces the reverse implication,
  a scoped closure and mandatory suspension on explicit ambiguity.
  See test_schema and test_reopen. Pin the schema by Git revision alongside
  the v0.1 wire format. Recheck historical records at their original revision.
* R05 closed for the checks below. A duplicate valid record passes individual
  validation twice. Joining history to the snapshot catches this and stale
  last-event pointers. See test_identity, test_evidence, test_budget,
  test_limits_and_corrections and test_validator.
* R07 closed for attempts through [attempt.py](../schemas/attempt.py).
  Reusing one temporary path with two writes left only the second value.
  The [Round 0 disclosure](../exp-01-parity-dumbbell/runs/round0-20261218T204833Z-58321b5/README.md)
  remains the historical record. [Synthetic failure](retry-demo/0001/stderr.log)
  (exit 7) survived [retry](retry-demo/0002/command.json) (exit 0).
  Rerun the wrapper with the same operation directory, in sequence. Atomic
  mkdir reserves a new number. Preserve command, cwd, stdout, stderr and exit
  together. Missing exit means incomplete, negative means signal, launch
  error maps to 127. Run commands with public arguments and unique output
  paths or stream results to stdout. The wrapper cannot protect arbitrary
  child file writes, deliberate edits or deleted directories. Freeze completed
  attempts externally before retry. No historical log was reconstructed.
* R06 suspended until the owner records a license decision.

## Evaluator protocol for R01 and R03

For each arm and round after investigator outputs are frozen, the independent
evaluator runs the following locally. Keep independent judgments separate.
No evaluation material is supplied here.

```sh
python3 experiments/schemas/measure.py fixed.json natural.json round.json independent-review.json
```

1. Freeze the same ordered public challenge IDs, raw bytes, contract and
   controls before either arm. For natural work, enumerate every distinct
   newly executed case before any rules or triage, including equal returns,
   exceptions and clean controls. One required flag/clear decision per paired
   case per stratum. Replays and retries never add units. Disjoint IDs.
   Incomplete executions block scoring until accounted for. Operator retains
   each ordered JSON array of IDs and hashes of corresponding raw inputs and
   outputs separately. Reconcile against the generator and raw logs before
   scoring. The script checks ID equality against these arrays. It cannot
   detect a jointly falsified inventory or changed bytes behind an ID.
2. round.json contains fixed and natural ID arrays, decisions with fixed and
   natural maps keyed by ID, attention, and complete. Each decision is
   [final mode, any AI adjudication call boolean, result]. Modes are mechanical
   (rule only), ai, human (final human authority even after AI), unresolved.
   Results are flag for suspected violation, clear for no violation, null
   for unresolved. Silent suppression stays unresolved. Require a trace for
   every rule decision. Count assisted unresolved and assisted human cases
   once each in AI/raw. Missing decisions remain unresolved and disable the
   AI rate. Reject comparisons with missing telemetry.
3. Independent review contains fixed and natural ID-to-flag/clear maps and
   findings (distinct independently confirmed real findings, deduplicated by
   cause). Omit unchecked IDs. Report coverage, exact matches/checked,
   missed flags/all reviewed positives (including abstentions) and false
   flags/reviewed negatives. These are opportunity counts. Separately audit
   distinct missed defects by grouping eligible positive IDs by independent
   defect ID and counting groups with no flagged member over all eligible
   groups. Never infer a detection rate from findings alone. Compare only
   fully reviewed matched fixed cohorts, report natural separately. A fall
   in intervention with worse coverage, accuracy, recall or false positives
   cannot support improvement. Zero denominators give null.
4. Attention rows are [pseudonymous person, inclusive start, exclusive end,
   role, task, setup or recurring] with integer UTC epoch seconds. Record
   investigator, operator, reviewer, evaluator and maintainer effort including
   preparation, intervention, adjudication, independent acceptance, evaluation,
   maintenance and false_positive_triage as a separate task. Record the manual
   comparator in its own matched ledger. Split multitasking intervals.
   Charge shared setup once under a frozen allocation. Check overlap across
   ledgers manually. Complete is true only after all roles attest coverage,
   including explicit zero work. Missing time makes totals and ratios unknown.
   Sum person-seconds across roles, divide by 60 for end-to-end and recurring
   minutes. Report each over the same distinct findings denominator and
   compare triage minutes with matched manual effort. Use the ledger as the
   sole time source. Event human_minutes may be null and is never added again.

## State checks for R02, R04 and R05

`python3 experiments/schemas/check_run.py ARM_DIR PREVIOUS_EVOLUTION_LOG`
requires a nonempty paired FRONTIER.jsonl and EVOLUTION.jsonl. Use the empty
root EVOLUTION.jsonl only for the initial checkpoint. Subsequently supply an
independently retained prior byte prefix. Freeze the plan, node targets,
budgets, tool and environment versions and snapshots outside investigator
control. Compare these at every checkpoint.

Each node starts open. Record explicit version identifiers in closure.tools,
contract and environment, scope, assumptions, invalidate_if and reopen_when,
plus a conclusion in summary and local nonempty evidence files with lowercase
SHA256 digest. No_signal is scoped. Unresolved questions suspend with an
observable trigger. Append invalidate referencing the active close in reopens
when a premise fails, or wake_up referencing the suspension when its trigger
occurs. Include reason and evidence. Recheck dependent nodes individually.
Append corrections using corrects with the earlier same-node event ID.
Retain failure traces. Transform and generalize end this node.

The checker joins unique IDs, parent chains, transitions, references, digests,
and final state. Count distinct event rounds per node (initial plus up to
two follow-ups), new_cases IDs once across the arm, at most 20 per round,
and input plus output tokens per node. Charge every generated case including
failed attempts to its originating event. Reconcile IDs against generation
logs manually. Keep challenge replays out of new_cases. At the token fuse
require budget_exhausted suspension. Two reported consecutive zero-gain
rounds require closure or suspension. Review actual gain, trigger occurrence,
case novelty, budget changes, active premises, evidence truth and judge
independence externally. Missing invalidations cannot be inferred from text.

## Stop and reopen

A single event schema cannot authenticate history, and an investigator's
filtered decisions cannot supply their own denominator. Separate frozen
inputs and prefix checks address these examples without a database, agent
runtime or automatic rule promotion. The tests are local evidence only.
Suspend controlled execution until independent review accepts the protocol,
the owner decides R06 and the preregistration checklist is frozen, including
challenge, matched controls, operator procedures, prompts and budgets.
