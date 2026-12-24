# MS008D exploratory feedback loop protocol

## Corpus and boundaries

Use already-public MS006/MS007 development records and the new exploratory task records only. Include successes, failures, contradictory claims, rejected proposals, incomplete attempts, scorer defects, and budget/resource stops. Each corpus record labels `observation`, `interpretation`, or `hypothesis` and points to source artifact plus digest. Do not read or alter MS008C/MS008B holdout content. Do not claim that observational attribution is causal.

## Cycle

1. **Working task:** fresh stateless Gemini Helium HIGH request. The worker receives current task, C0 contract, deterministic runner interface and current published working knowledge (empty initially). It predicts, runs via deterministic local Java runner, reviews actual output, and gives feedback. In each fresh call it does not receive another arm's work or hidden answers.
2. **Level 1 reflection:** worker answers the six questions in `prompts/worker.md`; “no new lesson” is valid. Feedback is stored verbatim with task and evidence digests.
3. **Level 2 evolution:** a separate stateless call receives accumulated public evidence and feedback, not only favorable examples. It may keep, refine, split, merge, demote, retire, reject, or propose changes to representation/retrieval. It receives no predetermined correction. Every proposal cites provenance, scope, counterevidence and testable validation.
4. **Level 3 introspection:** another separate stateless call receives the evolution proposal and evidence ledger. It critiques the mechanism, selection, lost information and new risk, and chooses `CONTINUE`, `PUBLISH`, `SUSPEND` or `DISCARD`. It can suggest process changes separately. No process suggestion is activated during this pilot without owner review.
5. **Candidate validation:** use frozen MS007 historical cases as development regression controls plus task-specific deterministic checks. Do not treat fitting historical evidence as independent validation. A publication requires no unresolved provenance/contract violation and no known historical regression. If it fails, retain the previous publication and preserve the rejected candidate.
6. **Inheritance:** publish versioned knowledge with parent hash, source references, decisions, validations and rollback. A fresh task follows publication and records what knowledge was delivered, retrieved, cited, applied, and whether it changed the decision. Delivery alone is not use.
7. **New feedback:** worker reflects on the fresh task, completing a second boundary if budget and stopping conditions permit.

## Recursion and stopping

Maximum three evolution/introspection cycles for one feedback batch; no minimum. Each additional cycle names expected new information and how it will be checked. Stop sooner on two consecutive zero-information-gain judgments, evidence/provenance failure, historical invariant regression, budget fuse, interruption, or unavailable external evidence. Select `SUSPEND` if a missing independent authority is necessary. `DISCARD` is not failure if no change is supported. Never silently modify L0 laws, C0 truth, historical records, evaluation criteria or budget.

## Measurement

Per task and loop call, record exact request/response, role, parent knowledge version, input/cached-input/reasoning/visible-output tokens, rate estimate, reported actual bill when available, wall time, status/exit code, human role/task/time, raw Java output and repetition equality. Missing billing or attention remains `UNKNOWN`. Preserve every failed attempt in a new directory. No retry overwrites earlier artifacts. Compare the candidate publication against prior knowledge and B-style ordinary notes on the same exploratory cases; outcomes are descriptive only, not independent causal estimates.

## Authority

Research owner authorizes spend and L0/L2 boundary. Codex is execution custodian and cannot relabel truth. Working model reports task evidence and feedback. Evolution model proposes knowledge changes. Introspection model challenges evolution. Deterministic Java runner establishes only observed parser output relative to C0. No independent evaluator or blind holdout custody is established for this exploratory milestone; report that limitation.
