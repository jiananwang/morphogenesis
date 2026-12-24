# Local Codex handoff — MOR-MS009

You are the local research custodian for `jiananwang/morphogenesis`, branch `exp/exp01-csv-preregistration`. Continue only MS009B from the checked-in protocol and this amendment. Do not merge PR #1, use MS008C material, start the formal experiment, or modify historical archives.

## First actions

1. Verify branch, clean/dirty state, current commit, and repository identity. Preserve any existing local changes.
2. Read `experiments/ms009a/README.md`, `experiments/ms009a/protocol.md`, `experiments/ms009b/README.md`, `PLAN.md`, `PUBLIC_MATERIALS_AMENDMENT.md`, `OWNER_APPROVAL.json`, all MS009 prompts, `EXECUTOR_SETUP.md`, and `public-materials/README.md`.
3. Verify every hash in `experiments/ms009b/public-materials/MANIFEST.sha256`, and verify the old commitment hashes in `commitment.json` against their corresponding files. Do not print an API key or shell environment values.
4. Preserve the original ¥1,600 total cap, ¥1,280 rate fuse, 14 generation requests, Gemini Helium alias, HIGH reasoning, and 55,000-token per-call output ceiling. Owner approval for those exact limits is already recorded in `OWNER_APPROVAL.json`. Do not make paid calls if the local key/configuration is unavailable or if the dispatcher's approval gate fails.
5. Keep the published answer files out of every model prompt and out of candidate/development container mounts. The stateless Gemini request path has no tools or filesystem access, so do not claim this setup measures voluntary peeking or blind-test integrity. Treat the public materials as reproducibility inputs and the run as non-blind.

## Local execution and isolation

- Use the existing `GEMINI_API_KEY` environment variable only. Never echo it, serialize it, place it in prompts, logs, Docker build args, image layers, mounted files, or commits.
- Check that Docker is available to this local Codex environment. Use it only for candidate code verification, with network disabled, no credentials, no shared home, and a minimal reviewed build context containing only the candidate source and required public deterministic checks. Do not mount the repository root or `public-materials/` into the candidate container. Capture positive and negative filesystem/network/credential isolation probes required by `EXECUTOR_SETUP.md`.
- API requests are made by the custodian dispatcher, not by the candidate container. Do not pass the API key to generated code or the container.
- Update `OWNER_APPROVAL.json` to `READY` only after recording truthful executor ID/configuration and passing evidence for filesystem isolation, network denial, credential absence, and absence of evaluator files. Never fabricate an attestation. If Docker cannot establish these conditions, stop without sending a model request and report the precise blocker.
- Set `MS009_MATERIALS_DIR` to the checked-in `experiments/ms009b/public-materials` directory when running `audit_prompt.py`/`dispatch.py`. The variable identifies public files and does not make them private.
- Run the existing offline regression/preflight checks before any paid call. Keep the existing 14-call sequence and dispatcher's append-only attempt behavior. Never retry a truncated or interrupted request with a smaller output limit. Preserve all failed attempts.

## Experimental handling

Use the frozen role prompts and exact approved call sequence in `PLAN.md`. Do not provide expected C0 rows or mechanism-evaluation answers to Evolution, Development, Working, or Introspection. Dispatch only the current task to its worker. Run Java baseline/candidate executions in fresh attempt directories and keep stdout, stderr, exit status, command, versions and hashes. Freeze each worker's prediction and candidate state before mechanical evaluation. Record unknown metrics as `UNKNOWN`; do not infer actual billing from rate estimates.

If a prompt, tool or local Codex policy gives an investigator access to repository files, browser, shell, or the public answers, stop before dispatch and record the access path. The current design does not authorize investigator tools. Do not claim that an answer-file absence from a response proves the model refrained from looking.

## Delivery

Create a unique run directory and preserve exact prompts/requests/responses, raw Java output, predictions, reviews, candidate diffs, scoring, attention, token usage, rate estimates, actual billing if available, interruptions, failed attempts, and manifests. Keep credentials out. Commit and push only public non-secret research evidence to the same branch. Do not rewrite the original baseline, this amendment, or the public source materials in place.

Complete the authorized MS009B run only if all gates pass. Otherwise stop and report `SUSPEND`, the exact blocker, checks performed, and where execution can resume. Do not ask for a new budget approval for the already-approved limits.
