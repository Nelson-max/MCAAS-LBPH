from __future__ import annotations

"""Attendance decision and logging logic for the thesis system.

This module receives the final fused recognition result and decides whether:
- attendance should be marked
- the event should be rejected
- the event is a duplicate for the current session

It is intentionally separated from UI and recognition so that:
- the logic is testable
- the logic is explainable in the thesis
- different decision settings can be evaluated experimentally
"""

from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional, Set

import csv
import json

from config.settings import ATTENDANCE_LOGS_DIR
 

@dataclass
class AttendanceDecisionConfig:
    session_name: str = "default_session"
    allow_single_mark_per_session: bool = True
    require_successful_fusion: bool = True
    unknown_label: str = "unknown"
    attendance_filename_prefix: str = "attendance"
    include_decision_reason: bool = True


class AttendanceLogicError(RuntimeError):
    """Raised when attendance logic cannot proceed."""


class AttendanceLogicModule:
    """Control attendance marking from fusion outputs."""

    def __init__(self, config: Optional[AttendanceDecisionConfig] = None) -> None:
        self.config = config or AttendanceDecisionConfig()
        self.marked_students: Set[str] = set()
        ATTENDANCE_LOGS_DIR.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------
    # Core decision logic
    # ------------------------------------------------------------------
    def evaluate_fusion_result(self, fusion_result: Dict[str, object]) -> Dict[str, object]:
        """Evaluate whether a fused identity should be marked as attendance."""
        if not isinstance(fusion_result, dict):
            raise AttendanceLogicError("fusion_result must be a dictionary.")

        student_id = fusion_result.get("final_student_id", self.config.unknown_label)
        success = bool(fusion_result.get("success", False))
        decision_reason = str(fusion_result.get("decision_reason", "unspecified"))

        if self.config.require_successful_fusion and not success:
            return {
                "mark_attendance": False,
                "student_id": self.config.unknown_label,
                "decision": "rejected",
                "reason": "fusion_not_successful",
            }

        if not student_id or student_id == self.config.unknown_label:
            return {
                "mark_attendance": False,
                "student_id": self.config.unknown_label,
                "decision": "rejected",
                "reason": "unknown_identity",
            }

        if self.config.allow_single_mark_per_session and student_id in self.marked_students:
            return {
                "mark_attendance": False,
                "student_id": student_id,
                "decision": "duplicate",
                "reason": "already_marked_in_session",
            }

        return {
            "mark_attendance": True,
            "student_id": student_id,
            "decision": "accepted",
            "reason": decision_reason,
        }

    def mark_attendance(self, evaluation: Dict[str, object]) -> Dict[str, object]:
        """Finalize marking if the evaluation allows it."""
        student_id = evaluation.get("student_id", self.config.unknown_label)
        should_mark = bool(evaluation.get("mark_attendance", False))

        if not should_mark:
            return {
                **evaluation,
                "timestamp": datetime.now().isoformat(timespec="seconds"),
                "written": False,
            }

        self.marked_students.add(str(student_id))
        record = {
            **evaluation,
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "session_name": self.config.session_name,
            "written": False,
        }
        return record

    # ------------------------------------------------------------------
    # Logging helpers
    # ------------------------------------------------------------------
    def write_record_to_csv(self, record: Dict[str, object], csv_path: Optional[Path] = None) -> Path:
        """Append an attendance record to a CSV log."""
        if csv_path is None:
            csv_path = self._default_csv_path()

        csv_path.parent.mkdir(parents=True, exist_ok=True)
        file_exists = csv_path.exists()

        fieldnames = [
            "timestamp",
            "session_name",
            "student_id",
            "decision",
            "reason",
            "mark_attendance",
            "written",
        ]

        with open(csv_path, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            if not file_exists:
                writer.writeheader()

            row = {
                "timestamp": record.get("timestamp"),
                "session_name": record.get("session_name", self.config.session_name),
                "student_id": record.get("student_id"),
                "decision": record.get("decision"),
                "reason": record.get("reason"),
                "mark_attendance": record.get("mark_attendance"),
                "written": True,
            }
            writer.writerow(row)

        return csv_path

    def write_record_to_json(self, record: Dict[str, object], json_path: Optional[Path] = None) -> Path:
        """Write or append attendance records to a JSON lines file."""
        if json_path is None:
            json_path = self._default_json_path()

        json_path.parent.mkdir(parents=True, exist_ok=True)
        with open(json_path, "a", encoding="utf-8") as f:
            json.dump(record, f)
            f.write("\n")
        return json_path

    # ------------------------------------------------------------------
    # Session helpers
    # ------------------------------------------------------------------
    def process_fusion_result(
        self,
        fusion_result: Dict[str, object],
        write_csv: bool = True,
        write_json: bool = True,
    ) -> Dict[str, object]:
        evaluation = self.evaluate_fusion_result(fusion_result)
        record = self.mark_attendance(evaluation)

        # Main CSV: save only true attendance marks
        if write_csv and record.get("decision") == "accepted" and record.get("mark_attendance") is True:
            self.write_record_to_csv(record)

        # Debug JSONL: save everything for thesis/debugging evidence
        if write_json:
            self.write_record_to_json(record)

        record["written"] = True if (
            (write_csv and record.get("decision") == "accepted" and record.get("mark_attendance") is True)
            or write_json
        ) else False

        return record

    # ------------------------------------------------------------------
    # Paths
    # ------------------------------------------------------------------
    def _default_csv_path(self) -> Path:
        date_tag = datetime.now().strftime("%Y%m%d")
        return ATTENDANCE_LOGS_DIR / f"{self.config.attendance_filename_prefix}_{date_tag}.csv"

    def _default_json_path(self) -> Path:
        date_tag = datetime.now().strftime("%Y%m%d")
        return ATTENDANCE_LOGS_DIR / f"{self.config.attendance_filename_prefix}_{date_tag}.jsonl"


def get_default_attendance_logic() -> AttendanceLogicModule:
    """Factory for UI and experiments."""
    return AttendanceLogicModule()
