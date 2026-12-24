# MOR-MS004 • Controlled Round 1 preflight

**SUSPEND** pending independent review and operational receipts. No controlled
round, mutation or model invocation occurred. This is a proposed protocol
and public verification package. The exact revision is the commit containing
this manifest (`git log -1 --format=%H -- experiments/ms004/MANIFEST.sha256`).

Base 13c239eb75557d3ea5b82ec932471b994393ceaf. Merge
c44715f0c5cc821666deb04589407b8bb9de284c brings only the five licensing
changes from 985333f5fda79e8f04ab942963cfb7ec71a3e17f into the experiment.
Older readiness notes remain historical.

## Preflight checklist

| Check | Disposition and evidence |
| --- | --- |
| R06 licensing | PASS. README scope, Apache-2.0, CC BY 4.0, NOTICE and CITATION.cff match the owner revision byte for byte. |
| Round 0 | PASS. [20 checksums and Git comparisons](staging/0001/stdout.log), [offline replay](replay/0001/stdout.log) exit 0. Both 36-case executions matched the archived observations and summary. Maven has no Java tests. |
| Regression | PASS. [11 initial tests](tests/0001/stderr.log), [12 final tests](tests/0002/stderr.log) including historical stop bypass. These are synthetic checks. |
| R08 gain | Mechanical blocker resolved for audited snapshots. Final counters alone could conceal an earlier mandatory stop. Recompute every node-round boundary from evidence-linked judgments. Independent review of meaning remains mandatory. |
| R09 attention | Self-declaration alone now yields unknown totals. Require the independent receipt described in the handoff. Missing coverage blocks cost conclusions. Establish roster and collection process before R1. |
| R10 evidence | Procedure specified. Provenance, semantic review and evaluator independence are open release gates. Digests and well-formed attestations cannot prove these. |
| R11 interruption | PASS for synthetic partial output, incomplete exit, missing executable, failure and retry. Prior directories survive. No exit inferred. Revisit process supervision only if orphan writes or concurrent retries occur. |
| Public configuration | PASS for [allowlisted staging](staging/0001/stdout.log). Equal shared bytes in separate files, distinct prompts, no answer files or hidden material. Same-host directories alone offer no access control. |
| Denominators | Changed ID inventories are rejected in test_measurement. External custody and independently checked controls remain unverified. |
| Protocol | [v1 proposal and amendments](PROTOCOL.md), [limits](arms.json), [common](common.md), [ordinary](A.md), [guided](B.md), [operator handoff](OPERATOR.md). Five-round design retained. |

### Conditions for release

- [ ] Owner and independent evaluator approve this revision, including the proposed model snapshot, two-call limit, routing, control adequacy and conflict definition. Confirm model access and log effective configuration.
- [ ] Separate principals pass reciprocal access-denial checks. Confirm independent custody, blinded operator plan and role attestations. Keep receipts outside investigator workspaces.
- [ ] Independently reproduce and sign the fixed challenge observations, eligibility and controls. Freeze raw inventories and establish natural workload custody before filtering.
- [ ] Verify source archive and runtime provenance, attention coverage procedure and matched manual comparator. Record any unknown setup time explicitly.

Reassess only when receipts arrive. Actual private injection remains after
both R3 freezes. No expansion into a scheduler, authentication service or
automatic semantic judge is justified by these checks. Investigate automatic
provenance tooling only if signed checkpoint reconciliation fails. Review
cohort composition before authorization if independent verification finds
inadequate coverage. Do not adapt it to measured outcomes.

## Verify without starting an experiment

From this directory run `sha256sum -c MANIFEST.sha256`. The manifest binds
this package and the applicable schema tools, excluding itself. From the
repository root with the MS003 Python environment and MS001 tool exports,
use a fresh external scratch directory. The captured command.json files
give the original executable paths. Offline replay used the existing
Maven cache and Temurin, with PYTHON_BIN set to the validation interpreter.

```sh
scratch=$(mktemp -d)
python3 -B experiments/schemas/attempt.py "$scratch/tests" python3 -B -m unittest discover -s experiments/schemas -v
python3 -B experiments/schemas/attempt.py "$scratch/staging" python3 -B experiments/ms004/verify.py
python3 -B experiments/schemas/attempt.py "$scratch/replay" experiments/exp-01-parity-dumbbell/runs/round0-20261218T204833Z-58321b5/commands.sh
```

Use the historical tools at the base commit for historical MS003 data.
This profile tightens run checks for rounds 1–5 only. No state migration.
