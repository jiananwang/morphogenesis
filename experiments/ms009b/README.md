# MOR-MS009B — Diagnosis and candidate variation

**Status:** PREPARED / NOT_RUN. The owner approved the JPY 1,600 total cap and JPY 1,280 rate fuse. No Gemini call has been made for MS009; execution remains suspended until a valid isolated, credential-free, network-disabled candidate executor is attested.

MS009B prepares separate Evolution, Development, Working and Introspection roles. The protocol defines their responsibilities, data boundaries and evaluation limits. No role has run for MS009.

Read `PLAN.md` for the exact 14-call sequence, stop points, ¥500 infeasible option, approved ¥1,600 complete-pilot envelope, and current sandbox blocker. Prompts are in `prompts/`; `dispatch.py` is a one-request append-only client and refuses requests without matching owner approval and an executor attestation. `audit_prompt.py` checks for private task and evaluator leakage. Neither script has been used to send a provider request.

The original MS009A freeze and plan describe custodied evaluation material as private. Before any MS009 call, the owner authorized publishing the exact inputs, answers and baseline observations for reproducibility. `PUBLIC_MATERIALS_AMENDMENT.md` records this additive change; the original records remain historical. The materials are now public and the experiment is explicitly non-blind. Stateless text-only Gemini calls do not expose a way to observe voluntary answer-file access.

The current managed environment cannot certify the required candidate sandbox: Bubblewrap network namespace setup failed, Landlock returned ENOSYS, and Docker access is denied. Do not run Development output until a suitable execution sandbox is available. See `experiments/ms009a/environment-preflight.json`.

Use [`EXECUTOR_SETUP.md`](EXECUTOR_SETUP.md) for the concrete isolated-executor requirements and a ready-to-send administrator request.

No independent external evaluator is appointed. The Codex custodian performs mechanical evaluation using the published answer files. This is a role-separated exploratory pilot, not an independent blind audit or causal validation.
