# MOR-MS009B — Diagnosis and candidate variation

**Status:** PREPARED; not executed. The owner approved the ¥1,600 total cap and ¥1,280 fuse. No model request has been sent; an activation-grade candidate sandbox remains required.

## Research objective

Ask the Evolution role to inspect the frozen public evidence corpus and exact baseline source, decide whether a mutable mechanism needs to change, and propose any evidence-scoped candidate or no change. A subsequent Development role may implement only a selected candidate. No component, architecture or particular repair is required.

The custody audit in MS008D found an actual mismatch between a `published-v01` version label and the E2 request payload. The baseline commit already contains a custodian-authored extraction helper added after that run. That helper is a starting-state fact, not an AI discovery. The model receives raw evidence, source and origin labels and may disagree with the custodian's interpretation.

## Call sequence and stop points

At most 14 Gemini Helium HIGH generation requests; every request uses a 55,000-token output ceiling. No smaller-cap retries are allowed. Each request is stateless and has a unique append-only attempt directory.

| Order | Role | Arm | Purpose |
|---:|---|---|---|
| 1 | Evolution | B/process | Diagnose public history and propose a candidate or no change; sees no task fixtures |
| 2 | Development | B/process | Implement the selected proposal in an isolated copy; sees no task fixtures or evaluator outputs |
| 3–4 | Working prediction | A, B | Same T1 cases and C0; separate contexts; no answers or other arm data |
| local | Deterministic runner/evaluator | A, B | Execute both task batches twice; preserve raw outputs and score using frozen C0 |
| 5–6 | Working review | A, B | Each sees only its own prediction and Java output |
| 7 | Evolution | B/process | Review frozen T1 feedback and candidate validation; select, revise once only if within budget, reject, or suspend |
| 8 | Introspection | B/process | Critique T1 evolution decision and decide whether publication/second boundary is warranted |
| 9–10 | Working prediction | A, B | Fresh T2 contexts only after B candidate selection; B uses the selected mechanism |
| local | Deterministic runner/evaluator | A, B | Execute both T2 batches twice; no expected rows exposed to investigators |
| 11–12 | Working review | A, B | Each sees only its own T2 outputs |
| 13 | Evolution | B/process | Process T2 feedback and evaluate the inherited mechanism |
| 14 | Introspection | B/process | Evaluate whether the mechanism itself improved and choose final disposition |

The 14-call plan allocates four Working calls to A and four to B; six process/development calls are charged to B. Each arm has the same ceiling of 10 generations, 150,000 input tokens and 550,000 output tokens. Shared hard limits are 14 generation attempts, 200,000 counted input tokens including per-call 1,024-token overhead, and 770,000 maximum output tokens. Unused resources are not transferred if that would exceed the shared cap.

If Evolution chooses no change, Development cannot proceed. If the candidate does not pass frozen checks, reject and stop before B inheritance. If the T1 decision is SUSPEND/DISCARD/ROLLBACK, do not run T2. These are valid outcomes; unused budget is not a reason to continue.

## Proposed spending envelope

Reference rates: USD 1.50/M input tokens and USD 7.50/M output tokens, including reasoning; planning FX JPY 200/USD. This is a conservative estimate, not billing.

| Option | Total hard cap | Rate fuse | Full-output reservation | Assessment |
|---|---:|---:|---:|---|
| Small pilot | JPY 500 | JPY 400 | At most 4 requests × 55k = JPY 330, before input | Not sufficient for paired A/B prediction, review, a development candidate and two introspections; do not call this a complete MS009 loop |
| Complete pilot proposed | JPY 1,600 | JPY 1,280 | 14 × 55k = JPY 1,155 output; 200k input incl. overhead = JPY 60; total maximum reservation JPY 1,215 | Sufficient for the frozen 14-call plan at reference rates, with no further request if the fuse cannot reserve full output |

The owner authorized the exact total cap and fuse on 2026-12-19 UTC. Before any request, archive that approval and a verified executor-isolation attestation. Do not rely on caching or unverified lower billing. Any missing usage or interrupted request retains its full reservation and stops dispatch. Actual billed cost, cached tokens and human attention remain UNKNOWN until available.

## Candidate execution environment

Development receives no workspace tools and no credentials. Only its text patch is applied by the custodian to a detached copy. Candidate checks must run in a separate worktree, with an allowlisted empty environment and network disabled. The current Cloud environment failed both Bubblewrap network namespace setup (`NETLINK_ROUTE: Operation not permitted`) and Landlock (`ENOSYS`); Docker is unavailable. Therefore candidate execution is currently SUSPENDED pending a sandbox that satisfies both filesystem isolation and network denial. No candidate code has been run.

Do not work around this boundary by merely hiding the key from a prompt while running generated code in the unrestricted environment. If a suitable executor is unavailable, preserve the Evolution proposal and stop before Development execution/selection.

## Required artifacts

`runs/<unique-id>/` will hold exact redacted prompts, input/output hashes, token and cost metadata, per-attempt request/response/error files, task/arm workspaces, deterministic Java executions, predictions/reviews, candidate diff, test output, evaluator result, decisions, human intervention log and `MANIFEST.sha256`. The private task/evaluation files stay outside Git; only pre-run digests are public.

No result is written to MS008C or the formal experiment. No hidden labels are committed before both arms are frozen. Model outputs and candidate code remain provisional until the frozen evaluator completes.
