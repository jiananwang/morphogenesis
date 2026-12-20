# MS006 | Independent rule evolution pilot

Design checkpoint on 301a57214ea8b3153d50eb0f3fa9585a92467767 plus
the separate [schema fix](schema/README.md). **SUSPEND at T2.** See [findings](findings.md) and the
[approved spending limit](activation.md). No formal cohort, mutation, hidden assessment or causal claim.
MS005 and MS005B are historical context for the operator only. Their shared
starter discrepancy motivates the first task. Different caps and retries
preclude pooling those pilots.

## Frozen design

[tasks.json](tasks.json) fixes five tasks in array order and four inputs each.
Use T1 through T5 and case IDs T1-1 through T5-4 by position. Repeat two
T1 anchors in T5. Keep the original Unicode baseline pair as a control.
Use complete Git history for auditing only. Send only [prompts.py](prompts.py)
return values. Task is the title and current ID-to-input map. No future
schedule, answer key, scoring or arm label. The only shared starting
knowledge is C0 and adapter identity. Model pretraining is uncontrolled.

Each task runs A, B and C with fresh stateless working calls for prediction
and then review. Give review its own proposal, raw Java JSONL decoded as
objects without expected rows and any offline receipt. No shared sessions,
memory, retrieval services, model tools or access to disk. Check serialized
requests against the allowed sources before dispatch. Store per-arm histories
outside model access. Reject any formal cohort overlap before execution.

- A receives null reference every time.
- B receives a list of its own prior NOTES verbatim in task order. Carry any
  accompanying artifact source with its note. No external curation.
- C receives only its last published edition, initially null. After each
  review a separate fresh evolution request sees C's accumulated completed
  packets, observations, feedback, receipts and previous edition. Preserve
  every decision and process suggestion. Only PUBLISH can replace the edition.
  KEEP retains it. Archive each version and digest even on no change.
  Require cited available evidence for changes. Suspend unsupported publication
  with reasons until counterevidence or clarification resolves it. Publication
  is provisional and confined to C. No independently accepted rules inferred.

Allow one further evolution call per boundary if requested and justified,
with the prior decision and verification receipt. Maximum depth two including
the first call. Reflect within every cycle. Track gain by question across
boundaries. New checkable evidence, a material exclusion or a demonstrated
capability qualifies. Duplication and unsupported proposals score zero.
Stop repeated exploration immediately and stop a question after two consecutive
zeros or two follow-ups. Fixed assessment replays do not reopen an investigation.
Require observable new evidence for reopening. Suspend ambiguity, unknown gain
or unresolved work at bounds with an explicit wake-up condition. Halt on
isolation, meter, identity or budget failure, truncation or incomplete execution.
Preserve partial attempts. No silent retries or changes to the design.

## Resources per arm, including C evolution

Gemini Developer API gemini-helium, HIGH, standard, default sampling.
20 generations, 20 countTokens checks, 300,000 cumulative input and
180,000 cumulative output including reasoning, 55,000 maximum output per
call, 180 seconds per request and 3,600 elapsed active seconds per arm.
One Java batch per task plus one byte replay, 30 seconds each. At most two
additional probes per task, 150 characters each. Allow one optional offline
Python execution per generation after inspection, isolated read-only packet,
no credentials, host files or network, disposable scratch, 5 seconds,
256 MiB and 16 KiB output. Retain blocked proposals. Never run generated
code outside isolation. A/B can leave capacity unused. Record this structural
difference and evolution overhead separately.

At the prior [standard text rates](https://ai.google.dev/gemini-api/docs/pricing)
of USD 1.50/M input and 7.50/M output, each maximum costs
0.45 + 1.35 = USD 1.80. Three arms cost at most USD 5.40 at these rates.
Request USD 6 total with a strict USD 2 cap per arm. Recheck rates before
dispatch. Count text before each generation and reserve 1,024 extra input
tokens (MS005 saw +67), plus the full allowed output within remaining limits.
Reduce the call cap to the remaining allowance. Reconcile returned usage
before proceeding. No borrowing or paid retries. Preserve uncertain charges
at full reservation and suspend. Estimates exclude human and hosting costs.

## Operator scoring after freeze

Before dispatch commit this design. Checkpoint immutable attempts and states
after each task. Use the unchanged Java runner and pinned dependency hashes.
Derive expected rows offline under C0 using strict Python csv.reader with
newline preservation and manual contract review. Resolve conflicts as unknown.
Never send these rows or labels to either role. Compare each adapter separately.
Exception or exact row mismatch on valid input is positive. Keep raw equality
separate. Score predictions and final judgments independently on 8 fixed
opportunities per task per arm, including exceptions and agreements. Count
correct over all eligible, false flags over compliant, explicit clears over
violations, unresolved separately and missed positives including abstentions.
Missing answers remain unresolved. Separate exploratory probes and retries.
Undefined denominators and unobserved measures remain UNKNOWN.

Record first replay-confirmed new failure signatures (adapter, symptom,
distinct demonstrated condition) separately from known P1-2 and duplicate
probes. Count repeated execution by exact input within arm, excluding mandatory
replays. Review repeated reasoning by cited hypotheses. Compare T1 to T5 on
identical inputs for correct-to-incorrect or unresolved transitions. Track
each knowledge item from source through proposal, checks, disposition,
publication and later challenge, revision or retirement. Distinguish delivery
from cited retrieval, concrete application, stated decision change and
observable outcome change. Require execution receipts for verified artifact
use. Record conflicts and damage even when aggregate scores improve.

Report calls, latency, input, visible and reasoning tokens, dollar estimates
and interventions by arm, task and role. Log human setup and recurring time
by role with UTC intervals when observed. Missing coverage makes totals
unknown. Compare transfer, repeated reasoning, verification, reflection
changes, confidence errors and regressions alongside incremental costs.
Do not infer causality, hidden reasoning, savings or improvement from rule
counts, note delivery or self-reports alone.
