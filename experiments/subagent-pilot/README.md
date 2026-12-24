# Subagent public-evidence pilot

## Status

One pre-registered paired worker pilot is complete. The Evolution subagent produced a three-claim evidence packet from the public history synthesis. A and B then received separate stateless prompts for the same eight public cases, covering 16 adapter outcomes. No Gemini or DeepSeek API was used. Expected C0 rows were omitted from every subagent prompt and read only after both worker responses were frozen.

## Results

- A matched the recorded Java output exactly on 12/16 judgments and matched the C0 contract rows on 15/16. It predicted returned rows for all three observed OpenCSV exceptions, so it made three false passes against actual behavior. It also predicted one row with a wrong record identifier.
- B matched the recorded Java output exactly on 13/16 judgments and matched the C0 contract rows on 13/16. It predicted the exception outcome for all three observed OpenCSV exceptions, but guessed the exception class incorrectly in all three.
- Outcome-type accuracy was 13/16 for A and 16/16 for B. The exact-output difference was +1 for B, while C0 contract correctness was two judgments lower for B.

This single draw is descriptive. It does not establish a general or causal benefit from knowledge. The model build, token usage, and platform billing for subagents are unavailable. The agents were asked not to use tools, and no tool calls were observed. That instruction is not a technical filesystem sandbox. The public tasks and answers make the pilot non-blind.

## Reproduction and records

The frozen prompts, Evolution response, worker responses, hashes, scoring note, script and exact command output are under `runs/subagent-pilot-01/`. Scoring is local and deterministic. No candidate code was run. MS008C was not accessed.
