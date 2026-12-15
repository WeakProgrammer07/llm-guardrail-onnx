#!/usr/bin/env bash
set -euo pipefail

MODE="${1:---sample}"

case "$MODE" in
  --sample|--full)
    ;;
  *)
    echo "Usage: $0 [--sample | --full]" >&2
    exit 1
    ;;
esac

echo "[run_all] Running pipeline in ${MODE} mode..."

# TODO: Wire up end-to-end stages as modules are implemented:
# 1. Build splits (or use data/sample in --sample mode)
# 2. Train TF-IDF baseline & MiniLM (raw + hardened)
# 3. Fit calibration & 3-way FPR thresholds
# 4. Export ONNX FP32 + INT8 & benchmark latency
# 5. Run 6-vector red-team evaluation & plot figures
# 6. Execute pytest suite

uv run pytest
