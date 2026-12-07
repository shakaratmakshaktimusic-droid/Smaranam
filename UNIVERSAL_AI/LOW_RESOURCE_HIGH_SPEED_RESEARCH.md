# Research: Achieving High Capability, Fast Response and Very Low Resource Use

**Date:** 2026-12-07  
**Status:** Research synthesis and engineering plan. No performance claims for our own implementation.

## 1. The engineering problem

The objective is not simply to fit models onto a phone. It is to maximise useful capability and responsiveness while minimising total system cost:
- time to first useful output and end-to-end latency;
- incremental idle and peak RAM;
- installed weights, runtime, caches and update footprint;
- CPU/GPU/NPU time and memory bandwidth;
- energy per successful task, battery drain and heat;
- interference with normal phone responsiveness.

A model that is small on disk can still be slow if it repeatedly streams weights from memory, has unsupported operators, creates large activations, or causes thermal throttling. A quantized model can also be slower if the target chip lacks fast kernels for that precision. Measure the entire pipeline.

## 2. Important findings from recent research

### 2.1 Model compression must be co-designed with the runtime
Chen et al. (Artificial Intelligence Review, 22 May 2026) survey quantization, pruning, distillation, low-rank methods, compiler/kernel optimization and KV-cache management. Their ALEM framing is Accuracy, Latency, Energy and Memory. They identify quantization, structured pruning with low-rank compensation, and paging/compression/eviction for KV cache as practical levers. The paper emphasises that memory bandwidth and system implementation determine whether theoretical compression becomes real speed.

Source: https://doi.org/10.1007/s10462-026-11538-1

**Implication:** do not choose the smallest checkpoint by file size alone. Choose model + precision + kernels + cache policy + device backend together.

### 2.2 Mobile memory restoration can dominate interactive latency
mzCache (MobiCom 2026; DOI 10.1145/3795866.3844495) studies Android multitasking memory pressure. It reports 2.1–5.5x lower time-to-first-token than storage-backed partial offload in its evaluated scenarios by coordinating GPU inference and CPU-side restoration. Its paper shows a workload where memory eviction turns a sub-second response into a multi-second response.

Source: https://arxiv.org/abs/2609.01338

**Implication:** the system must manage model residency, memory reclamation and restoration as first-class features. Avoid naïvely unloading to flash and reloading all weights on every turn. But do not permanently reserve scarce RAM either. Build a measured adaptive residency policy.

### 2.3 KV cache is a major long-context cost
TierKV (preprint 18 September 2026; conference listing indicates 2027) proposes predictive allocation of KV tokens across exact, low-rank and flash tiers. It reports 12.5–34% lower RAM-resident KV cache and up to 17.6x prefill throughput in its evaluated workloads, with minor accuracy degradation.

Source: https://arxiv.org/abs/2609.21172

**Caution:** the paper's device/model conditions and prefill throughput result are not a universal speedup; flash offload can hurt decode/energy on some devices. Treat it as a research candidate and reproduce only relevant parts.

### 2.4 Mobile GPU/NPU runtimes can avoid overhead beyond model compression
Google's LiteRT CompiledModel documentation recommends its newer API for current accelerator work. It describes automatic CPU/GPU/NPU selection, asynchronous execution, and zero-copy TensorBuffer interoperability; documentation states async execution can reduce latency up to 2x in applicable cases. Android's LiteRT documentation also describes Google Play services delivery of runtime/accelerators, potentially avoiding bundling runtime libraries in the APK.

Sources:
- https://developers.google.com/edge/litert/inference
- https://developer.android.com/ai/custom?hl=en

**Implication:** LiteRT CompiledModel/LiteRT-LM deserves an early controlled evaluation. Do not assume it is best for every model or every old phone; operator coverage and accelerator availability vary. Keep CPU fallback and compare another runtime.

### 2.5 Fast mobile image generation is possible on premium devices
SnapGen (CVPR 2025) reports a 372M-parameter model, few-step distillation and approximately 1.4-second 1024x1024 generation on a mobile device:
https://research.snap.com/publications/snapgen-taming-high-resolution-text-to-image-models-for-mobile-devices-with-efficient-architectures-and-training.html

