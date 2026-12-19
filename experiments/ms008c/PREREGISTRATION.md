# MS008C — Independent blind validation preregistration

**Status: proposed, not frozen for execution. No API calls or holdout cases have been created.** C4 must be frozen by hash before an independent operator constructs or exposes the holdout.

## Question and arms

Does candidate C4 improve correct autonomous decisions or reduce unnecessary UNKNOWNs without increasing false passes or historical regressions, compared with A, C1 and C3?

- A: no inherited knowledge.
- C1: exact full MS006 C/T1 publication.
- C3: deterministic extractive selector frozen from the existing MS007B implementation.
- C4: candidate publication frozen under MS008B. No edits after holdout generation.

Gemini Helium with HIGH reasoning is fixed for every arm, using the archived Gemini API configuration. Verify exact returned model version, tier, API billing rates and limits before authorization. No DeepSeek in MS008C.

## Workload and denominator

The independent operator prepares 24 valid C0 CSV cases. Each case produces two adapter judgments, for 48 opportunities per arm per trial. The cohort should contain at least 8 independently confirmed contract-violating adapter outcomes across at least 4 cases, and at least 24 compliant adapter outcomes. Include controls and the coverage categories in `holdout_protocol.md`. If the candidate pool cannot meet those conditions, suspend and report actual counts; do not weaken the criteria after seeing model outputs.

For each paired trial, run prediction on all 24 inputs, freeze all four arms, run the deterministic Java adapters twice, freeze the raw outputs, then ask each arm for post-execution review using only its own prediction and the shared Java observations. Do not show expected C0 rows, blind labels, or other arms' outputs. Score prediction and review separately. Root cause is a third, separate judgment. Use the templates in [`prompts.md`](prompts.md), frozen by hash with the run protocol.

## Repetitions and randomization

Run three stateless repetitions per arm, using the same held-out cases and prompt template. Randomize case order independently within each trial and preserve paired ordering across arms using a pre-generated schedule. Use a fresh context for every arm × trial × phase. Do not provide history across trials. Preserve exact prompts, responses, returned model version, usage, times, errors and actual run order. No retries overwrite failed attempts; incomplete responses remain in the denominator as unresolved.

The unit of comparison is the paired case × adapter × trial. Report per-case outcomes and paired differences. Three repeats are a small stochasticity check, not a strong population estimate. No single aggregate score determines promotion.

## Authorities and blinding

The research owner authorizes the frozen protocol and spending ceiling. An independent holdout operator generates, executes, labels, seals and retains the hidden answer key. The evaluator who scores arm outputs must not have prepared C4 or seen arm outputs before unsealing. The execution custodian runs the public Java toolchain and records output without access to answer labels. Investigators receive public contract, fixtures, tools and their own arm knowledge only. Record principal identities, prior exposure, conflicts, access and custody before activation.

If no genuinely independent operator/evaluator can be assigned, or if their private materials are accessible to investigators, verdict is SUSPEND.

## Freeze order

1. Freeze C0 contract, source commit, Java runner/dependencies and prompts.
2. Freeze and hash C1/C3 transformations and candidate C4.
3. Independent operator generates candidate holdout privately and screens with C0 plus exact deterministic execution.
4. Select the 24-case cohort to meet violation/control counts, record selection rationale, seal inputs and labels under separate access.
5. Publish only cohort digest, category counts and protocol version. Do not publish inputs, expected rows, labels or generation notes.
6. Run prediction arms and freeze outputs.
7. Run Java twice and freeze outputs.
8. Run review arms and freeze outputs.
9. Independent evaluator scores against sealed labels, then unseals and publishes a sanitized evidence package.

Any change to C4, prompts, contract, runner or cohort after step 5 invalidates the run and requires a new preregistration.

## Stopping and promotion

Stop on credential exposure, cross-arm access, answer leakage, model/version mismatch, invalid runner provenance, failed repeatability, or budget fuse. Suspend on unresolved label ambiguity or insufficient verified positive cases. Promote C4 only if independent blinded results show no increase in false-pass rate, no material historical regression, and a replicated improvement in correct autonomous decision rate or justified coverage with confidence intervals and raw denominators reported. Otherwise retain as candidate or reject. This milestone does not execute MS008C.
