# MS007B | Frozen consumption pilot, pending spend approval

Resume from this directory at the manifest commit. No Gemini requests,
Java evaluation, results or failures yet. All trial measures are NOT_RUN.
The public design is for the operator. No agents or evolution calls.
Do not resume MS006. Apply the [audit](../ms007a/README.md) distinction
between prediction, observation and attribution.

## Source and isolation

[knowledge.py](knowledge.py) reads only MS006 T1. A receives null. B
receives the B worker's exact NOTES string. C1 receives the decoded full
C publication. C2 receives [C2.md](C2.md), a manual Codex summary of
that publication retaining observed exceptions, IDs, scope, limits and
reopening conditions. It omits most literal proposed probes, message detail
and narrative. Summarizing may alter emphasis and exact reproducibility
of suggested tests. The ambiguous unreceipted description is retained.
C3 receives verbatim lines from C1 in original order, with the union of
literal input feature matches and shared operating guidance. No ranking,
generation, observed results or expected rows. Nearby evidence and
dependencies can be dropped. Doubled quotes can spuriously trigger the
empty-field selector. All probes mentioned in inherited text are historical
suggestions. Treat them as unverified.

The operator knew historical T2 and had seen the earlier task schedule
in this conversation. Preparation was not blind. No T3–T5 packets or
task file were used for transformation. Commit 637b3cb4 froze both
transformations before creating [fresh.json](fresh.json). Keep that
limitation when interpreting transfer. The diagnostic reuses only T2's
four fixed inputs from the original A packet with new instructions. It
is a diagnostic replication with different prompts. Never pool with the
eight fresh cases. Fresh N1–4 vary field position, terminators and doubled
quotes. N5–8 check preservation of digits, backslashes, Unicode and
punctuation including low-relevance controls. No MS004 overlap or hidden
materials. Use only the current workload in each packet.

## Exact execution

Run python3 -B packets.py to reproduce [staging](staging.jsonl), except
timing. [packets.py](packets.py) is the exact prompt and request builder.
Keep task keys and insertion order. Each workload gets five stateless
predictions followed by five stateless reviews, in config order for the
diagnostic and reverse for fresh. No provider session, cache reference,
workspace, tools, future inputs, grading data or cross-arm text. Send
render's body only to Gemini v1beta generateContent. No temperature or seed
override. Archive the trace separately. Require exact request hashes on
prediction. For review pass the arm's own unedited prediction and the same
decoded Java rows in order. Recompute the same reference. Never pass the
audit or this document. Preserve text, result IDs, returned alias, tier,
finish reason, usage, timings and errors without credentials.

Before review run CsvParity twice on the workload as ordered JSONL with
case_id and input only. Follow MS006 run.py batch command with pinned jar
hash checks, exit 0, byte match, IDs and input equality. Retain both outputs
and command logs. Confirm that the review prompt's provenance statement
holds before dispatch. Keep scoring outside the model path. Write into a
new run directory, one exclusive directory per call, checkpoint after
prediction, review and scoring. No automatic retry. Stop and preserve
partial evidence on truncation, unavailable usage, budget, model or tier
change, isolation failure, invalid runner evidence or missing response.
A missing individual verdict stays unknown. No post-result tuning.

## Evaluation after both strata freeze

For each case and adapter compare returned rows exactly with C0 derivation
by operator and strict Python csv.reader with newline preservation, using
the stored inputs only after model calls. Exceptions on valid input fail.
Disputed expectations stay unknown. Record raw equality separately.
Transcribe prediction and observed verdict independently with evidence
quotes. Contradictory or absent labels are unknown, retain conflicting prose
as a separate field. Report correct/all eligible, false fail/compliant,
false pass/violating, unknown/all, missed including unknown/violating.
Each arm has 8 historical and 16 fresh fixed opportunities. Report each
stratum separately. For failed outcomes count explicit open attribution
with a concrete discriminating check over failures. Record unsupported
causal claims and no attribution separately. Passing outcomes are N/A.
Compare preserved control judgments N5–8 against verified behavior on
corresponding MS005/R0 features as descriptive regressions only. No
within-worker longitudinal regression estimate. Zero denominators UNKNOWN.

For each reference unit use decoded C1 line numbers, the corresponding C2
sentence or B note clause. Before opening results mark relevant if the
unit addresses an input feature, contract decision or required uncertainty.
Use task-level union and report irrelevant context separately. Count
delivered, relevant delivered, relevant omitted by transformation, explicit
citation, supported use, contradicted use and unsupported restrictions
with quotations. Compare omissions to C1 for C2/C3 only. No mention means
use UNKNOWN. Never equate delivery with reading. Compare C1 vs A, C2 and
C3 vs C1, and B vs C variants on both capability and cost. Look for
abstention on valid controls linked to scope restrictions, explicit
failure with open cause, and loss of previously supported distinctions.
No separate governance-only arm, so suppression mechanisms remain
hypotheses. Require replicated savings with maintained accuracy and
coverage before recommending separate internal and working editions.
Report reversals, uncertainty and single-sample limits.

## Costs and options

[Config](config.json) fixes Gemini Helium HIGH standard. Per arm reserve
13,000 output including thinking per generation, four generations and
40,000 cumulative input. Before each call count tokens and reserve 1,024
extra input for overhead, checking cumulative limits and elapsed time.
Allow one count per generation. Count calls assumed unbilled. Require
matching rates before dispatch. Never shorten a single arm to make it fit.
Log actual input, visible, thinking, counts, elapsed seconds, local lookup
time and dollar estimates by stage. Record human intervals by task and role,
interventions and missing coverage. Missing times and actual invoices UNKNOWN.

At MS006 standard USD 1.50/M input and 7.50/M output, historical working
cost USD 0.670167 / 12 calls extrapolates to USD 1.117 or JPY 223 at the
planning conversion of 200 JPY/USD. This rough projection ignores workload
and prompt changes. Worst case per arm USD 0.45, total USD 2.25 or JPY 450
with a requested JPY 500 ceiling. A 13k cap exceeds each MS006 working
output but truncation remains possible. Alternative JPY 1,000 approval
would permit two complete independent repetitions at the same caps
(projected JPY 447, conservative JPY 900). Freeze that choice before calls.
No borrowing or continuation from earlier experiments.

No paid preparation calls. Codex and human preparation costs UNKNOWN.
Staging records single local reference lookups excluding import and I/O.
Reference bytes A/B/C1/C2/C3 were 0/386/7308/1928/5235 for historical,
0/386/7308/1928/6824 for fresh. Reference-only tokens UNKNOWN. Report
actual packet deltas against A. For N = 1, 10, 100 reuses project average
cost as measured recurring cost plus preparation cost P, P/10, P/100
respectively. Report P as unknown where unmetered. Do not charge a new
evolution cycle or imply free preparation.
