# MOR-MS008D report — offline correction and activation preflight

## Latest status — exploratory feedback loop stopped at call cap

Two exploratory feedback boundaries completed: E1 without knowledge and E2 with a knowledge-labeled payload. The 16-call generation cap is exhausted, so no more provider calls will be made in this run. The 55,000-token output ceiling was used for all continuation calls; no repeated low-cap truncation calls were made. The original 12,000-token E1 evolution response that ended with `MAX_TOKENS` remains as an incomplete attempt and was completed once through the saved-partial continuation path.

**Observed outcomes:** E1 predictions matched 3/4 adapter judgments (one false pass on OpenCSV E1-1); E2 matched 4/4, with the worker explicitly citing inherited knowledge. Both Java runs repeated byte-identically. E2 OpenCSV E2-1 violated C0 in execution; E2-2 passed on both implementations. These are small exploratory observations, not causal evidence.

**Material integrity finding:** the E2 worker record says `published-v01`, but the archived E2 request contains the full evolution/introspection material, including a superseded draft, `KE-HYP-001`, and operational/budget notes. The candidate publication was assembled from complete evolution responses rather than a worker-only extraction. Therefore E2 does not isolate curated domain knowledge; its four correct predictions cannot be attributed to the intended compact publication. This discrepancy is preserved in `runs/20261219T100915Z-v2/publication-audit.json`; the original request and worker result remain unchanged. The final E2 PUBLISH is a candidate disposition only; no subsequent worker consumed it.

Rate-based estimate across completed responses is **$1.026657 / JPY 205.33** at the recorded planning FX. A prior interrupted request retains an unknown-completion reservation of **$0.1100805 / JPY 22.02**, making total planning exposure JPY 227.35. Actual billing, cached input tokens and human attention are **UNKNOWN**. Full case-level denominators and limits are recorded in `runs/20261219T100915Z-v2/feedback-boundaries.json`.

## Status

Offline scoring correction and executable-loop preparation are complete. No paid API call or model generation occurred. The paid exploratory loop is **NOT_RUN**, pending owner authorization for a JPY 500 hard cap. The repo branch was `exp/exp01-csv-preregistration` at start `b02a0a64358aee71fab43feef0b9974ec714a8cf`.

## Historical scoring correction

**OBSERVED:** Arm B's MS007C raw prediction response places OpenCSV in column 1 and Commons CSV in column 2. The earlier scoring assumed Commons then OpenCSV and reversed the two N1 labels. Java shows Commons N1 passes and OpenCSV N1 fails. Corrected B is **8/16 correct, 8 UNKNOWN, 0 incorrect**; original archived score was 7/16 correct, 8 UNKNOWN, 1 false fail. The corrected canonical vector is `UFUPUPUUPPUPUUPP`.

The other MS007C prediction mappings and review mappings were checked from their table headers. All are Commons then OpenCSV; C2 review maps adapter names per row. In MS007B, parseable scored tables likewise identify their adapters, including explicit adapter rows in B/C2/C3 reviews. MS007B A prediction lacks a unique table mapping; its prior manually coded canonical-order vector remains legacy/UNVERIFIED. No other reversed explicit mapping was found.

The original score file, historical coding, MS008A report/matrix, and manifests remain untouched. The additive record `corrected_scores.json` includes all MS007C prediction vectors; review scores are carried over unchanged. This invalidates the specific MS008A claim that C1/C3 and B comparison was based on a fully correct historical B score, but does not change C1/C3 labels or their observed equality. Any comparison involving B must use this correction.

## Cost semantics

MS007C archived responses total 31,492 prompt tokens, 67,037 reasoning tokens and 27,911 visible output tokens. The archived rate-based estimate sums to **$0.759348**. Cached input tokens, actual billed charges and human attention are not present in archived evidence and remain UNKNOWN. The owner reports a lower billed amount; caching is an unverified hypothesis. Token use is overhead measurement, never a substitute for billing.

## Feedback-loop readiness

`feedback_corpus.json` points to and hashes public evidence for successful and failed runs, contradictory predictions, abstentions, rejected/generalized claims, truncation, failed dispatch and resource limits. It separates observation from hypothesis. Two exploratory tasks are frozen in `tasks.json`; they are explicitly development tasks, not blind cases. `execute_loop.py` uses fresh stateless Gemini Helium HIGH requests, a local deterministic Java replay, separate worker/evolution/introspection calls, append-only attempts, a maximum of three evolution cycles per batch, evidence-path-gated continuation, and an estimated-rate fuse at ¥400 with a ¥500 outer cap. Publication is exploratory and provenance-path validation does not establish semantic truth.

No feedback boundary has run yet, so there are no emergent knowledge changes, transfer observations, improvements or regressions to report. MS008B/C remain pending and their holdout materials were not read or used. No independent evaluator or blind custody is established for MS008D.

## Validation

Passed: 5 adapter-aware scoring tests including reordered headers, ambiguous/duplicate mappings and additive score preservation; MS008A validator and historical manifests; Python syntax compilation; evidence references/digests; `git diff --check`. No MS007 result was modified.

## Authorization needed

Authorize a total **JPY 500 maximum** for MS008D exploratory use of Gemini Helium HIGH, with a rate-based stop at JPY 400, at most 16 generation calls, 12,000 output tokens per call ceiling, and stop on unknown model/config, evidence-integrity failure or resource exhaustion. This authorization would cover two feedback boundaries and any permitted bounded introspection cycles. If actual billing data becomes available, record it separately; it is not required to proceed under the token-based safety fuse.

