#!/bin/sh
# Rebuild all GTA6 / Vice City art from source, then validate. Run from anywhere.
# Writes only to /workspace/smugglerwars/art/gta6/ (classic is never touched).
set -e
cd "$(dirname "$0")"
python3 icons.py >/dev/null
python3 chars.py >/dev/null
python3 portrait.py >/dev/null
python3 ui.py >/dev/null
python3 map.py >/dev/null
python3 mockups.py >/dev/null
python3 preview.py >/dev/null
python3 readme.py
python3 validate.py
