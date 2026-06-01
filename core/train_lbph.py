from __future__ import annotations

"""LBPH training utilities for the thesis attendance system.

This module trains LBPH models from the structured thesis dataset.
It supports:
- configurable LBPH parameters
- training from one selected camera view (baseline)
- training from all views combined (multi-view pooled baseline)
- model and metadata export for experiment tracking

Note:
True feature-level fusion may later require custom descriptor extraction logic.
At this stage, this module builds robust experiment-ready LBPH models from the
organized dataset and parameter settings needed for the thesis workflow.
"""

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    import cv2  # type: ignore
except Exception:  # pragma: no cover
    cv2 = None

import json
import numpy as np

from config.settings import CAMERA_VIEW_NAMES, DATA_ROOT, MODELS_DIR, SAVED_MODELS_DIR
from core.dataset_manager import DatasetManager
from core.preprocess import preprocess_face


@dataclass
class LBPHTrainingConfig:
    radius: int = 1
    neighbors: int = 8
    grid_x: int = 8
    grid_y: int = 8
    split: str = "train"
    use_all_views: bool = True
    selected_view: Optional[str] = None
    min_images_per_student: int = 1
    model_name_prefix: str = "lbph"


class TrainingError(RuntimeError):
    """Raised when LBPH training cannot proceed."""


class LBPHTrainer:
    """Train and export LBPH models from the thesis dataset."""

    def __init__(
        self,
        dataset_manager: Optional[DatasetManager] = None,
        config: Optional[LBPHTrainingConfig] = None,
    ) -> None:
        self.config = config or LBPHTrainingConfig()
        self.dataset_manager = dataset_manager or DatasetManager(root_dir=DATA_ROOT)
        self._require_cv2()

    # ------------------------------------------------------------------
    # Data loading
    # ------------------------------------------------------------------
    def load_training_samples(self) -> Tuple[List[np.ndarray], List[int], Dict[int, str]]:
        """Load face images and numeric labels from the dataset structure."""
        split_dir = self.dataset_manager.root_dir / self.config.split
        if not split_dir.exists():
            raise TrainingError(f"Training split does not exist: {split_dir}")

        images: List[np.ndarray] = []
        labels: List[int] = []
        label_to_student: Dict[int, str] = {}

        student_dirs = sorted([p for p in split_dir.iterdir() if p.is_dir()])
        if not student_dirs:
            raise TrainingError(f"No student folders found in: {split_dir}")

        label_counter = 0
        for student_dir in student_dirs:
            student_id = student_dir.name
            if self.config.selected_view and self.config.selected_view not in CAMERA_VIEW_NAMES:
                raise TrainingError(f"Invalid selected_view: {self.config.selected_view}")

            views = [self.config.selected_view] if self.config.selected_view else list(CAMERA_VIEW_NAMES)
            student_samples = 0

            for camera_view in views:
                view_dir = student_dir / camera_view
                if not view_dir.exists():
                    continue

                for image_path in sorted(view_dir.glob("*")):
                    if image_path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".bmp"}:
                        continue
                    face = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)
                    if face is None:
                        continue
                    face = preprocess_face(face)
                    images.append(face)
                    labels.append(label_counter)
                    student_samples += 1

            if student_samples >= self.config.min_images_per_student:
                label_to_student[label_counter] = student_id
                label_counter += 1
            else:
                # Remove any images added for undersampled students
                while labels and labels[-1] == label_counter:
                    labels.pop()
                    images.pop()

        if not images or not labels or not label_to_student:
            raise TrainingError("No valid training samples loaded from the dataset.")

        return images, labels, label_to_student

    # ------------------------------------------------------------------
    # Training
    # ------------------------------------------------------------------
    def create_recognizer(self):
        """Create an LBPH recognizer with configured parameters."""
        try:
            recognizer = cv2.face.LBPHFaceRecognizer_create(
                radius=self.config.radius,
                neighbors=self.config.neighbors,
                grid_x=self.config.grid_x,
                grid_y=self.config.grid_y,
            )
        except AttributeError as exc:
            raise TrainingError(
                "cv2.face is unavailable. Install opencv-contrib-python, not only opencv-python."
            ) from exc
        return recognizer

    def train(self) -> Dict[str, object]:
        """Train the model and save it to disk with metadata."""
        images, labels, label_to_student = self.load_training_samples()
        recognizer = self.create_recognizer()

        recognizer.train(images, np.array(labels))
        model_path = self._build_model_path()
        metadata_path = model_path.with_suffix(".json")

        model_path.parent.mkdir(parents=True, exist_ok=True)
        recognizer.write(str(model_path))

        metadata = {
            "model_path": str(model_path),
            "metadata_path": str(metadata_path),
            "config": asdict(self.config),
            "num_images": len(images),
            "num_labels": len(label_to_student),
            "label_to_student": label_to_student,
        }

        with open(metadata_path, "w", encoding="utf-8") as f:
            json.dump(metadata, f, indent=2)

        return metadata

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    def _build_model_path(self) -> Path:
        if self.config.selected_view:
            view_tag = self.config.selected_view
        else:
            view_tag = "all_views"

        filename = (
            f"{self.config.model_name_prefix}_"
            f"r{self.config.radius}_n{self.config.neighbors}_"
            f"gx{self.config.grid_x}_gy{self.config.grid_y}_"
            f"{view_tag}.xml"
        )
        return SAVED_MODELS_DIR / filename

    @staticmethod
    def summarize_training_split(dataset_manager: Optional[DatasetManager] = None) -> Dict[str, object]:
        dm = dataset_manager or DatasetManager(root_dir=DATA_ROOT)
        summary = dm.summarize_split("train")
        return summary

    @staticmethod
    def _require_cv2() -> None:
        if cv2 is None:
            raise TrainingError(
                "OpenCV is required for training. Install opencv-python and "
                "opencv-contrib-python in your active environment."
            )


def train_baseline_single_view(view_name: str = "camera1_frontal") -> Dict[str, object]:
    """Train a baseline LBPH model from one selected view."""
    config = LBPHTrainingConfig(
        selected_view=view_name,
        use_all_views=False,
        model_name_prefix="lbph_baseline_singleview",
    )
    return LBPHTrainer(config=config).train()


def train_multi_view_pooled() -> Dict[str, object]:
    """Train a pooled LBPH model using all camera views from the training split."""
    config = LBPHTrainingConfig(
        selected_view=None,
        use_all_views=True,
        model_name_prefix="lbph_multiview_pooled",
    )
    return LBPHTrainer(config=config).train()



def train_all_defense_models() -> Dict[str, object]:
    """Train the models needed for the final live defense demo.

    It trains:
    - one view-specific model per camera view, used by the live Attendance UI;
    - one pooled all-views model, used by experiments and as a fallback.
    """
    results: Dict[str, object] = {"single_view_models": {}, "pooled_model": None}

    for view_name in CAMERA_VIEW_NAMES:
        results["single_view_models"][view_name] = train_baseline_single_view(view_name)

    results["pooled_model"] = train_multi_view_pooled()
    return results


if __name__ == "__main__":
    import json

    metadata = train_all_defense_models()
    print(json.dumps(metadata, indent=2))
