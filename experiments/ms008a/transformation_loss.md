# Knowledge transformation loss

## Artifact chain and sizes

- C1 is the complete 7,308-byte decoded MS006 C/T1 publication.
- C2 is a 1,928-byte manual summary, a 73.6% byte reduction. It preserves the principal observed T1 mismatch, the warning against library-default assumptions, provenance limits, the separation of compliance from cause, and the Q1–Q4 topics.
- C3 is extractive from C1. It delivered 5,235 bytes on the historical workload and 6,824 bytes on the fresh workload. The fresh selector returned 49 of the 59 decoded publication lines (83%). It is a broad selection, not a minimal context.
- B is the worker's original 386-byte note. A receives no inherited knowledge.

## Losses and distortions

| Dimension | C2 summary | C3 extraction |
|---|---|---|
| Preconditions and scope | Broad scope and “one unreceipted run” limitation retained. Some individual probe conditions are collapsed into general summaries. | Literal source lines retain wording and local context, but omitted adjacent lines can sever dependencies. Per-task line sets vary. |
| Exceptions and examples | Retains the T1-1 exception class and where the lost text began, but drops the full qualified exception and exact message. Most exact probe literals and expected rows are omitted. | Retains exact text for selected lines. The fresh selector includes empty-field discussion for N4 because `""` occurs inside a doubled-quote input, even though N4 contains no empty field. |
| Evidence and provenance | T1 labels and “unreceipted” status remain, while precise source paths/line numbers and much of the supporting evidence detail are lost. | Exact source wording is retained for selected lines. Excluded lines and their links are invisible to the worker. |
| Uncertainty | Q1–Q4 and reopening conditions remain, but condensed phrasing can make caution sound broader than its individual trigger. | Q4 and other broad cautions can be selected for cases that only match a substring feature. The retrieval trace is deterministic but the feature mapping is semantically imperfect. |
| Generalization risk | Summarized historical findings can lose the contrast that bounded a claim. | Feature matching can overselect on syntax such as doubled quotes and can deliver a broad set of future probes unrelated to the immediate decision. |

## Observed outcomes, without causal attribution

Historical T2 prediction UNKNOWN counts were C1 5/8, C2 8/8 and C3 8/8. Their prompts differed in content and representation, and the operator had prior exposure to the design. C2 explicitly justified UNKNOWN by the absence of exact-shape execution and missing adapter configuration. This is a plausible explanation for conservative decisions, not proof the compression caused them. The six C2 unknowns on historically compliant cells are potentially avoidable in hindsight, but the predictions preceded the Java observations and should not be scored as wrong.

On the repeated fresh workload, C1 and C3 each predicted 10/16 judgments correctly with 6 UNKNOWN and had identical case-level verdicts. C2 predicted 6/16 correctly with 10 UNKNOWN. Nine of C2's ten unknown cells were compliant in the subsequent execution and one was the OpenCSV N1 violation. This does not make those nine pre-execution abstentions automatically unjustified. C2's fresh response explicitly called out the limited scope of prior evidence. It may, however, have left useful analogies from the historical evidence unused.

MS007C input-token totals were C1 9,158, C2 5,654, and C3 9,551 across prediction and review. C3's extracted payload was smaller than C1 by bytes, yet its input-token use was higher on this prompt. C2 used more total estimated cost than C1 for the two calls ($0.180231 vs. $0.169145) because output and reasoning consumption offset its smaller input. These are single-run observations, not stable cost ratios.

## Classification

- **Observed:** C2 contains no literal catalog of most C1 probe strings; C3's selector includes lines triggered by doubled quotes; C2 and C3 produce different T2 decisions; C1 and C3 match exactly on the MS007C fresh case-level judgments.
- **Inferred:** Loss of line-level evidence makes it harder to map a summary claim to a particular probe. The empty-field selector is a likely retrieval mismatch for N4.
- **Hypothesized:** C2's broad “only exact shapes” stance and C3's semantically loose selection may have affected uncertainty. A randomized, frozen C1/C2/C3 comparison is required to test this.
- **Untested:** Whether a more compact C4 can preserve conditional scope while reducing avoidable UNKNOWNs without increasing false passes.
