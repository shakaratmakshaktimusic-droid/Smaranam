"""Train and evaluate the first recurrent byte language-model candidate."""
from __future__ import annotations

import hashlib
import json
import tempfile
from pathlib import Path
from typing import Any

import torch

from .checkpoint import load_checkpoint
from .data import CorpusSplits
from .engine import TrainingConfig, train_model
from .generalization_experiment import _partition, _full_window_metrics
from .models import ByteGRULanguageModel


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
    torch.manual_seed(20261209)
    model = ByteGRULanguageModel(context_length=context, embedding_dim=16, hidden_dim=64)
    config = TrainingConfig(
        steps=steps, batch_size=32, context_length=context,
        learning_rate=0.002, evaluation_batches=24, seed=89, device="cpu",
    )
    with tempfile.TemporaryDirectory(prefix="smaranam-gru-lm-") as directory:
        checkpoint = Path(directory) / "byte-gru.pt"
        metrics = train_model(model, splits, config, checkpoint)
        restored = ByteGRULanguageModel(context_length=context, embedding_dim=16, hidden_dim=64)
        load_checkpoint(checkpoint, model=restored, map_location="cpu")
        probe = splits.validation[:context].unsqueeze(0)
        model.eval()
        restored.eval()
        with torch.inference_mode():
            original = model(probe)
            reloaded = restored(probe)
        if not torch.equal(original, reloaded):
            raise RuntimeError("GRU checkpoint reload changed inference output")
        generated = restored.generate(probe[:, :8], max_new_bytes=12)
    params = sum(p.numel() for p in model.parameters())
    return {
        **metrics,
        "model": "ByteGRULanguageModel",
        "model_status": "experimental_recurrent_candidate_not_selected",
        "initialization": "random; no pretrained weights",
        "context_length": context,
        "embedding_dim": 16,
        "hidden_dim": 64,
        "parameter_count": params,
        "parameter_bytes_fp32": params * 4,
        "train_combinations": train_combinations,
        "heldout_combinations": heldout_combinations,
        "full_window_validation": _full_window_metrics(restored, splits.validation, context),
        "checkpoint_reload_exact": True,
        "generation_probe_bytes": int(generated.shape[1] - probe[:, :8].shape[1]),
        "generation_output_shape": list(generated.shape),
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
