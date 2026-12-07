# Research Plan and Prior-Art Register

**Status:** Initial research scaffold; findings are preliminary, not an exhaustive novelty search.

## Research questions

1. What is the strongest demonstrated capability/resource frontier for local language and reasoning models on Android?
2. Which architecture families can reduce compute, memory bandwidth, KV-cache cost, and energy without unacceptable quality loss?
3. What is the best way to share representations across text, image, audio, and video while preserving modality-specific quality?
4. Which parts should be neural generation, deterministic software, retrieval, or classical signal processing?
5. Can one adaptive system route work among compact specialist pathways more efficiently than a single dense model or a collection of independent models?
6. What can be delivered on a 4 GB RAM / 64 GB legacy Android phone, and what requires graceful degradation or a stronger tier?
7. How can the system perform meaningful Android-wide agentic actions while respecting platform permissions, user confirmation, and sandbox boundaries?
8. How can it acquire current knowledge safely while keeping private data local and preventing untrusted data from changing model policy or weights?
9. What continual-learning methods reduce catastrophic forgetting and fit mobile storage/compute budgets?
10. What local image-generation/editing approaches can reach useful quality on each device tier?
11. What existing research already addresses these ideas, and what specific gap—if any—remains open?

## Research workstreams

### A. Efficient language and reasoning
- Dense compact models, recurrent/state-space and hybrid architectures.
- Sparse/conditional computation, mixture-of-experts, early exits, adaptive depth/compute.
- Distillation, quantization (including sub-8-bit), pruning, low-rank factorization, weight sharing.
- KV-cache compression, paging, eviction, context compression, speculative decoding.
- Reasoning quality vs inference cost; tool-assisted/deterministic reasoning where appropriate.

### B. Multimodal intelligence
- Shared multimodal token spaces vs modality-specific encoders and decoders.
- Vision token reduction, high-resolution tiling, OCR, spatial reasoning.
- Audio encoders/decoders, streaming ASR/TTS, codec/tokenizer choices.
- Video temporal sampling, event memory, hierarchical summaries.
- Cross-modal alignment and modality-specific quality benchmarks.

### C. Generation
- Latent diffusion, flow matching, autoregressive image generation, distillation and consistency methods.
- Mobile-friendly VAE/decoder, low-resolution then refinement, tiled generation.
- Image editing, inpainting/outpainting, instruction following and identity/content consistency.
- Separate feasibility envelope for T0, T1, and T2.

### D. Runtime and hardware co-design
- Android NDK, CPU SIMD, GPU delegates, NPUs/DSPs, backend availability and fallback.
- LiteRT/LiteRT-LM, ExecuTorch, llama.cpp, MLC-LLM and other candidates.
- Operator coverage, model formats, compiler conversion, cold-start, memory mapping.
- Scheduling, concurrency, thermal management, background execution, cancellation.
- Measure real devices; simulator/CI is not a substitute for physical-device performance.

### E. Memory and continual learning
- Working memory vs persistent memory vs external knowledge retrieval vs parameter adaptation.
- RAG and local indexes; provenance, deduplication, versioning, expiry and correction.
- Adapter-based adaptation, replay, regularization, distillation, evaluation for forgetting.
- Data minimization, consent, encryption, deletion, rollback and model governance.

### F. Agentic Android system
- Planner/executor separation, tool schemas, state observation, task decomposition.
- Accessibility APIs, intents, app links, notification listener, MediaProjection and other Android APIs: permissions and constraints.
- Confirmation policies, reversible vs consequential actions, recovery and auditability.
- Prompt injection from webpages/apps, malicious UI text, privilege escalation, data exfiltration.
- Never promise unrestricted system control; document exact supported action surface.

### G. Values, alignment, and knowledge governance
- Verified scriptural corpus and editions; quotation/citation provenance.
- Distinguish scripture, traditional commentary, interpretation, empirical fact and model inference.
- Safety and conduct tests rooted in Gaudiya Vaishnava principles, with uncertainty handling.
- Protect legitimate educational, medical, devotional and cultural contexts from overblocking.
- Human review and transparent correction process for disputed interpretations.

