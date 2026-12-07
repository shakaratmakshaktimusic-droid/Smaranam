"""Small controlled SAAF width/learning-rate sweep on the same held-out task."""
from __future__ import annotations
import hashlib, json, tempfile, time
from pathlib import Path
from typing import Any
import torch
from .data import CorpusSplits
from .engine import TrainingConfig, train_model
from .generalization_experiment import _partition, _full_window_metrics
from .models import SmaranamAdaptiveAssociativeField

CONFIGS = ((16, 4, 0.002), (16, 4, 0.005), (32, 8, 0.002), (32, 8, 0.005))

def run(steps: int = 400) -> dict[str, Any]:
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
    results = []
    for width, slots, learning_rate in CONFIGS:
        torch.manual_seed(20261216)
        model = SmaranamAdaptiveAssociativeField(context_length=context, width=width, memory_slots=slots)
        config = TrainingConfig(steps=steps, batch_size=32, context_length=context,
            learning_rate=learning_rate, evaluation_batches=24, seed=113, device="cpu")
        with tempfile.TemporaryDirectory(prefix="smaranam-saaf-sweep-") as directory:
            start = time.perf_counter()
            metrics = train_model(model, splits, config, Path(directory) / "model.pt")
            elapsed = time.perf_counter() - start
        results.append({**metrics, "width": width, "memory_slots": slots,
            "learning_rate": learning_rate, "training_seconds": elapsed,
            "full_window_validation": _full_window_metrics(model, splits.validation, context),
            "architecture": model.parameter_report()})
    return {
        "experiment": "saaf_width_memory_and_learning_rate_sweep",
        "status": "synthetic_hyperparameter_diagnostic_not_general_language_evidence",
        "protocol": {"steps_per_configuration": steps, "batch_size": 32, "context_length": context,
                     "seed": 113, "same_train_validation_split": True},
        "corpus_sha256": splits.sha256, "train_combinations": train_combinations,
        "heldout_combinations": heldout_combinations, "results": results,
    }

def main() -> None:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=400)
    args = parser.parse_args()
    print(json.dumps(run(args.steps), indent=2))

if __name__ == "__main__":
    main()
