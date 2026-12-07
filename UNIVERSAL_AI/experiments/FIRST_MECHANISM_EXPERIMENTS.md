# First Mechanism Experiments — 2026-12-07

**Status:** exploratory host-measured pilots; neither mechanism is accepted as a general solution.  
**Scope:** first pilots for the research programme.  
**Architecture decision:** none. These probes do not select a model family.

## 1. Computational reuse versus recomputation

**Question:** When an identical deterministic sub-computation repeats, does exact-result memoization reduce latency enough to justify retained state?

**Method:** 300 calls per workload; 100%, 50% and 10% unique keys (0%, 50% and 90% repeat rate); identical deterministic transform; seven warm-up/alternating measurement pairs; median wall time; Python standard library.

| Unique keys | Cache hit rate | Recompute median | Cache median | Speedup | Estimated cache bytes |
|---:|---:|---:|---:|---:|---:|
| 100% | 0% | 238.8 ms | 237.9 ms | 1.00× | 183,304 |
| 50% | 50% | 259.3 ms | 117.7 ms | 2.20× | 91,688 |
| 10% | 90% | 190.9 ms | 18.9 ms | 10.12× | 18,568 |

Cached and uncached checksums matched. At zero hits, caching provided no measurable benefit; the ~1.00× difference is measurement noise. Cache admission, eviction, stale-result invalidation and semantic equivalence remain untested.

**Provisional conclusion:** retain reuse as a candidate, but only with measured repeat probability and bounded memory. Do not introduce a global cache by default.

## 2. Sparse/top-k versus dense parameter updates

**Question:** Can reducing the fraction of parameter elements updated preserve task quality, and does it reduce elapsed training time?

**Method:** from-scratch 32×32 linear regression, zero initialisation; target-matrix densities 10%, 50%, 100%; same data, SGD schedule and 250 steps; dense updates versus top-k updates at 50% and 10%; three seeds per condition. Dense gradients are still calculated; only update elements are masked.

| Target density | Update fraction | Validation MSE | Median seconds | Counted write fraction |
|---:|---:|---:|---:|---:|
| 10% | 100% | 0.00835 | 0.1430 | 100% |
| 10% | 50% | 0.00832 | 0.1559 | 50% |
| 10% | 10% | 0.00837 | 0.1372 | 9.96% |
| 50% | 100% | 0.04914 | 0.1197 | 100% |
| 50% | 50% | 0.05090 | 0.1405 | 50% |
| 50% | 10% | 0.13406 | 0.1427 | 9.96% |
| 100% | 100% | 0.09920 | 0.1363 | 100% |
| 100% | 50% | 0.11923 | 0.1679 | 50% |
| 100% | 10% | 0.41603 | 0.1442 | 9.96% |

On this sparse synthetic target, 10% updates retained similar validation error while reducing counted writes by about 90%. As target density increased, aggressive sparse updates degraded quality. No consistent wall-time improvement appeared: top-k selection adds overhead while dense gradient computation remains unchanged.

**Provisional conclusion:** sparse updates are conditional on task structure and need a cheap way to identify relevant parameters. Do not assume sparse learning is faster or generally equivalent to dense learning.

## 3. Environment and evidence limits

Executed in the ChatGPT Python CPU environment: Python 3.13.5, PyTorch 2.10.0+cpu; five logical CPUs reported. Exact CPU model/clock, physical RAM and thermal state were unavailable. No GPU, Android device, energy meter or battery measurements were used. These are synthetic mechanism pilots, not language-model results, intelligence evidence or mobile benchmarks.

Raw machine-readable outputs: reuse_vs_recompute_results.json and sparse_vs_dense_results.json.

Reproduce from this directory:
- python reuse_vs_recompute.py --calls 300 --repeats 7 --output reuse_vs_recompute_results.json
- python sparse_vs_dense_updates.py --output sparse_vs_dense_results.json
- python -m unittest discover -s . -p 'test_mechanisms.py' -v

## 4. Next falsification work

1. Repeat reuse with cache-capacity/eviction limits and changing workloads; include stale-result invalidation.
2. Repeat sparse updates with structured block updates and a cheaper sparse-gradient path; compare at equal quality targets.
3. Add task families and more seeds before accepting either mechanism.
4. Profile on physical Android before making energy or latency claims.
