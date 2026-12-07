"""Strict validation for AI-authored experiment specifications.

Validation only: this module does not execute arbitrary code or grant cloud access.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ALLOWED_METRICS = {
    "train_loss", "validation_loss", "accuracy", "parameter_count",
    "wall_time_seconds", "peak_ram_mb", "checkpoint_bytes",
}
ALLOWED_ENTRYPOINTS = {"training.smoke_experiment.run"}


def validate_experiment(spec: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    required = {"experiment_id", "hypothesis", "entrypoint", "dataset_card", "seed",
                "budgets", "metrics", "acceptance"}
    optional = {"network_access", "requires_human_approval"}
    unknown = set(spec) - required - optional
    missing = required - set(spec)
    if unknown:
        errors.append(f"Unknown fields: {sorted(unknown)}")
    if missing:
        errors.append(f"Missing fields: {sorted(missing)}")
    if errors:
        return errors
    if not isinstance(spec["experiment_id"], str) or not re.fullmatch(r"[a-z0-9][a-z0-9._-]{2,63}", spec["experiment_id"]):
        errors.append("experiment_id must be 3-64 lowercase letters, digits, dots, underscores or hyphens")
    if not isinstance(spec["hypothesis"], str) or not 20 <= len(spec["hypothesis"]) <= 2000:
        errors.append("hypothesis must contain 20-2000 characters")
    if spec["entrypoint"] not in ALLOWED_ENTRYPOINTS:
        errors.append("entrypoint is not in the reviewed allowlist")
    if not isinstance(spec["dataset_card"], str) or not spec["dataset_card"].strip():
        errors.append("dataset_card must identify a reviewed dataset card")
    if type(spec["seed"]) is not int or not 0 <= spec["seed"] <= 2147483647:
        errors.append("seed must be a non-negative 32-bit integer")
    budgets = spec["budgets"]
    budget_limits = {"max_runtime_seconds": (1, 600), "max_steps": (1, 10000),
                     "max_ram_mb": (128, 8192), "max_disk_mb": (16, 4096)}
    if not isinstance(budgets, dict) or set(budgets) != set(budget_limits):
        errors.append("budgets must contain exactly the four bounded resource fields")
    else:
        for name, (low, high) in budget_limits.items():
            value = budgets[name]
            if type(value) is not int or not low <= value <= high:
                errors.append(f"{name} must be an integer from {low} to {high}")
    metrics = spec["metrics"]
    if not isinstance(metrics, list) or not metrics or any(m not in ALLOWED_METRICS for m in metrics) or len(set(metrics)) != len(metrics):
        errors.append("metrics must be a non-empty unique list of approved metric names")
    acceptance = spec["acceptance"]
    if not isinstance(acceptance, list) or not acceptance or any(not isinstance(x, str) or not 5 <= len(x) <= 500 for x in acceptance):
        errors.append("acceptance must be a non-empty list of 5-500 character checks")
    if spec.get("network_access", False) is not False:
        errors.append("network_access must be false")
    if spec.get("requires_human_approval", True) is not True:
        errors.append("requires_human_approval must be true")
    return errors


def load_and_validate(path: str | Path) -> dict[str, Any]:
    spec = json.loads(Path(path).read_text(encoding="utf-8"))
    errors = validate_experiment(spec)
    if errors:
        raise ValueError("; ".join(errors))
    return spec
