# Matched-Parameter Sequence Mechanism Comparison

**Status:** three-mechanism, four-task CI benchmark passed (run 47868290125). A vectorised sliding-window attention implementation, numerical-equivalence tests, analytical MAC accounting and same-process latency comparison passed CI run 47869868258. Synthetic CPU mechanism study only. No architecture decision.

## Question
Under the same trainable parameter count, data exposure, optimiser and number of updates, how do compact recurrent state updates and a fixed-window content-attention mechanism compare on tasks with different temporal dependency structure?

## Mechanisms
1. **Plain recurrent state:** a single tanh state update per input symbol.
2. **Gated recurrent state:** an explicit learned gate interpolates between the previous state and a new candidate state.
3. **Local-window attention:** single-head content attention restricted to the most recent eight symbols.

All three are randomly initialised and contain exactly **178 trainable parameters**. The gated cell uses width 8, with candidate and retention-gate projections; the plain recurrent cell uses width 11. Each receives the same generated minibatches, update count, token exposure and Adam learning rate for each seed/task. This remains a tiny mechanism-level comparison, not a production model proposal.

## Task families
- **Local XOR:** predict the XOR of the current input bit and the immediately preceding bit (zero before the first position). This tests short-range compositional processing.
- **Running parity:** predict the parity of every input bit seen from the beginning through the current position. This requires preserving a compact summary across arbitrary distance.
- **Delayed copy (4):** reproduce the input bit from four positions earlier; within the attention window.
- **Delayed copy (12):** reproduce the input bit from twelve positions earlier; outside the eight-symbol attention window.

Train on sequences of length 24; evaluate on held-out random sequences of lengths 24 and 64. The longer test checks whether a mechanism's behaviour survives beyond the training sequence length. The local attention window remains eight.

## Measurements
Parameter count, training tokens exposed, training time, final training loss, held-out loss and token accuracy at both lengths. Three random seeds are used in this first pass. Later replications should add task-generator variations, more seeds, data-efficiency curves, memory and inference measurements.

## Limitations
- Two synthetic binary tasks do not represent language, reasoning, multimodal perception or general intelligence.
- The plain and gated recurrent cells are minimal hand-designed controls, not representative of every recurrent/state-space design; one local-attention layer is not representative of all attention systems.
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


## Initial equal-budget pilot — 180 updates, 3 seeds

The first CI run used 178 parameters per mechanism, 180 updates, 32 examples per batch and 24 input symbols per training sequence (138,240 input symbols per seed). It completed successfully.

| Task | Mechanism | Median training seconds | Accuracy at length 24 | Accuracy at length 64 |
|---|---|---:|---:|---:|
| Local XOR | Recurrent state | 0.597 | 1.0000 | 1.0000 |
| Local XOR | Local-window attention | 0.246 | 0.7679 | 0.7555 |
| Running parity | Recurrent state | 0.592 | 0.5628 | 0.5186 |
| Running parity | Local-window attention | 0.246 | 0.5397 | 0.5169 |

**Interpretation:** the recurrent model learned the local XOR task in this budget; the tiny attention model did not reach the same quality. Neither model learned running parity reliably—the longer-sequence accuracy was near chance. This is not evidence that recurrent models cannot learn parity; it shows that this particular cell, optimiser and training budget did not solve it. The parity task remains unresolved.

To avoid prematurely concluding from an undertrained pilot, the next CI run increases the training budget to 600 updates while preserving equal parameters, data exposure per update, optimiser and seeds across mechanisms. Compare the extra training cost with quality gains, not just the final score.


## Extended equal-budget run — 600 updates, 3 seeds

CI run **47861279339** passed the full harness, all mechanism tests, the structured sparse-gradient benchmark and this sequence comparison.

| Task | Mechanism | Median training seconds | Accuracy at length 24 | Accuracy at length 64 |
|---|---|---:|---:|---:|
| Local XOR | Recurrent state | 1.000 | 1.0000 | 1.0000 |
| Local XOR | Local-window attention | 0.514 | 0.9736 | 0.9896 |
| Running parity | Recurrent state | 1.006 | 1.0000 | 1.0000 |
| Running parity | Local-window attention | 0.512 | 0.5387 | 0.5139 |

Each seed received 600 updates × 32 sequences × 24 symbols = 460,800 training input symbols per model. Both mechanisms remained exactly 178 parameters.

### Interpretation

