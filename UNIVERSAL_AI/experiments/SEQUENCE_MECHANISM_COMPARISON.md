# Matched-Parameter Sequence Mechanism Comparison

**Status:** implementation added; CI benchmark pending. Synthetic CPU mechanism study only. No architecture decision.

## Question
Under the same trainable parameter count, data exposure, optimiser and number of updates, how do a compact recurrent state update and a fixed-window content-attention mechanism compare on tasks with different temporal dependency structure?

## Mechanisms
1. **Recurrent state:** a single tanh state update per input symbol; the state is carried forward through the sequence.
2. **Local-window attention:** single-head content attention restricted to the most recent eight symbols; no information can flow from older positions except through the current local window.

Both are randomly initialised and contain exactly **178 trainable parameters**. The models use the same generated minibatches, training steps, token exposure and Adam learning rate for each seed/task. This is a deliberately tiny mechanism-level comparison, not a production model proposal.

## Task families
- **Local XOR:** predict the XOR of the current input bit and the immediately preceding bit (zero before the first position). This tests short-range compositional processing.
- **Running parity:** predict the parity of every input bit seen from the beginning through the current position. This requires preserving a compact summary across arbitrary distance.

Train on sequences of length 24; evaluate on held-out random sequences of lengths 24 and 64. The longer test checks whether a mechanism's behaviour survives beyond the training sequence length. The local attention window remains eight.

## Measurements
Parameter count, training tokens exposed, training time, final training loss, held-out loss and token accuracy at both lengths. Three random seeds are used in this first pass. Later replications should add task-generator variations, more seeds, data-efficiency curves, memory and inference measurements.

## Limitations
- Two synthetic binary tasks do not represent language, reasoning, multimodal perception or general intelligence.
- A minimal tanh recurrent cell is not representative of every recurrent/state-space design; one local-attention layer is not representative of all attention systems.
- Equal parameter count and data exposure do not imply equal FLOPs or memory traffic; those costs must be measured and reported separately.
- PyTorch CPU timings are host-specific and are not Android latency/energy evidence.
- The attention model has a hard eight-token information window by construction; its inability to infer parity from inaccessible earlier bits is a property of the tested mechanism, not proof that attention systems generally cannot represent long-range dependencies.

## Reproduction

```bash
python sequence_mechanism_comparison.py --output sequence_mechanism_results.json
python -m unittest discover -s . -p 'test_mechanisms.py' -v
```

## Decision rule
Do not choose a model family from this comparison. Look for repeatable quality/resource trade-offs across multiple sequence generators and task families. A mechanism that wins one task and loses another may be useful only as part of a later measured heterogeneous system; integration overhead must then be tested against simpler single-mechanism controls.
