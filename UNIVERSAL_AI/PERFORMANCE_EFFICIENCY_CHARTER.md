# Performance and Resource Efficiency Charter

**Status:** Non-negotiable engineering objective; numeric thresholds remain provisional until target-device baselines are measured.

## 1. The actual purpose

Build high-capability local intelligence with the smallest practical resource footprint and the fastest useful response. The system must feel responsive in ordinary interaction, not merely prove that a model can eventually complete a task.

The target is not "AI runs on the phone". The target is **high capability per unit of RAM, storage, compute, latency, energy and heat**.

"Negligible resources" is the aspiration, not a physically literal claim. Every inference consumes some compute, memory, energy and time. The engineering objective is to make incremental cost low enough that ordinary use does not noticeably impair normal phone operation, while transparently exposing tasks that exceed the device's budget.

## 2. User experience targets

The experience should approximate the responsiveness of a fast conversational assistant:
- Immediate visible acknowledgement and streaming response where appropriate.
- Low time-to-first-useful-token; do not wait for the entire answer before displaying it.
- Stable streaming without long pauses or repeated UI stalls.
- Short/simple requests should take a short path and must not invoke expensive multimodal models unnecessarily.
- Complex requests may take longer, but the system should communicate progress and allow cancellation.
- Avoid cold-start delay by keeping the tiny orchestration layer ready while unloading expensive specialists.
- Do not equate token throughput alone with perceived speed; measure time to first useful response and end-to-end task completion.

No promise of matching a cloud service's speed on every phone is made before physical-device measurements. A cloud service can use data-centre accelerators; local speed depends on the phone's CPU/GPU/NPU, memory bandwidth, thermals and model.

## 3. Resource objectives

Measure and minimise all of the following together:
- Incremental idle RAM and background CPU/battery drain.
- Peak RAM/PSS including model weights, KV cache, activations, native runtime and graphics/accelerator buffers.
- Installed bytes for app, runtime, shared core, each optional specialist, indexes and caches.
- CPU/GPU/NPU time and memory bandwidth.
- Energy per useful answer/task and energy per accepted image.
- Temperature rise, thermal throttling and sustained throughput.
- Cold start, warm start, time to first useful token, inter-token latency, total completion time.
- Quality, correctness, robustness and reliability.

A model that is fast only because it answers incorrectly is not efficient. A model that is tiny but takes a long time to reason is not efficient. A model that is fast for one query but overheats on repeated use is not efficient.

## 4. Architecture and runtime techniques to investigate

### Model-level
- Mobile-native architecture search and smaller models trained/distilled for target tasks.
- Weight sharing, grouped-query/multi-query attention, efficient attention and compact embeddings.
- Quantization with per-layer sensitivity testing; compare INT8 and lower-bit modes without accepting unacceptable quality loss.
- Structured pruning, low-rank methods and distillation.
- Early exit/adaptive depth and conditional computation for easy vs difficult tasks.
- Speculative decoding/self-speculation where verification overhead and draft memory do not erase gains.
- Context/KV-cache compression, paging, eviction and bounded context.
- Token/frame/crop/audio-chunk reduction based on task needs.

### System-level
- Shared core and runtime where this reduces duplicated costs; specialist components loaded only on demand.
- Model lifecycle manager with preflight memory admission, asynchronous loading, reuse where beneficial, unload/reclaim and safe cancellation.
- Avoid simultaneous residency of unrelated large specialists on T0.
- CPU/GPU/NPU scheduling based on measured operator support, memory headroom, power and thermal state.
- Kernel fusion, memory mapping, efficient buffer reuse, zero-copy paths where supported.
- Streaming pipeline, incremental decoding, caching of reusable non-private computations and cancellation/backpressure.
- Android UI must remain responsive; inference must not monopolise the main thread.
- Thermal-aware governor may reduce resolution, context, frame rate, generation steps or concurrency before the phone becomes unusable.

### Task-level
- Deterministic parsers and platform APIs instead of neural inference when they are more accurate and cheaper.
- Retrieval for fresh knowledge instead of repeated large-model memorisation or unnecessary long-context prompts.
- Route simple requests to low-cost path; invoke specialist or deeper reasoning only when needed.
- Reuse already-computed image/audio/video features when valid; do not repeatedly encode unchanged input.

