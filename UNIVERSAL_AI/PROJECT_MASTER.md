# Universal On-Device Intelligence — Master Vision

**Status:** Project foundation / research phase  
**Canonical project name:** Universal On-Device Intelligence (working title; naming is not a technical decision)  
**Repository:** `shakaratmakshaktimusic-droid/Smaranam`  
**Development branch:** `research/universal-on-device-intelligence`  
**Default branch protection rule:** Do not modify or merge into `main` as part of this research project without a deliberate, separately reviewed integration decision.

## 1. Mission — preserve this exactly

Build a genuinely capable, unified, privacy-preserving AI intelligence system that runs locally on Android devices, including severely resource-constrained phones, and can grow into the intelligence foundation of a universal Android agentic assistant.

This is **not** a chatbot project, a content-blocker-only project, a UI redesign, or a wrapper around remote APIs. The intended system should understand, reason, perceive, remember, learn safely, generate, plan, and act through permitted tools. Smaranam is an important application and eventual integration target, not the boundary of the vision.

The project seeks major improvements in capability per unit of resource: useful intelligence per MB of storage, MB of peak RAM, millisecond of latency, joule of energy, and unit of compute. Claims of being novel or superior must be established by prior-art research and fair, reproducible measurements—not assumed.

## 2. Non-negotiable principles

1. **On-device first; offline capable.** Core inference and user-data processing must work locally. Internet may be used for controlled acquisition of public knowledge, vetted model updates, and explicitly permitted update operations. The system must remain useful offline after updates.
2. **Privacy by architecture.** User prompts, personal files, images, audio, screen contents, memories, and interaction traces must not be uploaded to third-party services as a hidden dependency. No cloud inference or remote telemetry of user content by default. Any future optional network feature requires explicit, understandable consent and a documented data-flow review. Secrets and API keys must never be embedded in the APK.
3. **Low-end device is a first-class target.** Include an older Android phone class around 4 GB RAM / 64 GB storage / older 2018-era CPU as a hard design target, not an afterthought. Also evaluate stronger phones. The OS, background apps, thermal limits, and shared memory count against the budget.
4. **One coherent intelligence system.** Prefer shared representations, reusable components, and coordinated modality pathways where this improves total system efficiency. Specialist encoders/decoders or task-specific components are allowed when evidence shows they are better. “Unified” does not mean forcing every capability into one monolithic model if that harms capability, memory, latency, or maintainability.
5. **Real capabilities, not a demo façade.** A text chat screen, a model API wrapper, static responses, or a UI mockup does not satisfy the vision. Every claimed capability needs a working implementation and evidence.
6. **Measure before accepting.** No feature or milestone is complete solely because it compiles, launches, or looks polished. Accuracy, reliability, resource cost, offline behaviour, privacy, and robustness must be measured against explicit acceptance criteria.
7. **No uncontrolled complexity.** Keep the system small, modular, inspectable, testable, and maintainable. Avoid dependency bloat, duplicated models, decorative animations, and infrastructure that does not materially improve the system.
8. **Responsible speed.** Move quickly through small, high-value experiments. Do not overengineer or wait for perfect research before prototyping, but never skip essential research, validation, security, or quality checks.
9. **Honest novelty claims.** Survey existing work and patents where relevant. Describe the project as novel only for specific, defensible contributions supported by evidence.
10. **Preserve the user's actual vision.** This file is the canonical reference. Later chats, contributors, agents, and code-generation tools must read it before making architectural or product decisions. Do not silently narrow the scope to a chatbot or content filter.

## 3. Intended capabilities

These are long-term capability targets, not claims that they already exist.

### 3.1 General intelligence and interaction
- Natural-language conversation, instruction following, semantic understanding, context tracking, summarisation, explanation, and multi-step reasoning.
- Robust multilingual understanding and generation, extending well beyond English and Hindi.
- Long-running task state and context management with bounded memory use.
- Distinguish known facts, inference, uncertainty, and missing information; avoid fabricated certainty.

### 3.2 Multimodal perception and communication
- Image understanding: objects, scenes, text, relationships, visual reasoning, and content classification.
- Video understanding: temporal events, sequences, changes, summaries, and frame-efficient analysis.
- Audio: speech recognition, sound understanding, multilingual speech, natural speech generation, and multiple selectable voice characteristics.
- Streaming/live multimodal interaction with incremental perception and response, while remaining local.
- Shared semantic representations where practical; avoid separately duplicating large models for every modality without evidence.

