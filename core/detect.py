from __future__ import annotations

"""Face detection utilities for the thesis attendance system.

This module takes frames produced by the capture layer and performs:
- grayscale conversion
- face detection using Haar Cascade
- ROI extraction
- optional resizing and normalization
- metadata packaging for downstream recognition

The goal is to keep detection logic independent from the UI and reusable in:
- enrollment workflows
- attendance recognition
- experiment scripts
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    import cv2  # type: ignore
except Exception:  # pragma: no cover
    cv2 = None

import numpy as np

from config.settings import MODELS_DIR


@dataclass
class DetectionConfig:
    cascade_path: Path = MODELS_DIR / "haarcascade_frontalface_default.xml"
    scale_factor: float = 1.3
    min_neighbors: int = 5
    min_size: Tuple[int, int] = (60, 60)
    face_size: Tuple[int, int] = (200, 200)
    equalize_histogram: bool = True


class DetectionError(RuntimeError):
    """Raised when the detector cannot run properly."""


class FaceDetectionModule:
    """Reusable face detection service."""

    def __init__(self, config: Optional[DetectionConfig] = None) -> None:
        self.config = config or DetectionConfig()
        self._require_cv2()
        if not self.config.cascade_path.exists():
            raise DetectionError(
                f"Haar cascade file not found at: {self.config.cascade_path}"
            )

        self.face_cascade = cv2.CascadeClassifier(str(self.config.cascade_path))
        if self.face_cascade.empty():
            raise DetectionError(
                f"Failed to load Haar cascade from: {self.config.cascade_path}"
            )

    # ------------------------------------------------------------------
    # Preprocessing
    # ------------------------------------------------------------------
    def to_grayscale(self, frame: np.ndarray) -> np.ndarray:
        """Convert an input frame to grayscale."""
        if frame is None:
            raise DetectionError("Input frame is None.")
        if len(frame.shape) == 2:
            gray = frame
        else:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        if self.config.equalize_histogram:
            gray = cv2.equalizeHist(gray)
        return gray

    # ------------------------------------------------------------------
    # Detection
    # ------------------------------------------------------------------
    def detect_faces(self, frame: np.ndarray) -> List[Tuple[int, int, int, int]]:
        """Detect faces and return bounding boxes."""
        gray = self.to_grayscale(frame)
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=self.config.scale_factor,
            minNeighbors=self.config.min_neighbors,
            minSize=self.config.min_size,
        )
        return list(faces)

    def extract_face_rois(
        self,
        frame: np.ndarray,
        resize: bool = True,
    ) -> List[np.ndarray]:
        """Extract face regions of interest from a frame."""
        gray = self.to_grayscale(frame)
        faces = self.detect_faces(frame)
        rois: List[np.ndarray] = []

        for (x, y, w, h) in faces:
            roi = gray[y:y + h, x:x + w]
            if resize:
                roi = cv2.resize(roi, self.config.face_size)
            rois.append(roi)

        return rois

    def detect_and_package(
        self,
        frame: np.ndarray,
        camera_view: Optional[str] = None,
    ) -> Dict[str, object]:
        """Detect faces and return a packaged detection result."""
        gray = self.to_grayscale(frame)
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=self.config.scale_factor,
            minNeighbors=self.config.min_neighbors,
            minSize=self.config.min_size,
        )

        face_rois: List[np.ndarray] = []
        face_boxes: List[Tuple[int, int, int, int]] = []

        for (x, y, w, h) in faces:
            roi = gray[y:y + h, x:x + w]
            roi = cv2.resize(roi, self.config.face_size)
            face_rois.append(roi)
            face_boxes.append((int(x), int(y), int(w), int(h)))

        return {
            "camera_view": camera_view,
            "num_faces": len(face_rois),
            "boxes": face_boxes,
            "rois": face_rois,
            "success": len(face_rois) > 0,
        }

    def detect_from_multi_view_frames(
        self,
        frames: Dict[str, np.ndarray],
    ) -> Dict[str, Dict[str, object]]:
        """Run detection on a multi-view frame dictionary."""
        results: Dict[str, Dict[str, object]] = {}
        for camera_view, frame in frames.items():
            results[camera_view] = self.detect_and_package(
                frame=frame,
                camera_view=camera_view,
            )
        return results

    # ------------------------------------------------------------------
    # Visualization helpers
    # ------------------------------------------------------------------
    def draw_boxes(
        self,
        frame: np.ndarray,
        boxes: List[Tuple[int, int, int, int]],
        label: Optional[str] = None,
    ) -> np.ndarray:
        """Draw detected face boxes for UI preview or screenshots."""
        output = frame.copy()
        for (x, y, w, h) in boxes:
            cv2.rectangle(output, (x, y), (x + w, y + h), (0, 255, 0), 2)
            if label:
                cv2.putText(
                    output,
                    label,
                    (x, max(y - 10, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2,
                    cv2.LINE_AA,
                )
        return output

    def best_single_face_roi(self, frame: np.ndarray) -> Optional[np.ndarray]:
        """Return the largest detected face ROI from a frame, if available."""
        gray = self.to_grayscale(frame)
        faces = self.detect_faces(frame)
        if not faces:
            return None

        largest = max(faces, key=lambda box: box[2] * box[3])
        x, y, w, h = largest
        roi = gray[y:y + h, x:x + w]
        roi = cv2.resize(roi, self.config.face_size)
        return roi

    @staticmethod
    def validate_detection_set(
        detection_results: Dict[str, Dict[str, object]],
        require_all_views: bool = False,
    ) -> Dict[str, object]:
        """Summarize whether detection requirements were satisfied."""
        total_views = len(detection_results)
        successful_views = sum(
            1 for result in detection_results.values() if result.get("success")
        )

        if require_all_views:
            is_valid = successful_views == total_views
        else:
            is_valid = successful_views >= 1

        return {
            "total_views": total_views,
            "successful_views": successful_views,
            "requirement_met": is_valid,
        }

    @staticmethod
    def _require_cv2() -> None:
        if cv2 is None:
            raise DetectionError(
                "OpenCV is required for face detection. Install opencv-python and "
                "opencv-contrib-python in your active environment."
            )


def get_default_detector() -> FaceDetectionModule:
    """Factory used by UI and experiments."""
    return FaceDetectionModule()
