from __future__ import annotations

"""Run a multi-view pooled / feature-prepared experiment.

Note:
This experiment uses the current multi-view pooled LBPH training path together
with the feature-level packaging scaffold. It is a practical bridge for the
thesis while the deeper feature-level descriptor experiment is refined later.
"""

import json
import time
from pathlib import Path
from typing import Dict, List

from config.settings import EXPERIMENTS_OUTPUT_DIR, CAMERA_VIEW_NAMES
from config.settings import EXPERIMENTS_OUTPUT_DIR, DATA_ROOT
from core.dataset_manager import DatasetManager
from core.detect import FaceDetectionModule
from core.fusion import FusionModule
from core.recognize import LBPHRecognizerService, RecognitionConfig
from core.train_lbph import LBPHTrainer, LBPHTrainingConfig


def evaluate_feature_prepared(
    recognizer: LBPHRecognizerService,
    detector: FaceDetectionModule,
    fusion: FusionModule,
    dataset_manager: DatasetManager,
) -> Dict[str, object]:
    test_root = dataset_manager.root_dir / "test"
    total = 0
    correct = 0
    unknown = 0
    total_time = 0.0
    per_sample: List[Dict[str, object]] = []

    for student_dir in sorted([p for p in test_root.iterdir() if p.is_dir()]):
        student_id = student_dir.name
        view_files = []
        for view_name in CAMERA_VIEW_NAMES:
            view_dir = student_dir / view_name
            files = sorted([p for p in view_dir.glob("*") if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".bmp"}]) if view_dir.exists() else []
            view_files.append(files)

        max_len = min([len(files) for files in view_files]) if view_files and all(view_files) else 0
        if max_len == 0:
            continue

        import cv2

        for idx in range(max_len):
            frames = {}
            for view_name, files in zip(CAMERA_VIEW_NAMES, view_files):
                frame = cv2.imread(str(files[idx]))
                if frame is not None:
                    frames[view_name] = frame

            if not frames:
                continue

            start = time.perf_counter()

            import cv2

            predictions = []

            for view_name, frame in frames.items():
                if frame is None:
                    continue

                # Test images are already saved ROI faces
                face_roi = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                face_roi = cv2.resize(face_roi, (200, 200))

                pred = recognizer.predict_face(face_roi)

                predictions.append(
                    {
                        "view_name": view_name,
                        **pred,
                    }
                )

            if predictions:
                best = min(predictions, key=lambda p: float(p["confidence"]))
                predicted = best["student_id"] if best.get("accepted") else "unknown"
            else:
                best = None
                predicted = "unknown"

            elapsed = time.perf_counter() - start
            total += 1
            total_time += elapsed

            if predicted == "unknown":
                unknown += 1
            if predicted == student_id:
                correct += 1

            per_sample.append(
                {
                    "student_id": student_id,
                    "predicted": predicted,
                    "best_prediction": best,
                    "selected_views": len(predictions),
                    "elapsed_seconds": elapsed,
                }
            )

    accuracy = (correct / total) if total else 0.0
    avg_time = (total_time / total) if total else 0.0
    fps = (1.0 / avg_time) if avg_time > 0 else 0.0

    return {
        "experiment_type": "feature_prepared_multiview",
        "total_samples": total,
        "correct_predictions": correct,
        "unknown_predictions": unknown,
        "accuracy": accuracy,
        "average_processing_time_seconds": avg_time,
        "fps_estimate": fps,
        "per_sample": per_sample,
    }


def main() -> None:
    dataset_manager = DatasetManager(root_dir=DATA_ROOT)
    detector = FaceDetectionModule()
    fusion = FusionModule()

    training_config = LBPHTrainingConfig(
        selected_view=None,
        use_all_views=True,
        model_name_prefix="lbph_feature_prepared",
    )
    trainer = LBPHTrainer(dataset_manager=dataset_manager, config=training_config)
    metadata = trainer.train()

    recognizer = LBPHRecognizerService(
        config=RecognitionConfig(
            model_path=Path(metadata["model_path"]),
            metadata_path=Path(metadata["metadata_path"]),
            threshold=80.0,
        )
    )

    result = evaluate_feature_prepared(
        recognizer=recognizer,
        detector=detector,
        fusion=fusion,
        dataset_manager=dataset_manager,
    )

    output_path = EXPERIMENTS_OUTPUT_DIR / "feature_prepared_result.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, default=str)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
