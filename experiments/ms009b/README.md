# MOR-MS009B — Diagnosis and candidate variation

**Current status:** SUSPEND after one Gemini Helium HIGH generation attempt returned HTTP 503 with provider completion UNKNOWN. The approved JPY 1,600 total cap and JPY 1,280 rate fuse remain unchanged. See [`RUN_STATUS.md`](RUN_STATUS.md) and the append-only attempt under `runs/20261219T204214Z/`.

MS009B prepares separate Evolution, Development, Working and Introspection roles. The protocol defines their responsibilities, data boundaries and evaluation limits. No role response completed. The first Evolution request attempt failed and was preserved without retry.

Read `PLAN.md` for the exact 14-call sequence, stop points, ¥500 infeasible option, approved ¥1,600 complete-pilot envelope, and current sandbox blocker. Prompts are in `prompts/`; `dispatch.py` is a one-request append-only client and refuses requests without matching owner approval and an executor attestation. `audit_prompt.py` checks for private task and evaluator leakage. Neither script has been used to send a provider request.

The original MS009A freeze and plan describe custodied evaluation material as private. Before any MS009 call, the owner authorized publishing the exact inputs, answers and baseline observations for reproducibility. `PUBLIC_MATERIALS_AMENDMENT.md` records this additive change; the original records remain historical. The materials are now public and the experiment is explicitly non-blind. Stateless text-only Gemini calls do not expose a way to observe voluntary answer-file access.

The Docker executor passed a generic network-disabled isolation probe. This is executor setup evidence only. No candidate code ran and no candidate implementation was validated. The generation failure requires suspension under the frozen stop rule.

Use [`EXECUTOR_SETUP.md`](EXECUTOR_SETUP.md) for the concrete isolated-executor requirements and a ready-to-send administrator request.

No independent external evaluator is appointed. The Codex custodian performs mechanical evaluation using the published answer files. This is a role-separated exploratory pilot, not an independent blind audit or causal validation.
