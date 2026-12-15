#!/usr/bin/env bash
set -euo pipefail

echo "[download_data] Checking Hugging Face dataset connectivity and pulling splits..."

# TODO: Invoke guardrail.data.build_splits once implemented
uv run python -m guardrail.data.build_splits
