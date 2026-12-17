# Exp-01A runner — draft, not executed

This is a minimal raw-observation CLI, not Morphogenesis Runtime. It has not been compiled or run against the pinned Java libraries in this checkpoint. See ../PRE_REGISTRATION.md for the execution gates.

From this directory, on a Unix-like machine with Java 21, Maven 3.9.x and Python 3:

```sh
set -eu
mkdir -p local-run0
python3 ../baseline/generate_round0.py > local-run0/cases.jsonl
sha256sum local-run0/cases.jsonl
mvn -B -ntp compile dependency:copy-dependencies
mvn -B -ntp dependency:tree -DoutputFile=local-run0/dependencies.txt
java -cp 'target/classes:target/dependency/*' research.morphogenesis.CsvParity local-run0/cases.jsonl > local-run0/raw.jsonl
sha256sum local-run0/cases.jsonl local-run0/raw.jsonl target/dependency/*.jar > local-run0/SHA256SUMS
```

Use a new directory on every actual execution; do not overwrite earlier evidence. Record exact environment and dependency hashes in the pre-run manifest. The commands above are proposed setup/smoke commands, not an authorized controlled experiment. Freeze all prerequisites in PRE_REGISTRATION.md before the latter.

The fixture generator alone was executed in the review environment: 36 distinct cases and IDs, repeatable bytes, and a sanity check against Python's standard csv module. The expected SHA-256 of the generated UTF-8 JSONL is `7a2089c8d36e6a94a5dc6c95b99a1d54719f7212300f81e21cbf1acbd90a93d8`. This is fixture preparation evidence, not a Commons CSV/OpenCSV observation or finding.

The CLI emits one raw JSON record per input case. The two adapters produce either returned rows or a captured exception class/message. The raw_equal field is exact structural equality of these observations, not a verdict, and the independent expected_rows field is retained when supplied. An unexpected infrastructure failure is a failed run, not a detected defect. Partial output must be preserved and marked incomplete. No normalizer or automatic selection is present.

Do not check in local-run0 outputs, target binaries, private mutation manifests or unrelated assets. Publish actual evidence only after review and appropriate licensing and blind-scoring checks.
