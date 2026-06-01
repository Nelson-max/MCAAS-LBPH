from __future__ import annotations

"""Basic preprocessing helpers used before training and recognition."""

from typing import Tuple

try:
    import cv2  # type: ignore
except Exception:  # pragma: no cover
    cv2 = None

import numpy as np


class PreprocessError(RuntimeError):
    pass


def require_cv2() -> None:
    if cv2 is None:
        raise PreprocessError("OpenCV is required for preprocessing operations.")


def resize_face(face_roi: np.ndarray, size: Tuple[int, int] = (200, 200)) -> np.ndarray:
    require_cv2()
    return cv2.resize(face_roi, size)


def normalize_grayscale(face_roi: np.ndarray) -> np.ndarray:
    require_cv2()
    if len(face_roi.shape) != 2:
        raise PreprocessError("Expected a grayscale face ROI.")
    return cv2.equalizeHist(face_roi)


def preprocess_face(face_roi: np.ndarray, size: Tuple[int, int] = (200, 200)) -> np.ndarray:
    face_roi = resize_face(face_roi, size=size)
    return normalize_grayscale(face_roi)
