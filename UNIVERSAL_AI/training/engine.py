"""Architecture-agnostic next-byte training engine.

The engine does not choose a network. Any project-owned torch.nn.Module that
accepts [batch, context] byte IDs and returns [batch, 256] logits can use it.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import torch
import torch.nn.functional as F

from .checkpoint import load_checkpoint, save_checkpoint
from .data import CorpusSplits, sample_next_byte_batch


@dataclass(frozen=True)
class TrainingConfig:
    steps: int = 200
    batch_size: int = 32
    context_length: int = 16
    learning_rate: float = 1e-3
    weight_decay: float = 0.0
    gradient_clip_norm: float = 1.0
    evaluation_batches: int = 8
    seed: int = 17
    device: str = "cpu"


def _loss(model: torch.nn.Module, data: torch.Tensor, config: TrainingConfig,
          generator: torch.Generator, device: torch.device) -> float:
    model.eval()
    values = []
    with torch.no_grad():
        for _ in range(config.evaluation_batches):
            x, y = sample_next_byte_batch(data, config.batch_size, config.context_length, generator, device)
            logits = model(x)
            if logits.shape != (config.batch_size, 256):
                raise ValueError(f"Model must return [batch, 256] logits; got {tuple(logits.shape)}")
            values.append(F.cross_entropy(logits, y).item())
    return sum(values) / len(values)


def train_model(model: torch.nn.Module, splits: CorpusSplits, config: TrainingConfig,
                checkpoint_path: str | Path, resume_from: str | Path | None = None) -> dict[str, Any]:
    if config.steps < 1 or config.batch_size < 1 or config.context_length < 1 or config.evaluation_batches < 1:
        raise ValueError("steps, batch_size, context_length and evaluation_batches must be positive")
    if config.device.startswith("cuda") and not torch.cuda.is_available():
        raise RuntimeError("CUDA was requested but is not available")
    device = torch.device(config.device)
    model.to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=config.learning_rate, weight_decay=config.weight_decay)
    train_generator = torch.Generator(device="cpu").manual_seed(config.seed)
    eval_generator = torch.Generator(device="cpu").manual_seed(config.seed + 1)
    start_step = 0
    if resume_from is not None:
        resumed = load_checkpoint(resume_from, model=model, optimizer=optimizer, map_location=device)
        if resumed["metadata"].get("corpus_sha256") != splits.sha256:
            raise ValueError("Cannot resume: corpus fingerprint does not match checkpoint")
        previous_config = resumed["config"]
        for key in ("batch_size", "context_length", "learning_rate", "weight_decay", "gradient_clip_norm", "seed", "device"):
            if previous_config.get(key) != getattr(config, key):
                raise ValueError(f"Cannot resume: training setting {key} changed")
        start_step = int(resumed["step"])
        if config.steps < start_step:
            raise ValueError("Target steps cannot be less than checkpoint step")
        rng_state = resumed.get("rng_state", {})
        if "train_generator" not in rng_state or "eval_generator" not in rng_state:
            raise ValueError("Checkpoint does not contain resumable sampler state")
        train_generator.set_state(rng_state["train_generator"])
        eval_generator.set_state(rng_state["eval_generator"])
    # Reuse exactly the same held-out windows before and after training. Without
    # restoring this sampler state, the reported loss delta mixes learning with
    # validation-sample variation.
    evaluation_state = eval_generator.get_state()
    before = _loss(model, splits.validation, config, eval_generator, device)
    model.train()
    for _ in range(start_step, config.steps):
        x, y = sample_next_byte_batch(splits.train, config.batch_size, config.context_length, train_generator, device)
        optimizer.zero_grad(set_to_none=True)
        logits = model(x)
        if logits.shape != (config.batch_size, 256):
            raise ValueError(f"Model must return [batch, 256] logits; got {tuple(logits.shape)}")
        loss = F.cross_entropy(logits, y)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), config.gradient_clip_norm)
        optimizer.step()
    eval_generator.set_state(evaluation_state)
    after = _loss(model, splits.validation, config, eval_generator, device)
    metadata = {"corpus_sha256": splits.sha256, "corpus_bytes": splits.byte_count,
                "tokenization": "raw UTF-8 bytes; token IDs 0..255",
                "initialization": "model-defined; caller must use random initialization for scratch runs"}
    save_checkpoint(checkpoint_path, model=model, optimizer=optimizer, step=config.steps,
                    config=asdict(config), metadata=metadata,
                    rng_state={"train_generator": train_generator.get_state(),
                               "eval_generator": eval_generator.get_state()})
    return {"initial_validation_loss": before, "final_validation_loss": after,
            "validation_loss_delta": after - before, "steps": config.steps, "resumed_from_step": start_step,
            "parameter_count": sum(p.numel() for p in model.parameters()),
            "checkpoint": str(checkpoint_path), "corpus_sha256": splits.sha256}
