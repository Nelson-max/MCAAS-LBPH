from __future__ import annotations
from config.settings import CAMERA_VIEW_NAMES

"""Dataset manager for multi-view attendance experiments.

This module standardizes how enrollment and test images are stored for the thesis
implementation. The target layout is:

    data/
      train/
        student_001/
          camera1_frontal/
          camera2_left/
          camera3_right/
      test/
        student_001/
          camera1_frontal/
          camera2_left/
          camera3_right/

The manager supports:
- creating the required folder tree
- generating safe and consistent filenames
- saving images to the correct split / student / camera folder
- listing samples for training or testing
- validating dataset completeness
- exporting a simple manifest for experiments
"""

from dataclasses import dataclass
from datetime import datetime
import json
import re
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional


try:
    import cv2  # type: ignore
except Exception:  # pragma: no cover
    cv2 = None



VALID_SPLITS = {"train", "test"}
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp"}


@dataclass(frozen=True)
class SampleRecord:
    split: str
    student_id: str
    camera_view: str
    path: Path

    def to_dict(self) -> Dict[str, str]:
        return {
            "split": self.split,
            "student_id": self.student_id,
            "camera_view": self.camera_view,
            "path": str(self.path),
        }


class DatasetManager:
    """Manages the thesis dataset folder layout and sample bookkeeping."""

    def __init__(
        self,
        root_dir: str | Path,
        camera_views: Optional[Dict[str, str]] = None,
        image_suffix: str = ".jpg",
    ) -> None:
        self.root_dir = Path(root_dir)
        self.camera_views = camera_views or {view: view for view in CAMERA_VIEW_NAMES}
        self.image_suffix = image_suffix.lower()
        if not self.image_suffix.startswith("."):
            self.image_suffix = f".{self.image_suffix}"

    # ---------------------------------------------------------------------
    # Basic path helpers
    # ---------------------------------------------------------------------
    @property
    def train_dir(self) -> Path:
        return self.root_dir / "train"

    @property
    def test_dir(self) -> Path:
        return self.root_dir / "test"

    def initialize_structure(self) -> None:
        """Create the base train/test directories if they do not exist."""
        self.train_dir.mkdir(parents=True, exist_ok=True)
        self.test_dir.mkdir(parents=True, exist_ok=True)

    def normalize_student_id(self, student_id: str) -> str:
        """Return a safe student folder name.

        Examples:
        - "M02935/2024" -> "M02935_2024"
        - "student 001" -> "student_001"
        """
        value = student_id.strip()
        value = re.sub(r"[^A-Za-z0-9_-]+", "_", value)
        value = re.sub(r"_+", "_", value)
        return value.strip("_")

    def get_student_dir(self, split: str, student_id: str) -> Path:
        self._validate_split(split)
        student = self.normalize_student_id(student_id)
        return self.root_dir / split / student

    def get_camera_dir(self, split: str, student_id: str, camera_view: str) -> Path:
        self._validate_split(split)
        self._validate_camera_view(camera_view)
        return self.get_student_dir(split, student_id) / camera_view

    def ensure_student_structure(self, student_id: str, split: str = "train") -> Dict[str, Path]:
        """Create all required camera folders for a student in a given split."""
        self.initialize_structure()
        created: Dict[str, Path] = {}
        for camera_view in self.camera_views:
            folder = self.get_camera_dir(split, student_id, camera_view)
            folder.mkdir(parents=True, exist_ok=True)
            created[camera_view] = folder
        return created

    def ensure_student_in_all_splits(self, student_id: str) -> Dict[str, Dict[str, Path]]:
        return {
            "train": self.ensure_student_structure(student_id, "train"),
            "test": self.ensure_student_structure(student_id, "test"),
        }

    # ---------------------------------------------------------------------
    # File naming and saving
    # ---------------------------------------------------------------------
    def _next_sequence_number(self, folder: Path) -> int:
        existing_numbers: List[int] = []
        for image_file in folder.iterdir() if folder.exists() else []:
            if image_file.suffix.lower() not in IMAGE_EXTENSIONS:
                continue
            match = re.search(r"_(\d{3,})\.[A-Za-z0-9]+$", image_file.name)
            if match:
                existing_numbers.append(int(match.group(1)))
        return (max(existing_numbers) + 1) if existing_numbers else 1

    def build_filename(
        self,
        student_id: str,
        camera_view: str,
        sequence: Optional[int] = None,
        timestamp: bool = False,
    ) -> str:
        student = self.normalize_student_id(student_id)
        self._validate_camera_view(camera_view)
        if sequence is None:
            raise ValueError("sequence must be provided or generated through get_next_image_path")
        parts = [student, camera_view, f"{sequence:03d}"]
        if timestamp:
            parts.append(datetime.now().strftime("%Y%m%d_%H%M%S"))
        return "_".join(parts) + self.image_suffix

    def get_next_image_path(
        self,
        split: str,
        student_id: str,
        camera_view: str,
        timestamp: bool = False,
    ) -> Path:
        folder = self.get_camera_dir(split, student_id, camera_view)
        folder.mkdir(parents=True, exist_ok=True)
        sequence = self._next_sequence_number(folder)
        return folder / self.build_filename(student_id, camera_view, sequence, timestamp=timestamp)

    def save_image(
        self,
        image: Any,
        split: str,
        student_id: str,
        camera_view: str,
        timestamp: bool = False,
    ) -> Path:
        """Save an OpenCV image array to the dataset.

        Raises:
            RuntimeError: if OpenCV is unavailable.
            ValueError: if the image is empty or invalid.
        """
        if cv2 is None:
            raise RuntimeError("OpenCV is not available. Install opencv-python / opencv-contrib-python.")
        if image is None:
            raise ValueError("Cannot save an empty image.")

        save_path = self.get_next_image_path(split, student_id, camera_view, timestamp=timestamp)
        success = cv2.imwrite(str(save_path), image)
        if not success:
            raise IOError(f"Failed to save image to {save_path}")
        return save_path

    # ---------------------------------------------------------------------
    # Listing and validation
    # ---------------------------------------------------------------------
    def list_samples(
        self,
        split: Optional[str] = None,
        student_id: Optional[str] = None,
        camera_view: Optional[str] = None,
    ) -> List[SampleRecord]:
        """List matching samples from the dataset."""
        splits = [split] if split else sorted(VALID_SPLITS)
        records: List[SampleRecord] = []
        normalized_student_id = self.normalize_student_id(student_id) if student_id else None

        for split_name in splits:
            self._validate_split(split_name)
            split_dir = self.root_dir / split_name
            if not split_dir.exists():
                continue
            for student_dir in sorted(p for p in split_dir.iterdir() if p.is_dir()):
                if normalized_student_id and student_dir.name != normalized_student_id:
                    continue
                camera_dirs: Iterable[Path]
                if camera_view:
                    self._validate_camera_view(camera_view)
                    camera_dirs = [student_dir / camera_view]
                else:
                    camera_dirs = [p for p in student_dir.iterdir() if p.is_dir()]
                for cam_dir in camera_dirs:
                    if not cam_dir.exists():
                        continue
                    for image_file in sorted(cam_dir.iterdir()):
                        if image_file.suffix.lower() in IMAGE_EXTENSIONS:
                            records.append(
                                SampleRecord(
                                    split=split_name,
                                    student_id=student_dir.name,
                                    camera_view=cam_dir.name,
                                    path=image_file,
                                )
                            )
        return records

    def dataset_summary(self) -> Dict[str, Any]:
        summary: Dict[str, Any] = {"splits": {}}
        for split in sorted(VALID_SPLITS):
            split_records = self.list_samples(split=split)
            split_info: Dict[str, Any] = {
                "total_images": len(split_records),
                "students": {},
            }
            for record in split_records:
                student_info = split_info["students"].setdefault(
                    record.student_id,
                    {view: 0 for view in self.camera_views.keys()},
                )
                if record.camera_view in student_info:
                    student_info[record.camera_view] += 1
            summary["splits"][split] = split_info
        return summary

    def validate_student(
        self,
        student_id: str,
        split: str = "train",
        min_images_per_view: int = 1,
    ) -> Dict[str, Any]:
        """Validate whether a student has enough images in every view."""
        student = self.normalize_student_id(student_id)
        counts = {view: 0 for view in self.camera_views.keys()}
        for record in self.list_samples(split=split, student_id=student):
            if record.camera_view in counts:
                counts[record.camera_view] += 1
        missing_views = [view for view, count in counts.items() if count < min_images_per_view]
        return {
            "student_id": student,
            "split": split,
            "counts": counts,
            "min_images_per_view": min_images_per_view,
            "is_valid": len(missing_views) == 0,
            "missing_views": missing_views,
        }

    def export_manifest(self, destination: str | Path) -> Path:
        """Export a JSON manifest describing all samples and counts."""
        destination = Path(destination)
        destination.parent.mkdir(parents=True, exist_ok=True)
        manifest = {
            "generated_at": datetime.now().isoformat(timespec="seconds"),
            "root_dir": str(self.root_dir),
            "camera_views": self.camera_views,
            "summary": self.dataset_summary(),
            "samples": [record.to_dict() for record in self.list_samples()],
        }
        destination.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        return destination

    # ---------------------------------------------------------------------
    # Helpers
    # ---------------------------------------------------------------------
    def _validate_split(self, split: str) -> None:
        if split not in VALID_SPLITS:
            raise ValueError(f"Invalid split '{split}'. Expected one of: {sorted(VALID_SPLITS)}")

    def _validate_camera_view(self, camera_view: str) -> None:
        if camera_view not in self.camera_views:
            raise ValueError(
                f"Invalid camera_view '{camera_view}'. Expected one of: {list(self.camera_views.keys())}"
            )
