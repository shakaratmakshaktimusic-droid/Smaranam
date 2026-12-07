# Unified Intelligence Architecture — Research Blueprint v0.1

**Status:** Proposed architecture and falsifiable hypotheses. Not implemented and not selected as final.
**Purpose:** Test whether shared intelligence infrastructure can deliver a broad set of AI capabilities with less total resource use than independent models, without sacrificing task quality.

## 1. Research conclusion so far

Unifying multimodal intelligence is technically demonstrated in prior research:
- Perceiver demonstrates a shared latent bottleneck for high-dimensional inputs across image, audio, video and other modalities.
- ImageBind demonstrates a joint embedding space spanning six modalities.
- OneLLM aligns eight modalities to language through a unified framework.
- Emu3 (Nature, 28 January 2026) demonstrates a single autoregressive next-token framework for text, image and video understanding/generation.

Therefore, "combine all modalities into one model" is not a new claim. The open project question is narrower and more useful:

**Can we co-design a compact, adaptive, privacy-preserving, Android-deployable system that shares the right intelligence components across text, files, images, audio, video, generation and actions—and demonstrably improves the quality/resource frontier on constrained devices?**

Existing large-scale unified models do not prove feasibility on a 4 GB legacy phone. Conversely, their existence means we must not assume separate models are inherently necessary.

## 2. The central design principle: share common work, specialize irreducible work

Do not force every modality into identical raw processing or one giant always-loaded network. Split the system into shared and specialized layers.

### Layer A — Common system substrate (shared by every capability)
- A single task/request protocol and typed internal message format.
- Shared context/session state and bounded working memory.
- Shared persistent memory and local retrieval interface, with provenance and user controls.
- Shared planning/reasoning core for interpreting goals, decomposing tasks, selecting tools and integrating results.
- Shared confidence/uncertainty representation and verification policy.
- Shared safety, privacy, permission and consent gate.
- Shared scheduler for CPU/GPU/NPU selection, memory admission, model loading/unloading, thermal state, deadlines and cancellation.
- Shared caching, quantization/precision policy, telemetry that records performance only (never uploads private content), and resource accounting.
- Shared tool/action interface for Android, file operations, search/indexing and app integrations.

This layer is a high-confidence opportunity for reuse because it is largely independent of input modality.

### Layer B — Common semantic workspace / representation (shared where useful)
- Convert modality-specific outputs into a compact, typed semantic representation: entities, events, relations, timestamps, spatial references, text spans, source provenance and confidence.
- Use a bounded latent/token interface so the reasoning core can combine information from multiple modalities without ingesting every raw pixel or audio sample.
- Preserve modality identity, timing, spatial structure and source links; do not flatten away information needed for specialist tasks.
- Evaluate shared embeddings/latent tokens for cross-modal retrieval and fusion, not as a replacement for all task-specific features.

Candidate inspiration: Perceiver-style latent bottleneck, ImageBind-style aligned embeddings, OneLLM-style shared modality alignment. These are starting points for comparison, not direct architecture selections.

### Layer C — Small modality adapters / encoders (specialized, conditionally loaded)
- Text: tokenizer and language input pathway.
- Files: deterministic parsers first (PDF, DOCX, XLSX, PPTX, TXT, HTML, code, metadata); OCR or vision only for scanned/image-based content.
- Images: efficient visual encoder, OCR/layout pathway, high-resolution crop/patch selection.
- Audio: streaming ASR/audio event encoder with timestamps and speaker/segment metadata.
- Video: reuse image pathway plus sparse frame selection, temporal/event encoder and audio synchronization.
- Live input: streaming buffers and incremental encoders; avoid repeatedly processing unchanged content.

Important: file recognition is often a software parsing problem, not a reason to load another neural model. Use neural inference only where deterministic extraction is insufficient.

