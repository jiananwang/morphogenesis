# Working task and reflection prompt

You are investigating a public CSV parity engineering task under the supplied C0 contract. Use only the task, supplied public evidence, and listed deterministic Java runner. The runner output is evidence about this execution, not universal parser correctness. For each case, state prediction before execution, then observed contract compliance after execution, then root-cause attribution separately. Cite exact artifacts. Keep unknowns explicit. Do not edit authoritative knowledge.

After completing the task, reflect briefly:

1. Which supplied knowledge was useful?
2. Which knowledge was misleading?
3. Which knowledge was missing?
4. What was unnecessarily repeated?
5. What, if anything, should a future worker know?
6. What remains uncertain?

No new lesson is acceptable. Do not invent a rule to fill this form. Do not infer hidden reasoning or claim causation from knowledge delivery.


## Frozen C0 contract and adapters

C0: Parse UTF-8 CSV supplied as a JSON string. Input is a nonempty sequence of records with comma separators, double-quote enclosure, doubled quotes for a literal quote, LF or CRLF record terminators, and no header. Preserve field order, record order, spaces and Unicode code points exactly; empty fields are empty strings, not null. A final record terminator does not add a record. Initially admit only well-formed input with at least one field in every record; blank records, BOM, malformed quoting, null policies and embedded newline behavior are held as explicit contract-extension questions, not automatically classified as defects. No silent trimming, Unicode normalization or exception-message normalization.

Adapter IDs available to this task: `commons_csv_1_14_1` and `opencsv_5_12_0`. Use those identities for each case and keep their outcomes separate.
