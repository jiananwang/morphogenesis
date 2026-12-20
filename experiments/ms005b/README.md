# MOR-MS005B · Expanded B-arm retry

This additive package preserves the B-arm retry requested after MS005 Round 1 stopped at the local 5,500-token output cap. The original MS005 package and its manifest remain unchanged.

**Status:** B completed one exploratory batch and report with a 55,000-token request cap. No Round 2 was dispatched.  
**Remote branch base:** `386c1805ee2fd0acc37d01ece63155050af4a5f8`  
**Local starting commit:** `7098018c22b0e01cf7ce1e8ee33322da736bf674` (same tree as that remote base)  
**Run ID:** `ms005b-b-r1-expanded-20261219`

## What changed

The B plan and report requests used the same exact B-only inputs as the original attempt, HIGH reasoning, `gemini-helium`, standard service tier, and `maxOutputTokens=55000`—10 times the previous 5,500 request cap. No A-arm prompt or output was sent to B. The B plan input hash was checked against the original input. Gemini had no tools or workspace access.

This changes the resource ceiling for B while A remains at 5,500. The resulting A/B observations are not resource-matched and cannot support a causal comparison. The retry is exploratory only.

The owner-approved combined spending limit remains USD 1.00. Previously successful calls have an estimated USD 0.127785 cost; one earlier HTTP 402 had no usage metadata. This retry reserved USD 0.20 for that unmetered attempt. The 55,000-token plan and report limits each fit the remaining worst-case envelope after the plan response was received. Rates used were USD 1.50/M input and USD 7.50/M candidate plus thinking tokens. No billing console was available, so actual charges and current account quota remain unknown.

## Preserved attempts

`logs/B-R1-expanded/0001` stopped before any API request because this environment denied Bubblewrap network-namespace setup (`NETLINK_ROUTE: Operation not permitted`). `0002` preserved a second local socket-denial before the `countTokens` request left the process. Neither attempt incurred a Gemini generation call.

`0003` sent the B plan to Gemini. It returned `STOP` from `gemini-helium`, used 7,966 total tokens (2,833 input, 595 candidate, 4,538 thinking), and cost an estimated USD 0.042747. The local Java batch then completed with exit 0. The orchestration script stopped before sending a report because its input guard compared the report prompt against the original plan prompt; the generated B-only report prompt was saved and no second generation call was made in that attempt.

`0004` sent that exact saved report prompt after reconstructing and byte-checking it from B's own plan and Java observations. The response returned `STOP`, used 6,402 total tokens (4,077 input, 579 candidate, 1,746 thinking), and cost an estimated USD 0.023553. The response covered all six cases and said to continue. That is B's investigator judgment, not an independently validated stop decision.

Across the five original pilot generations, this retry's two generations and the three successful historical smoke generations, estimated successful-call costs total USD 0.194085. Including the USD 0.20 reserve for the unmetered HTTP 402 yields USD 0.394085 in known estimates plus reserve, below the approved USD 1.00 ceiling. Exact billing remains unknown.

## Round 1 observations

B proposed four additional cases and ran them with the two public exploratory starters, for six cases total. Raw results were **5 equal, 1 unequal**. The sole difference was the same `P1-2` quoted-final-field CRLF case: Commons CSV returned the expected row; OpenCSV threw `CsvMalformedLineException`. The four new B cases returned equal rows from both libraries. Full request/response metadata and raw observations are in `evidence/B-R1-expanded-03/`.

The Python CSV check in the retry script mechanically checked B's expected rows before execution. No independent evaluator reviewed those expectations or the parser discrepancy. No reusable capability was applied a second time, no deterministic tool was independently developed, and no inheritance was observed. Human attention remains unmeasured. B's report suggested a hypothesis about CRLF handling; the trigger and root cause remain unverified.

The model's `continue=true` did not authorize additional calls. This turn only resumed the interrupted B Round 1 attempt. The pilot stops here. A later round needs a newly stated, matched resource allocation and independent evaluation if comparison is intended.

## Reproduction and validation

The original isolation results are retained at `../ms005/trial/B/r1-plan/access.log`. In the resumed environment Bubblewrap could not create the network namespace, so the exact previously isolated prompt was reused by hash. A retry of the report prompt was reconstructed from B's own initial prompt, plan and local runner results, then checked byte-for-byte against the saved report input. Neither model request included tools or A-arm output.

Run `python3 -B verify.py` from this directory for local checks. It does not call Gemini. Actual command lines and exit codes for all four continuation attempts are retained under `logs/`. The initial 5,500-token `MAX_TOKENS` response remains unchanged at `../ms005/trial/B/r1-plan/result.json`.

An initial Round 0 manifest check was launched from the wrong working directory and failed on relative paths; it is preserved at `logs/original-ms005-manifest/0001`. The corrected run from `experiments/ms005` passed the archived manifest check at `logs/original-ms005-manifest/0002`.

`MANIFEST.sha256` covers this package except the manifest itself. Digests establish byte integrity, not semantic correctness.
