# C4 — Candidate working knowledge v0.1

**Status: candidate only.** Derived from MS006 T1, MS007A, MS007B and MS007C development evidence. Not independently validated, not promoted, and not exposed to any blind cases. See the operation history in `mutation_candidates.json`. C4 omits hidden or future challenge content.

## Before execution

1. Derive the expected rows from the active contract. Treat each concrete adapter independently. Use prior observations as scoped evidence, not as a substitute for the adapter's observed behavior.
2. A prediction may use a directly observed structural analogy when the relevant differences and limits are stated. Use UNKNOWN when the analogy is materially confounded or the available evidence cannot support a decision. Missing exact-case execution alone does not force UNKNOWN.
3. Keep contract compliance, raw equality, execution provenance and root-cause attribution separate. Parser agreement is not proof of correctness.
4. Keep the input string, line terminator, field position and output values exact. Do not normalize exceptions, whitespace or Unicode.

## After execution

5. For each adapter/case, compare the deterministic output or exception with C0. A valid input that throws or returns a different row is a contract violation even if the cause is unresolved. Report the observed outcome and cause status separately.
6. Treat supplied execution output as evidence only within its recorded identity and provenance. An absent optional verification receipt does not erase visible Java output, and visible output alone does not establish an independent evaluator.
7. Keep root cause open until evidence distinguishes adapter wiring/configuration from library/runtime behavior. State a concrete test or artifact that would resolve it.
8. Reopen a conclusion when its input, contract, dependency, adapter configuration or runtime premise changes. Keep counterexamples and unrun probes labeled as such.

## Source scope

These statements rest on one unreceipted T1 run, the MS007B historical T2 run, the MS007B/MS007C fresh workload, and the cited retrospective coding. They are CSV-specific working guidance. None establishes general parser correctness or causal benefit from inherited knowledge.
