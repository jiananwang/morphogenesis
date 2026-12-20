# Exploratory working knowledge v1 (development only)

# Completed Independent Knowledge Evolution Decision — Cycle 1

This completes the truncated prior response without repeating its synthesis or treating it as accepted.

## 1. Critical Amendments to the Prior Incomplete Draft

1. **Tighten `KE-CSV-001` anti-anchoring wording:** The draft cautioned specifically on "quoted fields and CRLF terminators (or trailing quoted fields)," omitting the other confounded differences (`"blue sky"` internal space vs `"r,92"` internal comma; unknown wrapper config/invocation). Corrected below to list all confounded dimensions evenly.
2. **Qualify Round 0 coverage:** `OBS-PASS-ROUND0` confirms 36/36 happy-path passes, but raw Round 0 inputs are absent here; it refutes blanket happy-path failure, **not** failure on quoted+CRLF inputs.
3. **Add missing V2 operational observations:** The prior draft omitted `OBS-MS008D-V2-EVOLUTION-TRUNCATION` (`MAX_TOKENS` at 12,000 cap; partial output excluded from publication/introspection) and `OBS-MS008D-V2-INTROSPECTION-INTERRUPTED` (local client interrupt; completion/billing unknown, max reservation retained).
4. **Separate non-causal scope from governance:** `KE-PROC-001` is strictly a representation/workflow recommendation for future candidate artifacts and dispatch hygiene; it does **not** alter frozen `C0`, research laws, archived evidence, evaluation criteria, or resource limits.
5. **Preserve epistemic rules:** Worker delivery ≠ verified consumption; observational post-publication changes ≠ causal proof of knowledge benefit.

---

## 2. Complete Candidate Proposal (`v0.1.0-candidate`)

