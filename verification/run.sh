#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1
certificate=$(mktemp "${TMPDIR:-/tmp}/torus-replay.XXXXXXXX")
trap 'rm -f "$certificate"' EXIT HUP INT TERM
python3 verification/check_rank.py object/torus.txt
python3 verification/check_tuples.py object/torus.txt
python3 verification/check_independent.py object/torus.txt
python3 construction/lift.py construction/matching14.txt "$certificate"
cmp object/torus.txt "$certificate"
printf '%s\n' 'PASS - bit-for-bit reconstruction'
