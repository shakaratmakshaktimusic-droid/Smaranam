# Candidate Architecture, Model and Runtime Matrix — v0.1

**Status:** Research shortlist only. No final architecture or runtime selected.  
**Evidence rule:** A paper benchmark, downloadable checkpoint, Android demo, and measured result on a low-end physical phone are different evidence levels.

## 1. Language/reasoning prior art — research inspiration only

**Important:** none of the listed checkpoints is a proposed foundation, default dependency or product brain. They are examples to study for design insights and, only if separately authorised, isolated comparison experiments. The owned model is trained from our own initialised weights.

| Candidate | Evidence / design signal | Why include it | What must be tested | Current decision |
|---|---|---|---|---|
| MobileLLM 125M / 350M | ICML 2024; deep-thin design, embedding sharing, grouped-query attention and block-wise weight sharing | Very small mobile-oriented baseline; useful for measuring architecture and parameter-efficiency effects | Quality on reasoning, multilingual tasks, instruction following; artifact size, peak RAM, tokens/s and energy | Include as compact baseline |
| MobileLLM 600M / 1B / 1.5B family | Official repository describes scaling the design beyond sub-billion models | Compare quality/resource curve across size | Same evaluation harness and runtime; actual model artifact sizes and physical-device feasibility | Include in model survey |
| MobileLLM-R1.5-950M | Official repository reports math/coding benchmark performance and comparison with a 1.5B baseline | Candidate for testing whether a smaller model can retain useful reasoning quality | Independently reproduce claims on held-out tasks; test latency, memory, multilingual coverage and Android conversion | High-priority research candidate; not yet selected |
| Qwen3-0.6B or other compact multilingual instruct model | Cited as a relevant compact baseline in recent mobile-model comparisons | Comparative baseline for language and multilingual coverage | Exact model card/license, artifact size, quantization, context, runtime and real device performance | Candidate; verify current checkpoint and license |
| Small recurrent/state-space or hybrid model family | Research direction; no specific candidate chosen yet | Test whether attention/KV costs can be reduced for long-running mobile interaction | Quality parity vs compact Transformer, decode throughput, memory bandwidth, mobile kernel availability | Research hypothesis, not a winner |

Sources:
- MobileLLM ICML 2024: https://proceedings.mlr.press/v235/liu24ce.html
- MobileLLM research/code/model release: https://github.com/facebookresearch/MobileLLM
- MobileLLM-Pro technical report: https://arxiv.org/abs/2511.06719

## 2. Multimodal prior art — study principles, not adopt models

| Workstream | Candidate families to investigate | Evaluation focus | Current decision |
|---|---|---|---|
| Image understanding | MobileVLM / MobileVLM V2, TinyLLaVA, SmolVLM and other compact vision-language models | OCR, visual QA, spatial reasoning, image safety, high-resolution handling, visual token count, RAM/latency | No model selected |
| Audio perception | Compact ASR models and on-device speech models documented in Google AI Edge ecosystem; open multilingual ASR alternatives | WER/CER by language/accent/noise, streaming latency, artifact size, offline behaviour | No model selected |
| Speech generation | Kokoro-82M INT8, PocketTTS 100M and smaller alternatives; Android system TTS as a baseline | Locale coverage, naturalness, intelligibility, voice control, cold start, streaming and footprint | No model selected; official examples show model bundle sizes can be hundreds of MB |
| Video | Frame encoders plus temporal/event models; hierarchical video-language approaches | Event order, temporal reasoning, frame sampling efficiency, long-video memory and latency | No single candidate selected |
| Image generation/editing | Latent diffusion/flow models, distilled few-step models, mobile-optimised pipelines and local editing models | Prompt adherence, edit fidelity, resolution, steps, runtime, peak RAM, energy and model storage | Research only; feasibility by device tier unresolved |

The project must compare a shared multimodal backbone against specialist modality pathways. A single model is not automatically more efficient than a small shared core with compact specialist components.

## 3. Runtime technologies — implementation tools, not model choices

