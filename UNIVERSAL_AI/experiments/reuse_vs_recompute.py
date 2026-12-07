"""Synthetic probe: exact-result memoization versus recomputation."""
from __future__ import annotations
import argparse, json, math, random, statistics, sys, time
from pathlib import Path

def expensive_transform(key: int, width: int = 16, rounds: int = 160) -> tuple[float, ...]:
    values = [math.sin((key + 1) * (i + 1) * 0.017) for i in range(width)]
    for step in range(rounds):
        scale = 0.91 + (step % 13) * 0.001
        values = [math.tanh(scale * values[i] + 0.07 * values[(i-1) % width]
                    - 0.03 * values[(i+3) % width] + (key % 7) * 0.0001)
                  for i in range(width)]
    return tuple(values)

def make_workload(calls: int, unique_fraction: float, seed: int) -> list[int]:
    if calls < 1 or not 0 < unique_fraction <= 1:
        raise ValueError("calls must be positive and unique_fraction in (0, 1]")
    unique_count = max(1, min(calls, round(calls * unique_fraction)))
    keys = list(range(unique_count))
    rng = random.Random(seed)
    workload = [keys[i] if i < unique_count else rng.choice(keys) for i in range(calls)]
    rng.shuffle(workload)
    return workload

def run_once(workload: list[int], use_cache: bool) -> dict:
    cache: dict[int, tuple[float, ...]] = {}
    hits = misses = 0
    checksum = 0.0
    started = time.perf_counter()
    for key in workload:
        if use_cache and key in cache:
            value = cache[key]; hits += 1
        else:
            value = expensive_transform(key); misses += 1
            if use_cache: cache[key] = value
        checksum += value[0]
    elapsed = time.perf_counter() - started
    estimated_bytes = sys.getsizeof(cache) + sum(
        sys.getsizeof(k) + sys.getsizeof(v) + sum(sys.getsizeof(x) for x in v)
        for k, v in cache.items())
    return {"elapsed_seconds": elapsed, "cache_hits": hits, "cache_misses": misses,
            "cache_entries": len(cache), "estimated_cache_bytes": estimated_bytes,
            "checksum": checksum}

def benchmark(calls: int = 300, fractions=(1.0, 0.5, 0.1), repeats: int = 7, seed: int = 41) -> dict:
    rows = []
    for fraction in fractions:
        workload = make_workload(calls, fraction, seed)
        uncached_runs, cached_runs = [], []
        run_once(workload, False); run_once(workload, True)
        for index in range(repeats):
            measured = {}
            for cached in ((False, True) if index % 2 == 0 else (True, False)):
                measured[cached] = run_once(workload, cached)
            uncached_runs.append(measured[False]); cached_runs.append(measured[True])
        if not math.isclose(uncached_runs[0]["checksum"], cached_runs[0]["checksum"],
                            rel_tol=1e-12, abs_tol=1e-12):
            raise AssertionError("cached and uncached outputs differ")
        plain = statistics.median(x["elapsed_seconds"] for x in uncached_runs)
        memo = statistics.median(x["elapsed_seconds"] for x in cached_runs)
        rows.append({"unique_fraction": fraction,
            "observed_cache_hit_rate": cached_runs[0]["cache_hits"] / calls,
            "uncached_median_seconds": plain, "cached_median_seconds": memo,
            "speedup_ratio": plain / memo if memo else None,
            "cache_entries": cached_runs[0]["cache_entries"],
            "estimated_cache_bytes": cached_runs[0]["estimated_cache_bytes"],
            "output_equivalent": True})
    return {"experiment": "exact_memoization_vs_recomputation", "evidence_level": "host_measured",
        "environment": {"python": sys.version, "platform": sys.platform},
        "settings": {"calls": calls, "repeats": repeats, "seed": seed, "width": 16, "transform_rounds": 160},
        "results": rows, "limitations": [
            "Synthetic deterministic function; not a neural-network or Android workload.",
            "Python object-size estimate excludes allocator overhead and process-wide RSS.",
            "No energy, thermal or UI-jank measurements.",
            "Exact-key cache does not model semantic retrieval or cache invalidation.",
            "Single-process wall time is sensitive to host load."]}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--calls", type=int, default=300)
    parser.add_argument("--repeats", type=int, default=7)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = benchmark(calls=args.calls, repeats=args.repeats)
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)

if __name__ == "__main__": main()
