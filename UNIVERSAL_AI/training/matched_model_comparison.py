"""Equal-update/data comparison with separately tuned learning rates."""
from __future__ import annotations
import hashlib
import json
import tempfile
import time
from pathlib import Path
from typing import Any
import torch
from .data import CorpusSplits
from .engine import TrainingConfig, train_model
from .generalization_experiment import _partition, _full_window_metrics
from .models import ByteContextMLP, ByteGRULanguageModel, ByteConvLanguageModel, SmaranamAdaptiveAssociativeField

def run(steps: int = 800) -> dict[str, Any]:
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
    specifications = [
        ("ByteContextMLP", lambda: ByteContextMLP(context_length=context, embedding_dim=8, hidden_dim=64)),
        ("ByteGRULanguageModel", lambda: ByteGRULanguageModel(context_length=context, embedding_dim=16, hidden_dim=64)),
        ("ByteConvLanguageModel", lambda: ByteConvLanguageModel(context_length=context, embedding_dim=16, channels=32)),
        ("SmaranamAdaptiveAssociativeField", lambda: SmaranamAdaptiveAssociativeField(context_length=context, width=32, memory_slots=8)),
    ]
    results = []
    for name, factory in specifications:
        torch.manual_seed(20261213)
        model = factory()
        learning_rate = 0.005 if name == "SmaranamAdaptiveAssociativeField" else 0.002
        config = TrainingConfig(steps=steps, batch_size=32, context_length=context,
                                learning_rate=learning_rate, evaluation_batches=24,
                                seed=103, device="cpu")
        with tempfile.TemporaryDirectory(prefix="smaranam-matched-model-") as directory:
            checkpoint = Path(directory) / "model.pt"
            started = time.perf_counter()
            metrics = train_model(model, splits, config, checkpoint)
            training_seconds = time.perf_counter() - started
        results.append({
            **metrics, "model": name,
            "parameter_count": sum(p.numel() for p in model.parameters()),
            "parameter_bytes_fp32": sum(p.numel() for p in model.parameters()) * 4,
            "learning_rate": learning_rate,
            "training_seconds": training_seconds,
            "full_window_validation": _full_window_metrics(model, splits.validation, context),
        })
    return {
        "experiment": "matched_budget_four_model_comparison",
        "status": "controlled_synthetic_comparison_not_natural_language_evidence",
        "protocol": {"steps_per_model": steps, "batch_size": 32, "context_length": context,
                     "learning_rates_by_model": {"SmaranamAdaptiveAssociativeField": 0.005, "reference_controls": 0.002},
                     "optimizer": "AdamW", "seed": 103,
                     "same_train_and_validation_bytes": True},
        "train_combinations": train_combinations, "heldout_combinations": heldout_combinations,
        "corpus_sha256": splits.sha256, "results": results,
    }

def main() -> None:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=800)
    args = parser.parse_args()
    print(json.dumps(run(args.steps), indent=2))

if __name__ == "__main__":
    main()
