"""Matched CPU inference and autoregressive-generation comparison.

Hosted Linux CPU measurements are diagnostic only; Android performance must be
measured on target devices. Both models use context 32 and similar parameter
budgets, random initialisation, batch size one, and identical timing protocol.
"""
from __future__ import annotations

import json
import statistics
import time
from typing import Any, Callable

import torch

from .models import ByteContextMLP, ByteGRULanguageModel


def _percentile(values: list[float], fraction: float) -> float:
    ordered = sorted(values)
    index = min(len(ordered) - 1, max(0, int(round((len(ordered) - 1) * fraction))))
    return ordered[index]


def _generate(model: torch.nn.Module, prompt: torch.Tensor, context: int,
              new_bytes: int) -> torch.Tensor:
    generated = prompt.clone()
    with torch.inference_mode():
        for _ in range(new_bytes):
            window = generated[:, -context:]
            if window.shape[1] < context:
                padding = torch.zeros((1, context - window.shape[1]), dtype=window.dtype)
                window = torch.cat((padding, window), dim=1)
            next_byte = model(window).argmax(dim=-1, keepdim=True)
            generated = torch.cat((generated, next_byte), dim=1)
    return generated


def _measure_model(name: str, factory: Callable[[], torch.nn.Module],
                   context: int, warmup: int, iterations: int,
                   generated_bytes: int) -> dict[str, Any]:
    torch.manual_seed(20261208)
    model = factory().cpu().eval()
    params = sum(p.numel() for p in model.parameters())
    probe = torch.randint(0, 256, (1, context), dtype=torch.long)
    with torch.inference_mode():
        for _ in range(warmup):
            model(probe)
        forward_samples = []
        for _ in range(iterations):
            start = time.perf_counter_ns()
            output = model(probe)
            forward_samples.append((time.perf_counter_ns() - start) / 1_000_000)

    short_prompt = probe[:, :min(8, context)]
    for _ in range(max(3, warmup // 10)):
        _generate(model, short_prompt, context, generated_bytes)
    generation_samples = []
    for _ in range(max(10, iterations // 10)):
        start = time.perf_counter_ns()
        generated = _generate(model, short_prompt, context, generated_bytes)
        generation_samples.append((time.perf_counter_ns() - start) / 1_000_000)

    median_forward = statistics.median(forward_samples)
    median_generation = statistics.median(generation_samples)
    return {
        "model": name,
        "context_length": context,
        "batch_size": 1,
        "parameter_count": params,
        "parameter_bytes_fp32": params * 4,
        "forward_latency_ms_median": median_forward,
        "forward_latency_ms_p95": _percentile(forward_samples, 0.95),
        "generation_bytes": generated_bytes,
        "generation_latency_ms_median": median_generation,
        "generation_latency_ms_p95": _percentile(generation_samples, 0.95),
        "generation_bytes_per_second": generated_bytes / (median_generation / 1000.0),
        "output_shape": list(output.shape),
        "generated_shape": list(generated.shape),
    }


def benchmark(context_length: int = 32, warmup: int = 100,
              iterations: int = 500, generated_bytes: int = 32) -> dict[str, Any]:
    if context_length < 8 or warmup < 1 or iterations < 10 or generated_bytes < 1:
        raise ValueError("context_length must be >=8; warmup, iterations and generated_bytes must be positive")
    torch.set_num_threads(1)
    results = [
        _measure_model(
            "ByteContextMLP",
            lambda: ByteContextMLP(context_length=context_length, embedding_dim=8, hidden_dim=64),
            context_length, warmup, iterations, generated_bytes,
        ),
        _measure_model(
            "ByteGRULanguageModel",
            lambda: ByteGRULanguageModel(context_length=context_length, embedding_dim=16, hidden_dim=64),
            context_length, warmup, iterations, generated_bytes,
        ),
    ]
    return {
        "status": "host_cpu_comparison_not_android_measurement",
        "protocol": "same process, one CPU thread, batch one, same context and timing protocol; each model randomly initialised",
        "warmup_iterations": warmup,
        "forward_iterations": iterations,
        "generation_repeats": max(10, iterations // 10),
        "results": results,
        "memory_note": "Parameter bytes are model-only FP32 weights. Runtime RAM, allocator overhead, Android PSS, energy and thermal behaviour are not measured here.",
    }


def main() -> None:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--context-length", type=int, default=32)
    parser.add_argument("--warmup", type=int, default=100)
    parser.add_argument("--iterations", type=int, default=500)
    parser.add_argument("--generated-bytes", type=int, default=32)
    args = parser.parse_args()
    print(json.dumps(benchmark(args.context_length, args.warmup, args.iterations, args.generated_bytes), indent=2))


if __name__ == "__main__":
    main()
