# MOR-MS009B current run status

## Historical Gemini path

The original Gemini path remains suspended. Three Evolution generation attempts returned HTTP 503 Service Unavailable. Provider completion and actual billing are UNKNOWN for all three. Their full reservations remain preserved in `runs/budget-ledger.json`. The original Gemini-specific input limits and records have not been rewritten.

## Separate DeepSeek exploratory continuation

The owner later directed use of DeepSeek and removal of the prior cumulative input-token ceiling. That instruction is recorded in `runs/20261220T013550Z/OWNER_PROVIDER_SWITCH_AMENDMENT.json`. The total cap remains ¥2,000, the rate fuse remains ¥1,600, the generation-request limit remains 14 including the three Gemini failures, and each request retains a 55,000-token output ceiling. Actual billing remains UNKNOWN.

DeepSeek calls 04 and 05 completed with HTTP 200 and finish reason `stop`. Evolution selected a narrow worker-payload filtering candidate. Development supplied a diff against a run-local source snapshot. No historical source file was changed. The first candidate test container attempt failed during import because its mount location had insufficient parent depth. That failure is preserved. The second attempt passed the public synthetic helper checks.

Docker access from the ordinary restricted shell returned named-pipe permission denied. An authorized `docker info` check succeeded. The passing candidate test used a disposable container with network disabled, read-only root, no added capabilities, no-new-privileges, a non-root user and resource limits. Only the candidate source and public synthetic test were mounted read-only. No credential, answer/evaluation material, repository root, or Docker socket was mounted.

This validation covers the helper's deterministic extraction behavior only. It does not establish full regression, publication-flow integration, prediction accuracy, mechanism benefit, or evaluator acceptance. The candidate remains run-local.

The public-materials manifest and frozen commitment hashes match the canonical Git object bytes. This Windows checkout presents CRLF line endings for text files, so raw working-tree SHA-256 values differ from the committed LF bytes. Five generation requests are counted, leaving nine within the approved request limit. The rate-based exposure estimate is about ¥394.52 before another request. Reserving one further maximum-sized DeepSeek request gives an estimated exposure of about ¥467.78, below the ¥1,600 fuse and ¥2,000 cap. These are not actual billing amounts.

**No formal controlled experiment has started.** MS008C was not accessed. PR #1 was not merged. See `runs/20261220T013550Z/README.md` and its manifest for detailed evidence.
