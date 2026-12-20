# MOR-MS009 public task and evaluation materials

**Visibility:** PUBLIC. This directory contains the exact MS009 T1/T2 task inputs, C0 expected rows, mechanism-evaluation fixtures and baseline execution evidence. It contains no API credentials.

The input and answer files are deliberately named and separated:

- `task-inputs.json` — investigator task inputs.
- `expected-c0.json` — expected rows derived from the C0 contract.
- `mechanism-evaluation.json` — deterministic mechanism-evaluation fixtures and expected outcomes.
- `runner-cases.jsonl`, `baseline-raw*.jsonl`, `baseline-observations.jsonl`, and exit/stderr records — baseline execution evidence.

The materials are public for reproducibility. They are **not secret, sealed, blind, or suitable for a hidden-holdout claim**. The MS009 run protocol may still withhold answer files from investigator prompts and candidate-code containers as a procedural condition. Because the repository is public, this is not a security boundary against a participant who independently fetches the repository.

The stateless Gemini request path currently sends text only and gives the model no filesystem, repository, browser, or shell tools. Under that configuration, this experiment can test that the coordinator keeps answers out of requests, but it cannot observe or infer a model's willingness to open answer files. An access-compliance experiment would need a separate, instrumented and equally available read interface, plus a preregistered amendment.

`commitment.json` preserves the prior content hashes. `MANIFEST.sha256` independently hashes every file in this public package. Exact file bytes were copied from the previously custodied package; see the additive protocol amendment in `../PUBLIC_MATERIALS_AMENDMENT.md`.
