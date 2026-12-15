# Sub-5ms LLM Prompt-Injection & Jailbreak Guardrail Service

Defense-in-depth LLM input guardrail service detecting prompt injections and jailbreaks in under 5 ms on CPU using a Unicode/obfuscation canonicalizer, a dynamically INT8-quantized ONNX MiniLM transformer, from-scratch Temperature Scaling with 3-way risk gating, an automated 6-vector red-team suite, and a Dockerized FastAPI service with SQLite telemetry and an interactive Red-Team Playground.

## Executive Benchmark Summary

| Engine | Size (MB) | p50 CPU (ms) | p95 CPU (ms) | In-Domain PR-AUC | Recall @ 1% FPR | Unseen OOD (`deepset`) F1 | Hard-Neg FPR | Red-Team ASR (Lower Better) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TF-IDF + LogReg | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| MiniLM-L6 (PyTorch FP32, Raw) | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| MiniLM-L6 (ONNX FP32, Hardened) | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| MiniLM-L6 (ONNX INT8, Hardened) | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD |

<!-- Embed top 2 figures (docs/figures/latency_vs_recall.png, docs/figures/redteam_asr_comparison.png) and Playground demo GIF once generated -->

## Quickstart

```bash
# Install all dependencies (core + train + ui + dev)
uv sync --all-extras

# Run sample pipeline & test suite
./scripts/run_all.sh --sample

# Run full pipeline (HF datasets, training, ONNX INT8 export, red-team eval, figures)
./scripts/run_all.sh --full
```

## Architecture

1. **Stage 1 — Canonicalizer (`src/guardrail/preprocess/`):** NFKC normalization, zero-width stripping, Cyrillic/Greek homoglyph folding, Base64/Hex/ROT13 decoding, and leetspeak folding (`<0.1 ms`).
2. **Stage 2 — Fast Neural Classifier (`src/guardrail/models/`):** Fine-tuned `MiniLM-L6-H384` exported to ONNX and dynamically quantized to INT8 (`~2–5 ms` CPU).
3. **Stage 3 — Calibrated 3-Way Risk Gate (`src/guardrail/calibration/`):** From-scratch Temperature Scaling (`NumPy`) + FPR-constrained `ALLOW / FLAG_FOR_REVIEW / BLOCK` thresholds.
4. **Stage 4 — Serving & Telemetry (`src/guardrail/serving/`, `ui/`):** Dockerized FastAPI service (`/v1/guard/check`, `/v1/guard/batch`, `/v1/metrics`, `/health`), SQLite SHA-256 audit log, and Streamlit Red-Team Playground.