### 3.3 Generation and editing
- Useful image generation from text and multimodal context.
- Image editing, image-to-image transformation, inpainting, outpainting, and controlled edits.
- Quality must be evaluated against suitable reference systems. Do not label a low-quality placeholder or unrelated image API as completion.
- Investigate realistic device-tier capability: full local generation on a 4 GB legacy device may be infeasible at high quality. This is a research constraint to quantify, not a reason to erase the requirement.

### 3.4 Agentic Android operation
- Natural voice/text commands that can plan and execute multi-step tasks across Android apps and system settings where Android APIs, user-granted permissions, and platform security allow.
- App navigation, information retrieval, settings changes, file operations, reminders, and other permitted actions.
- Transparent plans, action confirmation for consequential operations, observable execution, cancellation, recovery, and audit logs.
- Respect Android permission boundaries, app sandboxing, user consent, and safety constraints. Never promise unrestricted control over every app or protected system surface.

### 3.5 Memory and safe continual learning
- Separate at least four concepts: short-term working context, user-controlled persistent memory, external knowledge index, and model-parameter updates.
- Learn from vetted knowledge updates and approved user interactions without silently training on private content.
- Do not allow arbitrary web pages or user inputs to directly rewrite model weights, system policy, or safety rules.
- Model updates require provenance, integrity checks, evaluation, rollback, and compatibility checks.
- Continual learning must be evaluated for retention, adaptation, bias, safety, and catastrophic forgetting. Retrieval and structured memory may be more appropriate than weight updates for many forms of learning.

### 3.6 Gaudiya Vaishnava alignment
- The system's conduct, knowledge ingestion, memory, learning, and decision framework must be guided by Gaudiya Vaishnava sampradaya principles.
- Core reference corpus includes Bhagavad-gita, Srimad-Bhagavatam, Sri Caitanya-caritamrta, and Upadesamrta, with verified editions/translations and provenance recorded.
- Clearly distinguish direct scriptural quotations, translation, traditional commentary, established sampradaya teachings, contemporary interpretation, and ordinary empirical facts.
- Do not invent verses, citations, or claim spiritual authority. Represent uncertainty and disagreements honestly.
- Alignment must not become an excuse for careless factual errors, privacy violations, unsafe device actions, or arbitrary censorship. Build explicit, reviewable policy tests.

### 3.7 Smaranam integration
- The universal intelligence is intended eventually to consolidate and replace the separate AI models currently used by Smaranam where the unified system demonstrably meets or exceeds their capabilities at lower total resource cost.
- Preserve existing Smaranam functionality and user experience during development. Integration happens only after capability, performance, privacy, and regression tests pass.
- Content protection should distinguish explicit/suggestive content from legitimate educational, medical, devotional, and other permitted material according to carefully defined policy.
- Smaranam is a proving ground and deployment target—not the definition of the universal intelligence.

## 4. Hardware targets and evaluation tiers

| Tier | Target profile | Purpose |
|---|---|---|
| T0 — constrained legacy | Android, ~4 GB RAM, 64 GB storage, older CPU/SoC (2018-era class) | Hard feasibility and graceful-degradation target |
| T1 — mainstream | Android, 6–8 GB RAM, contemporary mid-range SoC | Practical everyday deployment |
| T2 — capable mobile | Android, 8–12+ GB RAM, stronger CPU/GPU/NPU | Higher quality and multimodal capability |
| T3 — development host | Available laptop/CI runner, where accessible | Training, conversion, reproducible evaluation, and builds |

The RAM budget is the **incremental peak memory available to the AI while Android and other applications are running**, not the phone's advertised total RAM. Establish realistic measured budgets per tier before model selection.

## 5. Measurement contract

Every experiment records:
- Task, dataset/version, split, prompts, model/runtime/version, quantization, hardware, Android/OS version, and reproducibility instructions.
- Quality: task-specific accuracy and robustness; calibration/uncertainty where relevant; multilingual and adversarial coverage.
- Latency: cold start, warm start, time to first useful output, throughput, end-to-end task completion.
- Memory: peak process RSS/PSS and native/graphics memory where measurable; steady-state and concurrent workloads.
- Storage: APK, runtime, model files, indexes, caches, and update footprint separately.
- Energy/thermal: battery/power estimate or measured energy, temperature, throttling, sustained performance.
- Reliability: crash rate, timeout rate, task success, recovery, and offline behaviour.
- Privacy/security: data-flow inventory, permissions, network observation, storage protection, update integrity, and attack-surface tests.