```json
{
  "proposal_id": "MS008D-KE-CYCLE1-PROP-001-REV1",
  "knowledge_version": "0.1.0-candidate",
  "supersedes": null,
  "prior_incomplete_ref": "MS008D-KE-CYCLE1-PROP-001 (truncated; not accepted as-is)",
  "cycle": 1,
  "causal_rule_status": "DEFERRED_UNDETERMINED",
  "invariants_preserved": {
    "c0_modified": false,
    "research_laws_modified": false,
    "archived_evidence_modified": false,
    "evaluation_criteria_modified": false,
    "resource_limits_modified": false,
    "holdout_accessed": false,
    "delivery_equated_with_consumption": false,
    "observation_equated_with_causal_proof": false
  },
  "entries": [
    {
      "id": "KE-CSV-001",
      "audience": "task_worker",
      "kind": "observation_with_bounded_caution",
      "status": "candidate",
      "statement": {
        "observations": [
          "MS008D-E1/E1-1 (input \"r91,\\\"blue sky\\\"\\r\\n\", C0 expected [[\"r91\",\"blue sky\"]]): commons_csv_1_14_1 returned [[\"r91\",\"blue sky\"]]; opencsv_5_12_0 threw com.opencsv.exceptions.CsvMalformedLineException (\"Unterminated quoted field at end of CSV line. Beginning of lost text: [\\\"blue sky\\\"\\r\\n]\").",
          "MS008D-E1/E1-2 (input \"\\\"r,92\\\",blue\\n\", C0 expected [[\"r,92\",\"blue\"]]): both adapters returned [[\"r,92\",\"blue\"]] (raw_equal: true).",
          "OBS-FAIL-MS007C-OPENCSV-N1: opencsv_5_12_0 threw CsvMalformedLineException on N1 while commons_csv_1_14_1 returned the C0 row (raw N1 input absent here; equivalence to E1-1 unestablished).",
          "OBS-PASS-ROUND0: both adapters passed all 36 public happy-path Round 0 cases (raw input shapes absent here)."
        ],
        "interpretation": "Well-formedness under C0 does not guarantee C0-compliant output from opencsv_5_12_0 under the MS008D-E1 runner; E1-1 and E1-2 differ simultaneously in terminator (CRLF vs LF), quoted-field position (final vs first), field content (space vs comma), and unquoted neighbor position, leaving root cause undetermined.",
        "bounded_caution": "When exact adapter wrapper source/config is absent, do NOT predict C0-compliant behavior for opencsv_5_12_0 solely from 'standard CSV defaults', especially on unverified quoted-field or CRLF cases. Flag risk/uncertainty without asserting a blanket failure rule for quoted fields or happy-path inputs.",
        "non_claims": [
          "Does NOT identify CRLF, trailing quote position, space-in-quotes, or wrapper config as the proven cause.",
          "Does NOT equate MS007C N1 with MS008D-E1 E1-1.",
          "Does NOT establish universal compliance of commons_csv_1_14_1."
        ]
      },
      "evidence": [
        "MS008D-E1 deterministic java_output (E1-1, E1-2)",
        "OBS-FAIL-MS007C-OPENCSV-N1 (experiments/ms007c/gemini-resume/runs/0001/java/raw.jsonl; sha256: 30a90acf0925bf92a95e0d9c45c96285bf0380db650b6eb90725e92a633f1d4a)",
        "OBS-PASS-ROUND0 (experiments/exp-01-parity-dumbbell/runs/round0-20261218T204833Z-58321b5/summary.json; sha256: f5aa7b837c523759dcb2fa40d4eb116ebdd4120eb9935036853c11daa5da2f82)"
      ],
      "scope": "Pre-execution prediction and post-execution analysis for commons_csv_1_14_1 and opencsv_5_12_0 on initial well-formed C0 inputs.",
      "preconditions": [
        "Task evaluates well-formed C0 CSV inputs against commons_csv_1_14_1 and/or opencsv_5_12_0.",
        "Exact adapter wrapper configuration is omitted or matches the MS008D-E1 runner."
      ],
      "exceptions": [
        "Re-evaluate rather than apply blindly if exact adapter wrapper source/config is provided and differs from the MS008D-E1 runner.",
        "Out of scope for C0 open extensions (blank records, BOM, malformed quoting, null policy, embedded newlines) without separate evidence."
      ],
      "known_harms": [
        "False-fail drift: workers may over-predict CsvMalformedLineException on passing opencsv_5_12_0 inputs.",
        "Abstention inflation: workers may overuse UNKNOWN judgments (cf. OBS-C2-UNKNOWN).",
        "Causal anchoring: workers may cite CRLF as proven despite non_claims."
      ],
      "validation": [
        "Run isolating cases on the same Java runner: (1) r91,\"blue sky\"\\n, (2) \"r,92\",blue\\r\\n, (3) r91,\"bluesky\"\\r\\n, (4) r91,\"blue sky\".",
        "Inspect public Java output for N1 raw input and both adapters' wrapper source/config.",
        "Track prediction outcomes and explicit worker citation/consumption separately on subsequent independent dev tasks (without treating delivery as consumption or correlation as proof)."
      ],
      "rollback_criteria": [
        "Demote/retire if wrapper inspection or isolating runs show E1-1 came from a non-applicable or corrected runner-specific defect.",
        "Demote/split if false-fails or uncalibrated UNKNOWNs outweigh prevented false-passes on subsequent dev tasks.",
        "Revise wording immediately if workers treat KE-CSV-001 as a proven causal rule."
      ]
    },
    {
      "id": "KE-HYP-001",
      "audience": "evolution_and_verification_planner_only",
      "kind": "hypothesis_ledger",
      "status": "unverified_do_not_expose_as_fact",
      "hypotheses": [
        "H-OPENCSV-CRLF-CLOSEQUOTE: Closing double-quote immediately followed by CRLF triggers CsvMalformedLineException.",
        "H-OPENCSV-FINAL-QUOTED: Quoted field in final record position triggers failure regardless of LF vs CRLF.",
        "H-OPENCSV-QUOTED-CONTENT: Internal field content (e.g., space inside quotes) triggers failure under runner/parser behavior.",
        "H-OPENCSV-WRAPPER-CONFIG: Runner wrapper reader/line-splitting or parser/escape options cause failure independent of library defaults.",
        "H-OPENCSV-INTERACTION: Failure requires a combination of two or more of the above features."
      ],
      "evidence": [
        "MS008D-E1 deterministic java_output (E1-1 vs E1-2 confounders)"
      ],
      "scope": "Internal planning of discriminating verification probes; excluded from worker factual knowledge.",
      "preconditions": [
        "Root cause of opencsv_5_12_0 E1-1 remains undetermined."
      ],
      "exceptions": [
        "Do not assert any entry to workers as an empirical rule or use it directly to score worker predictions."
      ],
      "known_harms": [
        "Premature narrowing if probes test only one favored hypothesis (e.g., CRLF alone).",
        "Leakage into worker prompts causing ungrounded causal explanations."
      ],
      "validation": [
        "Discriminating 2x2x2-style minimal pairs on the same Java runner plus inspection of adapter wrapper code."
      ],
      "rollback_criteria": [
        "Retire each refuted hypothesis upon counterexample; retire or archive ledger once isolating runs and wrapper inspection resolve the mechanism (promoting only verified facts as a new versioned candidate)."
      ]
    },
    {
      "id": "KE-PROC-001",
      "audience": "knowledge_pipeline_and_harness_notes",
      "kind": "representation_hygiene_recommendation",
      "status": "candidate_non_normative",
      "recommendations": [
        "Separate observation / interpretation / hypothesis / non_claims structurally in published knowledge.",
        "Key predictions and scoring explicitly by adapter_id (commons_csv_1_14_1, opencsv_5_12_0), not column position (addresses OBS-SCORING-DEFECT).",
        "Enforce a setup-completeness check requiring literal C0 contract and adapter IDs before worker dispatch; exclude incomplete runs from feedback pooling (addresses OBS-MS008D-V1-CONTEXT-FAILURE).",
        "Keep evolution/worker outputs concise and schema-bounded; never backfill MAX_TOKENS truncations or drop interrupted/failed traces (addresses OBS-OUTPUT-TRUNCATION, OBS-FAILED-ATTEMPT, OBS-MS008D-V2-EVOLUTION-TRUNCATION, OBS-MS008D-V2-INTROSPECTION-INTERRUPTED)."
      ],
      "evidence": [
        "OBS-SCORING-DEFECT (experiments/ms008d/mapping_audit.json; sha256: 73d5b42097966895f52e147764f10aff15de4381712e38cb7068180e1f5fec52; corrected_scores.json; sha256: 1be6b25138bc33c7ef556a48964afe27240fe77932b68e8a49d2c2e883ca133f)",
        "OBS-MS008D-V1-CONTEXT-FAILURE (experiments/ms008d/runs/20261219T100915Z-netretry1/attempt-summary.json; sha256: ee4a5e1b0f7c4e9f10a8791eed0d51c28083847262071fccaac39bbda64e20c1)",
        "OBS-OUTPUT-TRUNCATION (experiments/ms007b/pilot/fresh/C2/predict/result.json; sha256: de47af7707acdbf5c81b6e0d238d04dbd98654e6c239e0e5929ada122fa7bdc5)",
        "OBS-FAILED-ATTEMPT (experiments/ms007c/gemini-resume/dispatch/0001/exit.txt; sha256: 4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865)",
        "OBS-MS008D-V2-EVOLUTION-TRUNCATION (experiments/ms008d/runs/20261219T100915Z-v2/calls/03-knowledge-evolution/usage.json; sha256: 733d56b1b425a199dcd335b0439a0096945049f36f10dbd36791f48d0e8ec3f5)",
        "OBS-MS008D-V2-INTROSPECTION-INTERRUPTED (experiments/ms008d/runs/20261219T100915Z-v2/calls/04-evolution-introspection/reservation.json; sha256: 1282750c874e857052a655264ca74c7e6a02f40d47375a80ceb730b6d4d693df)"
      ],
      "scope": "Knowledge packaging, serialization, and dispatch/scoring hygiene only; not domain CSV rules.",
      "preconditions": [
        "Human/governance adoption without altering frozen evaluation criteria or resource limits."
      ],
      "exceptions": [
        "Does not retroactively overwrite archived scores, partial outputs, or ledger reservations (add corrected views additively)."
      ],
      "known_harms": [
        "Over-rigid conciseness constraints could omit nuanced caveats or counterexamples.",
        "Added adapter-ID schema checks require parser updates in legacy scripts."
      ],
      "validation": [
        "Audit next evolution/worker run for zero positional adapter swaps, literal C0+adapter presence, and complete non-truncated JSON/decision output."
      ],
      "rollback_criteria": [
        "Revise schema/prompt structure if truncations persist, caveats are lost, or checks block valid evidence capture."
      ]
    }
  ]
}
```

