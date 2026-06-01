"""Smoke test for the recognition module.

Usage:
    python experiments/test_recognition_module.py

Workflow:
1. Capture attendance frames
2. Detect faces
3. Load latest trained LBPH model
4. Recognize per camera view
5. Save simple JSON summary to outputs
"""

from __future__ import annotations

import json
from pathlib import Path

from config.settings import EXPERIMENTS_OUTPUT_DIR
from core.capture import CaptureModule
from core.detect import FaceDetectionModule
from core.recognize import LBPHRecognizerService


def main() -> None:
    capture = CaptureModule()
    detector = FaceDetectionModule()
    recognizer = LBPHRecognizerService.from_latest_model()

    frames = capture.capture_attendance_session_frames()
    detection_results = detector.detect_from_multi_view_frames(frames)
    recognition_results = recognizer.recognize_from_multi_view_detection(detection_results)
    summary = recognizer.summarize_recognition_set(recognition_results)

    EXPERIMENTS_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = EXPERIMENTS_OUTPUT_DIR / "recognition_smoke_test.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "recognition_results": recognition_results,
                "summary": summary,
            },
            f,
            indent=2,
            default=str,
        )

    print("Recognition summary:", json.dumps(summary, indent=2))
    print("Saved output to:", output_path)


if __name__ == "__main__":
    main()
