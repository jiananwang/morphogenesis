# MS008C metric definitions

Let each eligible opportunity be case × adapter × phase × trial. Prediction and review use separate denominators. `P` means PASS, `F` means FAIL, `U` means UNKNOWN. Truth is evaluated independently under C0 and exact Java output.

For pre-execution prediction, truth is the eventual adapter compliance label for that case. Let `V` be violating opportunities, `C` compliant opportunities, `TP` predicted FAIL on violation, `FN` predicted PASS on violation, `FP` predicted FAIL on a compliant outcome, and `TN` predicted PASS on a compliant outcome. UNKNOWN is neither correct nor incorrect and remains in the opportunity denominator.

- False pass rate = `FN / |V|`. Also report false-pass count and `|V|`. UNKNOWN on a violation is reported separately and included in the denominator.
- False fail rate = `FP / |C|`.
- Correct autonomous decision rate = `(TP + TN) / all eligible opportunities`.
- Decision coverage = `(TP + TN + FP + FN) / all eligible opportunities`.
- Selective accuracy = `(TP + TN) / decided opportunities`; undefined if no decisions.
- UNKNOWN rate = `UNKNOWN / all eligible opportunities`.
- Justified UNKNOWN rate = independently adjudicated justified UNKNOWN / all UNKNOWN; denominator zero means UNKNOWN.
- Potentially avoidable UNKNOWN rate = independently adjudicated avoidable UNKNOWN / all UNKNOWN; not mechanically inferred from a later correct answer.
- Post-execution review accuracy = correct compliance verdicts / all review opportunities, with UNKNOWN separately counted. Cause attribution accuracy is a separate labeled measure and never changes compliance accuracy.
- Historical regression rate = prior verified PASS cells changed to FAIL or UNKNOWN / all preserved historical control cells. Report FAIL and UNKNOWN regressions separately.
- Knowledge input tokens = input tokens attributable to inherited knowledge, measured by exact prompt component where tokenizer supports it; otherwise UNKNOWN. Total inference tokens = provider-reported input + visible output + reasoning tokens, per API accounting. Do not add overlapping provider totals twice.
- Estimated cost = published per-model token rates × metered token categories, per call, plus separately reported preparation cost. Actual invoice remains separate.
- Cost per correct autonomous decision = total paid API cost / number of correct non-UNKNOWN decisions. Undefined when denominator is zero. Report both API-only and preparation-amortized figures when preparation cost is known.

Report every metric by arm, phase, trial, adapter and case class. Provide counts and denominators and paired uncertainty intervals. Averages do not replace case-level matrices. No weighted composite score.

UNKNOWN is not rewarded as correct and is not automatically penalized. Its justification label must be assigned by the independent evaluator under a frozen evidence-adequacy rubric, without seeing arm identity where feasible. If justified-UNKNOWN adjudication cannot be blinded, disclose it as operator judgment and leave causal claims open.
