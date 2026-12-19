# MOR-MS009B — Diagnosis and candidate variation

**Status:** PREPARED / NOT_RUN. The owner approved the JPY 1,600 total cap and JPY 1,280 rate fuse. No Gemini call has been made for MS009; execution is suspended until a valid isolated, credential-free, network-disabled candidate executor is available.

MS009B prepares separate Evolution, Development, Working and Introspection roles. The protocol defines their responsibilities, data boundaries and evaluation limits. No role has run for MS009.

Read `PLAN.md` for the exact 14-call sequence, stop points, ¥500 infeasible option, approved ¥1,600 complete-pilot envelope, and current sandbox blocker. Prompts are in `prompts/`; `dispatch.py` is a one-request append-only client and refuses requests without matching owner approval and an executor attestation. `audit_prompt.py` checks for private task and evaluator leakage. Neither script has been used to send a provider request.

The MS009A freeze records an opaque commitment to non-public evaluation material. No model received that material, and no detailed evaluation results are included in this package.

The current managed environment cannot certify the required candidate sandbox: Bubblewrap network namespace setup failed, Landlock returned ENOSYS, and Docker access is denied. Do not run Development output until a suitable execution sandbox is available. See `experiments/ms009a/environment-preflight.json`.

Use [`EXECUTOR_SETUP.md`](EXECUTOR_SETUP.md) for the concrete isolated-executor requirements and a ready-to-send administrator request.

No independent external evaluator is appointed. The Codex custodian performs frozen mechanical evaluation and remains aware of all private evaluator data. This is a role-separated exploratory pilot, not an independent blind audit or causal validation.
