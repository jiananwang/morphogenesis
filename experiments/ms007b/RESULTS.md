# MS007B | SUSPEND during fresh prediction

Authorization and execution are recorded in [ACTIVATION.md](ACTIVATION.md).
The frozen README and config remain the pre-approval record. Historical
prediction and review completed in five separate arms. The reverse-order
fresh stage stopped after C3 and a truncated C2. No continuation, retry,
evolution, agent or formal experiment. Last successful generation was fresh
C3 prediction. [C2](pilot/fresh/C2/predict/result.json) hit 13,000 output
tokens (1,797 visible and 11,203 thinking). The [failure](pilot/failure.log)
and [dispatch](dispatch/0001) retain the failed assertion and exit 1.
No provider balance error was observed.

## Historical diagnostic only

Four fixed inputs × two adapters. Java replay was byte-identical. The
[observations](pilot/historical/java/raw.jsonl) show two OpenCSV exceptions
(T2-1 and T2-4) on valid inputs. The six other outcomes matched contract
rows. Each arm had zero false positives out of six compliant outcomes.

| Arm | Prediction correct /8 | False passes /2 | Abstain /8 | Review correct /8 | Input | Visible | Thinking | USD | Seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 6 | 2 | 0 | 8 | 2248 | 3363 | 8284 | 0.090725 | 44.85 |
| B | 7 | 0 | 1 | 8 | 2851 | 3419 | 11133 | 0.113417 | 56.66 |
| C1 | 3 | 0 | 5 | 8 | 8180 | 4723 | 13042 | 0.145508 | 65.40 |
| C2 | 0 | 0 | 8 | 8 | 4235 | 4775 | 8412 | 0.105255 | 48.99 |
| C3 | 0 | 0 | 8 | 8 | 6949 | 5396 | 13377 | 0.151221 | 69.21 |

C1, C2 and C3 abstained on both positives. Each review had 0/6 false
positives, 0/2 false negatives and 0/8 abstentions. All five kept cause
open for 2/2 and requested adapter source/configuration to distinguish
wiring from library behavior. A and B explicitly propose isolated library
comparisons. A correctly changed two predictions. No cause was established.

## Evidence of use

Paths below are relative to pilot/historical/ARM. Inspect predict/result.json
and review/result.json for full text. See [coding](coding.json) for manual
transcription, P pass, F fail, ? unknown, in input order with Commons first.
Matched relevance units per injection follow [relevance.md](relevance.md).
These are operator estimates. The following citations demonstrate at least
one use per knowledge-bearing arm. Exhaustive utilization counts are unknown.

- A received no history. Its prediction invokes “standard behavior” and
  predicts PASS even for both exceptions. Review explicitly revises that.
- B received 386 bytes (2/3 units relevant). “This directly matches the
  reference's reported” exception on T2-1 connects a similar feature to
  a correct forecast. Its T2-2 abstention distinguishes mixed features.
- C1 received 7,308 bytes (26/49). “one **unreceipted** run” limits its
  extrapolation. It correctly reports the prior six Commons matches.
  Review correctly calls T2-1 vs T2-3 a true minimal pair.
- C2 received 1,928 bytes (22/24). “All eight predictions are `UNKNOWN`
  because none of these four shapes were run” turns evidence scope into
  a restriction on forecasting. The guidance did not mandate abstention.
  It preserved Q1 uncertainty and also discussed irrelevant Q3 backslashes.
  Compression omitted literal probe examples and message details.
- C3 received 5,235 bytes (25/35). Its “passing those 6 cases does not
  establish” reasoning cites the scope warning. Retrieval omitted relevant
  line 18, which also covers doubled quotes. All eight abstentions leave
  whether this mattered unknown. Review separates cause and symptom but
  describes an optional Python check as independent verification. That
  check alone would not establish evaluator independence.

The scope warnings were applicable. Treating unseen shapes as unforecastable
is a possible overextension. No evidence isolates governance as the cause
or establishes that omitted content would change a decision. Explicitly
separated prompts coincided with correct outcomes despite unresolved cause.
The original MS006 prompt, probes and contexts differed.

## Fresh partial evidence and costs

C3 delivered 6,824 bytes (30/48 relevant) and referenced T1-4 when
extrapolating to N8. It predicted seven passes and nine unknowns. C2
delivered 1,928 bytes (23/24 relevant). Its partial table is preserved
without treating it as a completed response. Neither saw fresh observations.
A, B and C1 fresh predictions, fresh Java execution and all fresh reviews
are NOT_RUN. Fresh accuracy, cause, control regression and generalization
are UNKNOWN. No missing calls count as zero performance.

[Ledger](calls.jsonl) includes twelve generations and twelve token counts.
Each historical arm used two of each. C3 and C2 each added one of each.
Fresh C3 used 2,552 input, 3,237 visible and 8,841 thinking tokens
(USD 0.094413). Fresh C2 used 896, 1,797 and 11,203 (USD 0.098844).
The historical subtotal was USD 0.6061245. Including truncation USD
0.7993815 projects to JPY 129.10 at 161.5 or JPY 159.88 at 200.
Actual invoice UNKNOWN. Wall time first dispatch to last response 377.61s.
C3 local selection samples ranged 0.326–0.586 ms, excluding import.
No paid transformation calls. Human minutes and preparation cost P unknown.
Owner approval preceded dispatch. No observed mid-run human intervention.
Custodian coded and scored after stopping.

For historical-sized reuse only, projected recurring cost per use is the
table's USD column. Add arm-specific P, P/10 or P/100 for 1, 10 or 100
uses. C2 saved USD 0.0402525 per historical batch vs C1 and 4,630
thinking tokens, with three fewer correct forecasts. C3 used more thinking
and money than C1 despite smaller input. No demonstrated net capability
advantage for full, compressed or selected guidance over raw experience.
Abstention can be costly when a forecast is needed. Test replicated,
matched coverage and accuracy on unseen cases before separating working
and internal editions. No causal inference from one historical sample.

## Verification and resumption

From this directory run python3 -B ledger.py and python3 -B evaluate.py
and compare stdout with calls.jsonl and scores.jsonl. Run sha256sum -c
RESULTS.sha256. Reproduce Java from the recorded command with the local
absolute path to cases.jsonl and the original pinned runner. Delivered text
and usage are archived, provider-internal reasoning and exact build unknown.

Reopen only with a prospectively authorized new matched run addressing the
per-generation cap. Freeze the new limit for all arms, keep the interrupted
batch separate and use new inputs for an unseen replication. Revalidate
the historical forecast ranking and apparent abstention penalty first.
