"""Ablate associative recall and novelty-gated writes in SAAF."""
from __future__ import annotations
import hashlib, json, tempfile, time
from pathlib import Path
from typing import Any
import torch
from .data import CorpusSplits
from .engine import TrainingConfig, train_model
from .generalization_experiment import _partition, _full_window_metrics
from .models import SmaranamAdaptiveAssociativeField

def run(steps: int = 300) -> dict[str, Any]:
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
    variants = [("fullsaaf", True, True, True), ("without_associative_memory", False, True, True),
                ("without_novelty_gate", True, False, True), ("without_read_gate", True, True, False)]
    results = []
    for name, memory_enabled, novelty_enabled, read_enabled in variants:
        torch.manual_seed(20261215)
        model = SmaranamAdaptiveAssociativeField(context_length=context, width=32, memory_slots=8,
            use_associative_memory=memory_enabled, use_novelty_gate=novelty_enabled, use_read_gate=read_enabled)
        config = TrainingConfig(steps=steps, batch_size=32, context_length=context,
            learning_rate=0.005, evaluation_batches=24, seed=109, device="cpu")
        with tempfile.TemporaryDirectory(prefix="smaranam-saaf-ablation-") as directory:
            start = time.perf_counter()
            metrics = train_model(model, splits, config, Path(directory) / "model.pt")
            elapsed = time.perf_counter() - start
        results.append({**metrics, "variant": name,
            "associative_memory_enabled": memory_enabled, "novelty_gate_enabled": novelty_enabled, "read_gate_enabled": read_enabled,
            "learning_rate": config.learning_rate,
            "training_seconds": elapsed,
            "full_window_validation": _full_window_metrics(model, splits.validation, context)})
    return {"experiment": "saaf_associative_memory_and_novelty_gate_ablation",
        "status": "controlled_synthetic_ablation_not_general_intelligence_evidence",
        "protocol": {"steps_per_variant": steps, "batch_size": 32, "context_length": context,
            "learning_rate": 0.005, "seed": 109, "same_data_split": True},
        "corpus_sha256": splits.sha256, "train_combinations": train_combinations,
        "heldout_combinations": heldout_combinations, "results": results}

def main() -> None:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=300)
    args = parser.parse_args()
    print(json.dumps(run(args.steps), indent=2))

if __name__ == "__main__":
    main()
