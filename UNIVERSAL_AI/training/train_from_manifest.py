"""Train the from-scratch GRU on a locally supplied, rights-cleared corpus."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from typing import Any
import torch
import torch.nn.functional as F
from .corpus_ingest import load_local_corpus
from .engine import TrainingConfig, train_model
from .models import ByteGRULanguageModel

def evaluate(model: torch.nn.Module, data: torch.Tensor, context_length: int) -> dict[str, float]:
    if data.numel() <= context_length:
        raise ValueError("Validation documents are too short for the chosen context")
    windows = data.unfold(0, context_length + 1, 1)
    loss_total = 0.0
    correct = 0
    count = 0
    model.eval()
    with torch.inference_mode():
        for start in range(0, windows.shape[0], 512):
            batch = windows[start:start + 512]
            logits = model(batch[:, :context_length])
            targets = batch[:, context_length]
            loss_total += float(F.cross_entropy(logits, targets, reduction="sum").item())
            correct += int((logits.argmax(dim=-1) == targets).sum().item())
            count += targets.numel()
    return {"cross_entropy": loss_total / count, "accuracy": correct / count, "evaluated_bytes": count}

def run(manifest: str | Path, checkpoint: str | Path, steps: int = 1000,
        context_length: int = 64, validation_fraction: float = 0.2,
        seed: int = 20261210) -> dict[str, Any]:
    if steps < 1 or context_length < 8:
        raise ValueError("steps must be positive and context_length must be at least 8")
    splits, corpus_metadata = load_local_corpus(manifest, validation_fraction=validation_fraction)
    if splits.train.numel() <= context_length or splits.validation.numel() <= context_length:
        raise ValueError("Train and validation partitions must each exceed context_length")
    torch.manual_seed(seed)
    model = ByteGRULanguageModel(context_length=context_length, embedding_dim=16, hidden_dim=64)
    config = TrainingConfig(steps=steps, batch_size=32, context_length=context_length,
                            learning_rate=0.002, evaluation_batches=32, seed=seed, device="cpu")
    metrics = train_model(model, splits, config, checkpoint)
    result = {
        "model": "ByteGRULanguageModel",
        "training": metrics,
        "full_document_holdout": evaluate(model, splits.validation, context_length),
        "corpus": corpus_metadata,
        "checkpoint_path": str(checkpoint),
        "initialization": "random; no pretrained weights",
        "limitations": "language-model metrics do not establish reasoning or assistant capability",
    }
    return result

def main() -> None:
    parser = argparse.ArgumentParser(description="Train a from-scratch GRU using a verified local corpus manifest")
    parser.add_argument("manifest")
    parser.add_argument("--checkpoint", default="artifacts/local-gru.pt")
    parser.add_argument("--steps", type=int, default=1000)
    parser.add_argument("--context-length", type=int, default=64)
    parser.add_argument("--validation-fraction", type=float, default=0.2)
    parser.add_argument("--seed", type=int, default=20261210)
    args = parser.parse_args()
    result = run(args.manifest, args.checkpoint, args.steps, args.context_length,
                  args.validation_fraction, args.seed)
    print(json.dumps(result, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
