# Resource Feasibility Assessment

**Date:** 2026-12-07  
**Status:** Preliminary engineering assessment; not a device benchmark or guarantee.

## Executive answer

With the currently available resources—ChatGPT/research assistance, GitHub repository and CI, public research/open-source models, and access to Android phones for eventual physical testing—we can realistically research, design, implement and validate a useful unified on-device AI system. We cannot responsibly promise the full target capability set at high quality on a 4 GB, 2018-era Android phone, nor train a frontier foundation model from scratch with no dedicated GPU cluster or training budget.

The feasible route is to reuse pretrained open models, build a shared architecture and runtime layer, specialise only where required, and prove each capability through measured experiments. The project must not depend on cloud inference or hidden data upload.

## 1. Resource inventory and constraints

| Resource | Available / assumed | Practical use | Constraint |
|---|---|---|---|
| ChatGPT and research assistance | Available in this workflow | Literature review, architecture, code generation/review, debugging, test design | Not a persistent GPU training environment; no autonomous work between sessions |
| GitHub repository and connected tools | Access verified | Source, branches, issues/docs, version history, CI automation | Repository is not a model-training cluster |
| Public papers, model weights and source code | Available subject to license and download | Reuse pretrained components; reproduce selected experiments | Licenses, artifact sizes, conversion and compatibility vary |
| Hosted CI runners | Available subject to repository configuration/quota | Unit tests, static checks, schema validation, Android builds, small CPU tests | Not suitable for sustained large-model training or representative phone performance |
| Android devices | Physical test access must be confirmed per experiment | Real inference, memory, latency, battery, thermal and integration validation | Emulator/CI cannot substitute for physical device measurements |
| Dedicated GPU cluster / training budget | Not available in the current resource plan | Not assumed | Frontier-scale pretraining is out of scope |

Do not invent compute capacity or claim physical tests. Record the exact host and device whenever measured.

## 2. Feasibility by target tier

### T0 — legacy Android, around 4 GB RAM / 64 GB storage / older CPU
**Feasible target:** compact quantized text/reasoning, local retrieval and memory, deterministic file parsing, lightweight image classification/OCR or a small vision pathway, basic offline speech where compatible, and permission-aware deterministic Android actions—subject to measured headroom.

**Likely constraints:** slow CPU inference, limited memory headroom after Android/other apps, thermal throttling, large vision/audio decoder footprints, long cold starts and limited accelerator/operator support.

**Design:** one small core; conditionally load one specialist at a time; short context; bounded image resolution/frame rate/audio chunks; aggressive cache limits; no simultaneous residency of every model. Provide explicit unsupported/deferred states rather than crash or silently call cloud.

**Not yet established:** a full-quality live multimodal experience and useful local image generation/editing on this tier. These require experiments and may prove impractical at acceptable latency/quality.

### T1 — mainstream 6–8 GB Android
More realistic for a stronger shared reasoning core plus one or more specialist pathways, higher context/resolution, offline speech and selected image tasks. Concurrent workloads still require strict scheduling and device-specific tests.

### T2 — capable 8–12+ GB Android
Best target for richer multimodal models, more responsive interaction, larger context and local generation experiments. Still benchmark sustained thermal behaviour and total installed model footprint.

### T3 — development host / CI
Use for builds, test harnesses, conversion experiments and selected CPU evaluation. Without a dedicated GPU, large-scale training and broad hyperparameter sweeps are not realistic. CI metrics are not mobile-device metrics.

## 3. Capability/resource expectations

| Capability | Current resource outlook | Recommended strategy |
|---|---|---|
| Text/chat/reasoning | Achievable in compact form; quality varies sharply with model size | Compare compact open instruct models and runtimes; quantize and measure |
| Memory/knowledge | Achievable without weight training | Local structured memory + retrieval, provenance, user controls |
| File understanding | Many formats are practical without a neural model | Native parsers first; OCR/vision only for scanned or visual content |
| Image understanding | Small-model inference is plausible; complex reasoning is harder | Small vision encoder, crop/token budget, shared reasoning core |
| Audio/ASR | Offline compact options exist; language coverage and latency need testing | Compare small ASR models and platform speech baselines |
| TTS | Possible, but voice quality, languages and bundle size vary | Compare compact TTS with Android system TTS; measure actual bundles |
| Video | Basic analysis is plausible through sampled frames and temporal summaries | Reuse image pathway, sparse sampling and event memory |
| Live multimodal | Limited on T0; more plausible on T1/T2 | Streaming chunks, staged inference, backpressure and thermal-aware scheduling |
| Image generation/editing | Most demanding capability; high-quality local generation is unlikely to be practical on T0 without severe compromises | Keep in scope; test distilled/small pipelines by tier; do not promise before evidence |
| Android agent | Many tasks are feasible through approved APIs/intents; not unrestricted control | Planner + permission-gated executor, deterministic tools, Accessibility only where necessary |

