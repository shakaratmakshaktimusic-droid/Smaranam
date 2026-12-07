"""Synthetic probe: top-k sparse parameter updates versus dense SGD updates."""
from __future__ import annotations
import argparse, json, statistics, time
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
    update_fractions: tuple[float, ...] = (1.0, 0.5, 0.1)
    seeds: tuple[int, ...] = (11, 23, 37)

def make_data(seed: int, settings: Settings, target_density: float):
    generator = torch.Generator().manual_seed(seed)
    d = settings.dimension
    x_train = torch.randn(settings.train_examples, d, generator=generator)
    x_val = torch.randn(settings.validation_examples, d, generator=generator)
    target = torch.zeros(d, d)
    count = max(1, round(d*d*target_density))
    indices = torch.randperm(d*d, generator=generator)[:count]
    target.view(-1)[indices] = torch.randn(count, generator=generator) / (d ** 0.5)
    return x_train, x_train @ target.T, x_val, x_val @ target.T

def run_one(seed: int, target_density: float, update_fraction: float, settings: Settings) -> dict:
    x_train, y_train, x_val, y_val = make_data(seed, settings, target_density)
    weight = torch.nn.Parameter(torch.zeros(settings.dimension, settings.dimension))
    optimizer = torch.optim.SGD([weight], lr=settings.learning_rate)
    generator = torch.Generator().manual_seed(seed + 1000)
    writes = 0
    started = time.perf_counter()
    for _ in range(settings.steps):
        ids = torch.randint(0, settings.train_examples, (settings.batch_size,), generator=generator)
        loss = torch.mean((x_train[ids] @ weight.T - y_train[ids]) ** 2)
        optimizer.zero_grad(set_to_none=True); loss.backward()
        grad = weight.grad
        if update_fraction < 1.0:
            keep = max(1, round(grad.numel() * update_fraction))
            chosen = torch.topk(grad.view(-1).abs(), keep, sorted=False).indices
            mask = torch.zeros_like(grad).view(-1); mask[chosen] = 1.0
            grad.mul_(mask.view_as(grad)); writes += keep
        else:
            writes += grad.numel()
        optimizer.step()
    elapsed = time.perf_counter() - started
    with torch.no_grad(): mse = torch.mean((x_val @ weight.T - y_val) ** 2).item()
    possible = settings.steps * weight.numel()
    return {"seed": seed, "target_density": target_density, "update_fraction": update_fraction,
        "validation_mse": mse, "elapsed_seconds": elapsed, "parameter_update_writes": writes,
        "total_possible_writes": possible, "observed_write_fraction": writes / possible,
        "parameter_count": weight.numel()}

def benchmark(settings: Settings = Settings(), target_densities=(0.1, 0.5, 1.0)) -> dict:
    rows = []
    for density in target_densities:
        for fraction in settings.update_fractions:
            trials = [run_one(seed, density, fraction, settings) for seed in settings.seeds]
            rows.append({"target_density": density, "update_fraction": fraction, "seed_count": len(trials),
                "median_validation_mse": statistics.median(t["validation_mse"] for t in trials),
                "median_elapsed_seconds": statistics.median(t["elapsed_seconds"] for t in trials),
                "median_observed_write_fraction": statistics.median(t["observed_write_fraction"] for t in trials),
                "trials": trials})
    return {"experiment": "sparse_topk_vs_dense_parameter_updates", "evidence_level": "host_measured",
        "environment": {"torch": str(torch.__version__), "device": "cpu"},
        "settings": asdict(settings), "results": rows, "limitations": [
            "Synthetic linear regression only; no language or reasoning capability claim.",
            "Dense gradients are still computed; top-k selection adds overhead.",
            "Counted writes are a software proxy, not physical memory transactions or energy.",
            "No sparse hardware kernel, Android, thermal or battery measurements.",
            "Only three seeds; results are exploratory and require replication."]}

def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--output", type=Path)
    args = parser.parse_args(); result = benchmark(); rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)

if __name__ == "__main__": main()
