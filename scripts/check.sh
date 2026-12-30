#!/bin/bash
# Lint, format check and tests; CI runs the same script.
set -e
cd "$(dirname "$0")/.."
ruff check .
ruff format --check .
python3 -m pytest -q
