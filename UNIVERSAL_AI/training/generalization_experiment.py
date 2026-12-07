"""Compositional held-out evaluation for the from-scratch byte baseline.

Training and validation contain disjoint sentence combinations. Every subject,
verb and object appears in both partitions, probing recombination rather than
memorisation of repeated identical sentences. This remains a tiny synthetic
diagnostic, not a natural-language benchmark.
"""
from __future__ import annotations

import hashlib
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
    return {
        **metrics,
        "experiment": "heldout_compositional_sentence_combinations",
        "train_combinations": train_combinations,
        "heldout_combinations": heldout_combinations,
        "train_bytes": len(train_raw),
        "heldout_bytes": len(validation_raw),
        "context_length": context,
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