### Layer D — Shared reasoning and task core
- One compact language/reasoning model is the initial common intelligence candidate.
- It consumes text plus typed semantic tokens and tool results.
- It can ask a specialist to inspect a crop, audio segment, video interval or file region when needed.
- Use adaptive depth/compute: simple tasks take a short path; difficult tasks receive more steps, context or specialist calls.
- Keep tool execution separate from planning. The core proposes actions; a permission-aware executor validates and performs them.

### Layer E — Modality-specific output heads / generators
- Text response and structured output.
- Speech synthesis/vocoder.
- Image generation/editing decoder (potentially a diffusion/flow or autoregressive pathway).
- Video generation only after image generation and temporal modelling are separately validated.
- Android action executor and deterministic file output tools.

Generation is not identical to perception. High-quality image generation has different computational and decoder requirements from image understanding. Reuse the text/reasoning conditioning and semantic workspace, but keep a specialised image decoder if experiments show it is better.

## 3. Shared vs specialized: initial map

| Capability | Reuse/share | Keep specialized | Reason |
|---|---|---|---|
| Text chat/reasoning | Context, memory, planner, reasoning core, safety, scheduler | Text tokenizer/decoder if needed | Main shared intelligence path |
| File understanding | Same reasoning, memory, citation and task core | Format parsers, OCR, layout extraction | Most file formats are structured data; parsing avoids neural cost |
| Image recognition | Same reasoning and semantic workspace | Vision encoder, OCR/crop selector | Pixel statistics and spatial structure are modality-specific |
| Video recognition | Same reasoning, memory and image features | Temporal sampling, event/time encoder, audio sync | Meaning depends on changes and event order |
| Speech recognition | Same context/reasoning and semantic workspace | Audio front end, ASR decoder | Waveform/spectrogram processing is specialized |
| Speech generation | Same planner and text content | TTS/acoustic/vocoder decoder | Output waveform generation differs from language response |
| Image generation/editing | Same prompt understanding, memory, semantic conditioning | Image latent tokenizer and image decoder | Quality/compute requirements differ substantially |
| Android agent | Same reasoning, memory, task protocol and safety | Deterministic platform adapters and action executor | Device operations must be permission-checked and observable |

## 4. Low-end Android execution strategy

The system should be unified at the orchestration and knowledge level, not necessarily resident as one huge process with every model loaded.

1. **Load only what the task needs.** Do not keep ASR, TTS, vision, image generation and the language model resident simultaneously on T0.
2. **Shared memory budget manager.** Reserve OS headroom; estimate model peak working set before loading; reject, defer or degrade tasks safely when memory is insufficient.
3. **Sequential specialist execution.** Run encode → compact semantic result → unload/reclaim → reasoning or next specialist when concurrency is unnecessary.
4. **Bounded representations.** Compress long images/video/audio into task-relevant crops, frames, events, transcripts and summaries; retain links to original local content.
5. **Adaptive quality.** Select resolution, frame rate, audio chunk size, context length, quantization and number of reasoning steps from measured device capacity and user-selected quality/latency preference.
6. **Thermal-aware scheduler.** Stop or slow expensive generation when sustained performance or temperature crosses safe thresholds.
7. **Storage discipline.** Shared core and shared runtime are counted once; optional specialist packs are separately installable/downloadable; cache eviction and integrity checks are mandatory.
8. **Offline by default.** Model/knowledge updates are explicit, signed and verifiable; private inputs never require cloud inference.

T0 target means useful, staged capability with honest latency/quality limits. It does not yet mean simultaneous flagship-quality image generation, live video, ASR and chat on 4 GB RAM. Test this rather than promise it.

## 5. Falsifiable architecture hypotheses

- **H1 — Shared core reuse:** A shared reasoning/memory/planning core plus small specialists has lower total installed footprint and/or peak RAM than separate end-to-end models for a multi-task workload, at comparable task quality.
- **H2 — Semantic bottleneck:** A bounded shared semantic representation reduces cross-modal context and memory cost while preserving enough detail for downstream tasks.
- **H3 — Conditional loading:** Loading only the needed specialist reduces peak RAM and thermal load with acceptable cold-start penalties.
- **H4 — Deterministic file path:** Native parsers plus shared reasoning outperform a general vision-language model on structured document extraction in speed, accuracy and footprint.
- **H5 — Adaptive compute:** Task- and device-aware routing improves the quality/latency/energy Pareto frontier versus a fixed model/path.
- **H6 — Shared perception-generation conditioning:** Reusing semantic conditioning and some representations can reduce duplicated text/context computation, even if generation decoders remain specialist.

