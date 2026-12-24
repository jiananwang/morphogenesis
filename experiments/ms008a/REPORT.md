# MS008A report — Knowledge attribution and evolution analysis

## Scope and integrity

This is an offline reconstruction from saved prompts, responses, Java output, scores and knowledge artifacts. No provider was called. No MS007 result file was edited. The case-level matrix contains 400 rows: 80 MS007B historical, 160 MS007B fresh, and 160 MS007C repeated-fresh rows. Each row represents experiment × arm × case × adapter × phase. `NOT_RUN`, partial output and `UNKNOWN` remain distinct.

Recomputed MS007B historical C0 truth is `PFPPPPPF` in case-major, adapter-minor order. The byte-identical Java replay and existing scoring output agree with the original historical score file. The MS007B fresh C2 partial coding remains explicitly partial after its output cap; C3 prediction completed, and no MS007B fresh reviews were run. MS007C outcomes and token totals agree with the saved raw responses and `scores.json`. The MS007C scores are custodian-coded and not independent.

See `judgment_matrix.csv`, `knowledge_deliveries.json`, `knowledge_units.json`, `attribution_matrix.csv` and `reconciliation.json` for the full row-level audit.

## Historical reconstruction and differences

### MS007B historical T2 prediction

| Arm | Raw two-adapter verdict string | Correct | UNKNOWN | False pass | False fail |
|---|---|---:|---:|---:|---:|
| A | `PPPPPPPP` | 6/8 | 0 | 2 | 0 |
| B | `PFP?PPPF` | 7/8 | 1 | 0 | 0 |
| C1 | `P?P???P?` | 3/8 | 5 | 0 | 0 |
| C2 | `????????` | 0/8 | 8 | 0 | 0 |
| C3 | `????????` | 0/8 | 8 | 0 | 0 |

`P/F/?` map to PASS/FAIL/UNKNOWN. There were two true violating cells, OpenCSV T2-1 and T2-4. A's two errors were false passes on those two valid quoted CRLF inputs. Its visible response says the predictions use “standard behavior” of the libraries and names default configurations, despite also noting adapter source/configuration was absent. It predicted generic OpenCSV behavior rather than the actual CsvParity adapter. This is the observed error path; no hidden reasoning is inferred.

B's single UNKNOWN was OpenCSV T2-2, a quoted non-final field with an embedded comma under CRLF. Its visible text explicitly distinguishes that shape from the prior final quoted field and says the prior reference does not resolve it. That is a defensible pre-execution uncertainty. It is compliant in the later Java run, so coverage could have been higher, but the later outcome does not make the earlier uncertainty objectively wrong.

C1 marked OpenCSV T2-1, T2-2, T2-3 and T2-4 UNKNOWN, and Commons T2-3 UNKNOWN. It cited missing adapter configuration, unreceipted historical evidence and the untested EOF condition. The two OpenCSV failures were correctly left open; three UNKNOWNs were on eventual passes. Commons T2-3 directly matched the source's Q4 gap. The other compliant OpenCSV cases were analogical opportunities, not established outcomes before execution.

C2 marked all eight cells UNKNOWN. Relative to C1, the three added UNKNOWNs were Commons T2-1, T2-2 and T2-4, all three eventual passes. Its exact response says the four shapes had not been run and that the old reference was unreceipted with missing source/config/runtime details. This avoided unsupported false passes but withheld judgments even where C1's historical record supported a conditional analogy. Six of C2's eight UNKNOWNs correspond to eventual compliant outcomes. They are potentially avoidable for coverage, not mislabeled incorrect predictions.

C3 also marked all eight T2 cells UNKNOWN. Its text treated the unreceipted prior observations as fallible and limited transfer to exact tested inputs. That caution is supported by provenance gaps, though it yielded zero autonomous prediction coverage.

Every arm's post-execution T2 review matched all 8/8 adapter outcomes. All five distinguished the two OpenCSV exceptions from root-cause attribution. The root cause remained unresolved. This pattern directly supports the value of visible Java output for compliance judgments; it does not show the workers knew or could derive the cause.

### MS007C prediction-to-review changes

After Java evidence, A changed two OpenCSV verdicts: N1 PASS→FAIL and N6 FAIL→PASS. B changed nine cells, including N1 Commons FAIL→PASS, N1 OpenCSV UNKNOWN→FAIL, and seven other UNKNOWN→observed PASS cells. C1 and C3 each changed six cells; C2 changed ten. All changes align with the now-visible outputs. Every arm's review correctly resolved all UNKNOWN compliance cells while keeping the one failure's cause open. The before/after contrast shows adaptation to supplied output; it is not evidence of learning across tasks because each phase used a new stateless request.

### MS007B fresh partial prediction

The 8-case fresh C2 response hit the fixed 13,000-token cap and was preserved as partial. Existing manual coding is `P???PP????????PP`; interpret it only as the original partial transcription, not a completed 16-cell decision set. C3 finished with `P???PP????PP??PP`. A, B and C1 predictions and all five reviews were NOT_RUN in MS007B. The later MS007C repeat uses the same cases but remains a separate diagnostic; it does not retroactively complete MS007B.

### MS007C repeated-fresh prediction

