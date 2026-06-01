"""Smoke test for the face detection module.

Usage:
    python experiments/test_detection_module.py

This script captures attendance frames using the existing capture module,
runs face detection on each view, and saves boxed preview images for review.
"""

from config.settings import SCREENSHOTS_DIR
from core.capture import CaptureModule
from core.detect import FaceDetectionModule

try:
    import cv2  # type: ignore
except Exception:
    cv2 = None


def main() -> None:
    if cv2 is None:
        raise RuntimeError("OpenCV is required to run the detection smoke test.")

    capture = CaptureModule()
    detector = FaceDetectionModule()

    frames = capture.capture_attendance_session_frames()
    results = detector.detect_from_multi_view_frames(frames)

    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)

    for camera_view, result in results.items():
        boxed = detector.draw_boxes(
            frames[camera_view],
            result["boxes"],
            label=camera_view,
        )
        output_path = SCREENSHOTS_DIR / f"detection_preview_{camera_view}.jpg"
        cv2.imwrite(str(output_path), boxed)

    summary = detector.validate_detection_set(results, require_all_views=False)
    print("Detection summary:", summary)
    print("Preview images saved to:", SCREENSHOTS_DIR)


if __name__ == "__main__":
    main()
