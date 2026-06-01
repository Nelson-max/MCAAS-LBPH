from __future__ import annotations

"""Compare experiment result files and export a thesis-friendly summary."""

import json
import csv
from pathlib import Path
from typing import Dict, List

from config.settings import EXPERIMENTS_OUTPUT_DIR

RESULT_FILES = [
    "baseline_single_view_result.json",
    "feature_prepared_result.json",
    "decision_fusion_result.json",
]


def load_results() -> List[Dict[str, object]]:
    results = []
    for filename in RESULT_FILES:
        path = EXPERIMENTS_OUTPUT_DIR / filename
        if not path.exists():
            continue
        with open(path, "r", encoding="utf-8") as f:
            results.append(json.load(f))
    return results


def build_summary_rows(results: List[Dict[str, object]]) -> List[Dict[str, object]]:
    rows = []
    for result in results:
        rows.append(
            {
                "experiment_type": result.get("experiment_type"),
                "total_samples": result.get("total_samples"),
                "correct_predictions": result.get("correct_predictions"),
                "unknown_predictions": result.get("unknown_predictions"),
                "accuracy": result.get("accuracy"),
                "average_processing_time_seconds": result.get("average_processing_time_seconds"),
                "fps_estimate": result.get("fps_estimate"),
            }
        )
    return rows


def save_summary(rows: List[Dict[str, object]]) -> None:
    json_path = EXPERIMENTS_OUTPUT_DIR / "comparison_summary.json"
    csv_path = EXPERIMENTS_OUTPUT_DIR / "comparison_summary.csv"

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2, default=str)

    if rows:
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)


def main() -> None:
    results = load_results()
    rows = build_summary_rows(results)
    save_summary(rows)
    print(json.dumps(rows, indent=2, default=str))


if __name__ == "__main__":
    main()