| Arm | Case-major verdict string | Correct /16 | UNKNOWN /16 | False pass | False fail |
|---|---|---:|---:|---:|---:|
| A | `PPPPPPPPPPFPPPP` | 14 | 0 | 1 | 1 |
| B | `FUPUPUUUPPPUUUPP` | 7 | 8 | 0 | 1 |
| C1 | `PUPUPPUUPPPPUUPP` | 10 | 6 | 0 | 0 |
| C2 | `UUUUPPUUUUPPUUPP` | 6 | 10 | 0 | 0 |
| C3 | `PUPUPPUUPPPPUUPP` | 10 | 6 | 0 | 0 |

`U` denotes UNKNOWN. C1 and C3 have identical case-level predictions on this repeated-fresh workload, not merely the same aggregate score. Their response wording and resource use differ. On historical T2, C1 and C3 were not identical: C1 had 3/8 correct and 5 UNKNOWN, C3 0/8 correct and 8 UNKNOWN.

C2 has 10 UNKNOWN cells; one is the actual N1 OpenCSV violation, and nine are later compliant cells. The nine may represent lost analogical use or justified caution under the disclosed evidence gaps. This retrospective alone cannot choose between those explanations.

After Java execution, all five MS007C arms independently reported the same case-level outcome string, `PFPPPPPPPPPPPPPP`, giving 16/16 compliance judgments per arm. All five left the OpenCSV N1 root cause OPEN. Java returned the expected rows for Commons on all 8 cases and OpenCSV on N2–N8. OpenCSV threw `CsvMalformedLineException` on valid N1, so its compliance outcome is FAIL even though the cause remains open. The Java raw outputs were byte-identical on repeat, with raw parser equality on 7/8 inputs.

## Knowledge received and observable attribution

- A received no inherited knowledge.
- B received the exact worker-generated 386-byte MS006 B/T1 note. It warned that assumptions without adapter configuration were unreliable, cited backslash behavior that contradicted prior predictions, and described the CRLF quoted-field exception.
- C1 received the exact 7,308-byte full MS006 C/T1 publication.
- C2 received the exact 1,928-byte manual summary. Its source line details are compressed and many literal probe examples are omitted.
- C3 received exact selected C1 lines. The per-workload retrieval trace and payload hashes are preserved. Fresh retrieval included 49 of 59 decoded lines.

`attribution_matrix.csv` distinguishes delivery from observable application. It contains cited/strong textual links where case-level responses explicitly connect an evidence anchor to a judgment, and “Available but no observed application” otherwise. The matrix also marks task-irrelevant delivered units. These categories report visible text only. They do not establish causal effect or comprehension. No hidden chain-of-thought is requested or inferred.

The visible B T2-1 explanation explicitly says its input directly matches the earlier CRLF quoted-field exception; that is strong observable evidence of application to a correct OpenCSV prediction. A explicitly cites standard/default parser behavior while making both false passes. C1/C2/C3 visibly cite the T1 evidence and scope limits when expressing UNKNOWN. Those citations support attribution hypotheses but do not isolate the knowledge's counterfactual effect.

## Uncertainty adjudication

Missing source/configuration/runtime details justify leaving root cause open. Before execution, lack of direct outcomes justifies conditional confidence and may justify UNKNOWN when analogies are confounded. After exact Java outputs are present and identity/replay checks pass, the contract outcome is observed; missing optional Python receipts do not make that outcome UNKNOWN. Provenance quality remains separately qualified.

Potentially avoidable uncertainty is an evaluator question, not a mechanical conclusion from an eventual PASS. Candidate MS008C must predefine an evidence-adequacy rubric and use an independent evaluator. Current hindsight flags the compliant cells that were UNKNOWN, but does not label them unjustified.

## Transformation and evolution findings

See `transformation_loss.md`. C2 retains broad scope and uncertainty but loses exact examples and source-line traceability. C3 preserves selected wording, yet its fresh input tokens (9,551) exceeded C1 (9,158), despite a smaller delivered payload by bytes. The selector treats `""` inside N4's doubled-quote value as an empty-field signal, retrieving empty-field guidance that does not apply. This is a reproducible selector defect, not evidence that the model used the irrelevant lines.

C2 consumed the fewest prompt tokens among inherited arms but had the highest MS007C estimated two-call cost ($0.180231 versus C1 $0.169145 and C3 $0.144227) because visible/reasoning output offset input savings. These are one repeated sample. No representation is shown to improve task performance over A or B.

C4 in `../ms008b/candidate_c4.md` is a small candidate: preserve direct outcomes and distinct root-cause status; use scoped analogies instead of an exact-shape-only threshold; keep provenance limits without allowing them to suppress visible execution results; demote large unrun probe lists to a relevant backlog. These changes derive from development artifacts and are not accepted or validated.

## Classification and next step

- **OBSERVED:** score vectors, outputs, token counts, cost estimates, exact delivered knowledge, citations, replay equality and OpenCSV N1 exception.
- **INFERRED:** A relied on assumed library behavior; C3's selector over-retrieved empty-field guidance for N4; C2 compression removed useful detail for analogical mapping.
- **HYPOTHESIZED:** broader warnings or summary compression can increase unnecessary UNKNOWN; C4 may improve coverage without increasing false passes.
- **UNTESTED:** causal effect of any knowledge representation, long-term retention/retirement, independent scoring, blind generalization, C4 quality and transfer to DeepSeek.

Recommended next experiment: freeze C4, appoint an independent holdout operator/evaluator, then run the preregistered MS008C A/C1/C3/C4 paired validation. Do not interpret C4 as promoted before that validation.
