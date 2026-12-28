#!/bin/sh
# Runs every check, also with python -O, and six controls that must be rejected.
# Exits non-zero if a check fails, or if a control is accepted or fails with another message than expected.
# Needs Python 3.9 or later, no packages.
set -eu
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"
mkdir -p logs
run() {  # log name, then the command
  log="logs/$1.log"; shift
  if "$PY" -B "$@" > "$log" 2>&1; then echo "ok        $*"; else echo "FAIL      $*"; cat "$log"; exit 1; fi
}
control() {  # log name, the expected message, then the command
  log="logs/$1.log"; msg="$2"; shift 2
  if "$PY" -B "$@" > "$log" 2>&1; then echo "CONTROL ACCEPTED: $*"; exit 1; fi
  if ! grep -qxF "FAILED: $msg" "$log"; then echo "CONTROL DIED FOR ANOTHER REASON: $*"; cat "$log"; exit 1; fi
  echo "rejected  $*"
}
for f in check_moments check_overlap check_constants; do
  run "$f" "code/$f.py"
  run "$f-O" -O "code/$f.py"
  grep -q "^OK $f" "logs/$f.log"
  grep -q "^OK $f" "logs/$f-O.log"
done
control control-overlap 'identity (3)' code/check_moments.py control-overlap
control control-variance 'Lemma 2: the distance is larger than the bound' code/check_moments.py control-variance
control control-only-moved 'Lemma 6: the mean is larger than the bound' code/check_overlap.py control-only-moved
control control-half-links 'Lemma 6: the mean is larger than the bound' code/check_overlap.py control-half-links
control control-stabiliser 'Corollary 7(a): |Fix in L|, not in the stabiliser' code/check_overlap.py control-stabiliser
control control-no-tuning 'the truncated mean is not close to 1' code/check_constants.py control-no-tuning
echo "ALL PASSED"
