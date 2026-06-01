"""Small helper script to initialize the thesis dataset structure.

Run from the project root:
    python experiments/setup_dataset.py
"""
from config.settings import CAMERA_VIEWS, DATA_ROOT, ensure_runtime_directories
from core.dataset_manager import DatasetManager


def main() -> None:
    ensure_runtime_directories()
    manager = DatasetManager(DATA_ROOT, camera_views=CAMERA_VIEWS)
    manager.initialize_structure()
    manifest = manager.export_manifest(DATA_ROOT / "dataset_manifest.json")
    print("Dataset structure initialized.")
    print(f"Manifest written to: {manifest}")
    print("Expected camera views:")
    for key, label in CAMERA_VIEWS.items():
        print(f"- {key} ({label})")


if __name__ == "__main__":
    main()
