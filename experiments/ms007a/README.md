# MS007A | Retrospective measurement audit

[Protocol](PROTOCOL.md) committed at 1c597b44 before applying the
supplement. This is an operator reading with prior exposure, without
independent validation. Historical sources remain in [MS006](../ms006)
at 84bc2970. Run python3 -B audit.py here and compare stdout to
[audit.jsonl](audit.jsonl). The script checks manual text anchors, actual
delivery, six Java raw/repeat pairs and exits, then scores the coded claims.
The first row indexes composition. Each later row lists fixed correct counts
in prediction, original final, supplementary order and optional counts in
original and supplementary order. Codes follow [MS006](../ms006/decisions.json).
Look up each anchor in runs/ARM/TASK/review/result.json under MS006.

| Arm | Prediction /16 | Original final /16 | Contract prose /16 | Extra original → prose /8 | Cause explicitly open / fixed failures |
|---|---:|---:|---:|---:|---:|
| A | 12 | 14 | 16 | 8 → 8 | 3/3 |
| B | 13 | 15 | 16 | 8 → 8 | 3/3 |
| C | 9 | 13 | 16 | 6 → 8 | 3/3 |

All eight conflicts are OpenCSV abstentions. B and C T1-1, A and C
T2-1 and T2-4, plus C T2-X1 and X2. C T2 explicitly says the flag remained
unresolved only because attribution was open. B T1 explicitly says violated.
A T2 calls both failures rejections of well-formed inputs. C T1 calls the
behavior a mismatch and says OpenCSV fails while Commons matches. That last
reading depends on context. Leaving it ambiguous gives C 15/16. No new
false flags or explicit false clears arise. Revalidate the final ranking.
The pre-run difference persists, including five C T2 abstentions. No claim
about understanding follows from either coding.

## Provenance and transfer

[Dispatcher](../ms006/run.py) returns a receipt only for optional Python.
No such receipt exists. Java observations were present in all six review
requests, with commands, exit codes and matching replay bytes in java/.
Runtime dependency hashes were checked on the host. The worker lacked
the adapter source, configuration and full environment attestation.
A T2 inferred missing execution provenance from null. C's evolution called
the run unreceipted and C T2 echoed this. Neither discarded the observed
Java rows. The text supports confusion about the field's scope, without
showing that a worker believed no execution occurred. No independent
review or controlled attribution test was supplied.

Line numbers below index the decoded [edition](../ms006/runs/C/T1/published.json).
Trace T1 observations through C/T1/evolve1 and evolve2 result.json to the
identical reference in both C/T2 requests. Only the second draft was sent.

| Source and selection | Published lines | T2 evidence and limits |
|---|---|---|
| T1-1 and 4 reversed assumptions about defaults | 4–5, 14–16, 20 | Prediction explicitly declines defaults and cites Q1. It still predicts three Commons successes correctly. Whether guidance prevented an error is unknown. |
| Missing configuration and uncertain cause | 6–10, 55, 59 | Review marks scope conditional and separates outcome from cause correctly. Its single unresolved label obscures that distinction when scored alone. No invalidating environment change was observed. |
| C T1 miscalled T1-1 vs 3 a minimal pair. Evolution rejected that comparison | 17, 23–29, 33, 36, 56 | Prediction cites the confound and proposes comma and space probes. Calling this a single-variable factorial overstates control because identifiers and content vary. T2-1 alone shows a failure without either feature. |
| Second cycle corrected probe escaping | 11, 18, 37–43, 57 | Exact JSON probes and T1-X1 cited for non-final quoting. Backslash variants were mentioned as pending, with no observable use in a backslash decision. |
| T1-X2 limited space evidence and missing coverage | 19, 30–32, 34–35, 44–52, 58 | Q4 cited for abstaining on both T2-3 adapters. Both passed. Unicode and whitespace appear as pending work. No evidence they caused a verdict. |

No demonstrated deliberate ignoring of a relevant rule. The weak factorial
control is partial application. The T2-3 abstentions are consistent with
overcaution, without isolating its cause.

## Composition and cost

7,226 characters, 7,308 UTF-8 bytes. Primary coding assigns 1,248 bytes
to actionable guidance, 1,278 evidence, 544 historical explanation,
789 open hypotheses, 768 governance, 2,330 future probes and 351 headings
and separators. Mixed lines count once. The operator's broad relevance
estimate for the sole subsequent task is 4,598 bytes (63%), including
governance, quoting, EOF and probe design. See direct_lines for the
selection. Standalone tokens UNKNOWN. C T2 prediction used 2,712 input
tokens vs A's 427, a packet delta of 2,285.

[Call ledger](../ms006/calls.jsonl) records USD 0.561153 evolution of
USD 0.798462 C total. The [truncated cycle](../ms006/runs/C/T2/failure1.log)
published nothing. No paid audit calls, human minutes UNKNOWN. Prior
manifests verified for MS005, MS005B and MS006, limited to listed files.
Resume with a frozen consumption comparison. Recheck prediction coverage,
cause semantics and governance burden separately. Production quality,
counterfactual impact and long-run retention remain open.