Each hypothesis can fail. If sharing increases conversion overhead, memory residency, latency or quality loss, retain the more efficient specialist design.

## 6. Required comparison experiments

Compare three systems under the same hardware, datasets, prompts, output limits and quality targets:

**A. Independent baseline:** separate task models/pipelines, with common app-level orchestration only.

**B. Shared-core modular system:** common reasoning, memory, semantic workspace, scheduler and task protocol; modality specialists are conditionally loaded.

**C. Native unified model:** a single multimodal model or shared backbone that handles the relevant input/output tasks.

Measure:
- Sum of installed model/runtime size and incremental update size.
- Peak PSS/RSS for each task and for representative task sequences.
- Cold/warm latency, throughput, end-to-end task completion.
- Energy/thermal behaviour on physical devices.
- Per-task quality and cross-modal consistency.
- Concurrent-task interference, failure recovery and offline operation.
- Complexity, conversion stability, operator coverage and maintainability.

A fair comparison must include the shared infrastructure cost in B and the full model/runtime cost in A/C. Do not claim savings by counting only active parameters while ignoring resident weights, adapters, caches or runtime overhead.

## 7. Implementation plan and gates

### Stage 0 — Research and definition
- Complete prior-art map and record exact overlap with Perceiver, ImageBind, OneLLM, Emu3 and efficient mobile systems.
- Define multi-task workload traces and held-out test sets.
- Define device-specific incremental RAM/storage/latency budgets from measured baselines.
- No final architecture selection yet.

### Stage 1 — Architecture-neutral benchmark harness
- Build a dependency-light measurement/result format.
- Capture model metadata, task, hardware, cold/warm latency, memory, artifact sizes, quality result, energy/thermal if available, and evidence labels.
- Add schema validation and automated tests/CI.
- No model weights in Git.

### Stage 2 — Shared software substrate prototype
- Implement typed task protocol, local file parsers, bounded context, memory interface, scheduler interface and deterministic Android action abstraction.
- Use stub/test adapters only for interface validation; clearly label them as stubs, not AI capability.
- Establish real end-to-end text baseline before claiming reasoning capability.

### Stage 3 — Shared-core proof
- Integrate one compact language model and local retrieval/memory.
- Add one small image pathway and compare shared semantic handoff vs independent pipeline.
- Run A/B ablations: same model weights with/without shared components where possible; then compare to independent baselines.

### Stage 4 — Add modalities in evidence order
- Files/text first, then image understanding, ASR, TTS, video, image generation/editing, live streams.
- For every modality: prove standalone quality, then prove shared-core integration, then measure whole-system benefit.
- Do not add a modality solely to make a feature checklist look complete.

### Stage 5 — Device co-design and optimization
- Benchmark T0/T1/T2; choose runtime per model/task if necessary.
- Optimize loading, quantization, memory maps, cache, scheduling, thermal management and accelerator fallbacks.
- T0 may use sequential/low-resolution/offline modes; preserve T1/T2 higher quality.

### Stage 6 — Governed learning, agent and Smaranam integration
- Add source-aware retrieval, user memory controls, safe update/rollback and forgetting tests.
- Add permission-aware Android planner/executor.
- Integrate with Smaranam only after regression, privacy and resource gates pass.

## 8. Stop/go criteria

Proceed with shared components only when they improve at least one system-level objective without violating predeclared quality/privacy/reliability floors. Keep an architecture component only if it has evidence of net value. Do not require a single model for ideological uniformity.