## 3. Explicitly Excluded / Unpromoted Items

- **Causal root-cause claim for `opencsv_5_12_0`:** Deferred (confounded evidence; wrapper code missing).
- **`OBS-REJECTED-EXACT-SHAPE`:** Not promoted as a rigid rule (observed C2 position only; risks false-pass blind spots and inflated `UNKNOWN`s per `OBS-C2-UNKNOWN`).
- **`OBS-MS008D-V1-EVOLUTION-SUSPEND`:** Preserved as historical protocol tension (ref: `experiments/ms008d/runs/20261219T100915Z-netretry1/evolution/MS008D-E1/cycle-1/disposition.json`, sha256: `5e599821268fc9be2d1d8cbac7ab19e15c19680215012efdf4e6dd8000aaec39`), not relabeled `CONTINUE`.
- **`OBS-BUDGET-STOP-CONTEXT` & `HYP-CACHE-LOWER-BILL`:** Retained as non-domain billing context; unverified hypothesis absent invoice/cache export.
- **`OBS-MS008D-V1-CONTEXT-FAILURE`:** Excluded from valid task feedback pooling.

Evolution disposition: CANDIDATE

### Reassessment of Requested Check (`experiments/ms007c/gemini-resume/runs/0001/java/raw.jsonl`)

**Resource & Cap Check:** `after_this_cycle_calls = 4` equals `fresh_E2_boundary_calls_reserved = 4`. Additional evolution cycles would displace the frozen E2 feedback boundary; `CONTINUE` is disallowed.

