# MS008D continuation protocol v3

V3 retains the v2 task sequence, C0, prompts, and development corpus. It amends only the output ceiling/resource configuration after the v2 evolution request reached MAX_TOKENS at 12,000 output tokens. Under the owner instruction, subsequent generation requests use a 55,000 output ceiling where supported and do not make smaller-cap retries. The same cumulative JPY 500 authorization and JPY 400 rate-based fuse apply. A request that still reaches MAX_TOKENS is preserved and stops; it is not retried.

The v2 truncated output and interrupted introspection request are added to this version's feedback corpus as incomplete observations. They are not treated as a complete proposal or judgment. Full task, prompt, corpus, and resource config digests are in lock.json.
