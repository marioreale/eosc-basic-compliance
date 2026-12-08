#!/usr/bin/env bash
# Install eosc-basic-compliance from scratch, verify it, then run the checker.
#
# Run it from the folder that should contain the new clone, not from inside an
# existing one: it clones the repository into ./eosc-basic-compliance.
# Requires git and uv (see docs/GUIDE.md, section 1).
set -euo pipefail

echo "cloning git repo locally..."
git clone https://github.com/marioreale/eosc-basic-compliance.git
cd eosc-basic-compliance

echo "verifying installation..."
uv sync --locked
uv run pytest -q
uv run ruff check src tests
uv run basic-check points

echo
echo "installing the browser used to render pages..."
uv run playwright install chromium

echo
echo "running the test suite now..."
uv run basic-check run
