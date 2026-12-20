# MOR-MS009B DeepSeek completion run

## Outcome

The frozen T1/T2 sequence reached its final Introspection boundary. The final disposition is `NO_CHANGE`. Candidate revision 2 remains provisional and was not published or applied to historical source. Evolution selected no further process change. The generic `execute_loop.py` main path was not exercised with a live unambiguous worker-entry payload, so synthetic tests do not establish publication acceptance or causal benefit.

## Provider and budget

The owner directed a DeepSeek continuation and later instructed completion. Three earlier Gemini HTTP 503 attempts remain preserved and counted with UNKNOWN completion and billing. The completion instruction expanded the generation envelope to 17 total attempts, the minimum required to preserve those failures and finish the remaining frozen roles after Evolution and Development. Arm totals were A 4 and B 13. The ¥2,000 total cap, ¥1,600 rate fuse, DeepSeek model `deepseek-flash`, 55,000 output ceiling per request and 1,000,000-token provider context were retained. No aggregate input-token ceiling applied.

Fourteen DeepSeek requests completed with HTTP 200 and finish reason `stop`. Actual billing remains UNKNOWN. The final rate-based exposure, including the prior Gemini reservations and the separately estimated DeepSeek smoke request, is recorded in `final-run-summary.json`. This is a rate estimate, not an invoice.

## T1 and T2

Each A/B prediction and review used a separate stateless request. The paired arm prompts were textually identical at both tasks. No active worker knowledge was available to either arm. The initial Evolution output and the T1 Evolution output contained no explicit worker-entry JSON payload, so the candidate's fail-closed rule retained none.

T1 and T2 predictions were frozen before deterministic Java execution. Each task was run twice for each arm. Repeats had matching hashes. The local C0 score report contains counts and case dispositions, not expected row values. T1 exact prediction scores were A 7/8 and B 8/8. T2 scores were A 7/8 and B 7/8. Since both arms received no active knowledge and identical prompt bytes, these differences do not establish an effect of the candidate mechanism.

## Candidate validation

Candidate revision 1 passed helper and synthetic wiring tests but T1 Introspection identified that it selected the first of multiple explicit payload blocks and ignored malformed payloads before a later valid block. The custodian preserved revision 1 and made revision 2 as a scoped correction. Revision 2 requires one unambiguous, non-empty worker payload, rejects malformed or competing payloads, and retains prior active knowledge on rejection. It passed network-disabled Docker synthetic checks covering valid, missing, empty, wrong-shape, malformed and competing blocks, retention, prompt assembly, archive ordering and digest wiring.

The Docker test container mounted only the candidate source and public synthetic tests. It had no network, credentials, answers, repository root or Docker socket. Candidate source was never run on the host. The test does not exercise the generic `main()` publication path.

## Regression and material handling

The unfiltered 28-test suite failed in this Windows worktree because CRLF conversions broke frozen file hashes and the Python default encoding caused a GBK decoding error. That run included an existing filename-only `rglob` check under the MS008C path and opened no MS008C file. A sparse LF worktree excluded `experiments/ms008c`. The MS008D scoring and MS009 preflight suites then passed 19 tests. The MS008A module was excluded because its import requires a module from the excluded MS008C tree. Public package hashes and frozen commitments matched canonical Git object bytes.

Expected C0 rows were used only in the local scorer after predictions were frozen. They were absent from all model prompts and candidate containers. The materials are public, so this run makes no blind or hidden-holdout claim.

PR #1 was not merged. No MS008C file contents were read.

See `MANIFEST.sha256` for hashes of all run artifacts except the manifest itself.
