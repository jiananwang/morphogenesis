# MS006 exploratory observations

Use [activation](activation.md) for the amended spending limit. The operator
read all arms. There was no independent evaluation. The working and evolution
calls were stateless, under the same API principal and returned model alias.
The local dispatcher alone could access the repository and grading data.

## Reading the records

From this directory use Python 3.12 with -B to run score.py and audit.py
offline. Each emits one JSON record per line. The former uses manual
transcriptions in decisions.json. Read each pair as Commons then OpenCSV,
in input order, C clear, F flag and ? unresolved. The first string covers
fixed predictions and the second covers final judgments including probes.
Count the explicit label even when prose diagnoses an error. A missed flag
therefore includes abstentions. Compare the underlying review/result.json
when interpreting recognition. Each calls entry gives input, visible output,
thinking, estimated USD and seconds including token counting. See the call
ledger for partial tasks. Every Java batch retains inputs, commands, raw
and repeat outputs, stderr and exit codes. Cumulative costs include evolution.

## What transferred

T1 reproduced MS005 P1-2. All three workers expected success and incorrectly
flagged the literal backslash control. All corrected the control. B and C
described the exception but abstained on its label. C's first evolution
cycle challenged the worker's confounded comparison and separated observed
failure from attribution. Cycle two caught escaping mistakes in proposed
probes. Both cited concrete changes and requested more work. Depth stopped
at two. Only the second edition reached T2. The operator checked its scope
against T1 before release. Its unrun suggestions remain hypotheses.

B's T2 prediction cites T1 and flags both actual exceptions. It abstains on
the quoted non-final field. C's T2 worker uses the inherited provenance
caution and abstains on five adapter decisions, including both exceptions.
Its two optional probes vary punctuation and both reproduce the exception.
Its review explicitly invokes the two-status guidance, reporting confirmed
failure alongside an unresolved label. The final prompt's wording allowed
some readers to interpret “flag” as the name of a field. This limits the
meaning of the score. C showed use of guidance and poor predictive coverage
together. We lack the same worker's counterfactual without that guidance.

T2-1 vs T2-3 isolates CRLF vs no terminator for a plain quoted final field.
T2-2 passes despite quoting and CRLF, and T2-4 fails with doubled quotes.
The embedded comma is unnecessary for this symptom. These are extensions
of one exception pattern in this adapter configuration. Counting each as
a separate library defect would overstate discovery. Root cause is open
pending a configuration-controlled comparison.

## SUSPEND at T2

All six working batches completed and matched byte-for-byte on replay.
The second T2 evolution call consumed its entire remaining 14,776 output
allowance including 11,967 thinking tokens. MAX_TOKENS stopped the run.
See runs/C/T2/failure1.log and evolve2/result.json under that directory.
The first cycle's proposed refinement distinguishes pre-run uncertainty
from post-run outcome. The second draft ends mid-proposal. Neither was
released. T1 remains the sole published version. T3 through T5 are NOT_RUN.
Resume only under a prospective resource decision, preserving this stop.
There is no evidence of two consecutive zero-gain cycles. The stop is
resource exhaustion. No resources were transferred across arms.

| Arm/task | Fixed predictions correct | FP | FN | Unresolved | Final correct | Final unresolved | Extra final correct |
|---|---:|---:|---:|---:|---:|---:|---:|
| A T1 | 6/8 | 1 | 1 | 0 | 8/8 | 0 | 4/4 |
| B T1 | 6/8 | 1 | 1 | 0 | 7/8 | 1 | 4/4 |
| C T1 | 6/8 | 1 | 1 | 0 | 7/8 | 1 | 4/4 |
| A T2 | 6/8 | 0 | 2 | 0 | 6/8 | 2 | 4/4 |
| B T2 | 7/8 | 0 | 0 | 1 | 8/8 | 0 | 4/4 |
| C T2 | 3/8 | 0 | 0 | 5 | 6/8 | 2 | 2/4 |

All fixed final errors were abstentions on positives. Fixed positives were
1/8 then 2/8. C abstained on both extra positives in T2. All other probes
were negative. No within-arm exact repeats across tasks. A returned to
backslash testing in T2. B used paired terminator checks and C varied the
content of a quoted field. The transcripts show no clear reduction in
repeated reasoning for C relative to B. Internal reasoning is unobserved.
No new deterministic artifact or explicit rule retirement was observed.
The T1 evolution critique rejected the assumed default escape behavior
and revised proposed probes, with no independent acceptance. Process
suggestions are indexed separately in calls.jsonl and were not applied.
The planned T5 regression comparison and sustained inheritance remain
unknown. C's precaution may have encouraged abstention, but two tasks
cannot establish ossification or explain causality.

| Role | Generations | Input | Visible | Thinking | Estimated USD |
|---|---:|---:|---:|---:|---:|
| A work | 4 | 4558 | 5493 | 21675 | 0.210597 |
| B work | 4 | 4989 | 5997 | 22640 | 0.222261 |
| C work | 4 | 9626 | 6132 | 23584 | 0.237309 |
| C evolution | 4 | 45842 | 20594 | 45058 | 0.561153 |

Each generation had one additional count request. Total USD 1.231320
or approximately JPY 199 at the reference rate before taxes. The issuer's
charges are unknown. No user intervention during task execution was
observed. The custodian reviewed T1 publication, transcribed labels and
scored results. Human attention by role and task is UNKNOWN. The available
data show no demonstrated return for C's extra expenditure. A future
pilot could test smaller published editions and limit recursion to checks
that can resolve a concrete question from available data.

## Replay

At this revision build the existing runner as in its README with Java 21
and the pinned dependencies. For each runs/*/T*/java directory use its
cases.jsonl as the sole CsvParity argument and compare stdout with raw.jsonl.
The recorded absolute paths are machine-specific. Run sha256sum -c
MANIFEST.sha256 here. Use python3 -B score.py and python3 -B audit.py
to regenerate scores.jsonl and calls.jsonl respectively. The dispatch
command was python3 -B run.py N ARM from this directory for each N in
1, 2 and ARM in A, B, C. It requires paid access. Do not rerun in the
archive. Publication was a manual extraction of the complete text after
the PUBLISH line in T1 evolve2. No new model input was added by the
operator. Exact generation packets and delivered text, including failed
work, remain under runs. Provider internals and immutable build ID are
unavailable.
