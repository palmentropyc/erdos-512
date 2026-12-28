#!/bin/sh
# Runs every check. PYTHON selects the interpreter (Python 3 with numpy). Ends with a non-zero exit code if something fails.
cd "$(dirname "$0")" || exit 1
PYTHON=${PYTHON:-python3}; mkdir -p logs; bad=0
run() { name=$1; shift; if (cd code && "$PYTHON" "$@") > "logs/$name.log" 2>&1; then echo "ok    $name"; else echo "FAIL  $name"; tail -5 "logs/$name.log"; bad=1; fi; }
run exact exact.py
run decomposition decomposition.py
run norms norms.py 20
run sawtooth sawtooth.py 19
run differences differences.py
if [ $bad -eq 0 ]; then echo "ALL CHECKS PASSED"; else echo "SOME CHECK FAILED"; exit 1; fi
