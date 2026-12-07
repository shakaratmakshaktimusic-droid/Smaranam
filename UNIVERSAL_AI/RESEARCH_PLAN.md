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