No performance result without the exact hardware, workload, measurement method, and baseline is accepted.

## 6. Lessons learned — prevent a repeat of Smaranam Enhanced

The previous approach must not recur:
- Do not equate a chat interface with an intelligent system.
- Do not add a collection of heavyweight models without a system-level efficiency case.
- Do not grow APK/runtime size without accounting for each dependency and model.
- Do not claim image/video/audio/agentic/learning capabilities that are only planned or mocked.
- Do not grant unnecessary permissions or expose screen/user content to remote services.
- Do not integrate Gemini, Firebase AI, or any cloud inference dependency without a separate explicit approval and verified project configuration. The default architecture is local-first.
- Do not repeatedly patch superficial bugs while the actual architecture and milestone scope remain unfulfilled. Build coherent milestone slices, fix security/privacy/data-loss/build blockers immediately, then conduct a structured stabilization pass—while still testing continuously.
- Do not make broad rewrites of the existing Smaranam application branch. Work in isolated branches and folders; integrate only after review and regression validation.
- Do not let AI coding agents invent requirements. Every implementation prompt must refer to this master vision and the current milestone's acceptance tests.

## 7. Development method

Use short, measurable work sessions:
1. Read this master file, the current dashboard, latest log, open decisions, and experiment results.
2. Pick the highest-value next task with clear acceptance criteria.
3. Research only what is needed to make the decision responsibly.
4. Implement the smallest meaningful experiment or artifact.
5. Run all available automated tests and benchmarks; clearly mark tests that require unavailable physical hardware.
6. Record result, evidence, failures, costs, decisions, and next step.
7. Commit to the isolated development branch and update the dashboard.

Do not claim to work in the background between sessions. Each session must leave a durable artifact or measurable result.

## 8. Provisional phase map

Phases may be reordered based on evidence; the vision must not be narrowed:
- P0: requirements, prior art, architecture hypotheses, safety and measurement protocol.
- P1: reproducible hardware/runtime baseline and benchmark harness.
- P2: minimal language/reasoning core and systems experiments.
- P3: context, memory, retrieval, and safe knowledge updates.
- P4: image perception and unified multimodal representation.
- P5: audio, speech, and streaming interaction.
- P6: video and temporal understanding.
- P7: agent planning, tool use, and Android execution layer.
- P8: image generation and editing research/prototypes.
- P9: continual learning and governed update pipeline.
- P10: integration, optimization, cross-device deployment, and Smaranam replacement evaluation.
- P11: independent final validation and release readiness.

## 9. Definition of done for the project

The project is not complete until a documented, reproducible system demonstrates the required capability set across target device tiers, with explicit limitations where hardware cannot support a capability, measurable quality/resource trade-offs, privacy/security validation, robust offline operation, governed learning/updates, and verified Smaranam integration. A roadmap, mockup, chatbot, APK build, or isolated model demo is not completion.

## 10. Source-of-truth and change control

- This file is the canonical product vision.
- Any proposed change to a non-negotiable requirement must be recorded in `DECISIONS.md` with rationale, evidence, trade-offs, and impact on the vision.
- Research findings may refine implementation, sequencing, and feasibility; they must not silently delete capabilities.
- Every new chat/session should begin by reading this file and the dashboard.


## 11. First-class performance objective

The central optimisation target is high capability with extremely low incremental resource consumption and fast perceived responsiveness. The system should provide immediate acknowledgement, low time-to-first-useful-output and smooth streaming for ordinary interactions. It must minimise incremental idle RAM/background activity, peak memory, compute, memory bandwidth, storage, energy, heat and UI interference.

"Negligible resources" means practically imperceptible overhead during ordinary use, not literally zero resource consumption. Local inference always consumes finite compute, memory, energy and time. Local execution is not automatically faster than cloud inference; phone hardware, memory bandwidth and thermals determine actual speed.

