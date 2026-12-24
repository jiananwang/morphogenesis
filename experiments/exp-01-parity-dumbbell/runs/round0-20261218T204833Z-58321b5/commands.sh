#!/usr/bin/env bash
# Replay in a fresh directory. Use the exports printed by runner/bootstrap-local.sh.
set -euo pipefail
archive=$(cd "$(dirname "$0")" && pwd)
exp=$(cd "$archive/../.." && pwd)
out=$(mktemp -d)
echo "Replay directory $out"
cd "$out"
cp -R "$exp/runner/src" "$exp/runner/pom.xml" .
python3 "$exp/baseline/generate_round0.py" > cases.jsonl
python3 "$exp/baseline/generate_round0.py" > cases-generation-repeat.jsonl
cmp cases.jsonl cases-generation-repeat.jsonl
cmp cases.jsonl "$archive/cases.jsonl"
# Pass optional Maven flags as arguments, e.g. -s /path/to/settings.xml
mvn -B -ntp "$@" test dependency:copy-dependencies dependency:tree -DoutputFile=dependencies.txt 2>&1 | tee build.log
run_parser() {
    java -cp 'target/classes:target/dependency/*' research.morphogenesis.CsvParity cases.jsonl
}
first=0
second=0
run_parser > raw-observations.jsonl 2> execution-first.stderr.log || first=$?
run_parser > raw-observations-repeat.jsonl 2> execution-repeat.stderr.log || second=$?
printf 'run_1_exit_code=%s\nrun_2_exit_code=%s\n' "$first" "$second" | tee execution.log
"${PYTHON_BIN:-python3}" "$exp/runner/summarize_round0.py" --cases cases.jsonl \
    --repeat-cases cases-generation-repeat.jsonl --observations raw-observations.jsonl \
    --repeat-observations raw-observations-repeat.jsonl --execution-exit-code "$first" \
    --repeat-exit-code "$second" --output summary.json
cmp raw-observations.jsonl raw-observations-repeat.jsonl
cmp raw-observations.jsonl "$archive/raw-observations.jsonl"
cmp summary.json "$archive/summary.json"
