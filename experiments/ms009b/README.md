# MOR-MS009B — Diagnosis and candidate variation

**Status:** PREPARED / NOT_RUN. Owner approval for the proposed JPY 1,600 total cap and a valid isolated, credential-free, network-disabled candidate executor are both outstanding. No Gemini call has been made for MS009.

MS009B asks the Evolution role to assess the frozen historical evidence and starting implementation, then allows a Development role to implement only a selected, evidence-scoped candidate. A/B working requests use matching tasks and a fresh stateless context. The Development/Evolution contexts do not receive private tasks, answers or acceptance fixtures.

Read `PLAN.md` for the exact 14-call sequence, stop points, ¥500 infeasible option, ¥1,600 complete-pilot proposal, and current sandbox blocker. Prompts are in `prompts/`; `dispatch.py` is a one-request append-only client and refuses requests without a matching owner approval record. `audit_prompt.py` checks for private task and evaluator leakage. Neither script has been used to send a provider request.

`experiments/ms009a/freeze.json` commits to private fixture hashes without storing their contents in Git. The task, expected C0 rows, and mechanism evaluation files live outside the repository and have not been passed to any model. The existing Java runner executed these private fixtures twice and matched byte-for-byte; results remain in the private custodian workspace until after the model trials.

The current managed environment cannot certify the required candidate sandbox: Bubblewrap network namespace setup failed, Landlock returned ENOSYS, and Docker access is denied. Do not run Development output until a suitable execution sandbox is available. See `experiments/ms009a/environment-preflight.json`.

No independent external evaluator is appointed. The Codex custodian performs frozen mechanical evaluation and remains aware of all private evaluator data. This is a role-separated exploratory pilot, not an independent blind audit or causal validation.