## 4. Development strategy under these constraints

1. **Do not train a foundation model from scratch.** Start with open pretrained weights and proven research implementations; investigate targeted adapters/distillation only if host resources allow.
2. **Build the shared substrate ourselves.** Typed task protocol, shared context/memory, semantic workspace, safety/permission gate, model lifecycle manager, scheduler, cache and benchmark harness are within our software-engineering scope.
3. **Keep specialist models conditional.** Install/load only what is needed; share runtime and common components where real measurements show net savings.
4. **Prefer deterministic processing.** Parse structured files directly, use Android APIs for actions, and avoid neural inference when ordinary software is more accurate and cheaper.
5. **Build small, reproducible experiments.** First text baseline, then shared-core/file path, then one visual pathway; compare against independent baselines before expanding.
6. **Automate quality checks.** GitHub CI runs unit/integration tests, schema checks, static analysis and reproducible small tests. Physical-device profiling remains a separate evidence requirement.
7. **Use explicit tier profiles.** T0 must remain useful with reduced context/resolution and sequential specialists; T1/T2 unlock richer capability. Never imply all tiers have identical performance.
8. **Protect privacy and app stability.** No cloud inference, API-key embedding, private-content telemetry or changes to the production app branch without explicit review.

## 5. What would make the plan fail?

- No usable open model with acceptable license, quality and device footprint for a required capability.
- Runtime/operator incompatibility on target CPU/GPU/NPU.
- Shared components cost more RAM/latency than the independent baseline.
- Required quality floors cannot be met within device memory/thermal limits.
- No access to physical target devices for validation.
- Model updates, datasets or dependencies impose incompatible licensing/security obligations.

If a capability fails on T0, quantify the failure and test a reduced mode or stronger tier. Do not falsify the result or quietly remove it from the overall vision.

## 6. Immediate go/no-go sequence

**G0 — Build the measurement harness:** schema, validation tests, artifact-size inventory, timing and host-memory measurements. No model weights committed to Git.

**G1 — Establish a small text baseline:** compare at least two compact candidates on the same task suite and runtime conditions. Record model file size, peak memory, cold/warm latency and task quality. Host results are provisional until Android testing.

**G2 — Prove shared software reuse:** add deterministic file parsing, shared context/memory interfaces and task routing. Compare system footprint and behaviour with a separate-pipeline baseline.

**G3 — Add one visual specialist:** compare independent image QA against shared-core + vision specialist. Measure total installed bytes, peak PSS, latency and quality.

**G4 — Physical-device validation:** test on the actual target Android devices before declaring a capability accepted. If a target is unavailable, mark device evidence pending.

**G5 — Expand to audio, video and generation** only after the shared architecture and resource accounting are working.

## 7. Evidence and status rules

- A model card or paper is evidence of published design/results, not our own reproduction.
- A successful CI build is not evidence of mobile inference performance.
- A model running on a flagship phone is not evidence of T0 compatibility.
- A model file fitting in free storage does not mean its runtime peak RAM fits.
- A capability is accepted only after quality, reliability, privacy, offline and resource gates pass.

## 8. Preliminary decision

**GO** for the research, shared architecture, software substrate, compact-model integration and staged on-device experiments.

**NO-GO** for frontier-scale pretraining, promises of full flagship-quality capability on every 4 GB phone, or claims of complete performance before physical measurements.

This is a staged engineering project with a credible path to useful capability—not a guarantee that every ambitious feature will fit every device.


## Controlling correction — 2026-12-07

This document's earlier recommendation to reuse pretrained open models and use teacher distillation is **superseded**. The controlling project requirement is to develop the project's own model architecture and weights from random initialisation. No pretrained checkpoint may become the foundation and no teacher/distillation route is allowed unless the user explicitly approves a change.

The resource inventory and compute constraints in this document remain relevant: current resources support research, software work, CI and small CPU experiments, but do not establish the ability to train a frontier-scale model. Read RESEARCH_TO_IMPLEMENTATION_MASTER_PLAN.md for the current research programme and permitted implementation path. Existing models may be studied as prior art, but are not the default implementation blueprint or training teachers.