A "unified intelligence" milestone requires at minimum:
- Shared task/context/memory/planning/safety/scheduling substrate.
- At least two real modalities connected through a common semantic/task interface.
- A measured advantage over the independent baseline on a declared workload, or a clearly documented trade-off that justifies the shared design.
- No hidden cloud inference or private-data transfer.
- Reproducible test and benchmark reports.

## 9. Prior-art sources

- Perceiver (ICML 2021): https://proceedings.mlr.press/v139/jaegle21a/jaegle21a.pdf
- Perceiver IO (ICLR 2022): https://arxiv.org/abs/2107.14795
- ImageBind (CVPR 2023): https://arxiv.org/abs/2305.05665
- OneLLM (CVPR 2024): https://mlanthology.org/cvpr/2024/han2024cvpr-onellm/
- Emu3 (Nature, 28 Jan 2026): https://www.nature.com/articles/s41586-025-10041-x
- Unified multimodal understanding and generation survey (2025): https://arxiv.org/abs/2505.02567
- Efficient multimodal LLM survey (2025): https://doi.org/10.1007/s44267-025-00099-6


## 8. Stable contracts for continuous lightweight upgrades

The system must be evolvable without becoming a collection of tightly coupled experiments. Keep the following boundaries stable and versioned:

| Contract | Stable responsibility | Replaceable implementation examples |
|---|---|---|
| Request/task protocol | Typed request, cancellation, deadlines, provenance and result status | Fast classifier, deterministic parser, learned router |
| Model execution contract | Token/embedding input, streaming output, cache handles, resource estimates and cancellation | Dense decoder, recurrent core, conditional model |
| Tokenizer contract | Versioned token IDs, encode/decode and special-token metadata | Different tokenizer only through explicit migration |
| Modality contract | Typed semantic observations with source/time/confidence and bounded payload references | Vision/audio/video encoders and OCR/ASR |
| Generation contract | Typed generation request, constraints, progress and output metadata | Speech/image/video decoders |
| Memory contract | Scoped read/write/search, provenance, expiry, deletion and consent | Local key-value, vector, graph, file-backed stores |
| Runtime contract | Load, warm, execute, measure, unload and report supported operators | LiteRT, ExecuTorch, llama.cpp, native kernels |
| Tool/action contract | Declared Android action, permissions, preconditions, confirmation, result and rollback | Intents, AccessibilityService and platform APIs |
| Policy/provenance contract | Versioned policy decisions, evidence classes and audit trail | Scriptural corpus packs, classifiers, policy evaluators |

### 8.1 Compatibility and manifest rules

Every independently replaceable module must publish a small manifest containing:
- module identifier and semantic version;
- required contract/API version and supported optional features;
- artifact hashes, model/tokenizer compatibility and licence identifier;
- supported device/ABI/backend/operator requirements;
- declared installed-size, peak-RAM, idle-RAM, latency and energy envelope;
- offline/network behaviour and data-access permissions;
- migration requirements and rollback target.

No module may silently change shared data formats, token IDs, safety policy, memory meaning or Android permission scope.

### 8.2 Non-disruptive upgrade process

1. Keep the current known-good module as the active implementation.
2. Install the candidate side-by-side in an isolated test slot.
3. Run contract tests, golden task tests, privacy tests, failure injection and resource benchmarks.
4. Compare against the current module on the same workload and device tier.
5. Promote only if required quality floors hold and resource ceilings are not exceeded.
6. Migrate persisted state only through a versioned, tested adapter.
7. Preserve a one-step rollback to the previous module and model hash.

### 8.3 Fixed lightweight budgets, not hardware-driven bloat

T0/T1/T2 may differ in scheduling opportunities and permitted latency/quality targets, but all tiers inherit the same principle: no larger default model and no automatic increase in background residency. Extra compute headroom can be spent on lower latency, safer verification, higher-precision arithmetic where it materially helps, or bounded parallelism—not on uncontrolled model growth.

### 8.4 Design test

A future optimisation is architecturally acceptable only if this statement remains true:

**We can replace the attention implementation, quantization format, memory manager, modality encoder or inference backend without rewriting the task protocol, user memory, safety rules, Android tool contracts or existing app integration.**
