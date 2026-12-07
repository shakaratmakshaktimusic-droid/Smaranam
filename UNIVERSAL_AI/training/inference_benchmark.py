"""Isolated-process CPU inference/generation benchmark for project models."""
from __future__ import annotations
import json
import statistics
import subprocess
import sys
import time
from typing import Any, Callable
import torch
from .models import ByteContextMLP, ByteGRULanguageModel, ByteConvLanguageModel, SmaranamAdaptiveAssociativeField

def _percentile(values: list[float], fraction: float) -> float:
    ordered = sorted(values)
    index = min(len(ordered) - 1, max(0, int(round((len(ordered) - 1) * fraction))))
    return ordered[index]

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

def _generate(model: torch.nn.Module, prompt: torch.Tensor, context: int, new_bytes: int) -> torch.Tensor:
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

def _factory(name: str, context: int) -> Callable[[], torch.nn.Module]:
    factories = {
        "ByteContextMLP": lambda: ByteContextMLP(context_length=context, embedding_dim=8, hidden_dim=64),
        "ByteGRULanguageModel": lambda: ByteGRULanguageModel(context_length=context, embedding_dim=16, hidden_dim=64),
        "ByteConvLanguageModel": lambda: ByteConvLanguageModel(context_length=context, embedding_dim=16, channels=32),
        "SmaranamAdaptiveAssociativeField": lambda: SmaranamAdaptiveAssociativeField(context_length=context, width=32, memory_slots=8),
    }
    if name not in factories:
        raise ValueError(f"unknown model {name}")
    return factories[name]

def _measure_model(name: str, context: int, warmup: int,
                   iterations: int, generated_bytes: int) -> dict[str, Any]:
    torch.set_num_threads(1)
    torch.manual_seed(20261208)
    before = _proc_memory_kib()
    model = _factory(name, context)().cpu().eval()
    after_model = _proc_memory_kib()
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
    streaming_generation_samples = []
    streaming_generated = None
    if isinstance(model, SmaranamAdaptiveAssociativeField):
        for _ in range(max(3, warmup // 10)):
            model.generate(short_prompt, generated_bytes)
        for _ in range(max(10, iterations // 10)):
            start = time.perf_counter_ns()
            streaming_generated = model.generate(short_prompt, generated_bytes)
            streaming_generation_samples.append((time.perf_counter_ns() - start) / 1_000_000)
    after_inference = _proc_memory_kib()
    median_generation = statistics.median(generation_samples)
    median_streaming_generation = (statistics.median(streaming_generation_samples)
                                   if streaming_generation_samples else None)
    return {
        "model": name, "context_length": context, "batch_size": 1,
        "parameter_count": params, "parameter_bytes_fp32": params * 4,
        "forward_latency_ms_median": statistics.median(forward_samples),
        "forward_latency_ms_p95": _percentile(forward_samples, 0.95),
        "generation_bytes": generated_bytes,
        "generation_latency_ms_median": median_generation,
        "generation_latency_ms_p95": _percentile(generation_samples, 0.95),
        "generation_bytes_per_second": generated_bytes / (median_generation / 1000.0),
        "output_shape": list(output.shape), "generated_shape": list(generated.shape),
        "process_rss_kib_before_model": before.get("VmRSS"),
        "process_rss_kib_after_model": after_model.get("VmRSS"),
        "process_rss_kib_after_inference": after_inference.get("VmRSS"),
        "process_peak_rss_kib": after_inference.get("VmHWM"),
        "rss_delta_after_model_kib": after_model.get("VmRSS", 0) - before.get("VmRSS", 0),
        "rss_delta_after_inference_kib": after_inference.get("VmRSS", 0) - before.get("VmRSS", 0),
        "streaming_generation_latency_ms_median": median_streaming_generation,
        "streaming_generation_latency_ms_p95": (_percentile(streaming_generation_samples, 0.95)
                                                  if streaming_generation_samples else None),
        "streaming_generation_bytes_per_second": (
            generated_bytes / (median_streaming_generation / 1000.0)
            if median_streaming_generation else None),
        "streaming_generated_shape": list(streaming_generated.shape) if streaming_generated is not None else None,
        "measurement_process": "one fresh process per model; RSS includes Python/PyTorch runtime and allocator",
    }

def benchmark(context_length: int = 32, warmup: int = 100,
              iterations: int = 500, generated_bytes: int = 32) -> dict[str, Any]:
    if context_length < 8 or warmup < 1 or iterations < 10 or generated_bytes < 1:
        raise ValueError("context_length must be >=8; warmup, iterations and generated_bytes must be positive")
    names = ["ByteContextMLP", "ByteGRULanguageModel", "ByteConvLanguageModel",
             "SmaranamAdaptiveAssociativeField"]
    results = []
    for name in names:
        command = [
            sys.executable, "-m", "training.inference_benchmark",
            "--worker-model", name, "--context-length", str(context_length),
            "--warmup", str(warmup), "--iterations", str(iterations),
            "--generated-bytes", str(generated_bytes),
        ]
        completed = subprocess.run(command, check=True, capture_output=True, text=True)
        results.append(json.loads(completed.stdout))
    return {
        "status": "host_cpu_comparison_not_android_measurement",
        "protocol": "one fresh process per candidate; one CPU thread; batch one; same context and timing protocol; random initialisation",
        "warmup_iterations": warmup, "forward_iterations": iterations,
        "generation_repeats": max(10, iterations // 10), "results": results,
        "memory_note": "FP32 parameter bytes are model-only. Per-process RSS includes Python/PyTorch runtime and allocator; it is not Android PSS, energy or thermal measurement.",
    }

def main() -> None:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--context-length", type=int, default=32)
    parser.add_argument("--warmup", type=int, default=100)
    parser.add_argument("--iterations", type=int, default=500)
    parser.add_argument("--generated-bytes", type=int, default=32)
    parser.add_argument("--worker-model", choices=[
        "ByteContextMLP", "ByteGRULanguageModel", "ByteConvLanguageModel",
        "SmaranamAdaptiveAssociativeField"])
    args = parser.parse_args()
    if args.worker_model:
        result = _measure_model(args.worker_model, args.context_length, args.warmup,
                                args.iterations, args.generated_bytes)
    else:
        result = benchmark(args.context_length, args.warmup, args.iterations, args.generated_bytes)
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
