# MS007C — Gemini continuation results

This is a repeated exploratory diagnostic on the previously frozen MS007B fresh workload. C2 and C3 had already seen these case inputs in earlier stateless calls. This is not a new blinded sample, causal comparison, or formal experiment. MS007B evidence remains unchanged.

## Execution

- Gemini Helium, HIGH reasoning. Five stateless arms received prediction and post-execution review calls. All 10 generations finished with `STOP`.
- The Java runner executed twice on all 8 cases. Raw outputs were byte-identical. Seven cases had raw parser equality, and N1 differed. Commons CSV met the contract on 8/8. OpenCSV met it on 7/8 and threw `CsvMalformedLineException` on N1.
- The failed first dispatcher attempt did receive one valid A prediction. A bookkeeping collision happened after the raw API response was saved. Its result and cost were recovered from that raw response without resending it. Dispatcher attempt 0001 exited 1; attempt 0002 completed.

## Scored judgments

| Arm | Prediction correct | Unknown | False pass | False fail | Review correct |
|---|---:|---:|---:|---:|---:|
| A | 14/16 | 0/16 | 1 | 1 | 16/16 |
| B | 7/16 | 8/16 | 0 | 1 | 16/16 |
| C1 | 10/16 | 6/16 | 0 | 0 | 16/16 |
| C2 | 6/16 | 10/16 | 0 | 0 | 16/16 |
| C3 | 10/16 | 6/16 | 0 | 0 | 16/16 |

Each arm correctly preserved the OpenCSV N1 root cause as open. Prediction cells were coded against Java observations and the C0 contract. UNKNOWN cells remain unknown. See `scores.json` for coding definitions and denominators. These are operator-scored observations, not independent evaluation.

## Resource use

| Arm | Input tokens | Visible output | Reasoning output | Estimated USD |
|---|---:|---:|---:|---:|
| A | 3336 | 4079 | 13025 | 0.133284 |
| B | 3793 | 4322 | 12581 | 0.132462 |
| C1 | 9158 | 6082 | 14639 | 0.169145 |
| C2 | 5654 | 6723 | 16177 | 0.180231 |
| C3 | 9551 | 6705 | 10615 | 0.144227 |

Combined frozen MS007B and this continuation estimated spend was USD 1.558730, or JPY 311.75 at the approved conservative exchange rate. Remaining estimated allowance under the 500 JPY cap was JPY 188.25. Actual invoice and human attention are UNKNOWN. Cost uses the archived rate assumptions and counts thinking tokens as output.

## Findings and limits

On this one repeated workload, Arm A forecast N1 incorrectly in both directions across adapters, while B, C1, C2 and C3 mostly abstained on uncertain cases. Every arm classified post-execution compliance correctly on all 16 adapter-case judgments. This does not show that inherited knowledge improves capability. The workload is small, repeated, previously exposed to C2/C3, and scoring was performed by the custodian. Root cause for the OpenCSV N1 failure remains open.

## Evidence

- Exact prompts and responses: `runs/0001/predict/` and `runs/0001/review/`.
- Dynamic budget reservations and call costs: each call directory and `runs/0001/budget-ledger.json`.
- Java commands, stdout, stderr, exit codes and raw outputs: `runs/0001/java/`.
- Failed and successful dispatcher attempts: `dispatch/0001/` and `dispatch/0002/`.
- Offline outcome coding: `scores.json`.
