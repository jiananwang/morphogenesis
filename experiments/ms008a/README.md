# MS008A — Knowledge Attribution and Evolution Analysis

Offline reconstruction of the MS007B and MS007C evidence. No model API calls were made for this milestone. Raw artifacts and prior scores are read-only inputs; generated CSV/JSON/Markdown are supplementary analyses.

From the repository root:

```sh
python3 -B experiments/ms008a/reconstruct.py
python3 -B experiments/ms008a/analyze.py
python3 -B experiments/ms008a/validate.py
python3 -m unittest discover -s tests -p 'test_ms008a.py'
```

`judgment_matrix.csv` uses one row per experiment, arm, case, adapter and phase. `knowledge_deliveries.json` preserves the exact prompt-delivered knowledge strings and hashes. `attribution_matrix.csv` records observable textual evidence only. `knowledge_units.json` decomposes inherited artifacts while preserving their source text. Read [REPORT.md](REPORT.md), [transformation_loss.md](transformation_loss.md) and [limitations.md](limitations.md) before using any conclusion.

Predictions and post-execution reviews are scored separately. `UNKNOWN` remains a distinct label. A digest or parser agreement establishes artifact integrity/equality, not semantic truth or independent evaluation. No causal claim is made from the observed arm differences.
