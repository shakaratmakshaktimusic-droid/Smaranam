"""Train the first Smaranam Adaptive Associative Field from random initialisation."""
from __future__ import annotations
import hashlib
import json
import tempfile
from pathlib import Path
from typing import Any
import torch
from .data import CorpusSplits
from .engine import TrainingConfig, train_model
from .generalization_experiment import _partition, _full_window_metrics
from .models import SmaranamAdaptiveAssociativeField

def run(steps: int = 800, width: int = 48, memory_slots: int = 8) -> dict[str, Any]:
    if steps < 1:
        raise ValueError("steps must be positive")
    train_raw, validation_raw, train_combinations, heldout_combinations = _partition()
    context = 32
    splits = CorpusSplits(
        train=torch.tensor(list(train_raw), dtype=torch.long),
        validation=torch.tensor(list(validation_raw), dtype=torch.long),
        sha256=hashlib.sha256(train_raw + b"\0HELDOUT\0" + validation_raw).hexdigest(),
        byte_count=len(train_raw) + len(validation_raw),
    )
    torch.manual_seed(20261214)
    model = SmaranamAdaptiveAssociativeField(context_length=context, width=width,
                                              memory_slots=memory_slots)
    config = TrainingConfig(steps=steps, batch_size=32, context_length=context,
                            learning_rate=0.002, evaluation_batches=24,
                            seed=107, device="cpu")
    with tempfile.TemporaryDirectory(prefix="smaranam-saaf-") as directory:
        metrics = train_model(model, splits, config, Path(directory) / "saaf.pt")
    return {
        **metrics,
        "model": "SmaranamAdaptiveAssociativeField",
        "architecture_status": "original_project_defined_experimental_architecture",
        "initialization": "random; no pretrained weights",
        "architecture": model.parameter_report(),
        "train_combinations": train_combinations,
        "heldout_combinations": heldout_combinations,
        "full_window_validation": _full_window_metrics(model, splits.validation, context),
        "limitations": "small synthetic compositional byte task; not natural-language or reasoning evidence",
    }

def main() -> None:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=800)
    parser.add_argument("--width", type=int, default=48)
    parser.add_argument("--memory-slots", type=int, default=8)
    args = parser.parse_args()
    print(json.dumps(run(args.steps, args.width, args.memory_slots), indent=2))

if __name__ == "__main__":
    main()
