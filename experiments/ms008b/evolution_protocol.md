# MS008B — Versioned knowledge evolution protocol

## Record format

Every proposal conforms to `mutation_schema.json`. `evidence` references immutable artifacts and, where available, their SHA256. A proposal can remain pending, be rejected or be superseded. An operation is not accepted merely because a model proposed it.

## Lifecycle

1. Collect new observations and feedback with source, task, phase and provenance.
2. Deduplicate claims without merging distinct scopes or contradictory observations.
3. Associate claims with existing knowledge IDs; preserve source text and append-only history.
4. Propose KEEP, REFINE, SPLIT, MERGE, DEMOTE or RETIRE operations. State expected benefit and plausible harm.
5. Validate proposed edits against deterministic checks, historical counterexamples and a prospective evaluation protocol.
6. An independent reviewer decides whether a proposal meets the preregistered promotion criteria. Record accepted/rejected/suspended disposition and evidence.
7. Publish a new immutable candidate version. The prior version remains recoverable. Retired items do not appear in the active prompt unless explicitly retrieved for a documented challenge.
8. Evaluate retrieval and application in subsequent tasks. Delivery is not counted as use.

## Selection and rollback

Promotion is blocked by a new false pass, a material regression, unresolved provenance conflict, or insufficient independent evidence. Candidate changes are compared to a frozen parent. Roll back by selecting the parent publication and appending a retirement/rollback event; never edit history in place. C4 in this milestone is only a candidate derived from development evidence.

## Minimality

Use JSON for operations, Markdown for the active publication, CSV/JSONL for matrices, and Python stdlib for validation. Do not add an agent runtime, database, vector store or autonomous publisher.
