#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
submission="${1:-/app/answer.json}"
reward="${2:-/logs/verifier/reward.txt}"
mkdir -p "$(dirname "$reward")"
printf '0\n' > "$reward"
score=$(python3 -I "$here/judge.py" "$submission")
if [ "$score" = 1 ]; then
    printf '1\n' > "$reward"
fi
