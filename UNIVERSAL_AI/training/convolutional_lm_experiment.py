"""Train and evaluate the causal-convolution byte model on the shared split."""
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
from .models import ByteConvLanguageModel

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
    torch.manual_seed(20261211)
    model = ByteConvLanguageModel(context_length=context, embedding_dim=16, channels=32)
    config = TrainingConfig(steps=steps, batch_size=32, context_length=context,
                            learning_rate=0.002, evaluation_batches=24, seed=91, device="cpu")
    with tempfile.TemporaryDirectory(prefix="smaranam-conv-lm-") as directory:
        checkpoint = Path(directory) / "byte-conv.pt"
        metrics = train_model(model, splits, config, checkpoint)
    params = sum(p.numel() for p in model.parameters())
    return {
        **metrics,
        "model": "ByteConvLanguageModel",
        "model_status": "experimental_causal_convolution_candidate_not_selected",
        "initialization": "random; no pretrained weights",
        "context_length": context,
        "parameter_count": params,
        "parameter_bytes_fp32": params * 4,
        "train_combinations": train_combinations,
        "heldout_combinations": heldout_combinations,
        "full_window_validation": _full_window_metrics(model, splits.validation, context),
        "limitations": "small synthetic compositional corpus; not natural-language capability evidence",
    }

def main() -> None:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=800)
    args = parser.parse_args()
    print(json.dumps(run(args.steps), indent=2))

if __name__ == "__main__":
    main()
