# Research Log — 2026-12-07

## Scope
First targeted scan of on-device language model optimization, efficient multimodal models, continual learning, Android inference runtimes, Android agent permissions, and offline speech.

## Findings

### 1. On-device language intelligence is an active, mature research area
The 2026 *Artificial Intelligence Review* survey organizes the on-device stack around quantization, pruning, knowledge distillation, low-rank adaptation, inference runtimes, compiler/kernel optimization, memory management, hardware acceleration and KV-cache management. It proposes an Accuracy/Latency/Energy/Memory evaluation protocol and highlights memory bandwidth and KV-cache behaviour as important constraints.

**Decision:** Do not select a model based on parameter count or quantization label alone. Benchmark the complete model + runtime + device system. Treat KV cache and memory bandwidth as first-class design variables.

Source: Chen et al. (2026), https://doi.org/10.1007/s10462-026-11538-1

### 2. Efficient multimodal models already exist, but coverage and deployment remain challenging
The 2025 efficient MLLM survey describes compact vision encoders, small language backbones, projectors, token compression and MoE approaches. It notes that many efficient MLLMs still focus on image-plus-text input and text output, with limitations in long multimodal context, video, richer input/output modalities and real-device deployment evidence.

**Decision:** The research gap cannot simply be “combine image and text.” Investigate temporal/video understanding, audio, streaming, generative output, cross-modal sharing, and the gap between paper benchmarks and actual Android deployment.

Source: *Efficient multimodal large language models: a survey* (2025), https://doi.org/10.1007/s44267-025-00099-6

### 3. Continual learning must be separated from external knowledge updates
The 2025 ACM Computing Surveys review identifies catastrophic forgetting as a central issue when LLMs adapt to changing data. It distinguishes internal parameter updates from external knowledge resources.

**Decision:** The system will have separate stores and policies for working context, user memory, public knowledge and model weights. Daily knowledge acquisition should first be evaluated through provenance-aware local retrieval. Parameter updates are a separate governed process with retention tests and rollback.

Source: Shi et al. (2025), https://doi.org/10.1145/3735633

### 4. LiteRT is a credible runtime candidate, not yet the selected runtime
Google's current LiteRT documentation describes on-device inference across Android and other platforms, including CPU/GPU/NPU acceleration pathways and a recommended CompiledModel API for newer use cases. Its ecosystem also documents LiteRT-LM for generative models.

**Decision:** Add LiteRT/LiteRT-LM to the candidate matrix alongside ExecuTorch, llama.cpp and MLC-LLM. Compare actual operator coverage, model formats, cold start, memory, latency, energy, Android integration complexity and fallback behaviour before choosing.

Sources:
- https://developers.google.com/edge/litert/overview
- https://developers.google.com/edge/litert

### 5. Android agentic operation is permission- and lifecycle-bounded
Android AccessibilityService can inspect selected UI events and, when explicitly configured, retrieve active-window content and dispatch gestures. The user enables the service in Settings; broad event monitoring can be resource intensive. MediaProjection requires system-mediated consent; Android 14+ requires consent for each capture session. Background execution and foreground-service starts are constrained, and foreground services must be noticeable to the user.

**Decision:** The product vision remains Android-wide agentic operation, but no unrestricted-control claim. Design a permission-aware planner/executor with visible active state, user confirmation, stop controls, local processing, least privilege and API-first actions.

Sources:
- https://developer.android.com/guide/topics/ui/accessibility/service
- https://developer.android.com/reference/android/accessibilityservice/AccessibilityService
- https://developer.android.com/reference/android/media/projection/MediaProjection
- https://developer.android.com/about/versions/14/behavior-changes-14
- https://developer.android.com/develop/background-work/services/fgs
- https://developer.android.com/develop/background-work/services/fgs/restrictions-bg-start

### 6. Speech generation can be surprisingly large even when on-device
Google AI Edge's current MediaPipe TTS documentation lists a Kokoro-82M INT8/GPU bundle at roughly 295 MB and a PocketTTS 100M INT8 bundle at roughly 760 MB, with different locale coverage and hardware requirements. This is an instructive warning that parameter count alone does not describe installed footprint.

