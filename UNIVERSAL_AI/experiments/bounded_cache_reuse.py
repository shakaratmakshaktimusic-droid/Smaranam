"""Bounded LRU reuse experiment with explicit version invalidation.

Synthetic mechanism probe only; not a model or Android benchmark.
"""
from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
import time
from collections import OrderedDict
from dataclasses import dataclass
from pathlib import Path


def deterministic_transform(key: int, version: int, width: int = 16, rounds: int = 160) -> tuple[float, ...]:
    values = [math.sin((key + 1) * (i + 1) * 0.017 + version * 0.13) for i in range(width)]
    for step in range(rounds):
        scale = 0.91 + (step % 13) * 0.001
        values = [math.tanh(scale * values[i] + 0.07 * values[(i - 1) % width]
                    - 0.03 * values[(i + 3) % width] + (key % 7) * 0.0001)
                  for i in range(width)]
    return tuple(values)


@dataclass
class BoundedLRU:
    capacity: int
    version: int = 0

    def __post_init__(self):
        if self.capacity < 0:
            raise ValueError("capacity must be >= 0")
        self._items: OrderedDict[tuple[int, int], tuple[float, ...]] = OrderedDict()
        self.hits = self.misses = self.evictions = self.invalidations = 0

    def set_version(self, version: int) -> None:
        if version != self.version:
            self.invalidations += len(self._items)
            self._items.clear()
            self.version = version

    def get_or_compute(self, key: int) -> tuple[float, ...]:
        cache_key = (self.version, key)
        if self.capacity and cache_key in self._items:
            self.hits += 1
            self._items.move_to_end(cache_key)
            return self._items[cache_key]
        self.misses += 1
        value = deterministic_transform(key, self.version)
        if self.capacity:
            self._items[cache_key] = value
            if len(self._items) > self.capacity:
                self._items.popitem(last=False)
                self.evictions += 1
        return value

    @property
    def estimated_bytes(self) -> int:
        # Stable payload estimate; excludes Python allocator/object overhead.
        return len(self._items) * (16 * 8 + 16)


def make_trace(calls: int, key_space: int, version_every: int = 0) -> list[tuple[int, int]]:
    if calls < 1 or key_space < 1:
        raise ValueError("calls and key_space must be positive")
    trace = []
    for i in range(calls):
        # Repeating hot working set followed by a rotating tail.
        key = (i % min(8, key_space)) if i % 5 else ((i * 7) % key_space)
        version = i // version_every if version_every else 0
        trace.append((version, key))
    return trace


def run_trace(trace: list[tuple[int, int]], capacity: int) -> dict:
    cache = BoundedLRU(capacity=capacity)
    checksum = 0.0
    started = time.perf_counter()
    for version, key in trace:
        cache.set_version(version)
        checksum += cache.get_or_compute(key)[0]
    elapsed = time.perf_counter() - started
    return {"elapsed_seconds": elapsed, "hits": cache.hits, "misses": cache.misses,
            "evictions": cache.evictions, "invalidated_entries": cache.invalidations,
            "final_entries": len(cache._items), "estimated_payload_bytes": cache.estimated_bytes,
            "checksum": checksum}


def benchmark(calls: int = 500, repeats: int = 5) -> dict:
    scenarios = [
        ("stable_hot_working_set", make_trace(calls, 64)),
        ("working_set_exceeds_capacity", make_trace(calls, 128)),
        ("frequent_data_version_changes", make_trace(calls, 64, version_every=75)),
    ]
    rows = []
    for name, trace in scenarios:
        capacities = sorted({0, 4, 8, 16, 32, 64})
        measured = {capacity: [] for capacity in capacities}
        baseline = run_trace(trace, 0)
        for _ in range(repeats):
            for capacity in capacities:
                measured[capacity].append(run_trace(trace, capacity))
        for capacity in capacities:
            trials = measured[capacity]
            if any(not math.isclose(t["checksum"], baseline["checksum"], rel_tol=1e-11, abs_tol=1e-11)
                   for t in trials):
                raise AssertionError("bounded cache changed computed output")
            rows.append({"scenario": name, "capacity_entries": capacity,
                "median_elapsed_seconds": statistics.median(t["elapsed_seconds"] for t in trials),
                "hit_rate": statistics.median(t["hits"] / len(trace) for t in trials),
                "median_evictions": statistics.median(t["evictions"] for t in trials),
                "median_invalidated_entries": statistics.median(t["invalidated_entries"] for t in trials),
                "max_payload_bytes": max(t["estimated_payload_bytes"] for t in trials),
                "output_equivalent": True})
    return {"experiment": "bounded_lru_reuse_and_version_invalidation",
        "evidence_level": "host_measured_synthetic", "environment": {"python": sys.version, "platform": sys.platform},
        "settings": {"calls": calls, "repeats": repeats, "capacities": [0, 4, 8, 16, 32, 64]},
        "results": rows, "limitations": [
            "Synthetic deterministic transform; not neural inference or semantic retrieval.",
            "Payload bytes exclude Python object/allocator overhead and process RSS.",
            "Version changes clear all entries; finer-grained dependency invalidation is not tested.",
            "No Android, energy, thermal, battery, UI-jank or physical memory-bandwidth measurements.",
            "Wall time is host-load sensitive; results are exploratory."]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--calls", type=int, default=500)
    parser.add_argument("--repeats", type=int, default=5)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = benchmark(args.calls, args.repeats)
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
