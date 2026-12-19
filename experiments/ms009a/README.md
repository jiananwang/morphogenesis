# MOR-MS009A — Baseline and evaluation freeze

**Status:** PREPARED. The owner approved the proposed spend envelope on 2026-12-19 UTC. No model calls, generated patches, or paid API requests have run for MS009. Candidate execution remains blocked pending an isolated executor.

This package freezes the starting code and public historical evidence inventory for MOR-MS009. Private evaluation materials are excluded from Git and investigator prompts. `freeze.json` records an opaque commitment to the custodied materials without exposing their location or contents.

## Frozen starting point

- Branch: `exp/exp01-csv-preregistration`
- Starting commit: `3c610e94952913e8b773488326fa879c6c53b9ff`
- Baseline: exact source tree at the starting commit. The MS008D `worker_payload()` extraction helper was added by the custodian before this freeze; it is part of A's baseline and has not been proven in an actual new worker handoff.
- C0 and L0 are immutable for this pilot. Historical artifacts remain read-only.
- MS008C is not opened, inventoried, hashed, or used. No files from that directory are part of the prompt corpus.

## Research roles

Working, Evolution, Development and Introspection use separate stateless Gemini Helium HIGH requests. The Codex custodian stages exact request bodies, runs deterministic checks, and records interventions. A frozen mechanical evaluator applies criteria outside model prompts. The roles are separated by inputs and duties, not by organization; this is not independent external evaluation.

The custodian creates an evidence-indexed historical synthesis. It separates observed outputs, prior researcher interpretations, model proposals and unverified hypotheses. The Evolution model may choose any mutable mechanism to change or choose no change. Development implements only a selected proposal in an isolated copy. The protocol defines the role boundaries and private-material controls.

## Proposed spend

The complete two-boundary paired pilot cannot fit a JPY 500 hard cap while reserving the 55,000-token maximum output ceiling for every generation. The proposed complete-pilot option is JPY 1,600 total with a JPY 1,280 rate-based fuse, maximum 14 generation requests, 55,000 output tokens per request, and 200,000 cumulative counted input tokens including 1,024-token overhead per request. The mathematical worst-case reservation at the frozen reference rates and FX is JPY 1,215. Actual invoices remain unknown.

No API request is authorized by this preparation. See `../ms009b/PLAN.md` for call allocation and the approval request.

## Evidence and validation

- `source_manifest.json` records digests for the public historical source set through MS008D; MS008C is excluded.
- `evidence_packet.json` contains 57 selected, hashed public records for model input. It is a bounded subset of the 721-file inventory; no claim is made that every raw file was included in the prompt.
- `history_synthesis.md` is a custodian-authored evidence map, not new experimental evidence.
- `freeze.json` records the baseline, model configuration proposal, budget alternatives and an opaque private-material commitment.
- `protocol.md` defines arm isolation, immutable boundaries, selection, stopping and attribution.
- `validation-results.md` records offline preflight checks and their limits.
- `MANIFEST.sha256` covers this public package.

Before first model request, re-check the branch and commit, verify all hashes, verify that actual request bodies contain no private fixture or expected answer in Evolution/Development roles, and record the owner's written approval.

## Resume point

Resume at MS009B approval gate. If the JPY 1,600 envelope is not approved, do not make paid calls. The JPY 500 option is not sufficient for a complete paired feedback and inheritance loop under conservative full-output reservations. A smaller non-complete diagnostic would need a newly frozen scope and must not be described as the MS009 experiment.
