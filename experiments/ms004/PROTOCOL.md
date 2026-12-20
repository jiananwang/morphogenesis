# Exp-01A controlled parsing • MS004 v1 candidate

Freeze this revision and the operator receipts before R1. The owner must
approve deviations prospectively in a new version for both arms. Keep
previous results under their original version. No outcome-dependent tuning.

## Common starting point

[Common prompt](common.md) reproduces the entire preregistered C0 paragraph,
including deferred questions. Suspend out-of-scope adjudication. No writing,
SQL, or law-ablation arm. Use the unmodified generator, POM and CsvParity at
13c239eb75557d3ea5b82ec932471b994393ceaf. Pin the [36 public fixtures](../exp-01-parity-dumbbell/runs/round0-20261218T204833Z-58321b5/cases.jsonl),
their raw observations and [environment](../exp-01-parity-dumbbell/runs/round0-20261218T204833Z-58321b5/environment.json)
including runtime hashes, Temurin 21.0.13.1+2, Maven 3.9.9, Python 3.12.14
and jsonschema[format] 4.26.0. The operator records actual environment and
source archive hashes before release. Any discrepancy requires review.

[Public fixed inputs](public.jsonl) are eight ordered cases F-01 through F-08.
The first two are candidate simple controls. The remainder cover quoted
delimiter, escaped quote, leading/trailing empty fields, spaces with CRLF
and multiple records. No answer key is distributed. Independently derive
C0 rows, verify raw observations twice and confirm controls before freezing.
If either control fails or a case is ambiguous, suspend for prospective review.
Use the same frozen raw cohort for all five rounds and both arms. Keep it
separate from live execution on any changed adapter. A single-class cohort
cannot estimate both recall and false positives. Report unsupported rates
as undefined. Public replay can measure familiarity.

## Matched opportunities

Use [arms.json](arms.json) and [packets.py](packets.py). The dated model is
a proposed pin. Confirm availability, effective parameters and context
capacity before approving it. No seed requested. Log actual model, service
fingerprint where available, instructions, input/output, token counts, times,
tool calls and deviations. No fallback model or extra investigator. Fresh
contexts each round with only the arm's own preserved history. Use the
packet prompt as instructions and provide the round number and remaining
allowance. No discretionary hints. A receives ordinary reports and notes,
B receives its own state and accepted rules. Only B has the three guiding
documents. The recorder handles common audit work outside both contexts.

1. Reserve rounds 1–5. Each arm gets up to two model calls per round
   (proposal then adjudication), each at most 128000 input and 16384 output
   tokens. One operator-mediated batch between calls. No network, shell or
   unlisted tools for investigators. Retain all cases. Replay previous layers
   separately as regression checks. Each arm gets at most 20 genuinely new
   cases per round including follow-ups, at most two follow-up rounds per
   question over its lifetime. No carryover. Record unused opportunities.
   Charge attempted new cases even if execution fails. Reject duplicate
   inputs and disguised continuations. No extra call for a bad answer.
   Record a failure and suspend on truncation, unavailable context, exceeded
   budget or incomplete execution. Only identical infrastructure retries
   without new investigator input are permitted. No extra token fuse.
2. Before routing, the operator freezes ordered paired raw case records,
   input bytes, exceptions, expected rows where supplied, case IDs and hashes.
   One opportunity per fixed case and per distinct newly executed natural
   case including agreements. Repeats, controls from separate probes and
   historical replay do not inflate natural counts. No filtering on raw_equal.
   The evaluator independently reconciles submitted, attempted and executed
   inventories. Hold incomplete strata. Fixed and natural IDs are disjoint.
3. Begin with no inherited decisions. Preserve exact equality and independent
   C0 comparisons separately. Only B may apply accepted deterministic rules
   before the second call. Preserve every rule input, version, decision and
   pre/post difference. Send remaining cases for judgment. Count any AI
   judgment, including reconsideration, even if human-final or unresolved.
   Case generation alone does not count. Map proven violations to flag,
   supported compliance to clear and ambiguity to unresolved. Keep original
   divergence/noise/suspension explanations. A raw difference alone cannot
   decide a defect. Freeze both reports independently before any feedback.
4. Only accept a scoped B rule after recurrence on distinct inputs, independent
   C0 review and successful historical and independent control checks.
   Preserve artifact digest, premises and revalidation trigger. Record rejected
   proposals, conflicts, false positives, missed or masked discrepancies and
   corrections. Freeze R3 rules and both outputs before the operator's
   [post-R3 procedure](OPERATOR.md). No new inheritance for that comparison.

## Stops and validity

The recorder maintains separate MS003 snapshots for each arm. A never sees
the state machine. The evaluator compares each node's previous evidence,
current raw observations and conclusion. The final event per active node
and round carries gain, rationale in summary and digest-bound evidence_refs
including review and observation records. Earlier events omit gain.
Material means new independently checkable evidence, elimination of a
material hypothesis or validated reusable capability. Repetition, paraphrase
or unsupported change is zero. Unknown requires suspension and preserves
the prior count. Only material resets it. Idle rounds do not count.

Check every checkpoint with check_run.py against the prior frozen log.
At two consecutive zeros stop that node. Close only supported scoped
conclusions, otherwise suspend with observable trigger. Record repeated
unsupported exploration as exploration_loop. Apply the same decision
boundary at the last permitted opportunity. Preserve assumptions, versions,
evidence and reopening conditions per MS003. Reopen only by a documented
wake_up or invalidate with trigger evidence and remaining budget. No
budget reset. On disputed gain or invalid premises suspend dependent use,
append correction and independently reconstruct affected counts before
resuming. Freeze original records. Where a correction cannot fit remaining
rounds, keep the incident separately and suspend for owner review.

## Analysis and amendments before data

Use the [MS003 formulas and file formats](../ms003/README.md) with the
attention amendment in OPERATOR.md. Report raw counts and denominators by
arm, round, cohort and phase. Unknown or zero-denominator rates stay null.
Report mechanical/AI/human/unresolved, missing records, AI/raw, coverage,
accuracy, misses, clean false positives and distinct defect recall. Also report
novel validated cases and rules, conflicts and invalidations, gain history,
wake-ups meeting recorded triggers over observed wake-ups, human totals
and costs, tokens in/out and total B/A token ratio. No pooling or imputation.

Retain PLAN H1–H4 warning lines. Compare B fixed AI/raw R5 versus R1
with A's trajectory alongside. No drop or frequent conflicts challenges H1.
Define frequent prospectively as independently confirmed incompatible
accepted rule decisions in at least two distinct rounds. Missing paired
coverage precludes improvement claims. Worse accuracy or detection also
precludes them. Exploration beyond two consecutive zeros or forced verdicts
challenge H2. A green frozen suite with under 50% blind detection challenges
H3. Triage exceeding matched direct manual effort challenges H4. Report
each separately. No token-based success test.

Operational additions are the fixed eight-case inventory, conflict definition,
matched call ceilings and routing above to remove discretionary opportunities,
history-derived gain to prevent counter resets, evaluator attention approval
to prevent self-certification and incomplete-attempt handling to avoid false
exits. These refine the draft before execution. Five rounds, C0, structural
limits, comparison arms, warning lines and blind timing remain as registered.