| Runtime | Official Android evidence | Strengths to investigate | Risks / tests | Status |
|---|---|---|---|---|
| LiteRT / LiteRT-LM | Google AI Edge documents Android inference, CPU/GPU/NPU pathways and CompiledModel APIs | Broad on-device ecosystem, perception and generative model support | Operator coverage, delegate stability, model conversion, native library size, device-specific acceleration | Candidate |
| ExecuTorch | Official Android AAR and Java/Kotlin APIs; documented XNNPACK, Qualcomm AI Engine, Vulkan and MediaTek backends | PyTorch-oriented export path and multiple Android backends | AAR/native library footprint, operator support, model conversion friction, backend availability and latency | Candidate |
| llama.cpp | Widely used open-source CPU/GPU inference engine; Android build and integration must be independently checked for current state | Compact deployment path, broad quantized model ecosystem | JNI/build complexity, Android acceleration consistency, memory/thermal behaviour | Candidate; verify official Android docs/build |
| MLC-LLM | Official Android SDK; model compilation/package workflow; docs state physical mobile GPU is required for meaningful accelerated execution in its demo | Ahead-of-time model compilation and hardware-specific optimisation | Compilation complexity, GPU compatibility, package size, device freezes/driver quirks, low-end fallback | Candidate |
| Native custom C++/NDK runtime | Android NDK supports native CPU and accelerator integration | Maximum control over memory layout, scheduling, kernels and instrumentation | High engineering cost; do not build custom runtime until measurements show existing runtimes are insufficient | Research option, not first choice |

Sources:
- LiteRT: https://developers.google.com/edge/litert/overview
- ExecuTorch Android: https://docs.pytorch.org/executorch/stable/using-executorch-android.html
- MLC-LLM Android SDK: https://llm.mlc.ai/docs/deploy/android.html
- MobileLLM: https://github.com/facebookresearch/MobileLLM

## 4. Architectural approaches to compare

| Approach | Potential advantage | Main risk | Required experiment |
|---|---|---|---|
| Compact dense Transformer | Mature tooling, predictable dense kernels, strong baseline | KV cache and memory bandwidth costs; capacity/quality limits at small sizes | Quantized baseline across short and long context |
| Recurrent/state-space model | Potentially lower sequence-state cost and efficient streaming | Quality, long-range recall, mobile kernel maturity | Same task suite and device measurements as Transformer |
| Hybrid attention + recurrent/state-space | May balance local precision and long-range efficiency | Complexity and conversion/runtime support | Ablation of attention/state-space placement |
| Sparse/conditional compute or MoE | Potentially activate only a fraction of total parameters per token | Routing overhead, memory residency, poor mobile kernels | Measure actual activated compute and resident memory; do not infer efficiency from active parameter count |
| Shared core + modality specialists | Reuse language/reasoning while keeping modality front ends compact | Cross-modal alignment overhead and multiple artifacts | Compare total memory/storage/latency to separate models |
| Retrieval + small reasoning core | Cheap knowledge freshness and provenance; keeps personal memory local | Retrieval quality, stale/conflicting sources, context budget | Retrieval precision/recall and answer quality vs larger model |
| Adaptive task scheduler | Allocate compute based on task complexity, device headroom and thermal state | Misrouting, unpredictability and policy complexity | Compare fixed vs adaptive routing on identical workload traces |

## 5. Candidate comparison fields required before selection

For every candidate, collect:
- Exact model/checkpoint and version/hash.
- License and commercial/use restrictions.
- Parameter count and architecture family.
- Downloaded artifact size and quantized artifact size.
- Runtime package and native library footprint.
- Supported modalities, languages and context length.
- Conversion/export path and supported Android ABI.
- Operator/delegate compatibility on target SoCs.
- Published benchmark evidence and independently reproduced scores.
- Physical-device model, Android version and exact test setup.
- Peak RAM/PSS, cold/warm latency, throughput, energy, thermal behaviour.
- Offline capability, network behaviour and data-flow implications.
- Known bugs, limitations, safety risks and maintenance status.

## 6. No third-party model shortlist

The earlier idea of selecting compact checkpoints as a baseline is superseded. The first baseline must be our own tiny from-scratch model. Third-party checkpoints are not required to start architecture research or training. Runtime technologies may still be evaluated later for executing our own exported weights.

Do **not** select a final model or runtime yet.

First build a reproducible **from-scratch** language-model baseline with random initialisation. Compare our own architecture variants under equal parameter, training-compute and inference-resource budgets. Separately compare runtime technologies using our own exported checkpoint only after the architecture is justified. Add modality components only after their interfaces and training/evaluation requirements are specified.


## 7. Important distinction: references are not model selection

This matrix is a research comparison register, **not a shortlist for selecting the final Smaranam model**. The final target is a model family we develop and train. Existing checkpoints are not part of the default development path. Any exception, including a teacher/distillation study, requires an explicit separate decision and must not become a hidden dependency. Prior-art architectures can inspire hypotheses; our own measurements and training experiments decide what we build.

Do not start by integrating a large third-party model. First specify and implement a small from-scratch model/training proof. The full policy and staged path are in `OWN_MODEL_DEVELOPMENT.md`.
