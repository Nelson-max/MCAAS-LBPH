from __future__ import annotations

"""Run a baseline single-view LBPH experiment."""

import json
import time
from pathlib import Path
from typing import Dict, List

from config.settings import EXPERIMENTS_OUTPUT_DIR, DATA_ROOT
from core.dataset_manager import DatasetManager
from core.detect import FaceDetectionModule
from core.fusion import FusionModule
from core.recognize import LBPHRecognizerService, RecognitionConfig
from core.train_lbph import LBPHTrainer, LBPHTrainingConfig


def evaluate_single_view(
    recognizer: LBPHRecognizerService,
    detector: FaceDetectionModule,
    dataset_manager: DatasetManager,
    view_name: str = "camera1_frontal",
) -> Dict[str, object]:
    test_root = dataset_manager.root_dir / "test"
    total = 0
    correct = 0
    unknown = 0
    total_time = 0.0
    per_sample: List[Dict[str, object]] = []

    import cv2

    for student_dir in sorted([p for p in test_root.iterdir() if p.is_dir()]):
        student_id = student_dir.name
        view_dir = student_dir / view_name
        if not view_dir.exists():
            continue

        for image_path in sorted(view_dir.glob("*")):
            if image_path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".bmp"}:
                continue

            # Load saved ROI directly as grayscale
            face_roi = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)
            if face_roi is None:
                continue

            face_roi = cv2.resize(face_roi, (200, 200))

            start = time.perf_counter()
            prediction = recognizer.predict_face(face_roi)
            elapsed = time.perf_counter() - start

            total += 1
            total_time += elapsed

            predicted = prediction.get("student_id", "unknown")

            if predicted == "unknown":
                unknown += 1
            if predicted == student_id:
                correct += 1

            per_sample.append(
                {
                    "student_id": student_id,
                    "image_path": str(image_path),
                    "predicted": predicted,
                    "confidence": prediction.get("confidence"),
                    "accepted": prediction.get("accepted"),
                    "elapsed_seconds": elapsed,
                }
            )

    accuracy = (correct / total) if total else 0.0
    avg_time = (total_time / total) if total else 0.0
    fps = (1.0 / avg_time) if avg_time > 0 else 0.0

    return {
        "experiment_type": "baseline_single_view",
        "view_name": view_name,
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

    training_config = LBPHTrainingConfig(
        selected_view="camera1_frontal",
        use_all_views=False,
        model_name_prefix="lbph_baseline_singleview",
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

    result = evaluate_single_view(
        recognizer=recognizer,
        detector=detector,
        dataset_manager=dataset_manager,
        view_name="camera1_frontal",
    )

    output_path = EXPERIMENTS_OUTPUT_DIR / "baseline_single_view_result.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, default=str)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
