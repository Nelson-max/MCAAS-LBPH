"""Smoke test for the fusion module.

Usage:
    python experiments/test_fusion_module.py

Workflow:
1. Capture attendance frames
2. Detect faces
3. Recognize per view
4. Apply decision-level fusion
5. Save summary JSON to outputs/experiments
"""

from __future__ import annotations

import json

from config.settings import EXPERIMENTS_OUTPUT_DIR
from core.capture import CaptureModule
from core.detect import FaceDetectionModule
from core.recognize import LBPHRecognizerService
from core.fusion import FusionModule


def main() -> None:
    capture = CaptureModule()
    detector = FaceDetectionModule()
    recognizer = LBPHRecognizerService.from_latest_model()
    fusion = FusionModule()

    frames = capture.capture_attendance_session_frames()
    detection_results = detector.detect_from_multi_view_frames(frames)
    recognition_results = recognizer.recognize_from_multi_view_detection(detection_results)
    fusion_result = fusion.decision_level_fusion(recognition_results)
    summary = fusion.summarize_fusion_result(fusion_result)

    EXPERIMENTS_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = EXPERIMENTS_OUTPUT_DIR / "fusion_smoke_test.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "recognition_results": recognition_results,
                "fusion_result": fusion_result,
                "summary": summary,
            },
            f,
            indent=2,
            default=str,
        )

    print("Fusion summary:", json.dumps(summary, indent=2))
    print("Saved output to:", output_path)


if __name__ == "__main__":
    main()
