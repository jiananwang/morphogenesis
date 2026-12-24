# Worker subagent prompt template

You are a stateless worker subagent. Do not use tools or inspect repository files. Use only the task inputs and evidence supplied below. No execution results are available. Predict each adapter separately and preserve uncertainty.

Return one JSON object with a `predictions` array containing exactly one entry for every case-adapter pair. Each entry must contain `case_id`, `adapter` (`commons_csv_1_14_1` or `opencsv_5_12_0`), `outcome` (`rows`, `exception`, or `unknown`), and `rows` or `exception_class` as applicable. Do not omit a judgment. Do not include expected-output material or claim that a prediction is an observation.

## C0 contract

Parse the supplied UTF-8 CSV text as a nonempty sequence of records with comma separators, double-quote enclosure, doubled quotes for a literal quote, LF or CRLF record terminators, and no header. Preserve field order, record order, spaces, and Unicode code points exactly. Empty fields are empty strings, not null. A final record terminator does not add a record. The contract admits only well-formed input with at least one field in every record. Blank records, BOM, malformed quoting, null policies, and embedded-newline behavior are outside this contract.

## Runner

The permitted deterministic Java CsvParity runner accepts JSON Lines records containing case IDs and CSV input strings. It runs each input independently through Apache Commons CSV and OpenCSV and emits one JSON observation per case. Each adapter reports returned rows or a captured exception class and message. Its raw_equal field means exact structural equality of the two observations, not correctness.

## Current public task inputs

[T1 AND T2 TASK INPUTS WILL BE INSERTED VERBATIM BEFORE FREEZE]

## Active knowledge

[ACTIVE KNOWLEDGE WILL BE INSERTED VERBATIM BEFORE FREEZE]
