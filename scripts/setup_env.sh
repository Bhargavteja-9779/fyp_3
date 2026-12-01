#!/usr/bin/env bash
set -euo pipefail
python3 -m pip install -r requirements.txt
python3 scripts/get_data.py
python3 -m pytest -q tests