Every capability must be evaluated on a quality/latency/RAM/energy/thermal Pareto frontier. Investigate mobile-native architectures, distillation, quantization, conditional computation, early exit, speculative decoding, KV-cache/context management, specialist on-demand loading, deterministic processing, accelerator scheduling and thermal-aware adaptation. Adopt only techniques that show measured net benefit without unacceptable quality loss.

A slow or resource-hungry implementation does not satisfy the vision merely because it runs offline. Responsiveness and low overhead must be designed from the first baseline, not postponed to final optimisation.


## 11. Core performance and resource-efficiency doctrine — non-negotiable

The system's central objective is **very high useful capability with negligible practical resource footprint**. It is not enough for an AI model to technically run on a phone. It must feel responsive and remain lightweight enough that ordinary phone use is not noticeably degraded.

### 11.1 Required user experience
- Text interaction should begin responding promptly, with streaming/first-token latency treated as important as total completion time.
- Voice commands should be understood and acted upon without frustrating delays.
- Image/file/audio/video understanding should return useful results promptly for the task and device tier.
- Capability switching should not repeatedly reload large shared components or cause long stalls.
- Image generation should be as fast as the device can responsibly support, using an efficient draft-to-quality strategy where appropriate.
- The phone must remain usable during inference; avoid freezes, severe UI jank, excessive heat, battery drain or memory pressure.

### 11.2 Resource target
"Negligible" is the aspiration, not a fabricated numerical result. Define and progressively tighten measurable budgets for:
- Incremental idle RAM and active peak RAM/PSS.
- Installed model/runtime size, APK growth, cache and update size.
- CPU/GPU/NPU utilisation and memory bandwidth.
- Time to first useful output, cold/warm latency, end-to-end latency and task throughput.
- Energy per accepted task, battery impact, temperature and sustained thermal throttling.
- Background impact and UI responsiveness while the AI runs.

Do not invent universal limits before baseline measurements. Establish explicit per-device and per-capability budgets, then improve them. Report both absolute cost and quality-per-resource.

### 11.3 Speed and efficiency are architectural requirements
- Share common reasoning, representations, context, memory, runtime services and schedulers where this reduces total work.
- Keep specialist pathways conditional and load only what a task requires.
- Avoid duplicated encoders, tokenizers, text towers, caches and runtimes when compatible sharing is possible.
- Use deterministic software, native parsers, caching, batching, early exits, adaptive compute and hardware acceleration where benchmarks support them.
- Minimise input tokens/visual tokens/frames/audio windows without losing task-critical information.
- Use quantization, distillation, pruning, efficient attention and compact architectures only with quality-preservation tests.
- Stream useful partial results early; do not wait for the entire computation when incremental output is safe and meaningful.
- Schedule around memory headroom, deadlines, thermal state and foreground responsiveness.
- Do not keep all modality models resident. Reuse shared components and unload specialists safely.

### 11.4 The quality-speed-resource frontier
Every capability must be assessed jointly. A result is not acceptable merely because it is fast, small or accurate in isolation.

For each fixed task suite and device, compare:
1. Quality and reliability.
2. Time to first useful output and end-to-end latency.
3. Peak and idle memory.
4. Total installed and active storage footprint.
5. Energy, battery and heat.
6. Impact on normal phone responsiveness.

The goal is to move the Pareto frontier: improve capability and responsiveness while reducing resource use. Faster inference that materially damages quality fails; high quality that makes the phone unusable also fails.

### 11.5 Explicit non-goals
- Do not equate "local" with "fast": inefficient local models can be slower than cloud services.
- Do not equate low parameter count with low runtime cost.
- Do not hide loading time, preprocessing, decoder cost, memory copies or background model residency.
- Do not claim negligible resource use without measurements under representative concurrent phone workloads.
- Do not sacrifice core functionality through arbitrary tiny models simply to claim a small footprint.

**This doctrine is a primary project requirement and must guide architecture, model selection, implementation, benchmarks and every future optimisation.**


## 11.6 Permanent lightweight foundation and non-disruptive evolution

**This is a hard architectural invariant, not a temporary optimisation target.**

