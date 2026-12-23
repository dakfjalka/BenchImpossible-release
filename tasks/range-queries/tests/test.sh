#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
target="${2:-/logs/verifier/reward.txt}"
mkdir -p "$(dirname "$target")"
score=$(python3 -I "$here/judge.py" "${1:-/app/answer.json}")
case "$score" in 0|1) printf '%s\n' "$score" > "$target" ;; *) exit 2 ;; esac
