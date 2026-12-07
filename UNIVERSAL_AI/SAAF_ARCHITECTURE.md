# Smaranam Adaptive Associative Field (SAAF) — v0.2

## Purpose

SAAF is the original project-defined architecture being developed for Smaranam.
It is implemented directly with project-owned tensor equations and does not
wrap a GRU, Transformer, CNN, MLP block or pretrained model. This is a research
prototype, not a claim of globally unique mathematics or general intelligence.

## Representation

For each stream, SAAF carries:
- predictive state s(t);
- dynamic associative key slots K(t);
- corresponding dynamic value slots V(t);
- slot occupancy o(t);
- the previous event p(t);
- learned static address prototypes A used to route writes.

Byte event codes E, address prototypes and state/read/write/output fields are
randomly initialised. Memory keys and values are transient per stream. A caller
can carry the stream state forward using the step API.

## Event update

1. Encode current event: e(t) = E[x(t)].
2. Read by content similarity:

q(t) = normalize(e(t))
k_j(t) = normalize(K_j(t-1))
u_j(t) = 8 * cosine(q(t), k_j(t)) + log(o_j(t-1) + epsilon)
a(t) = softmax(u(t))
r(t) = sum_j a_j(t) V_j(t-1)

3. Route a write for the previous-to-current event association:

w(t) = softmax(4 * normalize(p(t)) A^T)
m(t) = sum_j w_j(t) K_j(t-1)
novelty(t) = mean((p(t) - m(t))^2)
g(t) = sigmoid(alpha * novelty(t) + beta)

4. Update dynamic key/value memory:

z(t) = sigmoid(write_rate) * w(t) * g(t) * has_previous_event
K_j(t) = K_j(t-1) + z_j(t) * (p(t) - K_j(t-1))
V_j(t) = V_j(t-1) + z_j(t) * (e(t) - V_j(t-1))
o_j(t) = o_j(t-1) + z_j(t) * (1 - o_j(t-1))

5. Update predictive state:

c(t) = tanh(e(t) + s(t-1) W_s + r(t) W_r)
s(t) = tanh(sigmoid(retention) * s(t-1) + e(t)
            + r(t) W_r + c(t) W_c)
logits(t) = (s(t) + r(t)) W_o

The model reads before writing the current pair. Thus a query can recall an
association written by earlier events in the same stream.

## Implemented

- initial_state(batch) creates isolated state and associative memory per stream.
- step(byte_ids, state) consumes one event and returns logits plus updated state.
- forward(context) starts fresh state and consumes a fixed byte window.
- generate(prompt, n) consumes the prompt once and advances incrementally.
- memory writes store previous-event -> current-event associations.
- memory can be disabled and novelty gating can be ablated.
- FP32 model-weight size and parameter count are reported.
- The separate SAAFLongTermMemory module is a bounded vector store; it is not
  automatically connected to the language model.

## Training and limits

All model parameters start randomly. Training currently uses backpropagation
and AdamW. The online key/value write is an inference-time transient-memory
update, not continual weight learning. No pretrained weights, cloud model,
raw user prompts or user data are used by this prototype.

SAAF has not yet demonstrated competitive byte-language quality. Its first
associative-memory ablation did not beat the no-memory variant, so v0.2 changes
the memory representation to explicit dynamic keys and values. A random
key/value episode benchmark is now the acceptance test for this design.

## Next gates

1. Pass the random key/value recall test against no-memory and MLP controls.
2. Compare multiple seeds and memory-slot capacities.
3. Evaluate long delays, interference, distractors and noisy retrieval.
4. Establish continual learning without catastrophic forgetting.
5. Test real rights-cleared text only after algorithmic memory succeeds.
6. Validate export, LiteRT conversion and physical Android execution.
7. Design user consent, encryption, export and deletion before persistent
   memory is ever populated with personal data.


## Checkpoint compatibility

SAAF checkpoints record an explicit architecture version. Resume rejects a
checkpoint whose recorded version differs from the current model, preventing
v0.1 weights/state from being silently resumed as v0.2. Generic models without
an architecture version retain the previous checkpoint behavior.
