#!/usr/bin/env bash
# Run this during the presentation for a live local "pipeline" demo.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "==> 1. Lint (Ruff — same gates as CI)"
pip install -q -r requirements-dev.txt
ruff check .
ruff format --check .

echo ""
echo "==> 2. Tests (pytest)"
pytest -v

echo ""
echo "==> 3. Build container image"
docker build -t demo-devops:local .

echo ""
echo "==> 4. Run container (visit http://127.0.0.1:5000)"
echo "    Press Ctrl+C to stop."
docker run --rm -p 5000:5000 demo-devops:local
