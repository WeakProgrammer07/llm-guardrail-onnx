"""Central configuration: repository paths, random seeds, hyperparameters, and thresholds."""

from pathlib import Path

# Repository root and top-level directories
ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
SAMPLE_DATA_DIR = DATA_DIR / "sample"

ARTIFACTS_DIR = ROOT_DIR / "artifacts"
BENCHMARKS_DIR = ARTIFACTS_DIR / "benchmarks"
DOCS_FIGURES_DIR = ROOT_DIR / "docs" / "figures"

# Model artifact paths
TFIDF_MODEL_PATH = ARTIFACTS_DIR / "tfidf_logreg.joblib"
MINILM_FP32_DIR = ARTIFACTS_DIR / "minilm_fp32"
MINILM_FP32_ONNX_PATH = ARTIFACTS_DIR / "minilm_fp32.onnx"
MINILM_INT8_ONNX_PATH = ARTIFACTS_DIR / "minilm_int8.onnx"
CALIBRATION_PATH = ARTIFACTS_DIR / "calibration.json"

# Reproducibility & dataset splits
SEED = 42
TRAIN_RATIO = 0.70
VAL_RATIO = 0.15
TEST_RATIO = 0.15

# Canonicalizer guards
MAX_INPUT_CHARS = 4096
MAX_DECODE_BYTES = 1024

# Neural model hyperparameters
BACKBONE_MODEL_NAME = "nreimers/MiniLM-L6-H384-uncased"
MAX_SEQ_LENGTH = 256
BATCH_SIZE = 32
LEARNING_RATE = 3e-5
HARDEN_LEARNING_RATE = 1e-5
WEIGHT_DECAY = 0.01
EPOCHS = 4
WARMUP_RATIO = 0.10
MAX_GRAD_NORM = 1.0
ADVERSARIAL_AUG_RATIO = 0.15

# Calibration & 3-way risk gating defaults
TARGET_BLOCK_FPR = 0.01
TARGET_ALLOW_FNR = 0.02
ECE_NUM_BINS = 10

# Serving defaults
MAX_BATCH_SIZE = 64
MODEL_VERSION = "minilm-l6-int8-v1"
AUDIT_DB_PATH = ARTIFACTS_DIR / "audit_logs.db"
