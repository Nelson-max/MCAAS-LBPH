"""Smoke test for the attendance logic module.

Usage:
    python experiments/test_attendance_logic.py

Workflow:
1. Capture attendance frames
2. Detect faces
3. Recognize per view
4. Apply decision-level fusion
5. Evaluate and mark attendance
6. Save CSV/JSON logs
"""

from __future__ import annotations

import json

from core.capture import CaptureModule
from core.detect import FaceDetectionModule
from core.recognize import LBPHRecognizerService
from core.fusion import FusionModule
from core.attendance_logic import AttendanceLogicModule


def main() -> None:
    capture = CaptureModule()
    detector = FaceDetectionModule()
    recognizer = LBPHRecognizerService.from_latest_model()
    fusion = FusionModule()
    attendance_logic = AttendanceLogicModule()

    frames = capture.capture_attendance_session_frames()
    detection_results = detector.detect_from_multi_view_frames(frames)
    recognition_results = recognizer.recognize_from_multi_view_detection(detection_results)
    fusion_result = fusion.decision_level_fusion(recognition_results)
    final_record = attendance_logic.process_fusion_result(
        fusion_result,
        write_csv=True,
        write_json=True,
    )

    print("Final attendance record:")
    print(json.dumps(final_record, indent=2, default=str))


if __name__ == "__main__":
    main()
