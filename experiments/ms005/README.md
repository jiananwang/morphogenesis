# MOR-MS005 · First Evolution Pilot

**Run ID:** `ms005-helium-high-20261218T225815Z`\
**Branch:** `exp/exp01-csv-preregistration`\
**Starting commit:** `39b88adf5e413b5354669a76595dd2fdac47787f`\
**Disposition:** exploratory pilot stopped during Round 1 after investigator B exhausted one response's output-token ceiling.

This package records an exploratory A/B attempt using Gemini Helium at HIGH reasoning. It is not a controlled comparison, independent evaluation, parser correctness proof, or evidence that Morphogenesis is effective. No formal Round 1 protocol, hidden challenge, or Round 0 evidence was changed. No hidden answer or mutation was created.

## Model access and isolation

Both investigators used the Google Gemini `generateContent` API, requested model `gemini-helium`, and returned model identifier `gemini-helium`, service tier `standard`, and `thinkingLevel=HIGH`. The provider did not return a distinct immutable model build identifier. Each investigator received a separate stateless request without tools. Both received the same C0 text, 36 public Round 0 cases, two exploratory starters, and the same Java `CsvParity` batch tool. A received the ordinary investigation prompt. B received those same materials plus `LAW.md`, `ATTRACTOR.md`, and `MORPHOGENESIS.md`.

Before investigation, each arm received a random marker probe. The isolated input reader ran in a Bubblewrap namespace with only its own exact prompt mounted read-only, no network route, and no inherited environment. In both arms, the reader returned its own marker and no other marker. Recorded access logs show denied reads of the other arm's marker, repository `.git/HEAD`, operator handoff, and (during investigation) the other arm's probe result. The model API received only the text returned by that isolated reader and had no tools. This verifies the local access boundary used for this pilot; it does not establish provider-side retention or internal service isolation.

The two exploratory starters are `P1-1` and `P1-2` in `challenge.json`. They are public, visible exploratory cases and do not overlap the formal MS004 public cohort. The API calls included no MS004 operator materials, hidden labels, or other arm outputs.

## Resource use

The owner authorized a combined ceiling of USD 1.00 for this exploratory work. Each investigation request had an 18,000-token input guard, 5,500 max output tokens (including reasoning), 90-second API timeout, and no automatic retry. The Java batch timeout was 30 seconds. Both arms had identical per-request settings. There was no API-enforced cumulative per-arm quota; the custodian stopped further dispatch as soon as B returned `MAX_TOKENS`.

The five pilot API calls used 8,103 prompt tokens, 1,765 candidate tokens, and 10,766 thinking tokens (20,634 total). Estimated standard-tier cost was USD 0.106137 at USD 1.50/M input tokens and USD 7.50/M candidate plus thinking tokens. This is a rate-based estimate, not an invoice or billing-console reading. The three successful archived smoke calls add 987 input, 486 candidate, and 2,203 thinking tokens, estimated at USD 0.021648. A fourth archived smoke attempt returned HTTP 402 without usage metadata; its charge is unknown. Thus recorded successful requests total an estimated USD 0.127785, while the exact billed amount remains unknown.

Full per-request metadata, response IDs, token breakdowns, request bodies, investigator-visible prompts, model outputs, marker probes, and execution logs are retained under `trial/`, `smoke/`, and `logs/`. No API credential is included. Cost rates should be rechecked before a later run against Google's current [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing).

## Round 1 observations

* **A completed one batch:** six distinct new cases (two starters and four investigator proposals); Java executed all six. Five cases produced equal raw library outputs. One case, `P1-2` (`sku8,"nut, bolt"` followed by CRLF), produced Commons CSV rows matching the recorded expected row and an OpenCSV `CsvMalformedLineException`. The raw outputs and exception are preserved in `trial/A/r1-run/raw.jsonl`.
* The case-level expectation check used Python's CSV parser and the recorded C0-derived expected rows. It is a mechanical cross-check, not an independent semantic evaluation. The discrepancy trigger remains unisolated; do not generalize it to parser correctness.
* A proposed probing a quoted trailing backslash, doubled quotes with punctuation, unquoted escape-like sequences, and a leading `#` plus trailing backslash. A deferred embedded newlines, BOM, blank records, malformed quoting, and further punctuation combinations. Its report recommended continuing because the only discrepancy had not been isolated. This is a reasonable investigator decision in the recorded scope, not a validated stopping rule.
* **B did not execute a case batch.** Its first plan request finished with `MAX_TOKENS` after using the full 5,500 output-token allowance (430 candidate plus 5,070 thinking tokens). The returned JSON text is incomplete and preserved. It was not parsed, repaired, retried, or treated as an accepted proposal. This resource exhaustion is the stop condition for this pilot; no further model calls were made.
* No investigator produced a reusable capability that was applied again, a new deterministic verification tool, or evidence of inheritance. The existing Java runner was provided equally to both arms. B's incomplete response does not support an evolutionary judgment.
* There was no independent evaluator. Investigator judgments remain investigator claims. No hidden challenge operator was used. Human durations were not recorded, so attention totals are unknown; the owner authorized the budget and the custodian prepared and dispatched the requests.

## Reproduction and validation

From the repository root, run `experiments/ms005/reproduce_offline.sh`. It repeats local checks only and does not call the model. Exact historical API invocation commands are in `logs/*/0001/command.json`; do not replay them to reproduce this result because a rerun would be a new paid observation and the pilot stopped on resource exhaustion.

Recorded validation:

* `logs/verify/0001`: PASS. The two archived 36-row smoke responses were identical; all six A cases matched the C0 expected rows under Python's CSV parser; raw equality flags were consistent; Java replay matched the archived A output byte-for-byte; pinned Round 0 dependency hashes matched.
* `logs/ms004-staging/0001`: PASS. Round 0 manifest and licensing/research-file comparisons passed; staged arm packets remained separated.
* `logs/schema-tests/0001`: FAIL, 11 of 12 tests passed. Existing `test_schema` expected `timestamp="yesterday"` to fail, but the current `date-time` schema format was not rejected by the test validator. This pre-existing regression is disclosed, not repaired in MS005.
* The archived successful smoke responses for the same 36-row payload were identical, although provider-reported thinking-token usage differed. This supports response replay observation for that payload only; it does not establish deterministic model reasoning.

`MANIFEST.sha256` covers all files in this package except the manifest itself. Digests establish byte integrity, not correctness or truth. The Round 0 archive remains unchanged.

## Final disposition

**Exploratory pilot: PARTIAL; stop condition reached.** One arm completed an exploratory round and the other exhausted a single-call limit before execution. Preserve the discrepancy as a lead for a separately authorized follow-up, not as independently evaluated evidence. Do not continue to Round 2 from this pilot. Any later experiment needs a fresh matched allocation and cumulative budget enforcement, independent evaluation, recorded human attention, and review of the existing schema-test failure. The formal five-round experiment remains separate and unstarted.
