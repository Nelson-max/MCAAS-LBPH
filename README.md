# MCAAS-LBPH-THESIS

This is the cleaned thesis project structure prepared from the uploaded baseline system.

## Purpose
This version separates the research contribution from the legacy UI-heavy code. The core focus is:
- LBPH-based face recognition
- multi-view / multi-camera input
- feature-level fusion
- decision-level fusion
- attendance decision logic
- experiment-friendly structure

## Current state
- `legacy/` contains preserved copies of the original key files
- `ui/` contains lightweight interface placeholders
- `core/` contains the new module boundaries for the refactor
- `models/` stores Haar cascade and trained LBPH models
- `data/` is prepared for structured train/test organization
- `outputs/` is prepared for attendance logs, screenshots, and experiment summaries

## Next implementation order
1. Implement dataset manager
2. Implement capture module
3. Implement detection + preprocessing
4. Refactor LBPH training
5. Build recognition pipeline
6. Add fusion logic
7. Connect UI
8. Run experiments


## Dataset manager and folder logic
The dataset now follows a strict multi-view layout:

```text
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
```

Implemented in `core/dataset_manager.py`.

Main responsibilities:
- create train/test directories
- create per-student multi-view folders
- generate clean filenames
- save images to the correct location
- list samples for training and testing
- validate whether each student has enough images per camera view
- export a JSON dataset manifest for experiment tracking

Quick start:
1. Run `python experiments/setup_dataset.py`
2. Use `DatasetManager.ensure_student_structure(student_id, split="train")` during enrollment
3. Save captured images with `DatasetManager.save_image(...)`
4. Validate student completeness before training


## Capture module
The capture layer is now implemented in `core/capture.py`.

It supports:
- enrollment capture that saves through `DatasetManager`
- guided single-camera enrollment when three physical cameras are not available
- attendance-session frame capture for recognition
- optional saving of raw attendance snapshots for thesis screenshots

Main methods:
- `capture_and_save_enrollment_set(...)`
- `guided_single_camera_enrollment(...)`
- `capture_attendance_session_frames()`
- `capture_attendance_and_optionally_save(...)`
- `save_frame_for_view(...)`

Why this matters:
- **Admin registration** can now save student images into the structured thesis dataset
- **Lecturer attendance start** can capture the current classroom frames for recognition
- the implementation stays aligned with the thesis while keeping the optimization stage as the main contribution


## Detection module
The face detection layer is now implemented in `core/detect.py`.

It supports:
- grayscale conversion and histogram equalization
- face detection using Haar Cascade
- ROI extraction and resizing
- packaged detection results for each camera view
- validation of whether required views contain usable faces
- boxed preview generation for UI and thesis screenshots

Main methods:
- `detect_faces(...)`
- `extract_face_rois(...)`
- `detect_and_package(...)`
- `detect_from_multi_view_frames(...)`
- `best_single_face_roi(...)`
- `validate_detection_set(...)`

Related file:
- `core/preprocess.py` for basic face normalization helpers


## Training module
The LBPH training layer is now implemented in `core/train_lbph.py`.

It supports:
- configurable LBPH parameter training
- single-view baseline training
- pooled multi-view training
- XML model export
- JSON metadata export for experiment tracking

Main functions:
- `train_baseline_single_view(...)`
- `train_multi_view_pooled(...)`

Main class:
- `LBPHTrainer`

Experiment script:
- `experiments/run_training.py`

Example:
```bash
python experiments/run_training.py --mode single --view camera1_frontal
python experiments/run_training.py --mode pooled --radius 2 --neighbors 16
```


## Recognition module
The LBPH recognition layer is now implemented in `core/recognize.py`.

It supports:
- loading trained LBPH XML models
- reading label-to-student mappings from JSON metadata
- predicting identity from detected face ROIs
- threshold-based acceptance and rejection
- per-view packaged recognition outputs
- multi-view recognition summaries before fusion

Main classes and methods:
- `LBPHRecognizerService`
- `load_model(...)`
- `predict_face(...)`
- `recognize_from_detection_result(...)`
- `recognize_from_multi_view_detection(...)`
- `summarize_recognition_set(...)`

Experiment script:
- `experiments/test_recognition_module.py`


## Fusion module
The multi-view fusion layer is now implemented in `core/fusion.py`.

It supports:
- decision-level fusion using majority agreement
- confidence-based conflict resolution
- configurable minimum agreement requirement
- feature-level input packaging scaffold for later experiments

Main methods:
- `decision_level_fusion(...)`
- `package_feature_level_inputs(...)`
- `summarize_fusion_result(...)`

Experiment script:
- `experiments/test_fusion_module.py`

Important note:
- Decision-level fusion is fully implemented now.
- Feature-level fusion is scaffolded as a packaged multi-view ROI step and will be completed further when we refine the experiment pipeline.


## Attendance logic module
The attendance decision layer is now implemented in `core/attendance_logic.py`.

It supports:
- evaluating fused identity results
- rejecting unknown identities
- blocking duplicate marks in the same session
- writing attendance logs to CSV
- writing attendance logs to JSONL
- resetting a session between classes

Main methods:
- `evaluate_fusion_result(...)`
- `mark_attendance(...)`
- `process_fusion_result(...)`
- `reset_session()`

Experiment script:
- `experiments/test_attendance_logic.py`

This module is important for the thesis because it makes the final attendance
decision explicit and testable, instead of mixing it directly into UI code.


## UI connection step
A lightweight demonstration interface is now connected in the `ui/` folder.

Files added:
- `app.py`
- `ui/main_window.py`
- `ui/enrollment_view.py`
- `ui/attendance_view.py`
- `ui/demo_view.py`

What this UI does:
- prepares student folder structures for enrollment
- runs the attendance recognition pipeline
- displays detection, recognition, fusion, and attendance outputs
- supports screenshot generation for Chapter 4

Important note:
- The UI is a support layer for interaction and presentation.
- The research contribution remains in the optimized recognition pipeline, not in interface design.


## Experiment runner and comparison pipeline
The project now includes a thesis-friendly experiment workflow.

Scripts added:
- `experiments/run_baseline.py`
- `experiments/run_feature_fusion.py`
- `experiments/run_decision_fusion.py`
- `experiments/compare_results.py`
- `experiments/run_all_experiments.py`

What they do:
- train baseline and multi-view models
- evaluate single-view and multi-view behavior on the `test/` split
- save detailed JSON outputs for each experiment
- export a compact comparison summary to JSON and CSV

Main output files:
- `outputs/experiments/baseline_single_view_result.json`
- `outputs/experiments/feature_prepared_result.json`
- `outputs/experiments/decision_fusion_result.json`
- `outputs/experiments/comparison_summary.json`
- `outputs/experiments/comparison_summary.csv`

These files will be useful later for:
- Chapter 4 tables
- accuracy comparisons
- processing-time comparison
- graph generation

