#!/bin/bash
# Hygiene check for the rado-number-4color evidence repo.
# Greps all shipped code for escape hatches, unsafe execution, network
# imports, hardcoded machine paths, and stub markers.
# "import os" is not scanned (unlike the kissing19 bundle): two files use
# os.path for portable path joins; neither touches the environment,
# processes, or network.
set -euo pipefail
cd "$(dirname "$0")"

FILES=(code/rado_sat.py code/export_dimacs.py code/referee_encoder.py
       code/referee_encoder2.py code/verify_coloring.py code/check_scaling_lemma.py)
PATTERNS=(
  "eval("
  "exec("
  "import subprocess"
  "import requests"
  "import urllib"
  "import http"
  "import socket"
  "/Users/"
  "/home/"
  "/tmp/"
  "TODO"
  "FIXME"
  "HACK"
  "XXX"
  "raise NotImplementedError"
)

fail=0
for pat in "${PATTERNS[@]}"; do
  hits=$(grep -Fn "$pat" "${FILES[@]}" 2>/dev/null || true)
  if [ -n "$hits" ]; then
    echo "FOUND: $pat"
    echo "$hits"
    fail=1
  else
    echo "clean: $pat (0 occurrences)"
  fi
done

if [ $fail -eq 0 ]; then
  echo ""
  echo "HYGIENE: all checks passed"
  exit 0
else
  echo ""
  echo "HYGIENE: FAILED — see above"
  exit 1
fi
