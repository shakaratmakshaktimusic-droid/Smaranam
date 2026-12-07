# Smaranam Adaptive Associative Field (SAAF) — v0.1

## Purpose

SAAF is the first original, project-defined model architecture in the Smaranam
universal-AI research branch. It is not a wrapper around a GRU, Transformer,
CNN or prebuilt language model. Its computation is written directly as a
state-and-associative-memory process using tensor operations.

This is an engineering proposal, not a claim that no researcher has ever
published a mathematically related mechanism. Novelty requires literature
review and independent replication.

## Core representation

For a byte event at position t, the model maintains:
- a continuous predictive state s(t) of width d;
- a small bank M(t) of m associative memory cells;
- learned byte event codes E[0..255];
- learned address keys K[1..m].

The memory is per sequence/window and resets at each forward call. It does not
store personal information or persist across sessions.

## Update equations

Address selection:

q(t) = s(t-1) + E[x(t)]

a(t) = softmax(q(t) K^T / sqrt(d))

Associative recall:

r(t) = sum_j a_j(t) M_j(t-1)

Novelty-gated write:

n(t) = ||E[x(t)] - r(t)||_2

g(t) = sigmoid(alpha * n(t) + beta)

c(t) = tanh(E[x(t)] + s(t-1) W_s + r(t) W_r)

M_j(t) = M_j(t-1) * (1 - eta * a_j(t) * g(t))
         + eta * a_j(t) * g(t) * c(t)

Predictive state:

s(t) = tanh(rho * s(t-1) + E[x(t)] + r(t) W_r + c(t) W_c)

Next-byte logits = s(T) W_o

All parameters start from random initialization. The current training loop uses
ordinary gradient descent through these custom equations; the novelty-gated
memory write is part of the architecture, not a claim of a new optimizer.

## First prototype boundaries

- Input: raw UTF-8 bytes, IDs 0..255.
- Output: next-byte logits.
- Context: fixed 32 bytes in the first experiment.
- Width: default 48.
- Associative cells: default 8.
- Memory resets for each context window.
- No pretrained weights, cloud inference, external model service or user data.
- No claim of general language understanding, reasoning, multimodal perception,
  continual learning or Android-wide autonomy yet.

## Next research gates

1. Verify numerical stability and gradient flow.
2. Compare at equal training budgets and parameter budgets against baselines.
3. Evaluate multiple seeds and longer contexts.
4. Test memory-slot ablations, write-gate ablations and no-memory ablations.
5. Measure operation count, wall time, peak RAM and generated-byte latency.
6. Convert only after exportability and Android runtime support are demonstrated.
7. Design persistent, privacy-controlled long-term memory as a separate layer;
   do not confuse this context-local associative memory with continual learning.
8. Add a custom learning/update rule only after a measurable stability and
   efficiency hypothesis is stated and tested.
