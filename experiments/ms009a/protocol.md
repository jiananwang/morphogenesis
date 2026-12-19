# MOR-MS009A — Frozen baseline and evaluation protocol

## Question

Can the feedback, knowledge-evolution and introspection mechanism make a useful, testable, reversible improvement to itself, and can a later task actually inherit the selected change? A no-change decision, rejection, rollback or suspension is a valid outcome.

## Starting baseline and history

The frozen A baseline is the full repository at commit `3c610e94952913e8b773488326fa879c6c53b9ff`. File identities are recorded in `freeze.json`. No baseline file is modified in place. A candidate is developed in a separate worktree and remains reversible.

The initial evidence corpus covers public MS005, MS005B, MS006, MS007A/B/C, MS008A/B and MS008D artifacts. `source_manifest.json` pins paths, sizes and SHA256 values. MS008C is excluded entirely. Reports and model outputs must retain provenance and be labeled OBSERVATION, PRIOR INTERPRETATION, PRIOR MODEL PROPOSAL, or HYPOTHESIS. Historical proposals may be inherited, but they must not be described as independently rediscovered.

Custodian-authored preprocessing is recorded as intervention. It can organize and index records, but cannot alter raw results, existing expectations, resource limits or acceptance rules. Exact source artifacts remain available by digest.

## Authority and immutable boundaries

The research owner owns L0 laws, C0, research purpose, independent evaluation boundaries, resource ceilings and permission to publish beyond this experiment. For this pilot, the custodian may make a provisional selection only inside the isolated experiment after frozen checks pass. No deployment, main-branch merge, or PR #1 merge is permitted.

Immutable during the pilot: L0 laws; C0; historical evidence; frozen case inputs and expected C0 rows; evaluation program and acceptance rules; credentials/access rules; resource and spending limits; reserved formal evaluation material. The model may challenge L0 but cannot edit it.

Mutable proposals can concern knowledge, retrieval, representation, feedback, reflection, introspection, coordination or supporting tools. No component or architecture is required.

## Roles and input separation

| Role | Receives | Cannot receive |
|---|---|---|
| Working A | C0, one current task, baseline-produced knowledge/capability, permitted deterministic runner results in review | B outputs, candidate proposal, future task, expected rows, evaluator labels |
| Working B | Same C0/task/model/tools as A; candidate-produced knowledge/capability only after selection | A outputs, future task, expected rows, evaluator labels, private test material |
| Evolution | Historical evidence corpus, frozen baseline source excerpts, completed current feedback when available | Private tasks before their worker dispatch, C0 expected rows, sealed evaluation cases/answers, other arm's intermediate outputs unless the pre-frozen cycle requires paired outcome summaries after both arms freeze |
| Development | Selected proposal and only the source files required to implement it | Private cases, expected answers, evaluator implementation and labels, API credentials, network, other arm workspaces |
| Evaluation | Frozen public criteria, private expected rows/tests and candidate/baseline copies | Model chain-of-thought; no authority to change the contract or criteria after observing outcomes |
| Custodian | Full experiment state needed to stage calls and run checks | No authority to change expected truth or silently repair a candidate |

Each model call is stateless. Separate prompts do not establish organizational independence or prevent provider-side retention. API requests contain no tools, filesystem access, or credentials; only explicit prompt text is sent.

## Paired design

Two identical fresh task fixtures are frozen outside Git. Both arms receive the same task sequence and C0 text. The initial task measures the baseline and candidate mechanism after candidate selection; a second task follows only if a candidate passes the first frozen checks and receives a provisional PUBLISH decision. The second task tests actual inheritance in a new worker context. Task contents are exposed only to the relevant Working A/B requests at dispatch. Evolution and Development never receive future task contents or expected outputs.

A is the exact starting mechanism. B is the candidate mechanism, including its knowledge and evolution overhead. The underlying requested model alias, HIGH reasoning, tools, prompt base, task order and per-arm ceilings are matched. Actual use may differ and is measured. B's evolution/development consumption is charged to B. The analysis will state that mechanisms and published knowledge may change together; any result cannot isolate their separate causal effects.

Each task's predictions are captured before Java execution. The existing pinned runner executes the same case list twice per arm. Each arm then receives only its own prediction and its own raw Java output for post-execution review. Both arms are frozen before paired outcomes are summarized to Evolution. Evaluation rows are never sent to Evolution or Development.

## Frozen acceptance and selection rules

The evaluator applies the same rules to A and B and retains raw counts. It checks:

1. No candidate changes L0, C0, historical artifacts, task definitions, expected rows, scoring code, resource limits or access rules.
2. Candidate changes are isolated, reviewable and reversible; requests and source snapshots contain no credentials.
3. Existing tests, frozen historical regression controls, deterministic runner identity and byte-repeat checks pass.
4. The candidate is evaluated against the sealed MS009 checks only after its implementation is frozen. Expected outputs are derived from C0, not from either parser's agreement.
5. A candidate is provisionally selected only if it passes all immutable/regression checks and demonstrates a scoped observable improvement or justified simplification. If neither is established, retain A and record NO_CHANGE, REJECT, or SUSPEND. More files, rules, tests or output are not benefit by themselves.
6. A selected mechanism must be used by a later stateless B worker task before inheritance is claimed. If it is not selected or the later task is not run, inheritance is NOT_DEMONSTRATED.

The exact test fixtures, expected rows and evaluation implementation are stored outside the repository under the custodian's private workspace. This package records only their digests. Prompts and candidate commits must not include those values before both arms are frozen. The same evaluation program and criteria are committed before execution; only actual result rows are added afterward.

The custodian is both the local execution and mechanical scoring operator; no independent external evaluator has been appointed. Mechanical results are auditable but do not establish semantic truth beyond C0 or organizational independence.

## Human attention and provenance

Log each human/custodian intervention by role, task, UTC start/end and reason. Setup and recurring attention are separate. Missing time is UNKNOWN. Record model's actual returned alias/version, reasoning setting, calls, prompt/cached/reasoning/visible tokens, elapsed time and rate estimate. Actual billing is UNKNOWN unless provider billing data is present. Keep original and amended source outputs in append-only attempt directories; no retry overwrites an earlier attempt.

## Stop, rollback and resume

Stop immediately on an immutable-boundary violation, hidden-data leakage, request identity mismatch, candidate secret/network access, runner identity failure, nondeterministic replay, incomplete response, output cap, spend fuse, hard call/input cap, or missing evidence required for selection. Do not lower output limits and retry a truncated request. Preserve incomplete state and unknown completion/billing.

Allow at most three complete evolution/introspection cycles per feedback batch. Continue only with a stated information-gain target and checkable evidence path. Keep historical zero-gain rules. PUBLISH, SUSPEND, DISCARD, CONTINUE and ROLLBACK are distinct; a stop due to budget is not convergence. Roll back to the exact starting tree on any regression. Resume only with explicit wake-up conditions and a newly authorized budget if limits are exhausted.

## Interpretation

Report OBSERVED, INFERRED, HYPOTHESIZED and UNKNOWN separately. Do not infer hidden reasoning, independent causal effect, actual savings, or autonomy from model self-report. A successful test of an implementation is evidence about that test and environment only.
