"""Reproducible CPU inference and memory probe for tiny byte models.

Measures single-example next-byte forward latency on CPU. This is not an
autoregressive generation benchmark or a physical Android-device measurement.
"""
from __future__ import annotations

import json
import statistics
import time
from typing import Any

import torch

from .models import ByteContextMLP


def _proc_memory_kib() -> dict[str, int]:
    values: dict[str, int] = {}
    try:
        with open("/proc/self/status", encoding="utf-8") as handle:
            for line in handle:
                if line.startswith(("VmRSS:", "VmHWM:")):
                    key, value, *_ = line.split()
                    values[key.rstrip(":")] = int(value)
    except OSError:
        pass
    return values


def _percentile(values: list[float], fraction: float) -> float:
    ordered = sorted(values)
    index = min(len(ordered) - 1, max(0, int(round((len(ordered) - 1) * fraction))))
    return ordered[index]


def benchmark(context_length: int = 16, warmup: int = 100, iterations: int = 500) -> dict[str, Any]:
    if context_length < 1 or warmup < 1 or iterations < 10:
        raise ValueError("context_length and warmup must be positive; iterations must be at least 10")
    torch.set_num_threads(1)
    torch.manual_seed(20261208)
    before_model = _proc_memory_kib()
    model = ByteContextMLP(context_length=context_length, embedding_dim=8, hidden_dim=64).cpu().eval()
    after_model = _proc_memory_kib()
    probe = torch.randint(0, 256, (1, context_length), dtype=torch.long)
    with torch.inference_mode():
        for _ in range(warmup):
            output = model(probe)
        samples = []
        for _ in range(iterations):
            start = time.perf_counter_ns()
            output = model(probe)
            samples.append((time.perf_counter_ns() - start) / 1_000_000)
    after_inference = _proc_memory_kib()
    median_ms = statistics.median(samples)
    p95_ms = _percentile(samples, 0.95)
    params = sum(parameter.numel() for parameter in model.parameters())
    return {
        "model": "ByteContextMLP",
        "status": "reference_microbenchmark_not_android_measurement",
        "context_length": context_length,
        "batch_size": 1,
        "iterations": iterations,
        "warmup_iterations": warmup,
        "parameter_count": params,
        "parameter_bytes_fp32": params * 4,
        "output_shape": list(output.shape),
        "latency_ms_median": median_ms,
        "latency_ms_p95": p95_ms,
        "estimated_single_byte_steps_per_second": 1000.0 / median_ms,
        "process_rss_kib_before_model": before_model.get("VmRSS"),
        "process_rss_kib_after_model": after_model.get("VmRSS"),
        "process_rss_kib_after_inference": after_inference.get("VmRSS"),
        "process_peak_rss_kib": after_inference.get("VmHWM"),
        "rss_delta_after_model_kib": (
            after_model["VmRSS"] - before_model["VmRSS"]
            if "VmRSS" in after_model and "VmRSS" in before_model else None
        ),
        "rss_delta_after_inference_kib": (
            after_inference["VmRSS"] - before_model["VmRSS"]
            if "VmRSS" in after_inference and "VmRSS" in before_model else None
        ),
        "memory_note": "Linux process RSS includes runtime and allocator overhead; deltas are noisy host-process measurements, not model-only RAM or Android PSS.",
    }


def main() -> None:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--context-length", type=int, default=16)
    parser.add_argument("--warmup", type=int, default=100)
    parser.add_argument("--iterations", type=int, default=500)
    args = parser.parse_args()
    print(json.dumps(benchmark(args.context_length, args.warmup, args.iterations), indent=2))


if __name__ == "__main__":
    main()
