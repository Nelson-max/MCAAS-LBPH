from __future__ import annotations

"""Recognition utilities for the thesis attendance system.

This module loads a trained LBPH model and performs recognition on detected face
ROIs. It is designed to sit between:
- the detection layer (which produces face ROIs per camera view)
- the fusion layer (which will combine recognition decisions later)

Supported responsibilities:
- loading XML model and JSON metadata
- predicting identity labels from face ROIs
- mapping labels back to student IDs
- packaging per-view recognition results
- filtering weak predictions using a threshold
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    import cv2  # type: ignore
except Exception:  # pragma: no cover
    cv2 = None

import json
import numpy as np

from config.settings import SAVED_MODELS_DIR
from core.preprocess import preprocess_face


@dataclass
class RecognitionConfig:
    model_path: Optional[Path] = None
    metadata_path: Optional[Path] = None
    threshold: float = 70.0
    select_largest_face_only: bool = True


class RecognitionError(RuntimeError):
    """Raised when recognition cannot run properly."""


class LBPHRecognizerService:
    """Reusable LBPH recognition service."""

    def __init__(self, config: Optional[RecognitionConfig] = None) -> None:
        self.config = config or RecognitionConfig()
        self._require_cv2()
        self.recognizer = None
        self.label_to_student: Dict[int, str] = {}

        if self.config.model_path:
            self.load_model(self.config.model_path, self.config.metadata_path)

    # ------------------------------------------------------------------
    # Model loading
    # ------------------------------------------------------------------
    def load_model(
        self,
        model_path: Path,
        metadata_path: Optional[Path] = None,
    ) -> None:
        """Load a trained LBPH XML model and its label mapping."""
        self._require_cv2()

        if not model_path.exists():
            raise RecognitionError(f"Model file not found: {model_path}")

        if metadata_path is None:
            metadata_path = model_path.with_suffix(".json")

        if not metadata_path.exists():
            raise RecognitionError(f"Model metadata not found: {metadata_path}")

        try:
            recognizer = cv2.face.LBPHFaceRecognizer_create()
        except AttributeError as exc:
            raise RecognitionError(
                "cv2.face is unavailable. Install opencv-contrib-python."
            ) from exc

        recognizer.read(str(model_path))

        with open(metadata_path, "r", encoding="utf-8") as f:
            metadata = json.load(f)

        raw_mapping = metadata.get("label_to_student", {})
        self.label_to_student = {int(k): v for k, v in raw_mapping.items()}
        self.recognizer = recognizer
        self.config.model_path = model_path
        self.config.metadata_path = metadata_path

    @classmethod
    def from_latest_model(cls) -> "LBPHRecognizerService":
        """Create a recognizer from the most recently modified saved model."""
        models = sorted(
            SAVED_MODELS_DIR.glob("*.xml"),
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )
        if not models:
            raise RecognitionError(
                f"No trained LBPH models found in: {SAVED_MODELS_DIR}"
            )
        service = cls()
        service.load_model(models[0], models[0].with_suffix(".json"))
        return service

    # ------------------------------------------------------------------
    # Prediction
    # ------------------------------------------------------------------
    def predict_face(self, face_roi: np.ndarray) -> Dict[str, object]:
        """Predict one face ROI and package the result."""
        if self.recognizer is None:
            raise RecognitionError("No recognizer loaded. Train or load a model first.")

        processed = preprocess_face(face_roi)

        label, confidence = self.recognizer.predict(processed)
        student_id = self.label_to_student.get(int(label), "unknown")
        accepted = float(confidence) <= self.config.threshold

        return {
            "label": int(label),
            "student_id": student_id if accepted else "unknown",
            "confidence": float(confidence),
            "accepted": accepted,
            "threshold": float(self.config.threshold),
        }

    def predict_multiple_faces(self, face_rois: List[np.ndarray]) -> List[Dict[str, object]]:
        """Predict a list of detected face ROIs."""
        results: List[Dict[str, object]] = []
        for roi in face_rois:
            results.append(self.predict_face(roi))
        return results

    def recognize_from_detection_result(
        self,
        detection_result: Dict[str, object],
    ) -> Dict[str, object]:
        """Recognize faces from one packaged detection result."""
        camera_view = detection_result.get("camera_view")
        rois = detection_result.get("rois", [])

        if not isinstance(rois, list):
            raise RecognitionError("Detection result 'rois' must be a list.")

        if not rois:
            return {
                "camera_view": camera_view,
                "num_predictions": 0,
                "predictions": [],
                "best_prediction": None,
                "success": False,
            }

        predictions = self.predict_multiple_faces(rois)

        # Lower confidence value means a stronger LBPH match.
        best_prediction = min(predictions, key=lambda item: item["confidence"])

        return {
            "camera_view": camera_view,
            "num_predictions": len(predictions),
            "predictions": predictions,
            "best_prediction": best_prediction,
            "success": True,
        }

    def recognize_from_multi_view_detection(
        self,
        detection_results: Dict[str, Dict[str, object]],
    ) -> Dict[str, Dict[str, object]]:
        """Recognize from all camera-view detection results."""
        results: Dict[str, Dict[str, object]] = {}
        for camera_view, detection_result in detection_results.items():
            results[camera_view] = self.recognize_from_detection_result(detection_result)
        return results

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    @staticmethod
    def summarize_recognition_set(
        recognition_results: Dict[str, Dict[str, object]],
    ) -> Dict[str, object]:
        """Summarize how many views produced accepted predictions."""
        total_views = len(recognition_results)
        successful_views = 0
        accepted_views = 0

        per_view: Dict[str, object] = {}
        for camera_view, result in recognition_results.items():
            best_prediction = result.get("best_prediction")
            success = bool(result.get("success"))
            accepted = bool(best_prediction and best_prediction.get("accepted"))

            if success:
                successful_views += 1
            if accepted:
                accepted_views += 1

            per_view[camera_view] = {
                "success": success,
                "accepted": accepted,
                "student_id": best_prediction.get("student_id") if best_prediction else None,
                "confidence": best_prediction.get("confidence") if best_prediction else None,
            }

        return {
            "total_views": total_views,
            "successful_views": successful_views,
            "accepted_views": accepted_views,
            "per_view": per_view,
        }

    @staticmethod
    def _require_cv2() -> None:
        if cv2 is None:
            raise RecognitionError(
                "OpenCV is required for recognition. Install opencv-python and "
                "opencv-contrib-python in your active environment."
            )


def get_default_recognizer() -> LBPHRecognizerService:
    """Factory that loads the newest available trained model."""
    return LBPHRecognizerService.from_latest_model()