#### 1. Direct Evidence Comparison (`observation`)
- **`N1` vs. `E1-1` (exact failure replication):**
  - `N1`: `"r61,\"blue sky\"\r\n"` → `commons_csv_1_14_1` returned `[["r61","blue sky"]]`; `opencsv_5_12_0` threw `com.opencsv.exceptions.CsvMalformedLineException`: `"Unterminated quoted field at end of CSV line. Beginning of lost text: [\"blue sky\"\r\n]"` (`raw_equal: false`).
  - `E1-1`: `"r91,\"blue sky\"\r\n"` → identical adapter outcomes, exception class, and lost-text message.
- **Passing minimal contrasts in `raw.jsonl` (all `raw_equal: true`, C0-compliant on both adapters):**
  - `N2`: `"\"r,62\",blue\r\n"` → quoted first field + CRLF terminator + unquoted final field **passed** (`[["r,62","blue"]]`).
  - `N3`: `"r63,\"blue sky\"\n"` → identical `"blue sky"` final quoted field shape as `N1`/`E1-1`, with **LF instead of CRLF**, **passed** (`[["r63","blue sky"]]`).
  - `N4`: `"r64,\"b\"\"e\""` → final quoted field with doubled quote and **no trailing terminator** **passed** (`[["r64","b\"e"]]`).
  - `N5`–`N8`: unquoted fields with LF (`0042`, `C:\tools!`, `Łódź`, `a-b_!`) all **passed**.
- **Comparison note:** `E1-2` (`"\"r,92\",blue\n"`) shares `N2`'s quoted-first-field shape (with LF).

