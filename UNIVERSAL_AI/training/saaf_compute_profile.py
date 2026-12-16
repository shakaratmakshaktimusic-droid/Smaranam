"""Profile SAAF inference costs without changing the model or claiming a speedup.

Run from UNIVERSAL_AI:
    python -m training.saaf_compute_profile --warmup 20 --iterations 100

The experiment compares the same randomly initialised weights with associative
memory enabled and disabled. It measures complete forward calls and streaming
single-token steps separately, reports latency percentiles and estimates the
explicit recurrent-state tensor footprint. Results are host measurements only.
"""
from __future__ import annotations

import argparse
import json
import statistics
import time

import torch

from training.models import SmaranamAdaptiveAssociativeField


def percentile(values: list[float], fraction: float) -> float:
    ordered = sorted(values)
    index = min(len(ordered) - 1, max(0, int(round((len(ordered) - 1) * fraction))))
    return ordered[index]


def measure(call, warmup: int, iterations: int) -> dict[str, float]:
    for _ in range(warmup):
        call()
    samples = []
    for _ in range(iterations):
        start = time.perf_counter()
        call()
        samples.append((time.perf_counter() - start) * 1000.0)
    return {
        "median_ms": statistics.median(samples),
        "p95_ms": percentile(samples, 0.95),
        "min_ms": min(samples),
        "max_ms": max(samples),
    }


def state_bytes(state) -> int:
    tensors = (
        state.predictive, state.memory_keys, state.memory_values,
        state.occupancy, state.pending_event, state.pending_valid,
        state.normalized_address_keys,
    )
    return sum(t.numel() * t.element_size() for t in tensors)


def profile_variant(*, use_memory: bool, warmup: int, iterations: int,
                    context_length: int, width: int, slots: int) -> dict:
    torch.manual_seed(20261216)
    model = SmaranamAdaptiveAssociativeField(
        context_length=context_length, width=width, memory_slots=slots,
        use_associative_memory=use_memory,
    ).eval()
    tokens = torch.randint(0, 256, (1, context_length), dtype=torch.long)
    next_token = torch.tensor([65], dtype=torch.long)
    with torch.inference_mode():
        state = model.initial_state(1)
        forward = measure(lambda: model(tokens), warmup, iterations)

        def one_step():
            model.step(next_token, state)

        step = measure(one_step, warmup, iterations)
        def sequence_steps():
            carry = model.initial_state(1)
            for i in range(context_length):
                _, carry = model.step(tokens[:, i], carry)
        sequence = measure(sequence_steps, warmup, max(5, iterations // 5))

    return {
        "associative_memory_enabled": use_memory,
        "parameter_count": model.parameter_report()["parameter_count"],
        "state_tensor_bytes_fp32": state_bytes(state),
        "forward": forward,
        "single_stream_step": step,
        "full_context_stream_steps": sequence,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--warmup", type=int, default=20)
    parser.add_argument("--iterations", type=int, default=100)
    parser.add_argument("--context-length", type=int, default=32)
    parser.add_argument("--width", type=int, default=32)
    parser.add_argument("--slots", type=int, default=8)
    parser.add_argument("--output")
    args = parser.parse_args()
    if args.warmup < 0 or args.iterations < 5:
        parser.error("warmup must be non-negative and iterations must be at least 5")
    if min(args.context_length, args.width, args.slots) < 1:
        parser.error("model dimensions must be positive")

    torch.set_num_threads(1)
    results = {
        "experiment": "saaf_compute_profile_v1",
        "evidence_level": "host_measured",
        "environment": {
            "torch": torch.__version__,
            "device": "cpu",
            "threads": torch.get_num_threads(),
        },
        "settings": vars(args),
        "results": [
            profile_variant(use_memory=True, warmup=args.warmup,
                            iterations=args.iterations, context_length=args.context_length,
                            width=args.width, slots=args.slots),
            profile_variant(use_memory=False, warmup=args.warmup,
                            iterations=args.iterations, context_length=args.context_length,
                            width=args.width, slots=args.slots),
        ],
        "limitations": [
            "Host CPU measurements are not Android measurements.",
            "Associative-memory ablation changes computation, not model quality equivalence.",
            "State tensor bytes exclude Python objects, allocator overhead and model weights.",
            "Short microbenchmarks do not measure energy, thermals or foreground UI jank.",
        ],
    }
    rendered = json.dumps(results, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(rendered + "\\n")
    print(rendered)


if __name__ == "__main__":
    main()