SnapGen++ reports a 0.4B elastic DiT, adaptive global-local sparse attention, shared supernetwork submodels and four-step distillation, with 1024x1024 generation around 1.8 seconds on iPhone 16 Pro Max:
https://snap-research.github.io/snapgenplusplus/

**Implication:** mobile generation needs purpose-designed compact architectures, step distillation and adaptive capacity—not merely a desktop diffusion model quantized and copied to Android. These results are premium-phone evidence, not T0 evidence. Our resource-limited team should initially reproduce/deploy existing checkpoints, not attempt large-scale teacher/student training from scratch.

### 2.6 On-device LLMs are often memory-bandwidth bound
MELT (MobiCom 2024) provides automated mobile model benchmarking and reports strong device heterogeneity, memory-bound execution, quantization trade-offs, and thermal effects under continuous execution.

Source: https://doi.org/10.1145/3636534.3690668

**Implication:** reducing arithmetic operations alone is insufficient. Minimise bytes moved per token, weight duplication, KV reads, copies between CPU/GPU/NPU, and repeated model loading.

## 3. Proposed system architecture: a fast path and a deep path

### 3.1 Always-ready lightweight control plane
Keep the always-active component small and deterministic:
- request parser / task classifier / safety gate;
- session manager and compact metadata;
- cache/model-residency manager;
- streaming interface and cancellation;
- scheduler that reads memory headroom, foreground load, temperature and device capabilities.

Do not keep the full image/audio/video/generation models resident. Do not put a large language model in the always-on service merely to classify every request.

### 3.2 Fast response path
For a simple task:
1. Reuse an already-loaded shared core if safely resident.
2. Keep context concise and retrieve only relevant memory.
3. Use an appropriately small, quantized model and efficient kernel.
4. Stream tokens or structured results as soon as useful output is available.
5. Stop early when confidence and task completion criteria are met.
6. Avoid invoking specialist models unnecessarily.

For deterministic tasks (open settings, parse a file, calculate, search a local index), use a tool or ordinary code instead of asking an LLM to reason through everything.

### 3.3 Deep path
For complex reasoning or multimodal tasks:
1. Route to a specialist only when required.
2. Process only selected image crops, audio windows or video frames.
3. Convert specialist output into a compact typed semantic representation.
4. Feed this to the shared reasoning core.
5. Allow additional reasoning steps only when the task needs them.
6. Unload/reclaim specialists after the task, retaining small hot metadata/caches where measurements justify it.

A lightweight fast path must not silently give a low-quality answer to a difficult task. It can say it is analysing, ask a clarifying question, or move to a deeper local path.

## 4. Highest-value techniques to investigate

| Technique | What it saves | Risks / caveats | Priority |
|---|---|---|---|
| INT8 / INT4 quantization with hardware-matched kernels | Weight storage, memory traffic, often RAM and latency | Accuracy loss; unsupported low-bit kernels may be slower | Very high |
| Distillation into compact students | Parameters and inference cost while retaining teacher capabilities | Requires training resources/data; use existing distilled models first | High |
| Structured pruning / layer-width variants | FLOPs, memory and weight traffic | Unstructured sparsity often gives no speed without sparse kernels | High |
| Grouped-query / multi-query attention | KV cache size and attention memory traffic | Architecture/checkpoint dependent | High |
| KV cache quantization, paging and eviction | Context memory | Reconstruction overhead and lost context can hurt quality | High |
| Prefix/context caching and local retrieval | Repeated prefill and redundant context | Cache invalidation, privacy and stale data | Very high |
| Speculative decoding | Decode latency if draft tokens are cheap and accepted | Draft model costs memory; may lose on bandwidth-limited phones | Experimental |
| Adaptive depth / early exit / cascaded model routing | Compute for easy tasks | Confidence calibration and difficult-query regressions | High |
| Conditional loading + predictive memory residency | Idle RAM and task-switch stalls | Flash reload may create long cold starts | Very high |
| Zero-copy buffers, fused kernels, accelerator delegation | Data movement and CPU overhead | Backend/operator fragmentation | Very high |
| Sparse visual tokens, crop selection, hierarchical video | Vision compute and context | Missed fine detail or temporal events | High |
| Few-step distilled mobile diffusion | Image generation compute and latency | Model training/distillation cost; quality loss | High for image work |
| Thermal-aware scheduling and adaptive model capacity | Sustained responsiveness and heat | Requires device sensors/profiling; scheduler complexity | High |

