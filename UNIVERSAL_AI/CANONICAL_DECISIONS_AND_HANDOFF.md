# Universal AI — Canonical Decisions and Handoff

**Last updated:** 2026-12-07  
**Repository:** `shakaratmakshaktimusic-droid/Smaranam`  
**Working branch:** `research/universal-on-device-intelligence`  
**Production rule:** never commit this work to `main` or alter the production app unless a separate integration decision is explicitly made.

This document is the durable project memory. Update it whenever a core requirement, architectural decision, constraint, milestone, or working location changes. It complements (does not replace) the detailed technical documents.

## 1. What we are building

Develop an original, unified, highly capable AI system whose core model architecture and trained weights are developed by this project. The long-term system should become a universal Android assistant/agent that can understand requests and carry out permitted tasks across Android apps and settings, not merely answer inside a chatbot screen.

It should ultimately support:
- natural text and voice conversation;
- reasoning, planning, multilingual understanding and long-context work;
- user-controlled persistent memory and local knowledge retrieval;
- document, file, image, audio and video understanding;
- speech output with selectable voices;
- image generation and editing, and eventually video capabilities where feasible;
- Android-wide agentic actions using official Android capabilities and user-granted permissions;
- privacy-preserving, scripturally grounded assistance where relevant to the Smaranam spiritual purpose.

The final system should feel like one coherent assistant, not a collection of unrelated chatbots or disconnected models.

## 2. Own-model requirement — controlling decision

- We are developing our own model architecture and own trained model weights.
- Core model development starts from random initialisation.
- Do not select an existing pretrained checkpoint as the final brain, default foundation, or permanent dependency.
- Existing papers, algorithms and models may be studied for mathematical ideas, engineering lessons, evaluation methods and failure analysis.
- Third-party weights, teacher models and distillation are not part of the default path. Any such exception requires a separate explicit decision and licence/data review.
- A wrapper around someone else's checkpoint is not our own trained model.
- No architecture is selected yet. Transformer, recurrent/state-space, linear attention, hybrids, sparse/conditional computation, shared representations and other ideas remain hypotheses to test.
- Do not claim unprecedented novelty without careful prior-art review. Originality must be demonstrated, not asserted.
- Build a tiny from-scratch learning proof first; label it honestly as a proof, not a capable universal assistant.

## 3. Permanent lightweight rule

Lightweight operation is a permanent architectural invariant, not a temporary low-end mode.

- Target old Android devices, including approximately 4 GB RAM / 64 GB storage / 2018-era hardware, while also supporting newer phones.
- Do not become resource-hungry on stronger hardware.
- Stronger hardware may improve latency, reliability, bounded parallelism or precision, but must not automatically load larger models or expand resource budgets.
- Fixed resource ceilings must be measured and documented; unknown limits remain unknown until profiled.
- Optimize the architecture and algorithms at their foundations rather than relying only on quantizing a heavyweight design.
- Load optional modality specialists only when required; unload them when safe.
- Preserve capability and degrade gracefully rather than silently pretending a feature worked.

## 4. Privacy, safety and user control

- Local/offline inference and private data processing by default.
- No hidden cloud inference or silent upload of prompts, screen contents, files, images, audio, memory or other personal data.
- No API keys or secrets embedded in APKs.
- Network use must be explicit, bounded and purpose-specific.
- Android actions must respect platform permission boundaries, user consent and confirmation requirements; never promise impossible or unrestricted access.
- Memory must be inspectable, controllable, provenance-aware and deletable by the user.
- A module failure must not trigger a hidden cloud fallback.

## 5. Spiritual grounding

Where spiritual guidance is requested, use trustworthy editions/translations and clearly distinguish:
- direct scriptural quotation;
- translation;
- traditional commentary;
- interpretive explanation;
- empirical or general factual claims.