**Decision:** Audio model size, locale coverage, runtime and vocoder costs must be tracked separately. Evaluate smaller streaming speech models and Android system speech APIs as baselines, but do not assume their quality/offline/multilingual behaviour meets the final requirement.

Sources:
- https://developers.google.com/edge/mediapipe/solutions/audio/text_to_speech/index
- https://developers.googleblog.com/en/on-device-speech-recognition-and-text-to-speech-in-google-ai-edge-gallery/

## Preliminary architecture hypotheses (not decisions)

H1. A compact shared semantic/reasoning core with conditional modality encoders/decoders may give better total efficiency than multiple fully independent general-purpose models.

H2. A local retrieval and structured-memory subsystem may provide most day-to-day knowledge freshness at much lower cost and risk than continuous parameter updates.

H3. An adaptive scheduler that chooses among CPU/GPU/NPU and model pathways based on task, thermal state, memory headroom and latency target may improve practical performance.

H4. Video should be processed hierarchically (event/scene sampling and temporal memory) rather than treating every frame as an independent high-resolution image.

H5. The agent should prefer deterministic Android APIs/intents and structured UI state, using accessibility and screen capture only when necessary and user-approved.

These hypotheses require experiments. They are not claims of novelty or proven improvements.

## Critical gaps still to research
- Comparative benchmarks for sub-1B/1B-class reasoning and multilingual models on real Android phones.
- SSM/recurrent/hybrid architectures vs compact Transformer baselines under mobile decode and long-context workloads.
- Efficient speech recognition/TTS for the required language coverage, model footprint and streaming latency.
- Efficient video temporal reasoning on low-end devices.
- Local image generation/editing feasibility and quality by hardware tier.
- Cross-modal parameter/representation sharing vs modular specialist pathways.
- Android NPU operator support and runtime fragmentation across target SoCs.
- Continual-learning methods with robust anti-forgetting and safe update governance.
- Dataset licenses and evaluation contamination for each modality.
- Prior patents and publications before asserting any unique invention.

## Next experiment/research action
Build a candidate matrix with at least 3 alternatives per workstream, including quality evidence, parameter/model size, actual downloadable artifact size, runtime, physical device results, supported languages/modalities, license, and known limitations. No winner is chosen until the matrix and baseline tests exist.


## 7. Unified multimodal prior art — key result for the user's shared-components hypothesis

The user's hypothesis is that image recognition, video understanding, file understanding, speech, text reasoning/chat and image generation contain common intelligence functions that should be shared rather than implemented as fully separate systems.

The targeted prior-art scan confirms that this is a legitimate and already active research direction:
- **Perceiver (ICML 2021):** compresses high-dimensional inputs through a small latent bottleneck and was evaluated across image, audio, video and point-cloud tasks. The paper explicitly describes reducing high-dimensional inputs before deeper processing.
- **ImageBind (CVPR 2023):** aligns six modalities into a joint embedding space and supports cross-modal retrieval/transfer.
- **OneLLM (CVPR 2024):** aligns eight modalities to language through a unified multimodal encoder/projection framework.
- **Emu3 (Nature, published 28 January 2026):** uses a shared discrete token space and one autoregressive next-token model for text, images and video, supporting both perception and generation.

Sources:
- Perceiver: https://proceedings.mlr.press/v139/jaegle21a/jaegle21a.pdf
- ImageBind: https://ai.meta.com/research/publications/imagebind-one-embedding-space-to-bind-them-all/
- OneLLM: https://mlanthology.org/cvpr/2024/han2024cvpr-onellm/
- Emu3: https://www.nature.com/articles/s41586-025-10041-x
- Unified multimodal understanding/generation survey: https://arxiv.org/abs/2505.02567

**Interpretation:** The general concept of unification is proven in research; it is not correct to dismiss it as impossible. However, those papers do not prove that a unified system will automatically be faster, smaller or better on a legacy 4 GB Android device. The resource-constrained deployment question remains open and must be measured.

### Refined technical hypothesis

