# Structured Sparse-Gradient Experiment

**Status:** implemented; CI validation pending. Synthetic host experiment only.

## Question
Can a sparse update method reduce the amount of gradient computation itself, rather than merely masking writes after computing a full dense gradient?

## Compared methods
- **Dense SGD:** computes and updates every matrix element.
- **Element top-k:** computes the full dense gradient, then updates only the largest-magnitude elements. This is a control for sparse writes, not sparse gradient computation.
- **Structured blocks:** computes gradients only for selected fixed-size matrix tiles and updates those tiles. Tile selection is random and seeded; no learned router is used.

All methods share the same generated data, initialisation, minibatch sequence, target, learning rate and step count for each seed/condition. Target matrices have controlled sparsity. The benchmark varies target density, requested update fraction and random seed.

## Accounting
The script reports validation MSE, elapsed host time, computed gradient elements, parameter update writes, and both fractions relative to dense full-matrix work. Structured tile sizes cause actual fractions to be quantised to whole blocks; the requested fraction is therefore not always the achieved fraction.

## Critical limitations
- The forward prediction and residual remain dense in all methods. This experiment does not establish end-to-end sparse inference.
- Element top-k still computes the entire gradient and adds selection overhead.
- Structured blocks reduce gradient tile calculations, but random selection may miss important parameters and is not an intelligent sparse policy.
- Python loops and small CPU tensors distort timings. A lower operation count is not proof of faster execution on a phone.
- Counted elements are software proxies, not physical memory transactions, energy or battery measurements.
- Synthetic linear regression is not a language/reasoning task. Results do not select an architecture.

## Reproduction
From UNIVERSAL_AI/experiments:

```bash
python structured_sparse_updates.py --output structured_sparse_results.json
python -m unittest discover -s . -p 'test_mechanisms.py' -v
```

## Decision rule
Do not adopt structured sparsity unless it preserves held-out quality across multiple task families and seeds while reducing total measured cost. Next work should test block-size sensitivity, deterministic/learned relevance policies, dense-vs-sparse kernels, and then representative sequence-learning tasks under matched quality and compute budgets. Physical Android measurements remain mandatory before efficiency claims.


## First CI benchmark observations — 2026-12-07

The first full GitHub-hosted CPU run completed all 36 method/condition rows (three target densities × four requested update fractions × three methods; three seeds per row). The benchmark calculations completed, but the workflow's post-processing step failed because the results file ended with an incorrectly escaped newline. That output-format bug has been fixed; the corrected workflow rerun is pending. The measurements below are extracted from the completed run's JSON printed to the job log, so treat them as exploratory host evidence.

Selected results:

| Target density | Method | Requested fraction | Median validation MSE | Gradient-compute fraction | Median seconds |
|---:|---|---:|---:|---:|---:|
| 10% | Dense | 100% | 0.00835 | 100% | 0.0167 |
| 10% | Element top-k | 10% | 0.00837 | 100% | 0.0336 |
| 10% | Structured blocks | 10% | 0.06480 | 9.375% | 0.0737 |
| 50% | Dense | 100% | 0.04914 | 100% | 0.0165 |
| 50% | Structured blocks | 10% | 0.37908 | 9.375% | 0.0743 |
| 100% | Dense | 100% | 0.09920 | 100% | 0.0172 |
| 100% | Structured blocks | 10% | 0.78503 | 9.375% | 0.0746 |

Interpretation:
- Element top-k at 10% on the 10%-dense target retained near-dense validation error, but still computed 100% of gradient elements and took about twice the dense host time.
- Random structured blocks reduced counted gradient computation to 9.375% at the requested 10% level, but validation error degraded substantially across all target densities.
- Structured blocks were slower than dense in this Python implementation even when computing fewer gradient elements. At 100% block coverage the tile-loop overhead was especially large (about 0.60 s versus about 0.017 s dense).
- This is a useful negative result: sparse arithmetic counts alone are insufficient. Selection quality and kernel/loop overhead dominate this prototype.

**Decision:** do not adopt random block updates. The next experiment should investigate whether cheap, task-informed block selection can preserve quality, and whether vectorised/fused kernels can remove per-tile Python overhead. Any such method must be compared on equal task quality and full end-to-end cost; if no approach wins, retain dense computation as the control.