## Post-authorization update — first execution attempt

The owner approved the JPY 500 cap. Gemini Helium HIGH returned four successful generation responses during `runs/20261219T100915Z-netretry1`; the local C0 Java runner was repeated twice for E1 and produced byte-identical output. Usage was 19,779 input, 17,079 reasoning, and 11,153 visible output tokens; cached input unavailable; rate-based estimate USD 0.2414085 / JPY 48.2817; actual billing and human attention UNKNOWN.

This attempt is **SUSPENDED / setup-incomplete**, not a valid completed feedback boundary. The worker prompt omitted the literal C0 contract and adapter IDs. The worker explicitly flagged the missing context. The evolution model proposed a candidate, then introspection chose SUSPEND and named an available MS007C raw-output file for further verification. No knowledge was published, no E2 task ran, and no performance result is claimed. The preserved attempt, requests, raw responses, Java outputs, decision, and manifest are under `runs/20261219T100915Z-netretry1/`.

Protocol v2 supplies exact C0 and adapter IDs, corrects the E1 title, adds the setup failure and SUSPEND decision to the public development corpus, and freezes task/prompt/corpus hashes in `protocol-v2/lock.json`. It does not reinterpret or reuse the incomplete attempt as a successful task. The cumulative budget ledger carries estimates and reservations forward across all attempts.

## Post-authorization update — v2 output interruption

The frozen v2 worker received literal C0 and both adapter IDs. E1 completed prediction, feedback, and two byte-identical Java executions. The evolution response exhausted its 12,000 output-token ceiling (`MAX_TOKENS`); it was not treated as complete or sent to introspection. One introspection request was then interrupted locally before a response. Provider completion and billing for that request remain UNKNOWN; its USD 0.1100805 worst-case reservation remains in the shared fuse. The v2 attempt used four generation requests, three complete responses, and four successful count-token requests. Cumulative completed-response estimate is USD 0.405900 (JPY 81.18); including the open reservation, planning exposure is about JPY 103.20. The call attempt count is 8/16; at most 8 remain.

Following the owner's direction, the continuation path will use one 55,000-token output ceiling, with the existing rate fuse and shared JPY 500 authorization; no smaller-token truncation/retry will be used. The interrupted response, request, reservation, and exit 130 are preserved. A continuation may use the partial response as explicitly incomplete input, but cannot publish it without complete evolution and introspection records.

## Post-authorization update — 55k continuation and local parser correction

The owner explicitly directed that lower output caps not be used to force truncation followed by retries. The resumed requests therefore use the frozen 55,000-token maximum output ceiling; the script refuses generation if it cannot reserve that full ceiling under the JPY 400 rate fuse. The v2 truncated evolution response and interrupted request remain preserved and are not replayed. The separate introspection request was already completed and is reused.

Two continuation requests completed with finish reason `STOP`: evolution continuation used 14,360 input, 3,186 reasoning and 3,935 visible output tokens (rate estimate $0.0749475); introspection used 13,136 input, 2,908 reasoning and 1,452 visible output tokens ($0.052404). Cumulative completed-response estimate is $0.5332515 / JPY 106.6503, with the prior interrupted request reservation of $0.1100805 / JPY 22.0161 still open. Actual billed charges, cached tokens and human attention remain UNKNOWN. Ten of sixteen generation attempts have been used.

The introspection requested inspection of public `MS007C/N1`. The file exists, contains eight JSONL records and has SHA256 `30a90acf0925bf92a95e0d9c45c96285bf0380db650b6eb90725e92a633f1d4a`. N1 input is `r61,"blue sky"\r\n`; Commons CSV returned `[["r61", "blue sky"]]`, while OpenCSV threw `CsvMalformedLineException` with an unterminated quoted-field message. This differs from E1-1 input `r91,"blue sky"\r\n` in record identifier and establishes a repeated raw-equality discrepancy with matching quoted-field shape, but does not establish a shared parser root cause. The complete file and hash are retained as retrieved evidence in the resumed run.

The first local resume process then failed to parse the model's labeled `Expected check:` and `Existing public evidence path:` fields. It made no API calls and is preserved as a runner error. The parser now recognizes these observed labels; regression tests cover the exact response. No knowledge publication or E2 task has occurred yet. The next approved step is bounded evolution on the retrieved evidence, followed by fresh E2 only if the evolution/introspection decision and remaining budget allow it.

A second local resume attempt also stopped before any provider request because the introspection labels were Markdown bold (`**Expected check:**`, `**Existing public evidence path:**`), which the first parser fix did not cover. The process consumed no generation or count-token calls; the parser now accepts the observed Markdown form and has a regression test. Both local failures remain separately recorded.

The E2 evolution model's final introspection chose PUBLISH for a new candidate, but the generation-call cap was reached immediately afterward; no E3 worker observed that candidate. A further code-level audit caught the publication assembly defect before any additional API call. The runner previously passed concatenated evolution responses as active worker knowledge. Its future publication path now extracts only the explicit `published_worker_entries` JSON block and fails closed when no such block exists. Offline regression tests cover this boundary. This code correction does not rewrite the E2 request or repair its attribution.