The likely best starting point is not one monolithic model. It is:
1. Shared common substrate: task protocol, context, memory, reasoning/planning, safety, privacy, scheduler, caching and resource management.
2. Shared semantic workspace: compact typed representations connecting entities, events, relations, timestamps, spatial references, text and provenance.
3. Conditional modality specialists: image/audio/video encoders and speech/image generation decoders loaded only when needed.
4. Deterministic file parsers before neural models for structured formats such as PDF, DOCX, XLSX and code; OCR/vision only for scanned or image-heavy files.
5. A single compact reasoning core to interpret and combine specialist results.

Image generation should reuse shared language/semantic conditioning but may retain a specialized latent decoder. Perception and generation are not computationally identical.

### Critical experiment

Compare independent pipelines (A), shared-core modular system (B), and a native unified multimodal model (C) on identical multi-task workloads. Measure total installed bytes, peak PSS/RSS, cold/warm latency, per-task quality, cross-modal consistency, energy/thermal behaviour, concurrency, failure recovery and offline operation. Count shared runtime/model/cache costs fairly.

### Research artifact

Added `UNIFIED_ARCHITECTURE_BLUEPRINT.md` with the proposed layer map, shared-versus-specialized matrix, low-end execution strategy, falsifiable hypotheses, ablation design, staged plan and stop/go criteria. No model has been selected, implemented or benchmarked as a result of this research.


## 8. Research: making the system genuinely fast and resource-light

### New system-level evidence
- The 2026 on-device LLM survey (published 22 May 2026) connects quantization/pruning/distillation with compilers, kernel fusion and KV-cache management. It explicitly frames evaluation as Accuracy, Latency, Energy and Memory (ALEM). Source: https://doi.org/10.1007/s10462-026-11538-1
- mzCache (MobiCom 2026, DOI 10.1145/3795866.3844495) addresses Android multitasking memory pressure and reports 2.1–5.5x lower TTFT than storage-backed partial offload in its evaluated scenarios. Source: https://arxiv.org/abs/2609.01338
- TierKV (2026 preprint) predicts future KV demand and allocates exact, low-rank and offloaded tiers; reports 12.5–34% less RAM-resident KV and up to 17.6x prefill throughput in its tested workloads. These numbers are workload-specific; offload can create I/O/energy overhead. Source: https://arxiv.org/abs/2609.21172
- LiteRT CompiledModel is the current recommended API in Google documentation, with CPU/GPU/NPU selection, asynchronous execution and zero-copy buffer interoperability. Its documentation states up to 2x latency reduction in applicable scenarios; not guaranteed on every device/model. Source: https://developers.google.com/edge/litert/inference
- SnapGen (CVPR 2025) and SnapGen++ (2026) show mobile-specific compact/few-step image-generation designs, but the published speed evidence is on modern premium devices. Sources: https://research.snap.com/publications/snapgen-taming-high-resolution-text-to-image-models-for-mobile-devices-with-efficient-architectures-and-training.html and https://snap-research.github.io/snapgenplusplus/

### Engineering conclusions
1. A small on-device model can still be slow if it is memory-bandwidth bound, reloads weights, has unsupported kernels, or triggers thermal throttling.
2. The always-ready control plane should be tiny and deterministic. Large specialists should load only when needed.
3. Use a fast path for common/simple tasks and a deeper path for difficult tasks, with quality-aware escalation rather than silently returning weak answers.
4. Memory residency and restoration are as important as model compression. Avoid both permanent residency of all models and naïve full reload from flash on every task.
5. Keep context short and retrieve relevant information; manage KV cache as a first-class subsystem.
6. Use LiteRT CompiledModel as an early runtime candidate, not a predetermined winner; compare against another runtime and verify actual operator/accelerator support on each target.
7. For image generation, use mobile-native few-step distilled models and adaptive capacity; do not try to fit a desktop model through quantization alone.
8. A fast user experience can stream partial useful output early, but interface feedback must not be misrepresented as model-generated content.

### Research artifact and next action
Added `LOW_RESOURCE_HIGH_SPEED_RESEARCH.md` with evidence, architecture, priority techniques, experiments, feasibility boundaries and implementation sequence. Next create a minimal benchmark schema and harness, then compare compact text model/runtime candidates on identical workloads.