#### 2. Hypothesis Update (`interpretation` vs. `hypothesis`, non-causal)
- **`H-OPENCSV-FINAL-QUOTED` (final quoted field alone fails): REFUTED** by `N3` and `N4`.
- **`H-OPENCSV-QUOTED-CONTENT` (`"blue sky"` / space in quotes alone fails): REFUTED as a standalone sufficient cause** by `N3` (remains open only as a possible co-factor with closing-quote + CRLF).
- **CRLF-alone failure (implied risk in prior `KE-CSV-001` wording): REFUTED** by `N2`.
- **`H-OPENCSV-CRLF-CLOSEQUOTE` (closing `"` immediately followed by `\r\n`): UNREFUTED / NARROWED — NOT causally proven.** Both failing cases (`N1`, `E1-1`) share this exact ending and show `\r\n` inside the exception's lost-text payload, while `N2` (CRLF after unquoted field), `N3` (LF after closing quote), and `N4` (EOF after closing quote) all pass.
- **`H-OPENCSV-WRAPPER-CONFIG` & `H-OPENCSV-INTERACTION`: STILL OPEN.** Adapter wrapper source/config is absent, no no-space closing-quote+CRLF probe (e.g., `r91,"bluesky"\r\n`) is in public evidence, and equivalence of MS007C vs. MS008D-E1 runner configs is unverified directly.

#### 3. Disposition & Rationale
- **Evolution disposition: `PUBLISH`** (standalone worker-facing candidate delta `MS008D-KE-CYCLE2-PROP-001`, `knowledge_version: 0.2.0-candidate`).
- **Why `PUBLISH` over `SUSPEND`/`DISCARD`:** Raw inspection of `raw.jsonl` directly resolved the Cycle 1 provenance gap, replicated `E1-1` on `N1`, refuted overly broad generalizations via `N2`–`N4`, and sharply lowered the Cycle 1 risks of false-fail drift and `UNKNOWN` inflation before the E2 boundary. Per Cycle 1 introspection, `KE-HYP-001` and `KE-PROC-001` are **split out** and **excluded** from the worker-facing published payload; uninspected `OBS-PASS-ROUND0` raw claims are omitted from `KE-CSV-001`.

---

#### 4. Candidate Delta (Standalone Worker-Facing Artifact)