## Initial prior-art register

| Work/source | What it establishes | Implication for this project |
|---|---|---|
| Chen et al., *On-device large language models: a survey of model compression and system optimization*, Artificial Intelligence Review (2026), DOI: 10.1007/s10462-026-11538-1 | Surveys quantization, pruning, distillation, low-rank methods, runtimes, KV-cache and an Accuracy/Latency/Energy/Memory evaluation framing. | We must benchmark the full model-runtime-device stack, not only parameter count. |
| *Efficient multimodal large language models: a survey*, Discover Artificial Intelligence (2025), DOI: 10.1007/s44267-025-00099-6 | Reviews compact vision-language models, projectors, token compression, MoE and limitations of current multimodal coverage. | A multimodal assistant is already a substantial active field; novelty cannot be claimed from combining modalities alone. |
| Shi et al., *Continual Learning of Large Language Models: A Comprehensive Survey*, ACM Computing Surveys (2025), DOI: 10.1145/3735633 | Reviews continual learning and catastrophic forgetting in LLMs. | Separate knowledge/memory updates from parameter updates; evaluate retention and forgetting explicitly. |
| Google AI Edge, LiteRT overview and LiteRT-LM documentation | Provides an actively maintained on-device inference ecosystem for Android and other edge platforms, with accelerator paths and model/runtime tooling. | LiteRT is a candidate to benchmark, not an automatic architecture choice. |
| Wang et al., *Empowering large language models to edge intelligence: A survey of edge efficient LLMs and techniques*, Computer Science Review (2025), DOI: 10.1016/j.cosrev.2025.100755 | Surveys edge LLM compression and deployment techniques. | Compare with existing edge-efficiency approaches before proposing new mechanisms. |

## Preliminary conclusions (not final architecture decisions)

- There is already substantial work on small on-device LLMs, multimodal models, quantization, pruning, distillation, runtimes, and continual learning. The overall goal is ambitious but not itself evidence of novelty.
- The most promising opportunity may lie in *system-level co-design*: adaptive compute, modality-aware shared representations, memory/runtime scheduling, safe persistent learning, and a complete Android agent loop under a jointly measured resource budget.
- No single compression method is universally best. The optimal design must be selected from measured trade-offs for each hardware tier.
- Current efficient multimodal systems often have limited modality coverage and practical deployment gaps. This is an area to investigate, not a claim that no prior solution exists.
- Image generation and high-quality live multimodal interaction on a legacy 4 GB phone may be the hardest feasibility constraints. Keep them in scope and quantify the limits rather than silently excluding them.

## Next research tasks

1. Extract and classify the key papers/references from the 2026 on-device LLM survey and efficient MLLM survey.
2. Build a comparison matrix of candidate architecture families and deployed model families with parameter count, modalities, model size, runtime, memory, quality, and device evidence.
3. Review Android runtime documentation and build a feature/operator/backend compatibility matrix.
4. Identify reproducible benchmark datasets and licensing constraints for each capability.
5. Map the specific research gap before proposing an original architecture.
6. Record each claim with source, publication date, evidence type, and confidence.

## Sources

- https://doi.org/10.1007/s10462-026-11538-1
- https://doi.org/10.1007/s44267-025-00099-6
- https://doi.org/10.1145/3735633
- https://doi.org/10.1016/j.cosrev.2025.100755
- https://developers.google.com/edge/litert/overview


## Expanded prior art: unified multimodal architecture (2026-12-07)

