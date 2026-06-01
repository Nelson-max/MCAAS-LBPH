"""Centralized settings for paths, thresholds, and experiment defaults."""
from pathlib import Path

# =========================
# PATHS
# =========================
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_ROOT = PROJECT_ROOT / "data"
TRAIN_DIR = DATA_ROOT / "train"
TEST_DIR = DATA_ROOT / "test"

MODELS_DIR = PROJECT_ROOT / "models"
SAVED_MODELS_DIR = MODELS_DIR / "saved_lbph_models"

OUTPUTS_DIR = PROJECT_ROOT / "outputs"
ATTENDANCE_LOGS_DIR = OUTPUTS_DIR / "attendance_logs"
EXPERIMENTS_OUTPUT_DIR = OUTPUTS_DIR / "experiments"
SCREENSHOTS_DIR = OUTPUTS_DIR / "screenshots"

# Ensure directories exist
def ensure_runtime_directories() -> None:
    for folder in [
        TRAIN_DIR,
        TEST_DIR,
        SAVED_MODELS_DIR,
        ATTENDANCE_LOGS_DIR,
        EXPERIMENTS_OUTPUT_DIR,
        SCREENSHOTS_DIR,
    ]:
        folder.mkdir(parents=True, exist_ok=True)

ensure_runtime_directories()

# =========================
# CAMERA CONFIGURATION
# =========================

# Logical camera names (USED EVERYWHERE)
CAMERA_VIEW_NAMES = [
    "camera1_frontal",
    "camera2_left",
    "camera3_right",
]

# Human-readable labels (for UI)
CAMERA_VIEW_LABELS = {
    "camera1_frontal": "Frontal View",
    "camera2_left": "Left View",
    "camera3_right": "Right View",
}

# Physical camera mapping (IMPORTANT)
# Final defense setup: laptop/front webcam + two USB cameras.
# Change these indexes only if test_cameras.py reports a different order.
CAMERA_SOURCE_MAP = {
    "camera1_frontal": 0,
    "camera2_left": 1,
    "camera3_right": 2,
}

# =========================
# RECOGNITION SETTINGS
# =========================
DEFAULT_THRESHOLD = 80

DEFAULT_LBPH = {
    "radius": 1,
    "neighbors": 8,
    "grid_x": 8,
    "grid_y": 8,
}

DEFAULT_FACE_IMAGE_SIZE = (200, 200)

MIN_ENROLLMENT_IMAGES_PER_VIEW = 10

# =========================
# EXPERIMENT CONFIG
# =========================
EXPERIMENTS_CONFIG = {
    "recognition_threshold": 80.0,
    "minimum_fusion_agreement": 2,
    "baseline_view": "camera1_frontal",
}