- With the larger budget, the recurrent state model learned both tasks, including running parity, and generalised to length 64.
- Local-window attention learned local XOR well, but stayed near chance on running parity because its eight-symbol input window cannot access the full prefix required by the task.
- In this specific PyTorch CPU implementation, local attention trained about twice as fast as the recurrent model. This is an implementation-level timing observation, not proof of lower theoretical or Android cost.
- The comparison demonstrates a real trade-off between local parallel processing and persistent sequential state. It does not establish a universal winner: the attention mechanism is deliberately restricted to a local window, and the recurrent cell is a minimal tanh recurrence.

### Provisional research decision

Retain both as distinct computational mechanisms for further testing; select neither as the core architecture. Next test more sequence generators, longer lengths, noise, delayed dependencies and compositional rules; add more seeds and learning curves. Profile memory/operations and implement efficient kernels before interpreting host time as a practical resource advantage. Test a combined system only after each component's independent value is established and then account for coordination cost.


## Expanded four-task suite — CI run 47862061340 passed

The expanded benchmark completed successfully for all four tasks, both mechanisms, three seeds and 600 updates per seed. The CI log reported full-sequence accuracy:

| Task | Mechanism | Length 24 | Length 64 |
|---|---|---:|---:|
| Delayed copy (4) | Recurrent state | 1.0000 | 1.0000 |
| Delayed copy (4) | Local-window attention | 0.9950 | 0.9956 |
| Delayed copy (12) | Recurrent state | 0.9130 | 0.7112 |
| Delayed copy (12) | Local-window attention | 0.7541 | 0.5928 |

**Metric correction:** full-sequence accuracy overstates delayed-copy performance because the first 4 or 12 positions have constant-zero targets. The evaluator now also calculates active-region loss and accuracy, excluding those undefined-prefix positions. The benchmark workflow's output has been updated to print both full and active-region accuracy. The run above predates that output correction, so active-region values must not be inferred from the table; record them only after the next CI run.

The result is a useful signal that the recurrent mechanism retains delayed information better in this tiny setup, but it does not establish robust long-term memory or a general architecture advantage.

### Corrected active-region results — CI run 47866777597

The corrected metric excludes the first 12 positions for delayed-copy-12 and the first 4 for delayed-copy-4:

| Task | Mechanism | Active accuracy length 24 | Active accuracy length 64 |
|---|---|---:|---:|
| Delayed copy (4) | Recurrent state | 1.0000 | 1.0000 |
| Delayed copy (4) | Local-window attention | 0.9940 | 0.9953 |
| Delayed copy (12) | Recurrent state | 0.8260 | 0.6445 |
| Delayed copy (12) | Local-window attention | 0.5081 | 0.4989 |

**Interpretation:** the recurrent model learns the 4-step recall task, but 12-step recall degrades substantially on longer sequences. The attention model is at chance on active 12-step positions, as expected when the required source token lies outside its eight-token window. The recurrent result is not yet reliable enough to claim robust memory. Next compare a parameter-matched gated recurrent update against the plain tanh recurrence, preserving local attention as a control.


## Next experiment — parameter-matched gated state retention

The corrected delayed-copy result shows that the plain tanh recurrent cell solves four-step recall but reaches only 0.6445 active accuracy on twelve-step recall at evaluation length 64. This is not strong enough to call it robust memory.

A third randomly initialised mechanism has now been added: an 8-unit gated recurrent state update. Its gate interpolates between the previous state and a candidate state. The gate and candidate projections together with the output head total exactly 178 trainable parameters, matching the 11-unit plain recurrence and the local-attention control.

The next CI run tests all three mechanisms on all four tasks with the same three seeds and 600-update budget. The hypothesis is that an explicit retention gate may improve delayed recall without increasing parameter count. It is not assumed to work; report the measured quality and runtime before deciding whether it merits further study.


## Gated-state result — CI run 47868290125

The gated recurrent model also had exactly 178 trainable parameters. It was evaluated on the same four tasks, three seeds and 600 updates as the plain recurrent and local-attention controls.

