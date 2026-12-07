# On-Device Image Generation — Feasibility and Experiment Plan

**Status:** Research plan; no image generator integrated or benchmarked yet.

## 1. Why this is difficult

Text-to-image diffusion systems repeatedly execute large neural networks. Memory pressure comes not only from model weights but also intermediate activations, attention tensors, latent tensors, text encoders, VAE/decoder and runtime buffers. Iterative denoising multiplies compute and energy. A phone has a much smaller thermal envelope than a data-centre GPU and may throttle during sustained work.

Cloud data-centre water use is not simply "the AI model heats up and drinks water": water impact depends on direct cooling design, electricity generation, climate, utilisation and hardware supply chain. On-device inference avoids the remote data-centre cooling demand for that individual generation request, but it is not impact-free: the phone consumes electricity, generates heat, uses battery, and its electricity and hardware have upstream impacts.

## 2. Evidence that mobile image generation is real

- Google Research's MobileDiffusion (31 Jan 2024) reports a 520M-parameter mobile-oriented latent diffusion design using one-step DiffusionGAN sampling and reports 512x512 generation in around 0.5 seconds on premium Android/iOS devices. This is a premium-device result, not evidence for a 4 GB legacy phone. https://research.google/blog/mobilediffusion-rapid-text-to-image-generation-on-device/
- SnapGen (CVPR 2025) reports a 372M-parameter model and 1024x1024 generation on a mobile device around 1.4 seconds, using a compact architecture, cross-architecture distillation and few-step generation. Published result must be independently reproduced and exact device details verified before using it as a project baseline. https://openaccess.thecvf.com/content/CVPR2025/papers/Chen_SnapGen_Taming_High-Resolution_Text-to-Image_Models_for_Mobile_Devices_with_Efficient_CVPR_2025_paper.pdf
- MixDQ (ECCV 2024) targets memory-efficient few-step diffusion; reports 3–4x model-size/memory reduction compared with FP16 under its evaluated settings and a 1.45x latency speedup. It highlights that quantization must protect text alignment and image quality. https://www.microsoft.com/en-us/research/publication/mixdq-memory-efficient-few-step-text-to-image-diffusion-models-with-metric-decoupled-mixed-precision-quantization/
- SnapGen++ (Jan 2026 preprint) explores adaptive sub-networks and four-step generation for edge devices; treat as a candidate research result, not a validated Android T0 deployment. https://arxiv.org/abs/2601.08303

These results establish that mobile image generation is not inherently impossible. They do not establish that high-quality generation is practical on the project's 4 GB / older-CPU T0 target.

## 3. Strategy for our system

### A. Do not start with a full-size general-purpose generator
Start from a mobile-native architecture or distilled model with a documented licence, architecture and reproducible checkpoint. Avoid bundling a large desktop model and hoping quantization alone solves the problem.

### B. Reduce computation
- Few-step or one-step distillation where quality remains acceptable.
- Compact network architecture designed for mobile rather than simply pruning a large model.
- Latent-space generation so the network does not repeatedly process full-resolution pixels.
- Quantization with layer-wise sensitivity analysis; test INT8 first, then lower precision only if quality survives.
- Efficient attention, operator fusion and supported CPU/GPU/NPU delegates.
- Prompt/text encoder sharing or reuse where licence and architecture allow; do not keep redundant text encoders resident.
- Reuse the shared reasoning/semantic conditioning path, but keep image decoder specialist if necessary.

### C. Reduce peak RAM and heat
- Load only image-generation components for this task; unload vision/audio/video specialists.
- Avoid simultaneous residency of unrelated models.
- Generate at a lower base resolution and upscale/refine only if the quality/energy trade-off is justified.
- Bound intermediate tensors, attention memory and batch size; use tiled decoding only if it does not introduce unacceptable seams or overhead.
- Thermal-aware scheduling, progress reporting, cancellation, cooldown and safe pause/resume.
- Offer draft/standard/high-quality modes selected from measured device headroom.

### D. Treat T0/T1/T2 honestly
- T0: investigate small, low-resolution, slow or draft generation; success is not guaranteed.
- T1: test useful local generation with a compact distilled model.
- T2: test higher resolution and quality with a stronger mobile model.
- T3: use available host resources for conversion, calibration, distillation experiments and evaluation only where compute permits. Do not assume a GPU is available.

## 4. Experiments before choosing a model

Compare at least:
1. MobileDiffusion-family candidate.
2. SnapGen-family candidate.
3. A compact distilled/quantized latent diffusion baseline compatible with an Android runtime.

For each candidate record:
- Exact checkpoint, hash, licence, download size and installed size.
- Runtime/native library size and required operators.
- Model parameter count and precision.
- Peak PSS/RSS including text encoder, VAE, intermediate activations and runtime buffers.
- Cold/warm latency and generation time at fixed resolutions.
- Prompt adherence, visual quality, diversity, text rendering and failure rate on a fixed held-out prompt suite.
- Battery delta or external power measurement, device temperature, thermal throttling and sustained throughput.
- Exact phone/SoC/RAM/Android/runtime/delegate.
- Offline operation and network audit.

Test at 256x256, 384x384 and 512x512 initially; higher resolution only after memory and quality gates pass. Use repeated runs and report median/p90, not best-case single runs.

## 5. Environmental objective

Track energy per accepted image (Wh or mWh where measurable), battery percentage, time, temperature and failed generations. Water use is not directly consumed by the phone during inference, but upstream electricity generation and hardware manufacturing can still have water footprints. Do not make numerical water-savings claims without a defensible lifecycle methodology and location-specific electricity/cooling data.

Our environmental objective is not merely "move compute from cloud to phone". It is to reduce total compute and energy per useful image, avoid unnecessary repeated generations, and choose local execution when its quality, energy and privacy trade-offs are better.

## 6. Integration with the unified architecture

The shared system provides prompt understanding, semantic conditioning, memory, safety and scheduling. The image-generation specialist receives a compact conditioned request and returns image output plus generation metadata. It is loaded on demand and released after generation. The shared core must not duplicate a large text encoder if the selected generator can reuse compatible embeddings.

Image understanding and image generation are related but not identical tasks. Do not force one visual model to do both unless experiments show quality and resource benefits.

## 7. Decision

**GO:** research and benchmark mobile-native image generation.

**NO-GO:** promising high-quality, fast generation on the 4 GB legacy device before actual tests; adding a large generator to the production APK; treating premium-phone speed claims as proof for T0.

Image generation remains part of the full vision. Device-specific quality/latency modes and graceful limits are implementation decisions, not deletion of the requirement.
