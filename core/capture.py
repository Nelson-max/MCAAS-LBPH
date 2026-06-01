from __future__ import annotations

"""Capture utilities for enrollment and attendance sessions.

This module connects camera/frame acquisition to the thesis dataset structure.
It supports two practical modes:

1. Enrollment capture:
   - capture and save student images into train/test split folders
   - store images under the correct student and camera-view directory
   - support either real multi-camera capture or guided single-camera capture

2. Attendance capture:
   - capture one frame per configured camera view for recognition
   - return frames in memory without saving them to the dataset by default

Design goals:
- keep OpenCV capture logic outside the UI
- save images only through DatasetManager
- make the code reusable from Tkinter views and experiment scripts
"""

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    import cv2  # type: ignore
except Exception:  # pragma: no cover
    cv2 = None

from config.settings import CAMERA_VIEW_NAMES, CAMERA_SOURCE_MAP, DATA_ROOT
from core.dataset_manager import DatasetManager


@dataclass
class CaptureConfig:
    """Configuration for enrollment and attendance capture."""

    # camera_map: Dict[str, int | str] = field(
    #     default_factory=lambda: {
    #         "camera1_frontal": 0,
    #         "camera2_left": 0,
    #         "camera3_right": 0,
    #     }
    # )
    # For USB camera
    camera_map: Dict[str, int | str] = field(
        default_factory=lambda: {
            "camera1_frontal": 0,
            "camera2_left": 1,
            "camera3_right": 2,
        }
    )
    # For IP cameras
    # camera_map: Dict[str, int | str] = field(
    #     default_factory=lambda: {            
            # "camera1_frontal": "rtsp://192.168.1.10/live",
            # "camera2_left": "rtsp://192.168.1.11/live",
            # "camera3_right": "rtsp://192.168.1.12/live",

    #     }
    # )

    image_width: int = 640
    image_height: int = 480
    warmup_frames: int = 10
    image_format: str = ".jpg"
    dataset_root: Path = DATA_ROOT
    save_preview_frames: bool = False


class CaptureError(RuntimeError):
    """Raised when frame acquisition fails."""


