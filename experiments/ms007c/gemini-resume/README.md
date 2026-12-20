# MS007C — Gemini continuation diagnostic

This continuation uses the existing Gemini Helium HIGH configuration and the already frozen MS007B fresh workload. It does not modify MS007B evidence. The workload has already been seen in isolated calls by C2 and C3, so this is a repeat diagnostic, not a new blinded evaluation or independent sample.

All five arms receive a new stateless prediction call on the same frozen inputs. Java runs both adapters twice and saves raw outputs. All five arms then receive a post-execution review. The prior fixed 13,000-token output cap is replaced by a dynamic cap derived from the remaining 500 JPY approved total. The calculation includes the archived MS007B estimated spend of USD 0.7993815, using its frozen conservative rate of 200 JPY/USD and rates of USD 1.50/M input and USD 7.50/M output, including thinking. A 5% reservation buffer is retained. Provider pricing or billing may differ from estimates. The client saves each exact request, raw response, extracted text, finish reason, usage metadata, and elapsed time before moving on. Failed or interrupted calls remain in place and are never overwritten.

The API key is read from `GEMINI_API_KEY` and is never written to evidence. No request is made during script validation. This diagnostic is exploratory and does not establish causal effects or formal controlled-experiment results.

Run from this directory with `python3 -B execute.py`. The output root `runs/0001` is exclusive. Stop and preserve files if a provider error or interrupted process occurs. Any later attempt requires a new run directory and must cite this one as prior history.