| Work/source | Demonstrated contribution | What it does not establish for this project |
|---|---|---|
| Jaegle et al., *Perceiver* (ICML 2021), https://proceedings.mlr.press/v139/jaegle21a/jaegle21a.pdf | A modality-flexible architecture uses cross-attention to compress large inputs into a smaller latent bottleneck; evaluated across images, point clouds, audio, video and combinations. | It does not prove best quality/resource trade-offs on legacy Android or cover all required generation and agent functions. |
| Jaegle et al., *Perceiver IO* (ICLR 2022), https://arxiv.org/abs/2107.14795 | A general input/output architecture supports structured tasks and scales linearly with input/output size through latent querying. | It is not itself a complete mobile universal assistant or proof that every modality should share one encoder. |
| Girdhar et al., *ImageBind* (CVPR 2023), https://arxiv.org/abs/2305.05665 | Learns a joint embedding across image, text, audio, depth, thermal and IMU modalities; demonstrates cross-modal retrieval and transfer. | A shared embedding space is not equivalent to shared reasoning, robust generation or low-memory end-to-end deployment. |
| Han et al., *OneLLM* (CVPR 2024), https://mlanthology.org/cvpr/2024/han2024cvpr-onellm/ | Aligns eight modalities to language with a unified framework, universal projection module and progressive alignment. | The existence of a unified framework does not establish low-end phone performance or a lower total system footprint. |
| Wang et al., *Emu3* (Nature, 28 Jan 2026), https://www.nature.com/articles/s41586-025-10041-x | A native autoregressive framework jointly tokenizes text, images and video and supports both perception and generation using next-token prediction. | Its large-scale training and inference evidence does not demonstrate that the model fits a 4 GB legacy phone or that a single-model approach beats a modular system there. |
| Zhang et al., *Unified Multimodal Understanding and Generation Models: Advances, Challenges, and Opportunities* (2025), https://arxiv.org/abs/2505.02567 | Surveys diffusion, autoregressive and hybrid approaches to combining understanding and generation. | The field is active; unification itself is not a defensible novelty claim. |

### Updated research question

The project should not ask only "Can modalities be unified?" Prior work answers yes. It should ask: **Which functions should be shared, at what representation level, under what conditional execution strategy, and does that design beat independent models on a complete Android resource budget?**

### Updated architecture hypothesis

Prioritize a shared task/context/memory/planning/safety/scheduler substrate and a compact semantic workspace, while retaining modality-specific front ends and output decoders where their inductive biases matter. Compare this shared-core modular design against both independent specialist pipelines and a native unified multimodal model.

### Required ablation

For the same multi-task workload and quality floors, compare:
A. independent models/pipelines;
B. shared core + conditional specialist pathways;
C. one native unified multimodal model.

Count every model, adapter, runtime, cache and shared component. Measure total installed footprint, peak PSS, cold/warm latency, quality, energy/thermal, concurrency and offline reliability. No architecture wins by parameter count alone.


## Additional workstream H — Low-resource, high-responsiveness co-design

Research and implement the complete system rather than isolated model compression:
- Quantization/structured pruning/distillation coupled to supported kernels and runtime.
- Memory-bandwidth-aware model layout, KV cache compression/paging and context/retrieval policy.
- Model residency, partial restoration, cache reuse and memory-pressure recovery.
- Fast/deep cascades, confidence-aware routing, adaptive depth and deterministic tool execution.
- Conditional specialist loading, shared semantic interfaces and low-copy data movement.
- CPU/GPU/NPU operator support, asynchronous execution, zero-copy buffers and runtime comparison.
- Thermal-aware scheduling, cancellation, streaming and foreground responsiveness.
- Mobile-native few-step image generation and adaptive-capacity models.

Prior-art additions:
- mzCache (MobiCom 2026): https://arxiv.org/abs/2609.01338
- TierKV (2026 preprint): https://arxiv.org/abs/2609.21172
- MELT (MobiCom 2024): https://doi.org/10.1145/3636534.3690668
- LiteRT CompiledModel: https://developers.google.com/edge/litert/inference
- SnapGen (CVPR 2025): https://research.snap.com/publications/snapgen-taming-high-resolution-text-to-image-models-for-mobile-devices-with-efficient-architectures-and-training.html
- SnapGen++ (2026): https://snap-research.github.io/snapgenplusplus/

Research rule: every speedup must be reproduced on the target device and measured end-to-end, including model load, preprocessing, data movement, decoding, memory restoration, energy and thermal effects. Paper speedups are not project benchmarks.
