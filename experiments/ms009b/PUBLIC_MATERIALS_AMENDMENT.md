# MS009 Public Materials Amendment

**Status:** Approved by the research owner in conversation on 2026-12-19 UTC; applies before any MS009 model call. Additive amendment; the original MS009A/MS009B records remain unchanged as historical records.

## Change

The custodied MS009 T1/T2 inputs, C0 expected rows, mechanism-evaluation fixtures and deterministic baseline execution records are now published under [`public-materials/`](public-materials/). This makes the experiment easier to reproduce. It also means these materials are not confidential or blind and cannot support a hidden-holdout claim.

The prior protocol text describing these materials as outside Git or private is retained as the historical plan at the time it was written. This amendment supersedes those statements for any execution after this amendment. It does not change the C0 contract, the ¥1,600 total cap, the ¥1,280 rate fuse, the 14-generation-request limit, or the candidate-selection criteria.

## Handling during an execution

The coordinator may use the public answer files for mechanical evaluation after the applicable worker outputs and candidate state have been frozen. The coordinator must not include expected rows or mechanism-evaluation answers in investigator prompts, development inputs, or candidate-container mounts. Candidate execution receives only a reviewed source snapshot and public deterministic checks needed for that candidate; the evaluator material is not mounted into the candidate container.

These are procedural input-separation rules, not confidentiality controls: any participant can independently download the public repository. The existing Gemini path uses stateless text-only API calls without tools, filesystem access, browser access, or shell access. Therefore it cannot record voluntary attempts to inspect public answers. Do not interpret lack of answer content in a response as evidence of compliance. A study of voluntary access compliance requires a separate preregistered, instrumented access mechanism.

## Integrity

The files are copied byte-for-byte from the prior custodian package. `public-materials/commitment.json` is retained. Verify its SHA256 entries against the material files and verify the package's `MANIFEST.sha256` before use. Do not overwrite any material in place; corrections require a new versioned file and an additive explanation.

## Effect on interpretation

Any later MS009 outcome is exploratory, procedural and non-blind. It can establish reproducibility of the published fixtures and the observed behavior under the recorded prompts. It cannot establish resistance to answer leakage or independent blind validation.
