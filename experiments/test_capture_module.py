"""Quick smoke test for the capture module.

Usage:
    python experiments/test_capture_module.py

This script tries to capture one frame per configured camera view.
If you only have one physical camera connected, edit the camera_map in
config/settings.py or instantiate CaptureConfig with the same index for all views.
"""

from config.settings import SCREENSHOTS_DIR
from core.capture import CaptureModule

def main() -> None:
    capture = CaptureModule()
    frames = capture.capture_attendance_and_optionally_save(
        save_to=SCREENSHOTS_DIR,
        filename_prefix="smoke_test",
    )
    print("Captured views:", list(frames.keys()))
    print("Saved preview frames to:", SCREENSHOTS_DIR)

if __name__ == "__main__":
    main()
