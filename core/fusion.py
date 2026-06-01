from __future__ import annotations

"""Fusion utilities for the thesis attendance system.

This module combines recognition outputs from multiple camera views.
It currently supports decision-level fusion directly and provides a
structured placeholder for feature-level fusion experiments.

Decision-level fusion implemented:
- majority voting across accepted view-level predictions
- confidence-based tie/conflict resolution
- configurable minimum agreement requirement

Feature-level fusion scaffold:
- packages multi-view detected face ROIs for pooled processing
- supports future descriptor-level experiments
"""

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple
from collections import Counter, defaultdict

import numpy as np


@dataclass
class DecisionFusionConfig:
    minimum_agreement: int = 2
    require_threshold_accepted: bool = True
    unknown_label: str = "unknown"


class FusionError(RuntimeError):
    """Raised when fusion inputs are invalid."""


class FusionModule:
    """Fusion service for multi-view recognition."""

    def __init__(self, config: Optional[DecisionFusionConfig] = None) -> None:
        self.config = config or DecisionFusionConfig()

    # ------------------------------------------------------------------
    # Decision-level fusion
    # ------------------------------------------------------------------
    def decision_level_fusion(
        self,
        recognition_results: Dict[str, Dict[str, object]],
    ) -> Dict[str, object]:
        """Fuse recognition results from multiple views.

        Input:
            recognition_results from `core.recognize.LBPHRecognizerService`
        Output:
            packaged final decision for attendance logic
        """
        if not isinstance(recognition_results, dict) or not recognition_results:
            raise FusionError("recognition_results must be a non-empty dictionary.")

        accepted_predictions: List[Dict[str, object]] = []
        all_best_predictions: List[Dict[str, object]] = []

        for camera_view, result in recognition_results.items():
            best_prediction = result.get("best_prediction")
            if not best_prediction:
                continue

            packaged = {
                "camera_view": camera_view,
                "student_id": best_prediction.get("student_id"),
                "confidence": best_prediction.get("confidence"),
                "accepted": bool(best_prediction.get("accepted")),
            }
            all_best_predictions.append(packaged)

            if self.config.require_threshold_accepted:
                if packaged["accepted"] and packaged["student_id"] != self.config.unknown_label:
                    accepted_predictions.append(packaged)
            else:
                if packaged["student_id"] != self.config.unknown_label:
                    accepted_predictions.append(packaged)

        if not all_best_predictions:
            return {
                "fusion_type": "decision_level",
                "final_student_id": self.config.unknown_label,
                "agreement_count": 0,
                "accepted_views": 0,
                "used_views": 0,
                "per_view_best_predictions": [],
                "decision_reason": "no_predictions",
                "success": False,
            }

        if not accepted_predictions:
            return {
                "fusion_type": "decision_level",
                "final_student_id": self.config.unknown_label,
                "agreement_count": 0,
                "accepted_views": 0,
                "used_views": len(all_best_predictions),
                "per_view_best_predictions": all_best_predictions,
                "decision_reason": "no_accepted_predictions",
                "success": False,
            }

        student_counter = Counter(pred["student_id"] for pred in accepted_predictions)
        top_student, top_count = student_counter.most_common(1)[0]

        if top_count >= self.config.minimum_agreement:
            supporting = [p for p in accepted_predictions if p["student_id"] == top_student]
            avg_conf = sum(float(p["confidence"]) for p in supporting) / len(supporting)
            return {
                "fusion_type": "decision_level",
                "final_student_id": top_student,
                "agreement_count": int(top_count),
                "accepted_views": len(accepted_predictions),
                "used_views": len(all_best_predictions),
                "average_confidence": float(avg_conf),
                "per_view_best_predictions": all_best_predictions,
                "decision_reason": "majority_agreement",
                "success": True,
            }

        # If no majority agreement, resolve by strongest confidence among accepted predictions
        strongest = min(accepted_predictions, key=lambda p: float(p["confidence"]))
        return {
            "fusion_type": "decision_level",
            "final_student_id": strongest["student_id"],
            "agreement_count": int(top_count),
            "accepted_views": len(accepted_predictions),
            "used_views": len(all_best_predictions),
            "average_confidence": float(strongest["confidence"]),
            "per_view_best_predictions": all_best_predictions,
            "decision_reason": "confidence_resolution",
            "success": True,
        }

    # ------------------------------------------------------------------
    # Feature-level fusion scaffold
    # ------------------------------------------------------------------
    def package_feature_level_inputs(
        self,
        detection_results: Dict[str, Dict[str, object]],
        use_largest_roi_per_view: bool = True,
    ) -> Dict[str, object]:
        """Prepare multi-view ROIs for future feature-level fusion experiments.

        At the current stage, this does not compute handcrafted concatenated
        LBPH descriptors directly. Instead, it packages the best available face
        ROIs from each view so the experimental pipeline can later compare:
        - pooled multi-view training
        - descriptor concatenation
        - view-combined recognition strategies
        """
        if not isinstance(detection_results, dict) or not detection_results:
            raise FusionError("detection_results must be a non-empty dictionary.")

        selected_rois: Dict[str, object] = {}
        selected_views = 0

        for camera_view, result in detection_results.items():
            rois = result.get("rois", [])
            boxes = result.get("boxes", [])

            if not rois:
                continue

            if use_largest_roi_per_view and boxes and len(rois) == len(boxes):
                areas = [int(w) * int(h) for (_, _, w, h) in boxes]
                best_index = int(np.argmax(areas))
                selected_rois[camera_view] = rois[best_index]
            else:
                selected_rois[camera_view] = rois[0]

            selected_views += 1

        return {
            "fusion_type": "feature_level_packaged",
            "selected_views": selected_views,
            "rois_by_view": selected_rois,
            "success": selected_views > 0,
        }

    # ------------------------------------------------------------------
    # Utility summaries
    # ------------------------------------------------------------------
    @staticmethod
    def summarize_fusion_result(fusion_result: Dict[str, object]) -> Dict[str, object]:
        """Create a short summary for UI, logs, and thesis screenshots."""
        return {
            "fusion_type": fusion_result.get("fusion_type"),
            "final_student_id": fusion_result.get("final_student_id"),
            "agreement_count": fusion_result.get("agreement_count"),
            "decision_reason": fusion_result.get("decision_reason"),
            "success": fusion_result.get("success", False),
        }


def get_default_fusion_module() -> FusionModule:
    return FusionModule()
