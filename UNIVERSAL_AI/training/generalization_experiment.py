"""Compositional held-out evaluation for the from-scratch byte baseline.

Training and validation contain disjoint sentence combinations. Every subject,
verb and object appears in both partitions, probing recombination rather than
memorisation of repeated identical sentences. This remains a tiny synthetic
diagnostic, not a natural-language benchmark.
"""
from __future__ import annotations

import hashlib
import math
from collections import Counter, defaultdict
import json
import tempfile
from itertools import product
from pathlib import Path
from typing import Any

import torch

from .data import CorpusSplits
from .engine import TrainingConfig, train_model
from .models import ByteContextMLP

SUBJECTS = ("robot", "student", "bird", "teacher", "artist", "farmer", "child", "doctor")
VERBS = ("observes", "follows", "helps", "studies", "guides", "finds", "builds", "greets")
OBJECTS = ("river", "garden", "planet", "machine", "forest", "village", "puzzle", "cloud")


def _partition() -> tuple[bytes, bytes, int, int]:
    train, heldout = [], []
    for i, (subject, verb, obj) in enumerate(product(SUBJECTS, VERBS, OBJECTS)):
        sentence = f"the {subject} {verb} the {obj}.\n"
        (heldout if i % 5 == 0 else train).append(sentence)
    return ("".join(train) * 8).encode(), ("".join(heldout) * 8).encode(), len(train), len(heldout)




def _next_byte_accuracy(model: ByteContextMLP, data: torch.Tensor, context_length: int) -> float:
    windows = data.unfold(0, context_length + 1, 1)
    correct = 0
    total = 0
    model.eval()
    with torch.inference_mode():
        for start in range(0, windows.shape[0], 1024):
            batch = windows[start : start + 1024]
            logits = model(batch[:, :context_length])
            correct += int((logits.argmax(dim=-1) == batch[:, context_length]).sum().item())
            total += batch.shape[0]
    return correct / total




def _full_window_metrics(model: ByteContextMLP, data: torch.Tensor, context_length: int) -> dict[str, float]:
    windows = data.unfold(0, context_length + 1, 1)
    loss_sum = 0.0
    correct = 0
    total = 0
    model.eval()
    with torch.inference_mode():
        for start in range(0, windows.shape[0], 1024):
            batch = windows[start : start + 1024]
            logits = model(batch[:, :context_length])
            targets = batch[:, context_length]
            loss_sum += float(torch.nn.functional.cross_entropy(logits, targets, reduction='sum').item())
            correct += int((logits.argmax(dim=-1) == targets).sum().item())
            total += targets.numel()
    return {'cross_entropy': loss_sum / total, 'accuracy': correct / total, 'evaluated_bytes': total}


def _ngram_metrics(train_raw: bytes, validation_raw: bytes, order: int, alpha: float = 0.1) -> dict[str, float]:
    counts: dict[tuple[int, ...], Counter[int]] = defaultdict(Counter)
    for index in range(1, len(train_raw)):
        target = train_raw[index]
        for width in range(1, min(order, index) + 1):
            counts[tuple(train_raw[index - width:index])][target] += 1
    loss_sum = 0.0
    correct = 0
    total = 0
    for index in range(1, len(validation_raw)):
        target = validation_raw[index]
        distribution = None
        for width in range(min(order, index), 0, -1):
            distribution = counts.get(tuple(validation_raw[index - width:index]))
            if distribution:
                break
        if not distribution:
            continue
        count_total = sum(distribution.values())
        probability = (distribution.get(target, 0) + alpha) / (count_total + alpha * 256)
        loss_sum -= math.log(probability)
        predicted = max(range(256), key=lambda token: distribution.get(token, 0))
        correct += int(predicted == target)
        total += 1
    return {'cross_entropy': loss_sum / total, 'accuracy': correct / total, 'evaluated_bytes': total}


def run(steps: int = 500) -> dict[str, Any]:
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
    torch.manual_seed(20261208)
    model = ByteContextMLP(context_length=context, embedding_dim=8, hidden_dim=64)
    config = TrainingConfig(steps=steps, batch_size=32, context_length=context,
                            learning_rate=0.003, evaluation_batches=24, seed=83, device="cpu")
    with tempfile.TemporaryDirectory(prefix="smaranam-generalization-") as directory:
        metrics = train_model(model, splits, config, Path(directory) / "model.pt")
    model_metrics = _full_window_metrics(model, splits.validation, context)
    ngram_controls = {str(order): _ngram_metrics(train_raw, validation_raw, order) for order in (2, 4, 8)}
    return {
        **metrics,
        "full_window_model_metrics": model_metrics,
        "ngram_controls": ngram_controls,
        "experiment": "heldout_compositional_sentence_combinations",
        "train_combinations": train_combinations,
        "heldout_combinations": heldout_combinations,
        "train_bytes": len(train_raw),
        "heldout_bytes": len(validation_raw),
        "context_length": context,
        "heldout_next_byte_accuracy": _next_byte_accuracy(model, splits.validation, context),
        "parameter_count": sum(p.numel() for p in model.parameters()),
        "split_policy": "disjoint Cartesian subject-verb-object combinations; every token component represented in both",
        "limitations": "synthetic templated byte prediction; not natural-language understanding",
    }


def main() -> None:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=500)
    args = parser.parse_args()
    print(json.dumps(run(args.steps), indent=2))


if __name__ == "__main__":
    main()
