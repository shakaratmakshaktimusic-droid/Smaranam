"""Atomic, resumable checkpoints for trusted local training runs."""
from __future__ import annotations
import os
from pathlib import Path
from typing import Any
import torch

def save_checkpoint(path: str | Path, *, model: torch.nn.Module,
                    optimizer: torch.optim.Optimizer, step: int,
                    config: dict[str, Any], metadata: dict[str, Any],
                    rng_state: dict[str, Any] | None = None) -> None:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix(destination.suffix + ".tmp")
    payload = {
        "format_version": 1, "step": int(step),
        "model_state": model.state_dict(),
        "optimizer_state": optimizer.state_dict(),
        "config": config, "metadata": metadata,
        "rng_state": rng_state or {},
    }
    torch.save(payload, temporary)
    os.replace(temporary, destination)

def load_checkpoint(path: str | Path, *, model: torch.nn.Module,
                    optimizer: torch.optim.Optimizer | None = None,
                    map_location: str | torch.device = "cpu",
                    expected_architecture_version: str | None = None) -> dict[str, Any]:
    payload = torch.load(path, map_location=map_location, weights_only=True)
    if payload.get("format_version") != 1:
        raise ValueError("Unsupported checkpoint format")
    if expected_architecture_version is None:
        expected_architecture_version = getattr(model, "architecture_version", None)
    saved_version = payload.get("metadata", {}).get("architecture_version")
    if saved_version != expected_architecture_version:
        if saved_version is not None or expected_architecture_version is not None:
            raise ValueError(
                "Checkpoint architecture version mismatch: "
                f"saved={saved_version!r}, current={expected_architecture_version!r}"
            )
    model.load_state_dict(payload["model_state"])
    if optimizer is not None:
        optimizer.load_state_dict(payload["optimizer_state"])
    return {key: payload[key] for key in ("step", "config", "metadata", "rng_state")}
