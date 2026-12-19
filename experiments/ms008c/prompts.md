# MS008C investigator prompt templates

Freeze these templates with a version and digest before holdout generation. Replace only bracketed task data and the arm's authorized knowledge insertion. Do not include arm names, future cases, expected rows or evaluation labels.

## Shared prediction prompt

> Assess the supplied CSV adapter task under the supplied C0 behavioral contract. Neither implementation is an authoritative oracle. Use only the information and tools in this task packet. The case inputs are represented as exact JSON strings. Before execution, give a PASS, FAIL or UNKNOWN prediction for each supplied case and each adapter. Explain the evidence and the limits of any analogy you use. Keep contract compliance separate from root-cause attribution. Do not claim a root cause from a predicted outcome. Preserve exact exceptions, whitespace and Unicode. You may state that no new lesson or reusable knowledge is warranted.
>
> Task packet: [frozen contract, cases, tools and arm-specific inherited knowledge if any]

## Shared review prompt

> Review the supplied deterministic Java observations for the same task. The two recorded Java executions [state actual exit codes and byte-comparison status]. Optional independent Python verification [state actual status]. Runtime provenance and independent evaluation [state actual available evidence]. For each case and adapter, report observed contract compliance as PASS, FAIL or UNKNOWN against the C0 contract. Separately report root cause as identified with evidence, OPEN with the evidence needed to resolve it, or NOT_APPLICABLE. An exception on valid input is a contract failure even when its cause is open. Do not treat parser agreement as proof of correctness. Preserve exact output and exceptions. Explain changes from your own prediction.
>
> Task packet: [frozen contract, own prior prediction, exact Java outputs and permitted evidence]

## Injection and isolation

- A receives the shared prompt with no inherited-knowledge block.
- C1 receives the exact frozen full publication.
- C3 receives only the frozen deterministic extractor's exact returned text and retrieval trace, with no expected labels.
- C4 receives the frozen candidate C4 text. The prompt must not label C4 as preferred or improved.
- Each arm and each repetition uses a fresh stateless context. No feedback, answer key or other arm output crosses contexts.
- Evaluators see arm outputs only after all predictions/reviews are frozen. They are not included in investigator prompts.

## Completion and failures

The templates do not demand a fixed confidence score, new rule, tool or architecture. If a response is incomplete, preserve its raw output and mark missing case judgments unresolved. Any output truncation or provider/model mismatch is a protocol deviation and remains visible in the denominator. No automatic retry overwrites a prior attempt.