```json
{
  "proposal_id": "MS008D-KE-CYCLE2-PROP-001",
  "knowledge_version": "0.2.0-candidate",
  "supersedes_candidate": "MS008D-KE-CYCLE1-PROP-001-REV1 (unpublished)",
  "cycle": 2,
  "disposition": "PUBLISH",
  "invariants_preserved": {
    "c0_modified": false,
    "research_laws_modified": false,
    "archived_evidence_modified": false,
    "evaluation_criteria_modified": false,
    "resource_limits_modified": false,
    "holdout_accessed": false,
    "delivery_equated_with_consumption": false,
    "observation_equated_with_causal_proof": false
  },
  "published_worker_entries": [
    {
      "id": "KE-CSV-001",
      "audience": "task_worker",
      "kind": "observation_with_bounded_caution",
      "status": "candidate_for_publish",
      "observations": [
        "FAIL (MS008D-E1/E1-1: \"r91,\\\"blue sky\\\"\\r\\n\"; MS007C/N1: \"r61,\\\"blue sky\\\"\\r\\n\"): commons_csv_1_14_1 returned C0 rows; opencsv_5_12_0 threw com.opencsv.exceptions.CsvMalformedLineException (\"Unterminated quoted field at end of CSV line. Beginning of lost text: [\\\"blue sky\\\"\\r\\n]\").",
        "PASS (both adapters, raw_equal: true): MS007C/N2 (\"\\\"r,62\\\",blue\\r\\n\"), MS007C/N3 (\"r63,\\\"blue sky\\\"\\n\"), MS007C/N4 (\"r64,\\\"b\\\"\\\"e\\\"\"), MS008D-E1/E1-2 (\"\\\"r,92\\\",blue\\n\"), and unquoted LF cases MS007C/N5–N8 (0042, C:\\tools!, Łódź, a-b_!)."
      ],
      "counterexamples_and_boundaries": [
        "CRLF alone does NOT force opencsv_5_12_0 failure: N2 (quoted first field + CRLF, unquoted final field) passed.",
        "Final quoted field or space inside quotes with LF does NOT force failure: N3 (r63,\"blue sky\"\\n) passed.",
        "Final quoted field with doubled quote and no trailing terminator does NOT force failure: N4 (r64,\"b\"\"e\") passed.",
        "Only observed failing shape in inspected public evidence: final quoted field containing \"blue sky\" immediately followed by CRLF (E1-1, N1)."
      ],
      "interpretation": "Well-formed C0 inputs are NOT guaranteed to succeed on opencsv_5_12_0 when a closing double-quote ends a record immediately before CRLF. Observed contrasts isolate the boundary away from standalone CRLF, standalone final-quoted position, or standalone space-in-quotes, without isolating whether space-in-quotes or adapter wrapper config also contributes.",
      "bounded_caution": "When exact wrapper source/config is absent, do NOT assume opencsv_5_12_0 matches C0 on inputs with a closing quote immediately before CRLF; flag high failure risk/uncertainty on that shape. Do NOT over-generalize failure to CRLF-terminated records with unquoted final fields (N2), quoted fields with LF (N3, E1-2), or final quoted fields without trailing terminator (N4).",
      "non_claims": [
        "Does NOT prove root cause inside opencsv_5_12_0 vs. runner wrapper/reader config.",
        "Does NOT rule out internal field content (e.g., space inside quotes) as a co-factor with closing-quote + CRLF.",
        "Does NOT establish universal compliance of commons_csv_1_14_1 or non-compliance on untested shapes."
      ],
      "evidence": [
        "MS008D-E1 java_output (E1-1, E1-2)",
        "experiments/ms007c/gemini-resume/runs/0001/java/raw.jsonl (N1–N8; sha256: 30a90acf0925bf92a95e0d9c45c96285bf0380db650b6eb90725e92a633f1d4a)"
      ],
      "scope": "Pre-execution prediction and post-execution review for commons_csv_1_14_1 and opencsv_5_12_0 on initial well-formed C0 inputs.",
      "preconditions": [
        "Well-formed C0 CSV input targeting commons_csv_1_14_1 and/or opencsv_5_12_0.",
        "Exact adapter wrapper source/config is omitted or matches the MS008D-E1 / MS007C Java runners."
      ],
      "exceptions": [
        "Re-evaluate if wrapper source/config is supplied and differs from the tested runners.",
        "Out of scope for C0 open extensions (blank records, BOM, malformed quoting, null policy, embedded newlines)."
      ],
      "known_harms": [
        "False-fail drift if applied beyond closing-quote + CRLF shapes (e.g., to N2/N3/N4-like inputs).",
        "Abstention inflation (UNKNOWN) if workers treat open uncertainty as blanket unpredictability.",
        "Causal anchoring if workers cite CRLF-after-quote as a proven library bug despite non_claims."
      ],
      "validation": [
        "Evaluate worker citation/consumption separately from delivery on the frozen E2 feedback boundary (do not equate outcome correlation with causal proof).",
        "Future post-E2 discriminating check: inspect wrapper source/config and test closing-quote + CRLF without space (e.g., r91,\"bluesky\"\\r\\n) and with escaped quote (e.g., r91,\"b\"\"e\"\\r\\n)."
      ],
      "rollback_criteria": [
        "Demote/retire if wrapper inspection or subsequent public Java runs show the failure is non-applicable or resolved.",
        "Demote/split if false-fails or uncalibrated UNKNOWNs outweigh prevented false-passes on E2+ dev tasks.",
        "Revise immediately if workers misstate KE-CSV-001 as proven root cause or apply it to N2/N3/N4 shapes."
      ]
    }
  ],
  "excluded_from_worker_payload": [
    "KE-HYP-001 (internal ledger updated: FINAL-QUOTED and standalone QUOTED-CONTENT refuted; CRLF-alone refuted; CRLF-CLOSEQUOTE and WRAPPER-CONFIG/INTERACTION retained unverified).",
    "KE-PROC-001 (separate non-normative pipeline/harness note: adapter-ID keying, setup-completeness gate, artifact splitting, non-truncation/trace retention).",
    "OBS-PASS-ROUND0 (raw inputs uninspected; omitted from worker-facing claims)."
  ]
}
```

Final decision: PUBLISH
