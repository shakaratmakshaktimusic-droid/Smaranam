# Original Architecture Exploration Register

**Decision state:** exploration only. No named architecture is selected. No third-party checkpoint is the foundation. All model weights in the core development path begin from our own random initialisation.

## Research principles worth testing

| Research idea | What it teaches us | Our own experiment | What we must not assume |
|---|---|---|---|
| Gated linear attention / recurrent matrix state | Some sequence operations can be expressed with linear-time recurrent state and parallel-friendly training algorithms | Implement a minimal independent version and compare memory/latency/quality against a tiny local-attention model | Linear complexity does not automatically mean faster on Android; hardware kernels and accuracy matter |
| Short-term attention + learned long-term memory | Separate mechanisms can handle precise current context and compressed historical information | Test bounded local attention plus explicit external memory; later test a small learned memory state | A huge context window is not free; learned test-time memory can create privacy and interference risks |
| Unified multimodal latent/token spaces | Different modalities can share representations and support cross-modal transfer | Define our own typed semantic interface; test text-image/audio alignment with small controlled tasks | One universal encoder/decoder may be less efficient than small conditional modality paths |
| Coarse-to-fine retrieval and early exit | Cheap first-pass indexing can avoid expensive processing of every item | Build a low-cost candidate stage followed by query-driven refinement | Early exit can lose relevant information; measure recall and correction rate |
| Depth/width/parameter sharing | Reusing blocks or embedding tables can lower unique parameter count | Compare deep-thin, shared-block and conventional small architectures at matched budgets | Parameter count alone does not measure latency or peak RAM |
| Mobile hardware co-design | Architecture and execution layout should be measured together | Profile operator mix, memory movement, cache, CPU/GPU support and thermal behaviour | Desktop FLOPs or paper-reported phone timings are not our device results |

## Sources and interpretation

1. **Gated Linear Attention (ICML 2024):** presents gated linear attention with recurrent inference state and a hardware-aware training algorithm. This motivates an experiment, not adoption of its full architecture. https://proceedings.mlr.press/v235/yang24ab.html
2. **Titans (NeurIPS 2025):** separates short-term attention, learned long-term neural memory and persistent task memory. Its paper also discusses memory capacity, privacy/security and architecture trade-offs. We should test bounded explicit memory first and treat learned test-time memory cautiously. https://proceedings.neurips.cc/paper_files/paper/2025/hash/a4ca07aa108036f80cbb5b82285fd4b1-Abstract-Conference.html
3. **Mobile-O (2026 preprint):** explores a compact unified vision-language-diffusion system and reports mobile-device experiments. Its result is evidence that joint understanding/generation is worth studying, not proof that its design fits our older target devices or should be copied. https://arxiv.org/abs/2602.20161
4. **Reminisce (Nature Communications, 2025):** demonstrates a coarse-to-fine on-device multimodal memory/retrieval pipeline and reports throughput gains in its evaluated setup. The useful principle is query-driven refinement, not a requirement to use its model. https://www.nature.com/articles/s41467-025-60802-5
5. **MELT (MobiCom 2024):** shows why mobile evaluation must include end-to-end latency, memory, energy and thermal behaviour, not just parameter count. https://doi.org/10.1145/3636534.3690668

## Experiment rules

- Implement each research idea independently where possible; document the mathematics and our own implementation.
- Use random initialisation for the owned model.
- Keep the data, tokenizer, parameter count and training compute controlled across comparisons.
- Run ablations: change one major factor at a time.
- Report held-out quality, memory, latency, energy, thermal effects, artifact size and reliability together.
- Preserve negative results. Do not select a technique because its paper abstract sounds promising.
- Do not claim novelty until prior art is reviewed and the implementation has demonstrably distinct contributions.

## First concrete experiments

1. Tiny byte-level next-token learner from random initialisation — validate the training loop without a large tokenizer or pretrained vocabulary.
2. Compare a simple local-attention block with a recurrent-state block on the same tiny corpus and parameter budget.
3. Add a bounded retrieval memory as a separate non-neural baseline; measure whether it improves long-context recall without increasing model weights.
4. Only after the above are reproducible, test a hybrid and evaluate whether the added complexity earns its resource cost.

The initial experiments are engineering proofs. They are not a claim that a tiny model is already a useful general assistant.
