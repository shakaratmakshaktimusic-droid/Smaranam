# Smaranam Adaptive Associative Field (SAAF) — v0.1

SAAF is the first original, project-defined model architecture in the Smaranam
universal-AI research branch. It is not a wrapper around a GRU, Transformer,
CNN or prebuilt language model. Its computation is written directly as a
state-and-associative-memory process using tensor operations. This is an
engineering proposal, not a claim of globally unique mathematical novelty.

## Core representation

For each byte event, maintain a continuous predictive state s(t) and a bank
M(t) of m associative memory cells. Learned byte event codes E and learned
address keys K start from random initialisation. Memory is per stream and can
be carried forward with the streaming API or reset for a new window.

## Update equations

q(t) = s(t-1) + E[x(t)]
a(t) = softmax(q(t) K^T / sqrt(d))
r(t) = sum_j a_j(t) M_j(t-1)
n(t) = ||E[x(t)] - r(t)||_2
g(t) = sigmoid(alpha * n(t) + beta)
c(t) = tanh(E[x(t)] + s(t-1) W_s + r(t) W_r)
M_j(t) = M_j(t-1) * (1 - eta * a_j(t) * g(t))
         + eta * a_j(t) * g(t) * c(t)
s(t) = tanh(rho * s(t-1) + E[x(t)] + r(t) W_r + c(t) W_c)
Next-byte logits = s(T) W_o

## Implemented capabilities

- initial_state(batch) creates independent transient memory for each stream.
- step(byte_ids, state) consumes one byte and returns logits plus updated state.
- forward(context) resets state and consumes a fixed-size context.
- generate(prompt, n) uses streaming state instead of recomputing the whole prompt.
- use_associative_memory and use_novelty_gate support controlled ablations.
- Parameter count and model-only FP32 storage are reported.

All parameters start randomly. Training currently uses backpropagation and
AdamW through these custom equations. The novelty-gated memory write is an
architectural update rule, not a claim of a new optimizer.

## First prototype boundaries

- Input: raw UTF-8 bytes, IDs 0..255; next-byte logits as output.
- Training context: 32 bytes; default width: 32; default memory cells: 8.
- Transient memory resets for a new forward call; persistent user memory is not
  implemented.
- No pretrained weights, cloud inference, external model service or user data.
- No claim yet of language understanding, reasoning, multimodal perception,
  continual learning or Android-wide autonomy.

## Next gates

1. Verify numerical stability, gradient flow and exportability.
2. Compare against controls at equal training and parameter budgets, across seeds.
3. Measure ablations with and without associative recall and novelty gating.
4. Evaluate long-context retention, interference and noisy/variable-delay tasks.
5. Design and test a genuine continual learning rule.
6. Measure operations, wall time, peak RAM and generated-byte latency.
7. Validate LiteRT conversion and physical Android execution before APK use.
8. Add privacy-controlled persistent memory as a separate, user-governed layer.


## Bounded long-term memory research module

A separate experimental vector-only store lives in training/memory.py. It has
fixed capacity, similarity-based merges, confidence decay, least-utility
replacement and explicit clearing. It stores numerical vectors only. It is
not automatically connected to SAAF inference and is not yet a continual
weight-learning mechanism. User data must not be added until consent,
encryption, deletion and poisoning safeguards are designed and tested.


## Algorithmic memory evaluation

A separate random-episode task tests whether the associative memory actually
helps: each episode generates fresh key/value bindings, then asks for the value
associated with one query key. The full SAAF is compared with the same model
with associative memory disabled and a small MLP control. The memory mechanism
must improve held-out accuracy over the no-memory ablation to justify its cost.