| Task | Mechanism | Train seconds | Active accuracy L24 | Active accuracy L64 |
|---|---|---:|---:|---:|
| Local XOR | Plain recurrent | 0.915 | 1.0000 | 1.0000 |
| Local XOR | Gated recurrent | 1.590 | 1.0000 | 1.0000 |
| Local XOR | Local attention | 0.427 | 0.9736 | 0.9896 |
| Running parity | Plain recurrent | 0.909 | 1.0000 | 1.0000 |
| Running parity | Gated recurrent | 1.562 | 1.0000 | 0.9997 |
| Running parity | Local attention | 0.433 | 0.5387 | 0.5139 |
| Delayed copy (4) | Plain recurrent | 0.891 | 1.0000 | 1.0000 |
| Delayed copy (4) | Gated recurrent | 1.564 | 1.0000 | 1.0000 |
| Delayed copy (4) | Local attention | 0.420 | 0.9940 | 0.9953 |
| Delayed copy (12) | Plain recurrent | 0.933 | 0.8260 | 0.6445 |
| Delayed copy (12) | Gated recurrent | 1.565 | 0.6466 | 0.5331 |
| Delayed copy (12) | Local attention | 0.421 | 0.5081 | 0.4989 |

### Finding

The gated update did not improve any task over the plain recurrence at this budget. It matched parity and short-delay recall, but was substantially slower in this Python/PyTorch CPU implementation and worse on 12-step recall. **Do not carry this gated cell forward as a preferred mechanism.** Retain it as a negative control.

The attention implementation currently forms dense sequence-wide score matrices and masks positions outside its local window. Its nominally local information flow therefore does not yet translate into a genuinely local compute kernel. The next engineering experiment should implement a true sliding-window attention kernel and verify numerical equivalence against the dense reference, then measure the latency trade-off. This tests whether local attention's observed host-speed advantage can be improved without changing its mathematical result.


## Sliding-window kernel and inference operation accounting — validation pending

The previous local-attention forward pass constructed a full sequence-by-sequence score matrix and masked out distant positions. This preserved local information flow but still performed dense attention matrix work. It has now been replaced in the training/inference path by a vectorised indexed-window kernel that computes scores only against the permitted recent window. The original dense masked path remains as `forward_dense_reference`.

Tests compare local and dense outputs at sequence lengths 1, 7, 8, 9, 17 and 64 with a numerical tolerance of 1e-6. The next CI run must pass this equivalence test before any speed claim is accepted.

The benchmark now reports an analytical multiply-accumulate (MAC) estimate per inference sequence:
- Plain recurrent (11 units): 154 × sequence length.
- Gated recurrent (8 units): 160 × sequence length.
- Local attention (width 6): 156 × sequence length + 12 × sequence length × window width (8). The vectorised kernel uses fixed-width gathered windows; masked prefix slots are still included in this conservative arithmetic estimate.

These estimates count matrix/vector MACs only. They exclude nonlinearities, softmax, elementwise work, memory movement, Python overhead and backend kernel costs. They are not measured FLOPs, latency or energy. At length 64, the vectorised local-window formula estimates 16,128 MACs versus 304,896 for the former dense masked attention computation. Actual wall time must still be measured; the Python loop may offset some theoretical savings.


### Sliding-window validation — CI run 47869250475

The vectorised indexed-window implementation passed dense-reference equivalence tests at sequence lengths 1, 7, 8, 9, 17 and 64. All benchmark, training and mechanism tests passed.

At length 64, the analytical estimate is 16,128 MACs for the local kernel versus 304,896 for the previous dense masked computation (about 18.9× fewer counted MACs). At length 24, the estimate is 6,048 versus 45,216 (about 7.5× fewer). These are operation-model estimates, not hardware measurements.

However, local-attention training took about 1.0–1.04 seconds per seed/task in this run, compared with about 0.42 seconds for dense attention in the earlier CI run. Cross-run timing is not a controlled kernel A/B test, but it warns that fewer MACs did not automatically produce lower wall time. The gather and tensor-operation overhead may dominate at these tiny sizes. **Do not claim this kernel is faster or adopt it as an efficiency win yet.** Next measure dense and local inference/training paths side-by-side in the same process, then test a fused/vectorised backend only if the measured gain justifies it.


### Same-process dense versus local kernel timing — CI run 47869868258

Using identical model weights and input tensors (batch 32, sequence length 64), after five warm-ups and 25 paired repetitions:

| Forward path | Median | p95 |
|---|---:|---:|
| Dense masked reference | 0.674 ms | 0.726 ms |
| Vectorised local window | 0.762 ms | 0.794 ms |

The local kernel was about 13% slower at the median despite an estimated 18.9× reduction in MACs. Numerical equivalence passed, but the gather/indexing and tensor-operation overhead erased the theoretical compute advantage on this host. **Keep the dense implementation for this PyTorch CPU control; do not adopt the local kernel as an efficiency improvement.** A fused backend could change the result, but it would need a new same-process benchmark and target-device validation.
