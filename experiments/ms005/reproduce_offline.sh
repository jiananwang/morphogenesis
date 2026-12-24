#!/usr/bin/env bash
set -u
repo="$(git rev-parse --show-toplevel)"
cd "$repo/experiments/ms005"
python3 ../schemas/attempt.py logs/verify python3 -B verify.py
verify_rc=$?
cd "$repo/experiments/ms004"
python3 ../schemas/attempt.py ../ms005/logs/ms004-staging python3 -B verify.py
staging_rc=$?
cd "$repo"
python3 experiments/schemas/attempt.py experiments/ms005/logs/schema-tests python3 -B -m unittest discover -s experiments/schemas -v
schema_rc=$?
printf 'offline verification exit=%s; MS004 staging exit=%s; schema tests exit=%s\n' "$verify_rc" "$staging_rc" "$schema_rc"
test "$verify_rc" -eq 0 && test "$staging_rc" -eq 0 && test "$schema_rc" -eq 0
