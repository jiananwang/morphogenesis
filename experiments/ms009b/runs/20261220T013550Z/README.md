# MOR-MS009B DeepSeek exploratory continuation

This run preserves three earlier Gemini HTTP 503 attempts and records a separate DeepSeek continuation after the owner directed use of DeepSeek. The Gemini failures retain their complete reservations and UNKNOWN provider completion and billing states.

DeepSeek Evolution and Development each returned HTTP 200 with finish reason `stop`. Their prompts and responses are preserved under `calls/`. The Evolution output selected a narrow candidate that filters active worker knowledge to explicit `published_worker_entries`. The Development output proposed a change to a run-local copy of `execute_loop.py`. Historical source files were left unchanged.

Candidate validation had two container attempts. Attempt 01 failed during module import because the mount path was too shallow for the script's repository-relative path calculation. The candidate helper assertions did not run in that attempt. Attempt 02 corrected the mount location and passed the public synthetic deterministic helper tests with exit code 0. Both attempts and their exact commands, outputs, exit codes and hashes remain recorded. `candidate-source-manifest.json` records the initial harness revision, while `candidate-source-manifest-attempt-02.json` matches the passing attempt. The passing test covers helper extraction only. It is not a full regression, publication-flow integration result, prediction result, or formal evaluator result.

The Docker daemon was inaccessible from the ordinary restricted shell due named-pipe permission denial. An authorized `docker info` check succeeded before the candidate container attempts. The passing container had network disabled, a read-only root, no added capabilities, no-new-privileges, a non-root user, resource limits, and read-only mounts for only the reviewed candidate file and public synthetic test. No API credentials, public answer files, private evaluation files, repository root, or Docker socket were mounted.

The DeepSeek request records use the owner-authorized ¥2,000 total cap and ¥1,600 rate fuse. The prior 450,000-token aggregate input ceiling was removed by the owner's provider-switch instruction. Each request retained the 55,000-token output ceiling and DeepSeek's 1,000,000-token context limit. Five of fourteen generation requests are counted, including the three preserved Gemini failures. Actual billing remains UNKNOWN. See `provider-budget-and-attempt-summary.json` for rate estimates and exposure calculations.

No formal controlled experiment was started. MS008C was not accessed. PR #1 was not merged. The generated candidate remains run-local and has not replaced historical source.

See `MANIFEST.sha256` for hashes of this run's artifacts, excluding the manifest itself.
