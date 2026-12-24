# MOR-MS009B current run status

## Completion state

The owner-directed DeepSeek continuation completed the frozen T1/T2 sequence. Fourteen DeepSeek calls returned HTTP 200 with finish reason `stop`. Three earlier Gemini 503 attempts remain preserved and counted, with provider completion and billing UNKNOWN. The owner’s later “continue to completion” instruction expanded the total generation envelope from 14 to 17 attempts, the minimum required to finish the remaining frozen roles. All 17 are used.

The final Introspection disposition is `NO_CHANGE`. Candidate revision 2 remains provisional and is not published or integrated into historical source. The synthetic helper and ambiguity checks pass in Docker. A live unambiguous worker-entry payload did not traverse the generic `execute_loop.py` main publication path. The evidence therefore does not establish evaluator acceptance or a causal prediction benefit.

## Resource and evaluation summary

The ¥2,000 total cap, ¥1,600 rate fuse, 55,000-token output ceiling per request and 1,000,000-token DeepSeek context remained in force. No aggregate input ceiling applied. The final rate-based exposure is about ¥413.89, including retained Gemini reservations and a separate DeepSeek smoke estimate. Actual billing is UNKNOWN.

T1 exact prediction scores were A 7/8 and B 8/8. T2 scores were A 7/8 and B 7/8. The paired prompts were textually identical, and neither arm received active knowledge in either task. These scores cannot be attributed to the candidate mechanism. Java output repeats were identical. The local C0 score record contains counts, not expected row values.

## Gates and limitations

The unfiltered 28-test suite failed in the Windows checkout because CRLF conversion broke frozen hash checks and a Python default-codepage decode failed. That run included one existing filename-only scan under the MS008C path and opened no MS008C file. A sparse LF checkout excluded the entire MS008C directory. The MS008D scoring and MS009 preflight suites passed 19 tests. The MS008A module was excluded because it imports from the excluded MS008C tree.

Candidate revisions were run only in disposable network-disabled Docker containers with read-only mounts for candidate source and public synthetic tests. No credential, evaluator answer, repository root or Docker socket was mounted. Public materials and frozen commitments were verified against canonical Git object bytes. The task and answer materials are public, so no blind or hidden-holdout claim is made.

No MS008C contents were read. PR #1 is merged on main at `a8d1bb3`; this work did not perform that merge. The dated run-level README is preserved as captured. Detailed evidence is in `runs/20261220T024230Z/`.
