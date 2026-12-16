# Smaranam Universal AI — Start Here in the Next Chat

**Prepared:** 7 December 2026  
**Repository:** `shakaratmakshaktimusic-droid/Smaranam`  
**Working branch:** `research/universal-on-device-intelligence`

## First instruction

Continue the existing project from this repository and branch. Do not restart from generic brainstorming, repeat already settled questions, or make the user restate the vision. Read this file, then the linked canonical documents. Keep chat replies short; put substantial research and engineering detail in repository files.

## The user's latest clarification

The user was sharing an idea, **not issuing a new plan**. Do not automatically convert every thought into a milestone, architecture decision or implementation commitment. Explore the idea critically first, explain what is known and unknown, and only formalise it when evidence supports doing so.

The latest idea/question is:

> Current local models are commonly described by sizes such as 500 million, 1 billion or 3.4 billion. Could we build a much more capable intelligence system with far fewer parameters/resources—potentially more capable than existing systems—by rethinking how intelligence is represented, learned and computed?

The user said “tokens” while giving billion-scale model-size examples. Clarify the distinction without making an issue of wording:
- **Parameters** are learned numerical values in a model; 500M, 1B and 3.4B commonly refer to parameter counts.
- **Tokens** can mean tokenizer vocabulary units, input/output sequence units, or training tokens; these are different quantities.
- **Model size alone** does not determine system capability, memory use, latency, energy or total resource cost.

Treat “highest possible capability with very few parameters/resources” as a research ambition, not a proven result or a fixed numeric target. Do not assume the answer is simply a smaller Transformer, quantisation, pruning, distillation or a conventional compact model.

## Core mission

Discover and build an original, unified, highly capable, privacy-preserving, offline-first intelligence system for Android, designed from first principles for extremely constrained hardware. It must ultimately reason, learn, remember, perceive, generate and act across Android apps/settings within real platform permissions—not merely act as a chatbot.

The project's own model architecture and trained weights must be developed from random initialisation. Existing research is allowed as scientific inspiration and comparison. Do not adopt pretrained checkpoints as the foundation or use teacher-model distillation unless the user explicitly changes this requirement. No architecture has been selected.

## Permanent constraints

- Design for low-end Android, including approximately 4 GB RAM / 64 GB storage and older CPU hardware; newer phones are not an excuse for uncontrolled resource growth.
- The user's Vivo T4x (8 GB RAM / 128 GB) is an eventual physical test target, but no remote claim of physical-device testing is permitted.
- Offline/local by default; no hidden cloud inference or silent upload of private data; no secrets/API keys in APKs.
- Respect Android security, permissions, lifecycle and user confirmation boundaries.
- Do not modify the production app or `main`; work only on the research branch until integration is explicitly approved.
- User has no PC/GPU; current practical resources are ChatGPT/tools, GitHub/CI and phone access. Do not promise frontier-scale pretraining from these resources.
- Speed means efficient progress without unnecessary delay or overengineering—not skipping research, testing or validation.
- Report only work actually completed. Never claim background work between sessions.

## Research posture

The user wants conventional AI assumptions questioned, not treated as the default. Examine the underlying computational problem across relevant fields: information theory, compression, algorithmic induction, memory, representation, learning rules, computational reuse, conditional computation, causal/world models, program induction, dynamical systems, neuromorphic methods, symbolic computation and hybrids.

These are research directions, not a prescribed architecture. Do not choose a winner based on novelty, elegance, parameter count or one paper. Compare practical capability and total cost, including:
- parameters and model/checkpoint storage;
- training data and training compute;
- inference operations, latency and throughput;
- peak and idle RAM;
- working memory and persistent memory/index storage;
- data movement, cache behaviour and coordination overhead;
- update/write cost and continual-learning retention;
- energy, thermal load and foreground responsiveness;
- robustness, calibration, generalisation and failure recovery.

Investigate the possible separation between:
1. learned model parameters;
2. persistent facts/episodes/procedures stored in external memory;
3. temporary working state that can be discarded.

Learning is not permanently retained unless the relevant state is saved. Test whether capabilities are better stored in weights, structured memory, reusable procedures, or combinations. Do not assume every new fact requires changing model weights.

“Learn faster” means reaching a specified level of generalising, retained and calibrated capability at lower total data/compute/time cost—not merely reducing training steps or accepting lower quality.

## Modern AI limitations

Study modern systems' observable failure modes and their causes: hallucination, false confidence, pattern completion mistaken for reasoning, memorisation versus generalisation, data inefficiency, stale knowledge, catastrophic forgetting, retrieval/context failures, poor calibration, causal/counterfactual weakness, multilingual and multimodal imbalance, bias, tool/prompt-injection vulnerabilities, benchmark contamination, alignment trade-offs and inference costs.

Do not invent proprietary details about ChatGPT/Gemini internals. Separate public evidence from inference. For each claim inspect primary sources, methods, task scale, baselines, hardware, metrics, limitations, independent replications and counterexamples. Preserve negative results.

