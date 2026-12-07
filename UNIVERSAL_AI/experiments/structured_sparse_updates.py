"""Compare dense, element-top-k, and sampled structured-block SGD updates.

Synthetic linear regression mechanism study. Structured blocks compute gradients
only for selected tiles; the forward pass and residual remain dense.
"""
from __future__ import annotations

import argparse
import json
import statistics
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import torch


@dataclass(frozen=True)
class Settings:
    dimension: int = 32
    train_examples: int = 512
    validation_examples: int = 256
    steps: int = 250
    batch_size: int = 64
    learning_rate: float = 0.08
    update_fractions: tuple[float, ...] = (1.0, 0.5, 0.25, 0.1)
    seeds: tuple[int, ...] = (11, 23, 37)
    block_size: int = 4


def make_data(seed: int, settings: Settings, target_density: float):
    generator = torch.Generator().manual_seed(seed)
    d = settings.dimension
    x_train = torch.randn(settings.train_examples, d, generator=generator)
    x_val = torch.randn(settings.validation_examples, d, generator=generator)
    target = torch.zeros(d, d)
    count = max(1, round(d * d * target_density))
    indices = torch.randperm(d * d, generator=generator)[:count]
    target.view(-1)[indices] = torch.randn(count, generator=generator) / (d ** 0.5)
    return x_train, x_train @ target.T, x_val, x_val @ target.T


def run_one(seed: int, target_density: float, fraction: float, method: str,
            settings: Settings) -> dict:
    if method not in {"dense", "element_topk", "structured_blocks"}:
        raise ValueError(f"unknown method: {method}")
    if not 0 < fraction <= 1:
        raise ValueError("update fraction must be in (0, 1]")
    x_train, y_train, x_val, y_val = make_data(seed, settings, target_density)
    d = settings.dimension
    weight = torch.nn.Parameter(torch.zeros(d, d))
    generator = torch.Generator().manual_seed(seed + 1000)
    block = settings.block_size
    if d % block:
        raise ValueError("dimension must be divisible by block_size")
    blocks_per_axis = d // block
    block_coords = [(r, c) for r in range(blocks_per_axis) for c in range(blocks_per_axis)]
    total_elements = d * d
    computed = writes = 0
    started = time.perf_counter()

    for _ in range(settings.steps):
        ids = torch.randint(0, settings.train_examples, (settings.batch_size,), generator=generator)
        xb, yb = x_train[ids], y_train[ids]
        residual = xb @ weight.T - yb
        scale = 2.0 / (settings.batch_size * d)

        if method == "dense":
            grad = (residual.T @ xb) * scale
            weight.data.add_(grad, alpha=-settings.learning_rate)
            computed += total_elements
            writes += total_elements
        elif method == "element_topk":
            grad = (residual.T @ xb) * scale
            keep = max(1, round(total_elements * fraction))
            chosen = torch.topk(grad.reshape(-1).abs(), keep, sorted=False).indices
            flat = weight.data.view(-1)
            flat[chosen] -= settings.learning_rate * grad.reshape(-1)[chosen]
            computed += total_elements
            writes += keep
        else:
            desired = max(1, round(total_elements * fraction))
            elements_per_block = block * block
            block_count = min(len(block_coords), max(1, round(desired / elements_per_block)))
            order = torch.randperm(len(block_coords), generator=generator)[:block_count].tolist()
            for index in order:
                br, bc = block_coords[index]
                r0, c0 = br * block, bc * block
                r1, c1 = r0 + block, c0 + block
                tile_grad = (residual[:, r0:r1].T @ xb[:, c0:c1]) * scale
                weight.data[r0:r1, c0:c1].add_(tile_grad, alpha=-settings.learning_rate)
            tile_elements = block_count * elements_per_block
            computed += tile_elements
            writes += tile_elements

    elapsed = time.perf_counter() - started
    with torch.no_grad():
        mse = torch.mean((x_val @ weight.T - y_val) ** 2).item()
    possible = settings.steps * total_elements
    return {
        "seed": seed, "target_density": target_density, "update_fraction_requested": fraction,
        "method": method, "validation_mse": mse, "elapsed_seconds": elapsed,
        "gradient_elements_computed": computed, "parameter_update_writes": writes,
        "gradient_compute_fraction": computed / possible, "observed_write_fraction": writes / possible,
        "parameter_count": total_elements,
    }


def benchmark(settings: Settings = Settings(), target_densities=(0.1, 0.5, 1.0)) -> dict:
    rows = []
    for density in target_densities:
        for fraction in settings.update_fractions:
            for method in ("dense", "element_topk", "structured_blocks"):
                trials = [run_one(seed, density, fraction, method, settings) for seed in settings.seeds]
                rows.append({
                    "target_density": density, "update_fraction_requested": fraction, "method": method,
                    "seed_count": len(trials),
                    "median_validation_mse": statistics.median(t["validation_mse"] for t in trials),
                    "median_elapsed_seconds": statistics.median(t["elapsed_seconds"] for t in trials),
                    "median_gradient_compute_fraction": statistics.median(t["gradient_compute_fraction"] for t in trials),
                    "median_observed_write_fraction": statistics.median(t["observed_write_fraction"] for t in trials),
                    "trials": trials,
                })
    return {
        "experiment": "dense_vs_element_topk_vs_structured_block_updates",
        "evidence_level": "host_measured_synthetic",
        "environment": {"torch": str(torch.__version__), "device": "cpu"},
        "settings": asdict(settings), "results": rows,
        "limitations": [
            "Synthetic linear regression only; no language, reasoning or generalisation claim.",
            "Forward prediction and residual calculation remain dense in all methods.",
            "Element top-k computes the full dense gradient before selecting updates.",
            "Structured blocks compute only selected gradient tiles but use random block selection, not learned routing.",
            "Counted gradient elements and writes are software proxies, not physical memory transactions or energy.",
            "Small CPU tensors and Python tile loops distort timings; no Android, thermal or battery measurements.",
            "Only three seeds; results are exploratory and require replication.",
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = benchmark()
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    if args.output:
        print(f"Wrote benchmark results to {args.output}")
    else:
        print(rendered)


if __name__ == "__main__":
    main()