Relevant Gaudiya Vaishnava sources include Bhagavad-gita, Srimad-Bhagavatam, Sri Caitanya-caritamrta and Upadesamrta. Never fabricate verses, citations or spiritual authority.

## 6. How research should be used

Research is for inspiration and falsifiable experiments, not automatic adoption. Current exploration includes:
- gated linear attention and recurrent sequence state;
- local/short-term attention combined with bounded long-term memory;
- explicit retrieval and coarse-to-fine refinement;
- parameter sharing and deep-thin designs;
- conditional computation only if total storage/residency and measured latency justify it;
- shared semantic interfaces with conditional modality-specific front ends/decoders;
- mobile hardware-aware scheduling and memory management.

Every proposed technique must be tested against the same data, task suite and resource limits. Preserve negative results. Compare quality, latency, peak/idle RAM, storage, energy, thermal behaviour, privacy and reliability together.

## 7. Development path

1. Maintain complete, durable vision and decision records.
2. Define falsifiable architecture hypotheses and fixed resource budgets.
3. Implement a tiny byte-level next-token learner from random initialisation.
4. Verify learning, held-out performance, deterministic checkpoint save/load and CPU inference.
5. Compare local attention and recurrent-state alternatives under matched parameter/training budgets.
6. Test bounded external retrieval memory separately.
7. Develop our own training/data/evaluation pipeline and progressively improve model capability as lawful data and compute allow.
8. Add instruction following, reasoning, multilingual behaviour and tool planning with rigorous evaluation.
9. Export and benchmark our own weights on Android; compare runtimes as execution tools, not model foundations.
10. Add multimodal components incrementally through stable interfaces.
11. Integrate with the Smaranam Android application only after tests and explicit integration approval.

No stage is complete merely because code compiles or a demo looks convincing.

## 8. Where all work lives

The active durable workspace is the GitHub repository and branch stated at the top of this document.

- All current research, specifications, architecture experiments, training code and progress records are kept under `UNIVERSAL_AI/` on the research branch.
- The current work is not yet integrated into the Android app's production code.
- The `main` branch and production app are protected; do not modify them for this research.
- Use `UNIVERSAL_AI/STATUS.md` as the live dashboard and next-step handoff.
- Use `UNIVERSAL_AI/PROJECT_MASTER.md` for the full vision.
- Use `UNIVERSAL_AI/OWN_MODEL_DEVELOPMENT.md` for the from-scratch model roadmap.
- Use `UNIVERSAL_AI/ORIGINAL_ARCHITECTURE_EXPLORATION.md` for research hypotheses and experiments.
- Use `UNIVERSAL_AI/UNIFIED_ARCHITECTURE_BLUEPRINT.md` for system architecture and stable interfaces.
- Use `UNIVERSAL_AI/contracts/` for machine-readable protocols and module compatibility rules.
- Use `UNIVERSAL_AI/benchmarks/` for benchmark schemas, validators and tests.

The branch is intentionally isolated so development can proceed without disrupting the existing app. Do not create the new AI as an untracked side project in a separate chat or an unrelated location; continue from this workspace and update the records.

## 9. Collaboration and reporting rules

- User is not expected to make technical architecture choices or repeat already stated requirements.
- Continue autonomously with small, verifiable steps and explain decisions in plain language.
- Avoid endless research and avoid rushing past essential research, testing or validation.
- Do not claim background work. Report only work actually completed.
- Do not claim physical-device tests without a real device run.
- Clearly label proof-of-concept, research, host test, emulator test and physical-device evidence.
- Keep user-facing updates concise.
- Before any production integration, explain the change and preserve the current app's functionality.

## 10. Open facts — do not invent

- Exact available training hardware/accelerator budget and lawful training corpus scale have not yet been inventoried.
- No own model architecture has been selected.
- No useful assistant model has yet been trained from scratch.
- No physical low-end Android benchmark has yet been completed.
- Resource ceilings for each target tier must be established by measurements, not guessed from total RAM.
