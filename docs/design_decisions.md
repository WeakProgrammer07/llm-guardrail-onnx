# Design Decisions

## 1. Defense-in-Depth Architecture
- **Stage 1 (Canonicalizer):** Deterministic pure-Python Unicode/obfuscation normalizer (`<0.1 ms`) before tokenization.
- **Stage 2 (ONNX Runtime INT8 MiniLM):** Fast Rust tokenizer + dynamically INT8-quantized `MiniLM-L6-H384` for sub-5 ms CPU inference.
- **Stage 3 (Calibrated 3-Way Risk Gate):** From-scratch Temperature Scaling (`NumPy`/`SciPy`) with FPR-constrained thresholds (`ALLOW / FLAG_FOR_REVIEW / BLOCK`).
- **Stage 4 (FastAPI + SQLite Telemetry):** Privacy-by-design logging storing SHA-256 prompt hashes only (no raw PII).

## 2. Tokenizer & Preprocessing Failure Modes
<!-- Document observed tokenizer edge cases and canonicalizer trade-offs here -->

## 3. FPR vs. Recall & Hard-Negative Trade-Offs
<!-- Document 1% FPR threshold tuning on validation + curated hard negatives -->

## 4. INT8 Quantization Trade-Offs
<!-- Document model size reduction, latency speedup, thread tuning, and Recall@1%FPR delta -->

## 5. Known Limitations
<!-- Document out-of-scope threats (e.g., multi-turn semantic drift, indirect tool-output injections) -->