### Speculative decoding decision
Do not automatically adopt it. On a phone, the draft model takes extra RAM and may increase memory traffic. Compare small draft + target against target alone on each device. Keep only when total latency and energy improve at the same quality.

### Flash offload decision
Treat flash as storage, not as free RAM. Frequent weight/KV swapping can make decoding slower and hotter. Prefer compact active working sets, memory-mapped weights and selective restoration; measure actual I/O stalls.

## 5. Shared computation without a monolithic model

Build one reusable control and intelligence substrate:
- task protocol, session state and semantic workspace;
- common context/memory/retrieval;
- shared reasoning core;
- safety, policy, permissions and provenance;
- scheduler, runtime manager and resource accounting.

Retain specialist encoders/decoders for vision, audio, video, speech and image generation where required. Load them conditionally. Use deterministic parsers for structured documents.

Avoid over-sharing incompatible components: a vision encoder, audio front end and diffusion decoder have different computational structures. The research objective is to eliminate duplicate general-purpose reasoning, context, text processing, runtime, memory and repeated preprocessing—not to force every modality into one set of weights.

## 6. Device-adaptive execution policy

At each task, observe:
- total/free memory and recent pressure;
- current foreground app and whether user interaction must stay smooth;
- CPU/GPU/NPU availability and supported operators;
- thermal state and sustained frequency/throttling;
- model currently resident and cost to switch;
- task deadline, quality requirement and input complexity.

Then select:
- model size / subnetwork capacity;
- quantization/kernel path;
- specialist load or reuse;
- image resolution / visual token count / video frame rate / audio chunk;
- context/KV budget;
- number of reasoning or diffusion steps;
- whether to defer a non-urgent task until thermal headroom returns.

The controller should be deterministic and interpretable initially; avoid adding a learned scheduler until a rule-based baseline has measurements.

## 7. Practical implementation sequence with current project resources

The current team has ChatGPT/research assistance, GitHub and CI, public models/source, and Android devices for tests when available; no dedicated GPU cluster or training budget is assumed.

### Phase A — instrumentation before optimisation
- Implement a small benchmark-result schema and test validator.
- Add model/artifact inventory and per-stage timers.
- Create an Android benchmark app/service or instrumentation harness isolated from the production app.
- Record memory, cold/warm latency, UI jank, thermal and energy where sensors/measurement permit.
- Establish at least one real-device baseline; CI host numbers are not phone evidence.

### Phase B — fast text baseline
- Select two compact, permissively licensed candidates after exact model-card/license verification.
- Test two runtime candidates (LiteRT-LM/CompiledModel and one alternative such as llama.cpp or ExecuTorch).
- Compare precision/kernel combinations only when supported.
- Use identical prompt/task suite; measure TTFT, decode rate, quality, RAM, energy and warm/cold transitions.
- Start with short context and local retrieval; test long-context/KV techniques separately.

### Phase C — shared core and fast/deep routing
- Implement deterministic tools and local file parsing before more models.
- Add a compact router with confidence/complexity gates.
- Compare fast-only, deep-only and cascade on held-out tasks.
- Ensure complex tasks do not silently fall through to a weaker answer.
- Implement memory-aware conditional loading and cancellation/recovery.

### Phase D — first multimodal integration
- Add one vision specialist and a compact semantic interface.
- Compare independent VLM versus specialist + shared reasoning core.
- Measure total model size, active/peak RAM and full user-visible latency.
- Add audio only after the common interfaces and profiling work.

