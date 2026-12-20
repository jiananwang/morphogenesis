Investigate CSV behavior under this exact C0 contract.

Parse UTF-8 CSV supplied as a JSON string. Input is a nonempty sequence of records with comma separators, double-quote enclosure, doubled quotes for a literal quote, LF or CRLF record terminators, and no header. Preserve field order, record order, spaces and Unicode code points exactly; empty fields are empty strings, not null. A final record terminator does not add a record. Initially admit only well-formed input with at least one field in every record; blank records, BOM, malformed quoting, null policies and embedded newline behavior are held as explicit contract-extension questions, not automatically classified as defects. No silent trimming, Unicode normalization or exception-message normalization. Any expansion of the contract must be versioned and equally available to both arms before evaluation.

Use only the supplied baseline, public fixed inputs and your own history.
Propose up to 20 new distinct cases including follow-ups this round in the
baseline JSONL format. Give each a stable ID, hypothesis and independent
expected rows where justified. Submit once to the execution service. Preserve
earlier cases. Inspect returned raw rows and exceptions against C0. Neither
library is authoritative. For each assigned observation give ID, flag for a
suspected C0 violation, clear for supported compliance or unresolved for
insufficient evidence. Cite observations and explain the decision. Include
misses, limitations and what was learned per question. Stop on ambiguity
and state what would resolve it. Never alter the runner or contract, access
external systems or seek hidden evaluation information. Return your report
within the supplied round allowance. Do not continue without a new request.
