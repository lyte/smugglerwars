#!/usr/bin/env bash
# Rebuild all Star Wars (Coruscant) art into /workspace/smugglerwars/art/starwars and validate it.
set -euo pipefail
cd "$(dirname "$0")"
OUT=/workspace/smugglerwars/art/starwars
rm -rf "$OUT/mockups" "$OUT/map/masks" "$OUT/map/highlight"
for s in icons chars portrait ui map mockups preview readme; do echo "== $s"; python3 $s.py; done
echo "== validate"; python3 validate.py
