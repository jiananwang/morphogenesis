# Exp-01A — CSV parsing pilot: draft pre-registration

Date: 2026-12-18. Status: DRAFT / NOT RUN. Based on PR #1 head dd272daba803c123c2cb2e15d4a2208dc51d2107. This document narrows the first pilot to parsing; writing and SQL replication remain future stages of PLAN.md. It neither changes the Law nor reports research results.

## Review gates

Before a controlled run:
- R01: freeze a public repeated challenge cohort and separately measure natural adjudication opportunities. Count every raw opportunity before any suppression. Retain raw evidence and count deterministic decisions, AI-assisted decisions, unresolved decisions, and incorrect decisions; report independently checked accuracy and denominators. Do not count suppressed observations as solved.
- R02: make each close event refer to a durable, scoped conclusion and explicit premises (contract, versions, evidence and revalidation conditions); no_signal is not a proof of equivalence. Reconcile this with the v0.1 record schema before starting.
- R03: record human attention by role and task, including operator preparation, independent acceptance, adjudication, triage, manual comparator effort and maintenance. Record one-time setup separately from recurring work; report both end-to-end and recurring totals. Distinguish missing measurements from zero; use non-overlapping human person-minutes.
- R04: enforce both directions of failure_category/is_failure_trace consistency.
- R05: retain executable regression tests for schemas and validator; check run-level references and budgets outside record validation.
- R06: owner selects the public research license before inviting reuse/redistribution.

## Candidate targets and environment

- org.apache.commons:commons-csv:1.14.1; release source commit e14ef86d34211f9d1b9b6040c5f6dbafc93ba907 (https://apache.googlesource.com/commons-csv/+/refs/tags/rel/commons-csv-1.14.1).
- com.opencsv:opencsv:5.12.0; release https://sourceforge.net/projects/opencsv/files/opencsv/5.12.0/ and https://central.sonatype.com/artifact/com.opencsv/opencsv/5.12.0. Exact source commit: pending verification.
- Both target projects publish Apache-2.0 licensing information. Check LICENSE/NOTICE and transitive dependencies before redistributing any artifacts.
- Java 21, Maven 3.9.x, Python 3 for fixture preparation. Freeze exact vendor/version, OS, locale, timezone, runtime dependency tree and SHA-256 for every resolved runtime artifact, source archive, contract, runner and public fixture. Do not start the controlled run until these are recorded. No target binary has been downloaded or tested in this checkpoint.

## Proposed authorized contract C0

Parse UTF-8 CSV supplied as a JSON string. Input is a nonempty sequence of records with comma separators, double-quote enclosure, doubled quotes for a literal quote, LF or CRLF record terminators, and no header. Preserve field order, record order, spaces and Unicode code points exactly; empty fields are empty strings, not null. A final record terminator does not add a record. Initially admit only well-formed input with at least one field in every record; blank records, BOM, malformed quoting, null policies and embedded newline behavior are held as explicit contract-extension questions, not automatically classified as defects. No silent trimming, Unicode normalization or exception-message normalization. Any expansion of the contract must be versioned and equally available to both arms before evaluation.

Use direct record-level comparison against independent expected outcomes, not one library as an oracle. Preserve observed rows, exception classes/messages and adapter configuration even when later rules classify a difference as irrelevant. Implementation errors or setup failures must not be labeled behavioral findings.

## Round 0 preparation

Generate the public 36-case happy-path cross product of six distinct literal field values (plain ASCII, a number represented as text, a field with spaces, Japanese text, an accented character and a punctuation-containing unquoted field). All fixtures have two nonempty fields, one LF-terminated record, and explicitly constructed expected rows. No learned rules. The fixture generator is not the parser oracle for future adversarial cases. Archive all observations, including setup failures; do not drop disagreements to make the suite green.

## Controlled rounds

- Run independent baseline and Morphogenesis arms with the same model/version, authorized contract, target/runner digests, initial fixture set, outer structural limits, blind evaluation and tool access. Freeze prompts and seeds where available; no cross-arm access.
- Use up to 20 genuinely new cases per round and at most two follow-up rounds per diff node as in PLAN.md. Reserve five outer round opportunities; a stopped node remains stopped unless a recorded trigger occurs. Record unused opportunities.
- Before R1, freeze a repeated public challenge cohort containing independently verified observations and negative controls; replay the same raw cohort at each round without charging it as newly generated cases. Keep the challenge distinct from natural discovery. Report the fixed-cohort and natural-opportunity denominators separately.
- Freeze inherited rules and both arms' outputs at R3. In the isolated operator environment, use five eligible, independently checked blind adapter mutations and an unmutated control; do not expose identities, patches or labels to either investigator. Freeze both arms' subsequent outputs before unsealing. Do not use this public file or chat as a sealed label store.
- Score frozen-suite raw detection, post-normalizer detection, newly discovered violations after exploration, and clean-control false positives separately. Record distinct defects and eligible denominators; use undefined for zero denominators. A decrease in AI involvement with a decrease in verified coverage or accuracy is not healthy collapse.
- Human attention: use start/end or elapsed active time, role, task, arm, round and one-time/recurring category; avoid double counting concurrent activities. Capture direct manual comparator time on matched scope. Tokens are telemetry.
- Apply existing stop/suspend conditions. Do not treat a setup failure as a controlled run or a green suite as proof of correctness.

## Readiness checklist

- [ ] Review gates R01–R05 resolved or explicitly documented with equivalent pre-run checks; license decision recorded.
- [ ] Exact OpenCSV source commit and all runtime artifact hashes verified.
- [ ] Runner built, independent expected outcomes checked, public Round 0 actually executed and archived.
- [ ] Case contract, fixed challenge, comparison and scoring procedure frozen.
- [ ] Both arm prompts/model, run budgets, operational metric definitions and operator measurement procedure frozen.
- [ ] Independent operator prepares sealed mutations and clean control outside agent access.
- [ ] Immutable manifests and run directories prepared.

Only then begin a controlled run. This file contains no measurements, blind labels, synthetic evolution events or evidence of experimental success. Root JSONL files must remain empty.