## Current durable project documents

Read in this order:
1. [Canonical decisions and handoff](CANONICAL_DECISIONS_AND_HANDOFF.md)
2. [Project master vision](PROJECT_MASTER.md)
3. [Live status dashboard](STATUS.md)
4. [Research-to-implementation master plan](RESEARCH_TO_IMPLEMENTATION_MASTER_PLAN.md)
5. [First-principles intelligence research](FIRST_PRINCIPLES_INTELLIGENCE_RESEARCH.md)
6. [Resource feasibility](RESOURCE_FEASIBILITY.md)
7. [Training engine](training/)

The research-to-implementation plan contains the detailed hypothesis and experiment programme, including modern-AI limitations and data/learning-efficiency experiments. It is a research guide, not proof that any proposed architecture works.

## Current honest state

- Research branch exists and is separate from production.
- A detailed research-to-implementation plan and evidence register have been committed.
- A small architecture-agnostic PyTorch training engine exists and has passed local CPU tests; it is infrastructure only, not a capable trained AI.
- No final architecture has been selected.
- No useful assistant model has been trained from scratch.
- No low-end physical Android benchmark has been completed.
- No spiritual corpus has yet been ingested; source rights and editions require verification.

## How to proceed

Continue with careful, high-information research and small falsifiable experiments. Prioritise questions that can genuinely distinguish competing mechanisms. Start with architecture-neutral experiments where possible; use random initialisation, fixed seeds, clean held-out task generators, matched compute/data budgets, multiple seeds and complete resource accounting. Do not train a large model or lock in an architecture before the evidence justifies it.

Keep the user's latest parameter-efficiency idea open. The next session should first inspect the current research plan and source register, then investigate whether there are overlooked computational principles that could reduce the amount of learned state and computation required for generalisable intelligence. Do not prematurely turn the idea into a fixed roadmap.

The first major domain-specific knowledge milestone remains a source-aware Gaudiya Vaishnava knowledge and reasoning layer, with Prabhupada's works and purports carefully authenticated and other traditions/teachers represented accurately in their own contexts. This is separate from choosing the core intelligence architecture.

## Communication

Keep user-facing responses brief and direct. Do the substantive work in the repository. Ask only when a genuinely essential decision or permission is missing. Do not overwhelm the user with forms, speculative plans or long progress narration.


## 2026-12-16 continuation — modular capability decision

The user approved the following direction for the universal Smaranam project:
- One lightweight shared intelligence core, with optional capability modules.
- Image understanding, video understanding and general-purpose Android agent must be independently switchable and preferably independently installable.
- Device tiers are practical starting points: 4 GB devices receive the lightweight core and only basic capabilities that pass tests; 6 GB devices may qualify for image understanding and more capable agent operations; 8 GB+ devices may qualify for video and heavier specialist modules.
- These are provisional admission floors, never promises based on RAM alone. Check app memory class, actual free RAM, CPU/NPU/GPU, storage, thermals and measured quality/latency.
- Installing a module must not automatically enable it. Enabling must not automatically load every model. Heavy specialists should load on demand, unload safely and be mutually exclusive by default.
- The user wants the project pursued comprehensively, but no claim of human-level universal intelligence is permitted. It remains an open research problem; focus on measurable, useful capabilities.

Work begun on branch feature/modular-capability-runtime:
- Added UNIVERSAL_AI/MODULAR_CAPABILITY_ARCHITECTURE.md.
- Added app/src/main/java/com/example/ai/modules/CapabilityPlanner.kt and seven unit tests.
- Added a STATUS.md progress entry.
- Draft PR #9 was opened for CI visibility; it is not approved for merge. The branch contains the existing research history as well as this work. Do not merge into main.
- Signed release workflow failed at the secret-validation step before compilation because release signing secrets are unavailable in this branch. CodeQL PR job was still running at the last check. Android unit-test/debug-build status is not yet verified.

Continue from the branch and run/test actual code. The planner is only an admission prototype; external APK installation, signature verification, IPC, model loading, thermal-aware scheduling and physical-device benchmarks remain unimplemented. Do not describe the optional capabilities as already working.


## 2026-12-16 correction — low-end AI vision is a core requirement
Do not impose a 6 GB minimum for image understanding or an 8 GB minimum for all video understanding. The user explicitly requires compact vision and useful multimodal AI on low-end devices. The planner now admits compact image understanding, sequential sparse-frame short-video analysis, and basic agent planning on 4 GB devices after real device benchmarks. CPU/GPU fallback is mandatory; NPU acceleration is optional. Dimensity 6300 with 8 GB is a target CPU/GPU fallback device; Dimensity 7300 is a stronger NPU-equipped comparison device. 6/8 GB tiers should improve quality, resolution, context length, speed and concurrency—not unlock the only implementation. Low-end video is not promised to be real-time. Latest Android Debug CI for 7e8ed8ce was still running at the last check.
