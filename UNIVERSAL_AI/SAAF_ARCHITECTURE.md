# Smaranam Adaptive Associative Field (SAAF) — v0.3

SAAF is the original project-defined model architecture being developed for
Smaranam. It is implemented directly with project-owned tensor equations and
does not wrap a GRU, Transformer, CNN, MLP block or pretrained model. This is
an experimental architecture, not a claim of globally unique mathematics.

## State

Each stream carries predictive state s, dynamic associative key slots K,
value slots V, occupancy o, the previous event p, a pending-event flag, and
normalised static address prototypes A. All learned parameters are randomly
initialised.

## Event equations

Encode e = E[x]. Read memory by content similarity:

q = normalize(e)
score_j = 8 * cosine(q, normalize(K_j)) + log(o_j + epsilon)
a = softmax(score)
r_raw = sum_j a_j V_j

Confidence-gated read:
c_read = max_j(score_j)
g_read = sigmoid(gain_read * c_read + bias_read)
r = g_read * r_raw

Write previous-event -> current-event association:

w = softmax(4 * normalize(p) A^T)
m = sum_j w_j K_j
novelty = mean((p - m)^2)
g_write = sigmoid(gain_write * novelty + bias_write)
z_j = sigmoid(write_rate) * w_j * g_write * has_previous_event
K_j <- K_j + z_j * (p - K_j)
V_j <- V_j + z_j * (e - V_j)
o_j <- o_j + z_j * (1 - o_j)

Predictive state and output:

c = tanh(e + s W_s + r W_r)
s' = tanh(sigmoid(retention) * s + e + r W_r + c W_c)
logits = (s' + r) W_o

The read gate is intended to suppress irrelevant memory retrieval during
ordinary sequence prediction while allowing strong content matches to recall
stored associations. It is a learned gate and must be validated, not assumed.

## Implemented

- initial_state(batch) creates isolated stream state.
- step(byte_ids, state) consumes one byte and returns logits plus updated state.
- forward(context) resets state and processes a fixed window.
- generate(prompt, n) uses incremental state.
- memory stores previous-event -> current-event associations.
- associative memory, novelty write gate and read gate have independent ablations.
- architecture-versioned checkpoints reject incompatible model versions.
- separate bounded vector-only long-term memory prototype is not yet connected.

## Evidence and limitations

SAAF v0.2 reached 100% on a 2,048-episode random key/value recall test; its
no-memory ablation was at chance and an MLP control reached 33.25%. However,
on the synthetic compositional byte-language task SAAF remained behind the MLP
and causal-convolution controls, and memory ablation still showed interference.
v0.3 adds a confidence-gated read to address that conflict.

No natural-language reasoning, multimodal intelligence, continual weight
learning, Android performance or low-end suitability is claimed.

## Next gates

1. Verify v0.3 read-gate ablation and repeat key/value recall.
2. Compare at multiple random seeds and varied numbers of key/value pairs.
3. Test distractors, repeated keys, delayed queries and memory interference.
4. Improve latency before any low-end Android deployment.
5. Train on rights-cleared real text after algorithmic memory is stable.
6. Design privacy controls before persisting any user-derived memory.
