#!/bin/sh
# Rebuild all Classic art from source, then validate. Run from anywhere.
set -e
cd "$(dirname "$0")"
python3 icons.py >/dev/null
python3 chars.py >/dev/null
python3 dez_hurt.py >/dev/null
python3 portrait.py
python3 ui.py >/dev/null
python3 map.py >/dev/null
python3 mockups.py >/dev/null
python3 preview.py >/dev/null
python3 readme.py
python3 validate.py
# README banner and Classic title card, from the title art in static/art/.
python3 docs_images.py
