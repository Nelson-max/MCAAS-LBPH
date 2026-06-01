"""Training entry point for the thesis project.

Usage examples:
    python experiments/run_training.py
    python experiments/run_training.py --mode single --view camera1_frontal
    python experiments/run_training.py --mode pooled

This script prints metadata for the trained model and saves:
- XML model file
- JSON metadata file
"""

from __future__ import annotations

import argparse
import json

from core.train_lbph import LBPHTrainingConfig, LBPHTrainer


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["single", "pooled"], default="pooled")
    parser.add_argument("--view", default="camera1_frontal")
    parser.add_argument("--radius", type=int, default=1)
    parser.add_argument("--neighbors", type=int, default=8)
    parser.add_argument("--grid-x", type=int, default=8)
    parser.add_argument("--grid-y", type=int, default=8)
    args = parser.parse_args()

    if args.mode == "single":
        config = LBPHTrainingConfig(
            radius=args.radius,
            neighbors=args.neighbors,
            grid_x=args.grid_x,
            grid_y=args.grid_y,
            selected_view=args.view,
            use_all_views=False,
            model_name_prefix="lbph_baseline_singleview",
        )
    else:
        config = LBPHTrainingConfig(
            radius=args.radius,
            neighbors=args.neighbors,
            grid_x=args.grid_x,
            grid_y=args.grid_y,
            selected_view=None,
            use_all_views=True,
            model_name_prefix="lbph_multiview_pooled",
        )

    trainer = LBPHTrainer(config=config)
    metadata = trainer.train()

    print(json.dumps(metadata, indent=2))


if __name__ == "__main__":
    main()
