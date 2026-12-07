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
