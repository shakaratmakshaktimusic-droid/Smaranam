"""End-to-end from-scratch byte-model baseline experiment.

Uses only a tiny original synthetic corpus. The result validates model training,
held-out evaluation, checkpoint save/reload and CPU inference; it says nothing
about broad language capability.
"""
from __future__ import annotations

import argparse
import json
import tempfile
from pathlib import Path
from typing import Any

import torch

from .checkpoint import load_checkpoint
from .data import split_byte_corpus
from .engine import TrainingConfig, train_model
from .models import ByteContextMLP


def make_synthetic_corpus() -> bytes:
    """Return a deterministic, original, repetitive corpus with no external data."""
    sentences = (
        "the small robot learns from clear examples.",
        "a bright star shines above the quiet river.",
        "careful reasoning connects each useful idea.",
        "the green garden grows beside the old house.",
        "simple systems solve carefully defined tasks.",
        "a curious student studies the moving clouds.",
        "the blue bird follows the warm morning light.",
        "good experiments separate evidence from guesses.",
    )
    return (("\n".join(sentences) + "\n") * 240).encode("utf-8")


def _run_in_directory(checkpoint: Path, steps: int) -> dict[str, Any]:
    context_length = 16
    raw = make_synthetic_corpus()
    splits = split_byte_corpus(raw, validation_fraction=0.2, context_length=context_length)
    torch.manual_seed(20261207)
    model = ByteContextMLP(context_length=context_length, embedding_dim=8, hidden_dim=64)
    config = TrainingConfig(
        steps=steps,
        batch_size=32,
        context_length=context_length,
        learning_rate=0.003,
        evaluation_batches=12,
        seed=41,
        device="cpu",
    )
    metrics = train_model(model, splits, config, checkpoint)
    restored = ByteContextMLP(context_length=context_length, embedding_dim=8, hidden_dim=64)
    load_checkpoint(checkpoint, model=restored, map_location="cpu")
    probe = splits.validation[:context_length].unsqueeze(0)
    model.eval()
    restored.eval()
    with torch.no_grad():
        original_logits = model(probe)
        restored_logits = restored(probe)
    if not torch.equal(original_logits, restored_logits):
        raise RuntimeError("checkpoint reload changed model inference output")
    if metrics["final_validation_loss"] >= metrics["initial_validation_loss"]:
        raise RuntimeError("from-scratch baseline did not reduce held-out validation loss")
    result = {key: value for key, value in metrics.items() if key != "checkpoint"}
    result.update({
        "model": "ByteContextMLP",
        "model_status": "reference_baseline_only_not_selected",
        "initialization": "random; no pretrained weights",
        "corpus_kind": "original_synthetic_repeated_sentences",
        "corpus_bytes": len(raw),
        "model_parameter_bytes_fp32": metrics["parameter_count"] * 4,
        "checkpoint_bytes": checkpoint.stat().st_size,
        "checkpoint_reload_exact": True,
        "cpu_inference_output_shape": list(original_logits.shape),
    })
    return result


def run(steps: int = 300, checkpoint_path: str | Path | None = None) -> dict[str, Any]:
    if steps < 1:
        raise ValueError("steps must be positive")
    if checkpoint_path is not None:
        destination = Path(checkpoint_path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        return _run_in_directory(destination, steps)
    with tempfile.TemporaryDirectory(prefix="smaranam-byte-baseline-") as directory:
        return _run_in_directory(Path(directory) / "baseline.pt", steps)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=300)
    parser.add_argument("--checkpoint", type=Path)
    args = parser.parse_args()
    print(json.dumps(run(steps=args.steps, checkpoint_path=args.checkpoint), indent=2))


if __name__ == "__main__":
    main()
