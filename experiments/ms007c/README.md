# MS007C — DeepSeek configuration options

Two selectable provider configurations are staged in `configs/`:

- `deepseek-flash.json`, the lower-cost option requested for the next pilot.
- `deepseek-v4-pro.json`, the other model returned by the authenticated `/models` endpoint for the configured API key.

Both use the DeepSeek OpenAI-compatible chat completions endpoint and read the credential from `DEEPSEEK_API_KEY`. The files set `max_output_tokens`, `max_calls`, and `max_spend_jpy` to `null`, meaning this configuration imposes no local cap. Provider/account limits and billing still apply. Use of either configuration can incur charges.

These are configuration records only. No paid generation request has been made, and the archived MS007B executor still calls Gemini. The configurations do not make that executor switch providers. Before an experiment can run, create a new execution path that reads one selected file, preserve the run's exact resolved config, and record actual token usage and charges. Do not point the existing MS007B executor at these files or alter its historical records.

Model availability was checked using the authenticated, read-only DeepSeek `/models` endpoint. This verifies the returned IDs for that key at check time. Prices, model behavior, reasoning controls, and output ceilings have not been verified here.

## Selecting and calling a model

`client.py` defaults to Flash. For example, `python3 client.py "your prompt"` selects Flash, while `python3 client.py --config deepseek-v4-pro.json "your prompt"` selects V4 Pro. Use `--show-config` to verify selection without a request. The client does not set a `max_tokens` value and does not enforce call or monetary budgets. Each prompt can incur charges. No generation request has been made while preparing this client.

This client is a standalone DeepSeek call path. It does not change the underlying model in a Codex conversation, nor does it replace or resume the archived MS007B runner.

The Gemini continuation diagnostic is documented separately in [`gemini-resume/RESULTS.md`](gemini-resume/RESULTS.md). It used the previously available Gemini Helium key and the explicit 500 JPY cumulative authorization. The DeepSeek client/configurations have not been used for generation.