class CaptureModule:
    """High-level capture service used by enrollment and attendance workflows."""

    def __init__(
        self,
        dataset_manager: Optional[DatasetManager] = None,
        config: Optional[CaptureConfig] = None,
    ) -> None:
        self.config = config or CaptureConfig()
        self.dataset_manager = dataset_manager or DatasetManager(
            root_dir=self.config.dataset_root,
            camera_views={view: view for view in CAMERA_VIEW_NAMES},
            image_suffix=self.config.image_format,
        )

    # ------------------------------------------------------------------
    # Camera helpers
    # ------------------------------------------------------------------
    def open_camera(self, camera_index: int):
        """Open a camera safely and apply the configured frame size."""
        self._require_cv2()
        cap = cv2.VideoCapture(camera_index)
        if not cap.isOpened():
            raise CaptureError(f"Unable to open camera index {camera_index}.")
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.config.image_width)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.config.image_height)
        return cap

    def warmup_camera(self, cap) -> None:
        """Read a few frames to stabilize exposure and focus."""
        for _ in range(max(0, self.config.warmup_frames)):
            cap.read()

    def capture_single_frame(self, camera_index: int):
        """Capture one frame from a specific camera index."""
        cap = self.open_camera(camera_index)
        try:
            self.warmup_camera(cap)
            ok, frame = cap.read()
            if not ok or frame is None:
                raise CaptureError(f"Failed to capture frame from camera index {camera_index}.")
            return frame
        finally:
            cap.release()

    def capture_all_views_once(self) -> Dict[str, "object"]:
        """Capture one frame per configured camera view for attendance recognition.

        Returns:
            Dict[str, frame]: A map like {"camera1_frontal": frame, ...}
        """
        frames: Dict[str, "object"] = {}
        for camera_view, camera_index in self.config.camera_map.items():
            frames[camera_view] = self.capture_single_frame(camera_index)
        return frames

    # ------------------------------------------------------------------
    # Enrollment helpers
    # ------------------------------------------------------------------
    def capture_and_save_enrollment_set(
        self,
        student_id: str,
        split: str = "train",
        images_per_view: int = 10,
    ) -> Dict[str, List[Path]]:
        """Capture and save a full enrollment set for one student.

        This method is intended for real multi-camera setups or for systems where
        the operator captures each configured view in sequence. One image is taken
        at a time from each configured camera and stored through DatasetManager.
        """
        self.dataset_manager.ensure_student_structure(student_id, split=split)
        saved_paths: Dict[str, List[Path]] = {view: [] for view in self.config.camera_map}

        for _ in range(images_per_view):
            for camera_view, camera_index in self.config.camera_map.items():
                frame = self.capture_single_frame(camera_index)
                saved_path = self.dataset_manager.save_image(
                    image=frame,
                    split=split,
                    student_id=student_id,
                    camera_view=camera_view,
                    prefix="enroll",
                )
                saved_paths[camera_view].append(saved_path)
        return saved_paths

    def save_frame_for_view(
        self,
        frame,
        student_id: str,
        camera_view: str,
        split: str = "train",
        prefix: str = "capture",
    ) -> Path:
        """Save a provided frame into the thesis dataset structure.

        This is the most UI-friendly method. The Tkinter layer can capture or
        preview frames however it likes, then pass the selected frame here.
        """
        return self.dataset_manager.save_image(
            image=frame,
            split=split,
            student_id=student_id,
            camera_view=camera_view,
            prefix=prefix,
        )

    def guided_single_camera_enrollment(
        self,
        student_id: str,
        split: str = "train",
        images_per_view: int = 10,
        single_camera_index: int = 0,
    ) -> Dict[str, List[Path]]:
        """Enrollment fallback for one physical camera.

        The operator captures the same student three times by guidance:
        - frontal pose
        - left-angled pose
        - right-angled pose

        This supports thesis experiments even when three physical cameras are not
        available during data collection.
        """
        self.dataset_manager.ensure_student_structure(student_id, split=split)
        saved_paths: Dict[str, List[Path]] = {view: [] for view in CAMERA_VIEW_NAMES}

        for camera_view in CAMERA_VIEW_NAMES:
            for _ in range(images_per_view):
                frame = self.capture_single_frame(single_camera_index)
                saved_path = self.dataset_manager.save_image(
                    image=frame,
                    split=split,
                    student_id=student_id,
                    camera_view=camera_view,
                    prefix="guided",
                )
                saved_paths[camera_view].append(saved_path)
        return saved_paths

    # ------------------------------------------------------------------
    # Attendance session helpers
    # ------------------------------------------------------------------
    def capture_attendance_session_frames(self) -> Dict[str, "object"]:
        """Capture current frames for attendance recognition.

        The recognition module will later perform:
        - face detection
        - preprocessing
        - LBPH recognition
        - fusion
        - attendance marking
        """
        return self.capture_all_views_once()

    def capture_attendance_and_optionally_save(
        self,
        save_to: Optional[Path] = None,
        filename_prefix: str = "attendance",
    ) -> Dict[str, "object"]:
        """Capture attendance frames and optionally save raw snapshots for evidence."""
        frames = self.capture_attendance_session_frames()
        if save_to is not None:
            save_to.mkdir(parents=True, exist_ok=True)
            self._require_cv2()
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            for camera_view, frame in frames.items():
                output = save_to / f"{filename_prefix}_{camera_view}_{timestamp}.jpg"
                cv2.imwrite(str(output), frame)
        return frames

    # ------------------------------------------------------------------
    # Static helpers for UI integration
    # ------------------------------------------------------------------
    @staticmethod
    def frame_to_grayscale(frame):
        """Convert a BGR frame to grayscale."""
        if cv2 is None:
            raise CaptureError("OpenCV is not available.")
        return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    @staticmethod
    def resize_frame(frame, width: int = 640, height: int = 480):
        """Resize a frame for display or storage normalization."""
        if cv2 is None:
            raise CaptureError("OpenCV is not available.")
        return cv2.resize(frame, (width, height))

    @staticmethod
    def draw_label(frame, text: str, x: int = 10, y: int = 30):
        """Draw a simple label on a frame for demo screenshots."""
        if cv2 is None:
            raise CaptureError("OpenCV is not available.")
        cv2.putText(
            frame,
            text,
            (x, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2,
            cv2.LINE_AA,
        )
        return frame

    @staticmethod
    def _require_cv2() -> None:
        if cv2 is None:
            raise CaptureError(
                "OpenCV is required for capture operations. Install opencv-python and "
                "opencv-contrib-python in your active environment."
            )


def get_default_capture_module() -> CaptureModule:
    """Factory used by UI and experiments."""
    return CaptureModule()