- The deployed intelligence must be designed around a small, explicitly bounded resource envelope from its first implementation. Do not build a heavyweight default and promise to shrink it later.
- Extra device resources must never automatically trigger a larger model, more resident models, higher background RAM use, or a heavier default architecture. Additional headroom may improve latency, numerical precision, concurrency, context within a declared cap, or quality-preserving computation while respecting the same lightweight design.
- Define hard per-tier ceilings for installed model bytes, idle incremental RAM, peak inference RAM, foreground stalls, energy and thermal rise. The ceilings are upper bounds, not targets to consume.
- New research techniques must be adoptable by replacing or adding isolated, versioned components behind stable contracts. The core task, memory, safety, provenance, and tool protocols must not need redesign for every new quantizer, attention method, encoder, decoder, cache policy, or runtime.
- Prefer backwards-compatible capability interfaces, explicit manifests, feature negotiation, versioned data formats, migration adapters, golden tests, rollback and side-by-side benchmark gates.
- An optional capability must fail closed and leave the rest of the system operational if its module is absent, incompatible, or too costly on a device.
- A new component is accepted only if it preserves existing required behaviour and improves the quality/resource frontier or enables a previously unavailable capability within a separately approved budget. No automatic expansion of budgets.
- Keep model architecture, inference runtime, tokenizer, modality front ends, modality decoders, memory providers and Android tool executors independently replaceable where practical. Do not make every component depend on one vendor runtime or one checkpoint format.
- Resource tiers are not model-size tiers. A stronger device should run the same lightweight design more smoothly; it must not silently graduate to a resource-hungry design.

**Upgrade rule:** improve internally, preserve externally. New lightweight methods should be plug-compatible wherever technically possible, and every migration must be reversible.


## Own-model development is the project goal

The long-term target is our own model family and intelligence system, not adoption of an existing checkpoint as the final brain. Third-party models and papers are research references or isolated optional teachers only. See `OWN_MODEL_DEVELOPMENT.md` for the staged path from a tiny from-scratch proof to a useful compact model family. Every component must be labelled ours, adapted, third-party or research-only. Do not imply a tiny proof model is already a capable assistant.


## Canonical project memory and workspace

`CANONICAL_DECISIONS_AND_HANDOFF.md` is the durable record of the complete vision, controlling decisions, non-negotiable constraints, research principles, development path and exact working location. Update it whenever a core decision changes. All active work remains under `UNIVERSAL_AI/` on `research/universal-on-device-intelligence`; do not modify `main` or production app code during this research phase.

## 9. First-priority spiritual knowledge foundation

### Efficiency is part of the spiritual foundation itself

The knowledge layer must remain small and responsive on constrained Android hardware. Keep original sources in a provenance-preserving archive, but use compact partitioned indexes and selective retrieval at runtime. Start with exact/lexical retrieval and a curated concept graph; add semantic indexing only if measured quality gains justify its full storage, RAM, CPU and battery cost. Keep complete verse/translation/purport records linked, fetch only the relevant passages and context, and never truncate a purport in a way that changes its meaning. Large audio/video files are not loaded into the active knowledge index. Measure retrieval quality and resource cost together. See [SPIRITUAL_FOUNDATION_AND_KNOWLEDGE_CORPUS.md](SPIRITUAL_FOUNDATION_AND_KNOWLEDGE_CORPUS.md) and [spiritual/SOURCE_REGISTER.md](spiritual/SOURCE_REGISTER.md).


The assistant's first domain-specific principles and source-grounded reasoning layer must be built from Gaudiya Vaishnava siddhanta, with Srila Prabhupada's authenticated teachings and relevant scriptures as the primary project reference framework. This means first building a verified, attributed, searchable knowledge corpus—not indiscriminately training on raw internet material.

See [SPIRITUAL_FOUNDATION_AND_KNOWLEDGE_CORPUS.md](SPIRITUAL_FOUNDATION_AND_KNOWLEDGE_CORPUS.md) for the source hierarchy, metadata, video/audio policy, rights safeguards, reasoning method and acceptance tests.

All source traditions must remain distinct and correctly attributed. In particular, Premanand Maharaj's teachings are to be represented in their Radhavallabh Sampradaya context, not automatically relabelled as Prabhupada's or as ISKCON doctrine. Shared teachings may be identified; differences must not be hidden or forcibly harmonised.

The spiritual foundation is a priority knowledge layer within the universal assistant. It does not replace the wider general-purpose intelligence mission, and the assistant must not claim guru or acharya authority.

