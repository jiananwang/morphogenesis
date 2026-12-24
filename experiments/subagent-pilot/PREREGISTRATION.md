# Subagent public-evidence pilot preregistration

## Status

Prepared and frozen before subagent dispatch. This is a separate local subagent pilot. It does not continue or amend the frozen MS009B call sequence and makes no claim about Gemini or DeepSeek API availability.

## Research question

Does adding a model-generated, evidence-indexed summary of prior public CSV research change a stateless worker subagent’s exact predictions on the public MS009 T1 and T2 tasks?

## Scope and materials

Use the C0 contract and the eight public task inputs in `experiments/ms009b/public-materials/task-inputs.json`. There are two adapters per input, for 16 case-adapter judgments. The Evolution role receives only the C0 contract and `experiments/ms009a/history_synthesis.md`. It receives no MS009 T1/T2 task inputs and no expected C0 rows. The expected C0 file is reserved for local scoring after worker outputs are frozen.

The materials are public and previously used in MS009. This pilot is not blind, sealed, or an independent replication. MS008C is excluded and must not be accessed.

## Design

1. Dispatch one stateless Evolution subagent with no inherited conversation history. It may return `NO_CHANGE` or a structured evidence packet with no more than six claims. Every claim must cite a supplied historical source and state scope and uncertainty.
2. If the packet is absent, malformed, or `NO_CHANGE`, stop and record the gate outcome. Do not improvise a replacement packet.
3. Otherwise dispatch one baseline worker A and one knowledge worker B as separate stateless subagents with no inherited conversation history. Both receive identical C0 text, T1/T2 case inputs, runner description, output schema, and request wording. A receives no active knowledge. B receives exactly the unedited Evolution packet.
4. Ask both workers not to use tools or inspect repository files. Their prompts contain all allowed inputs and exclude answer files. This is a prompt boundary, not a technical filesystem sandbox.
5. Freeze both raw outputs and their hashes before opening expected C0 rows. Score locally without copying expected rows into any prompt.
6. Make one dispatch per role. Preserve failures or malformed outputs and do not retry.

## Outcomes

The primary outcome is exact predicted-output correctness over 16 case-adapter judgments. A returned row must match the frozen expected rows exactly. An exception prediction is correct only if the recorded outcome is an exception of the predicted class. An abstention or unparseable cell scores incorrect and is counted separately.

Report A and B correct counts, unknown counts, false passes on C0 violations, false failures on compliant cells, and the paired difference `B minus A`. A positive difference with no increase in false passes is a directionally supportive observation only. No significance test or generalization claim is planned for this single task set and one draw per arm.

## Resource and integrity limits

This pilot makes no Gemini or DeepSeek API request. Subagent provider build, token usage, and platform billing are unavailable to the custodian and will be reported as unknown. No API credential is placed in prompts or artifacts. Do not run candidate code. Preserve one append-only run directory and source hashes. Stop if role separation, prompt integrity, or evidence integrity cannot be maintained.