### Phase E — image generation track
- Reproduce a published mobile-native checkpoint before attempting any custom training.
- Verify weights, license, runtime, exact test device and reported settings.
- Measure generation quality, latency, RAM, energy and thermal over repeated generations.
- Investigate adaptive subnetwork/few-step/quantization only after a stable baseline.

### Phase F — optimisation and scale-down
- Identify the dominant bottleneck from traces; optimise one at a time.
- Repeat the same benchmark after each change.
- Port to T0 and T1; do not infer older-device performance from a flagship.
- If T0 cannot meet a quality/latency target, reduce task scope/resolution/parallelism and document the exact limit while preserving the broader vision.

## 8. Experiments and hypotheses

**E1: Quantization/runtime co-search.** Same model across supported precisions and runtimes. Measure quality, TTFT, decode, RAM and energy. Determine whether INT4 actually accelerates the target SoC or only shrinks weights.

**E2: Fast/deep cascade.** Compare one small model for all tasks, one larger model for all tasks, and small-first with selective escalation. Evaluate quality and p90 latency, not just average speed.

**E3: Residency policy.** Compare keep-resident, unload-to-flash, and adaptive hot-set/partial restoration under realistic app switching. Measure wake latency, idle RAM and battery.

**E4: Context/KV management.** Compare bounded context, retrieval, prefix reuse, KV quantization and paging on identical long-conversation tasks. Check factual recall and answer quality.

**E5: Shared-core versus independent specialists.** Same workload and quality floors; count all runtime/model/cache costs. Test whether shared reasoning and semantic handoff reduce duplication.

**E6: Image generation.** Baseline published mobile-native model, then compare resolution, step count, quantization and thermal policy. Do not use generated image quality as the only metric.

## 9. Success criteria

Do not claim "ChatGPT speed" as a blanket guarantee. Cloud ChatGPT runs on large server infrastructure; old phones have a different compute and thermal envelope. Instead, set per-device service-level targets after baseline measurement.

The product should:
- show useful streamed progress promptly;
- answer simple/common tasks on a fast path;
- reserve deeper compute for tasks that need it;
- avoid repeated cold loads and redundant work;
- preserve foreground responsiveness and battery;
- meet predeclared quality floors;
- remain offline and private.

A capability is not accepted if it is fast but poor, accurate but makes the phone unusable, or small on disk but slow due to memory/I/O bottlenecks.

## 10. What we cannot honestly promise yet

- Near-zero CPU/RAM/energy while running high-capability generative models. Computation has a physical cost.
- ChatGPT-level quality and response speed for every task on a 2018-era 4 GB phone.
- 1024px image generation in premium-phone research times on low-end hardware.
- Stable NPU acceleration on every Android SoC.
- Large-scale student distillation or training without suitable compute.

The achievable target is to make common tasks very responsive and resource-light, make complex tasks progressively more capable with bounded cost, and provide hardware-aware modes without cloud dependency.

## 11. Primary references

- Chen et al., *On-device large language models: a survey of model compression and system optimization* (2026): https://doi.org/10.1007/s10462-026-11538-1
- MELT, *Mobile Evaluation of Language Transformers* (MobiCom 2024): https://doi.org/10.1145/3636534.3690668
- mzCache, *On-Device LLM Memory Management under Multitasking* (MobiCom 2026): https://arxiv.org/abs/2609.01338
- TierKV, *Long-Context On-Device LLMs via Predictive Multi-Tier KV Caching* (2026 preprint): https://arxiv.org/abs/2609.21172
- LiteRT CompiledModel inference: https://developers.google.com/edge/litert/inference
- Android LiteRT integration: https://developer.android.com/ai/custom?hl=en
- SnapGen (CVPR 2025): https://research.snap.com/publications/snapgen-taming-high-resolution-text-to-image-models-for-mobile-devices-with-efficient-architectures-and-training.html
- SnapGen++ (2026): https://snap-research.github.io/snapgenplusplus/
