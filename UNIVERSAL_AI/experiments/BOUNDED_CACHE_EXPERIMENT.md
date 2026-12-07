# Bounded Cache Reuse Experiment

**Status:** implemented; CI validation pending. Synthetic host experiment only.  
**Question:** When does retaining a previously computed result save enough work to justify memory residency, and how should the cache behave when capacity or source data changes?

## Design

- Exact-key reuse only; no semantic similarity assumptions.
- Fixed entry capacities (0, 4, 8, 16, 32, 64) make memory growth explicit.
- Least-recently-used eviction bounds entry count.
- A source-version change invalidates retained entries before any subsequent lookup.
- Every cached configuration is checked against recomputation using an output checksum.
- Workloads include a stable hot set, a working set larger than cache capacity, and periodic source-version changes.

## Required interpretation

A cache hit is not automatically a system-level speedup. A useful implementation must account for repeat probability and locality; lookup, hashing and bookkeeping overhead; memory residency and memory pressure; invalidation correctness; cache warm-up and cold-start costs; and whether recomputation is actually expensive.

The experiment reports hit rate, evictions, invalidated entries, estimated payload bytes and wall time. The byte estimate excludes Python allocator/object overhead. Wall time is host-load sensitive.

## Safety and correctness properties

1. Capacity zero behaves as recompute-only.
2. Entry count never exceeds configured capacity.
3. Least-recently-used entries are evicted first.
4. Changing the source version clears old entries before serving the new version.
5. Cached and uncached outputs remain numerically equivalent.

## Reproduction

From UNIVERSAL_AI/experiments:

```bash
python bounded_cache_reuse.py --calls 500 --repeats 5 --output bounded_cache_results.json
python -m unittest discover -s . -p 'test_mechanisms.py' -v
```

## Limitations and next work

This is a deterministic synthetic transform, not a neural inference, Android, retrieval or multimodal workload. It does not measure process RSS, memory bandwidth, energy, temperature, battery drain or UI responsiveness. Version-wide invalidation is deliberately conservative; dependency-level invalidation is not yet tested.

**No cache policy is accepted for the product from this experiment alone.** Next, compare structured sparse-update mechanisms and then run matched-budget sequence-learning mechanism pilots. Physical-device profiling remains mandatory before making mobile efficiency claims.