## 5. Required performance benchmark

For each target phone and workload, measure:
1. Cold-start and warm-start latency.
2. Time to first useful token/output.
3. Inter-token latency and tokens/second (for language).
4. End-to-end task completion time.
5. Peak and steady-state PSS/RSS; incremental idle RAM.
6. CPU/GPU/NPU utilisation and memory bandwidth where available.
7. Energy per request/token/image; battery delta with repeated workloads.
8. Temperature rise, throttle onset and sustained throughput after repeated requests.
9. App/UI frame stability, jank and responsiveness during inference.
10. Task quality and success rate on the same held-out evaluation set.

Use a fixed workload mix: short chat, long answer, reasoning, local retrieval, file parsing, image question, ASR, TTS, video summary, image generation, and a repeated multi-task session. Report median and p90 across repeated trials, and cold/warm results separately.

## 6. Acceptance principles

- Establish the actual baseline on each physical device before setting numeric targets.
- Define per-tier latency and resource budgets from measured device headroom, not advertised total RAM.
- Ordinary short chat must not load image/video/generation specialists.
- The idle/background system should have a tiny footprint; expensive models are demand-loaded.
- The app must remain usable and cancellable during inference.
- Thermal and memory pressure must trigger graceful degradation, not crashes or uncontrolled slowdown.
- Compare quality at matched task difficulty. Never trade away correctness silently.
- Report the Pareto frontier: quality vs latency vs peak RAM vs energy. Select a configuration that meets quality floors and best serves the user experience.
- If a capability cannot meet the T0 speed/quality budget, report that honestly and test a lower-resolution/low-duty-cycle mode or a stronger tier. Do not remove it from the overall vision.

## 7. Evidence motivating the programme

- MELT (MobiCom 2024) reports mobile LLM inference is substantially memory-bound, quantization trades memory against accuracy, and continuous execution can create energy and thermal challenges. https://doi.org/10.1145/3636534.3690668
- EdgeLLM (IEEE Transactions on Mobile Computing, 2025) explores speculative decoding for mobile inference and reports up to 9.3x speedup in its evaluated setup. This is not a universal expected gain. https://doi.org/10.1109/TMC.2024.3513457
- CoordGen (2025 preprint) studies speculative decoding plus dynamic hardware scheduling and reports up to 3.8x speed and 4.7x energy efficiency in its tested smartphones/workloads. Treat as a research candidate pending independent reproduction. https://arxiv.org/abs/2510.15312
- MNN-AECS (2025 preprint) reports adaptive CPU-core selection reducing energy while maintaining speed in its evaluated devices. https://arxiv.org/abs/2506.19884
- SnapGen (CVPR 2025) reports mobile text-to-image generation using a compact distilled model and few-step sampling. https://openaccess.thecvf.com/content/CVPR2025/papers/Chen_SnapGen_Taming_High-Resolution_Text-to-Image_Models_for_Mobile_Devices_with_Efficient_CVPR_2025_paper.pdf
- NanoFLUX (ICML 2026) reports distilled 512x512 mobile image generation in approximately 2.5 seconds in its evaluation. This does not imply T0 legacy-device performance. https://proceedings.mlr.press/v306/chavhan26a.html

## 8. Implementation order

1. Add performance metrics to the benchmark schema before selecting models.
2. Establish a tiny idle app/runtime baseline and a compact text-model baseline.
3. Optimise time-to-first-token and inter-token latency, not just total tokens/second.
4. Add memory/KV-cache accounting and model load/unload measurements.
5. Add thermal/energy tests and repeated-session workloads.
6. Add one specialist at a time and measure its marginal cost.
7. Apply adaptive routing, speculative decoding, quantization and scheduling only when ablations show real net benefit.
8. Carry the same measurement discipline to image generation and all other modalities.

## 9. Decision

Speed and extremely low resource consumption are first-class requirements, not final polish. The project must be designed and benchmarked around them from the first working baseline.
