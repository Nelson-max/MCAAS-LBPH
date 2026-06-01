from __future__ import annotations

"""Run all thesis experiment stages in sequence.

This orchestrator runs:
1. baseline single-view experiment
2. feature-prepared multi-view experiment
3. decision-level fusion experiment
4. comparison summary export
"""

import subprocess
import sys

SCRIPTS = [
    "run_baseline",
    "run_feature_fusion",
    "run_decision_fusion",
    "compare_results",
]


def main() -> None:
    for script in SCRIPTS:
        print(f"\n=== Running {script}.py ===")
        result = subprocess.run(
            [sys.executable, "-m", f"experiments.{script}"],
            check=False,
        )

        if result.returncode != 0:
            raise SystemExit(f"Experiment step failed: {script}.py")


if __name__ == "__main__":
    main()