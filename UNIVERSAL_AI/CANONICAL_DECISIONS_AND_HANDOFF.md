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


## 11. Explicit assistant operating instruction — never drift to model selection

This is a controlling instruction for every future session and every technical decision:

- The task is to **invent, implement, train and improve our own AI model/architecture**, not to choose an existing model.
- Never recommend selecting, downloading, integrating, or adopting a third-party pretrained checkpoint as the project's foundation or default route.
- Never quietly turn the project into "pick a small model, quantize it, and wrap it in Smaranam."
- Existing models/papers are permitted only as sources of ideas, algorithms, mathematical insight, evaluation methodology and failure analysis. Do not treat their weights as our model.
- No teacher model or distillation unless the user separately and explicitly approves that research direction.
- Every core model begins with our own random initialisation and is trained through our own documented training pipeline.
- Keep the distinctions clear: architecture design, training-engine implementation, dataset preparation, actual model training, evaluation, optimisation and Android deployment are separate activities.
- Do not say that a training engine is itself an intelligent model. Do not claim a model has learned until a real training run and held-out evaluation demonstrate it.
- Before proposing training scale, establish actual available compute, storage, lawful data and budget. Do not assume a GPU or cloud budget exists.
- Start with a tiny from-scratch proof to validate the learning pipeline, then use measured experiments to develop our original architecture and progressively more capable weights.
- If the assistant begins discussing model shortlists or checkpoint integration as the main path, stop and correct course using this document.

## 12. Training strategy agreed in discussion

Training and Android inference are separate phases. The model can be trained on an available suitable computer/accelerator and the project's own resulting checkpoint can later be exported and optimised for Android. GitHub is for code, configuration, records and suitable small artifacts; it is not the training compute environment and should not be treated as the storage location for large model checkpoints.

Training sequence:
1. Inventory actual hardware, available accelerator memory, storage, operating constraints and budget. Do not invent access to GPU compute.
2. Implement a reproducible training engine and dataset pipeline.
3. Start with a tiny byte-level next-token model using random initialisation and a small legally usable corpus.
4. Verify loss reduction, held-out performance, checkpoint save/reload, deterministic evaluation and CPU inference.
5. Compare original architecture hypotheses under matched parameter and training-compute budgets.
6. Expand training data/model capability only when compute and data justify it.
7. Add instruction tuning, reasoning, multilingual tasks, memory and multimodal training in separately evaluated stages.
8. Export only our own trained weights to Android after the model and runtime pass quality, privacy and resource tests.

A tiny proof is only evidence that the training pipeline works. It is not the intended assistant or proof of general intelligence.

## 13. Spiritual foundation is a first-priority knowledge layer

## 14. Efficiency is a foundational constraint for spiritual knowledge

- User emphasised that efficiency is the biggest concern. This is now a mandatory design constraint for the first spiritual knowledge milestone, not a later optimisation.
- Updated `SPIRITUAL_FOUNDATION_AND_KNOWLEDGE_CORPUS.md` with an efficiency-first architecture: compact canonical records, cold archive vs active index, verse/purport hierarchy, staged retrieval (filters → lexical → concept graph → optional semantic search → evidence rerank → minimal context), selective loading, incremental packs and bounded caching.
- **Purports must be preserved in full and linked to their exact verse/edition.** Paragraph-level indexing is permitted for precise retrieval, but the full purport and surrounding context must remain fetchable; never truncate away meaning.
- Start with efficient lexical retrieval and curated concept links. Test semantic retrieval only if it provides enough additional accuracy to justify index size, RAM, CPU and battery. No pretrained embedding checkpoint is adopted; develop and measure our own compact representation if needed.
- Keep large media out of the active runtime index. Store permitted metadata/transcripts/timestamps; use user-controlled optional media packs. No continuous background indexing.
- Added a measurable efficiency evaluation: corpus/index bytes, update cost, p50/p95 latency, RAM, CPU/energy, candidate count, evidence-context size, recall/precision, attribution and faithfulness. Numeric budgets must be measured on target hardware, not guessed.
- Created `UNIVERSAL_AI/spiritual/SOURCE_REGISTER.md` with initial primary/archive/institutional/video source leads and per-source rights/provenance status. **No bulk copying, download or training is authorised by this register**; source-specific rights must be verified.
- Initial research references: MobileRAG (on-device partial index loading/selective content reduction), EdgeVDB (compact embedded retrieval), MiniRFANN (disk-resident compressed retrieval), and Google AI Edge on-device RAG. These are inspiration only, not selected dependencies or our performance claims.
- Current status: architecture specification and source discovery are recorded; corpus acquisition, rights clearance, indexing implementation and device benchmarks remain incomplete.


- User clarified that the first foundational teaching priority is Gaudiya Vaishnava siddhanta and principles, especially the complete authenticated teachings of Srila Prabhupada, with relevant scriptures, ISKCON materials, other Vaishnava acharyas, and recorded teachings/videos.
- Added `SPIRITUAL_FOUNDATION_AND_KNOWLEDGE_CORPUS.md` as the detailed controlling plan for this work.
- Build a verified, searchable, versioned spiritual knowledge corpus and source-aware reasoning layer before attempting to make the assistant issue spiritual judgements. This is not permission to indiscriminately scrape the internet or pour unverified material into model weights.
- Source hierarchy and provenance must remain explicit: primary scripture; Prabhupada's authenticated works and recordings; Gaudiya acharya sources; ISKCON institutional documents; other Vaishnava sampradayas and contemporary teachers; wider internet/community material.
- Every quote and teaching must retain author/speaker, source, context, date/edition/timestamp where available, language, lineage/tradition, rights status and verification status. Distinguish scripture, translation, purport, commentary, institutional position, personal teaching and assistant synthesis.
- **Premanand Maharaj must be represented accurately and respectfully in his own Radhavallabh Sampradaya context.** His satsangs can be an important source for learning and comparison, but must not be silently attributed to Srila Prabhupada or presented as identical to ISKCON/Brahma-Madhva-Gaudiya doctrine. Explain shared teachings and differences without forced harmonisation.
- Include videos/audio through lawful and verifiable means: catalogue source metadata and timestamps; prefer official/authorised transcripts and permitted materials; public availability does not automatically grant bulk-download, copying, training or redistribution rights.
- First establish retrieval, citation, provenance and tradition-distinction quality. Any later training examples must be curated, rights-reviewed and evaluated. Do not use raw web/video scraping as a substitute for training our own randomly initialised model.
- This spiritual foundation is a priority layer of the universal assistant, not a replacement for its wider general-purpose intelligence goals. The assistant must not claim to be a guru or spiritual authority; it should state uncertainty and direct users to qualified guidance when appropriate.
- Initial source leads and acceptance criteria are documented in the new spiritual foundation plan. No claim is made that the corpus has already been acquired or ingested.



## 2026-12-07 — Architecture method reopened from first principles
- The user clarified that the unknown is **how** to create the required intelligence and efficiency, not the desired capabilities or efficiency goal. The underlying computational foundations must be reconsidered rather than taking conventional AI architecture as the blueprint.
- Controlling research document: [FIRST_PRINCIPLES_INTELLIGENCE_RESEARCH.md](FIRST_PRINCIPLES_INTELLIGENCE_RESEARCH.md).
- No architecture family is privileged or selected. Existing architecture families, biological mechanisms, information theory, alternative computing paradigms and conventional systems may all be studied as evidence or controls, not copied as a default design.
- Research must be repeated, critical and experimental: inspect primary sources, assumptions, limitations, independent replication, counterexamples and practical Android implementation costs.
- Efficiency is total lifetime cost: acquisition/training, updates, inference, memory, data movement, coordination, recovery, latency, energy, heat and background overhead.
- Do not equate fewer parameters, brain inspiration, sparse activity, compression or a paper-reported result with proven practical efficiency.
- Current action: construct primary-source research matrix and falsifiable mechanism-level experiments before any architecture decision. Existing code and benchmark infrastructure may be retained as tools, but must not constrain the new research direction.


## 2026-12-07 — Research-to-implementation master plan (controlling)
- Read [RESEARCH_TO_IMPLEMENTATION_MASTER_PLAN.md](RESEARCH_TO_IMPLEMENTATION_MASTER_PLAN.md) first for the current research method and implementation sequence.
- The user's instruction is to redefine the underlying computational method through sustained, critical, cross-disciplinary research and repeated practical experiments—not to choose a conventional architecture or shrink an existing model.
- No architecture family is selected. Existing neural, symbolic, dynamical, probabilistic, algorithmic, evolutionary, neuromorphic and hybrid paradigms are research material only.
- Project model architecture and weights must be developed from random initialisation. Pretrained checkpoints are not the foundation; no teacher-model distillation or training on third-party model outputs unless the user explicitly approves.
- Earlier RESOURCE_FEASIBILITY.md, OWN_MODEL_DEVELOPMENT.md and ARCHITECTURE_FROM_FIRST_PRINCIPLES.md contained suggestions to reuse pretrained checkpoints or optionally distil from teachers. Those suggestions are superseded by the new master plan; the resource/compute assessment remains relevant, but not its pretrained-model route.
- Research has surfaced important negative findings. Forward-Forward's original preliminary paper reports slower learning and worse performance on several toy problems; predictive coding has theoretical and flexibility benefits but no demonstrated universal efficiency advantage; SNN sparsity is not equivalent to measured hardware energy savings; universal induction has computability limits.
- The initial two mechanism-isolating CPU pilots are now complete; next, strengthen them with bounded-cache/eviction and structured sparse-update tests, then compare tiny from-scratch sequence mechanisms under matched budgets. No model architecture or system blueprint is selected.
- User requests short chat updates; substantial research and progress should be committed to files rather than long conversational explanations.


## 2026-12-07 — Modern AI failure analysis and efficient learning
- The master plan now includes Section 14, which treats current AI limitations as a research map, not a blueprint.
- Study public evidence for hallucination, reasoning/generalisation, memorisation, data inefficiency, catastrophic forgetting, context/retrieval failures, calibration, causality, multilingual/multimodal alignment, prompt injection, benchmark contamination and evaluation instability.
- Proprietary ChatGPT/Gemini internals are not fully public. Never invent exact architecture/training details or assume a failure observed in one model is universal.
- Faster learning means less total cost to reach generalising, retained, calibrated capability—not rushed or under-validated training.
- Added E9–E14: data-value/curriculum, memorisation-vs-rule discovery, verified self-generated learning, bounded-memory continual learning, calibration/abstention and contamination-resistant evaluation.
- All candidate methods remain hypotheses. Compare against random/simple baselines with equal compute, hidden tests, multiple seeds and full resource accounting.


## 11. Latest execution update — 2026-12-07

Two initial mechanism pilots are now committed under `UNIVERSAL_AI/experiments/`:
- Exact-result memoization versus recomputation: synthetic deterministic workloads showed no benefit without repeated keys, about 2.20× at 50% hits, and about 10.12× at 90% hits. Cache memory estimates were measured.
- Sparse/top-k versus dense parameter updates: on a synthetic 10%-sparse linear target, 10% updates retained similar held-out MSE while reducing counted update writes by about 90%; quality worsened on denser targets. The experiment did not show a consistent time improvement because dense gradients were still computed.

Both are exploratory host-only results. They do not establish an AI architecture, language capability, energy savings or Android performance. The GitHub Actions workflow is configured to test their deterministic invariants; a run for this latest workflow revision has not yet been observed. Continue with bounded-cache/eviction and structured sparse-update experiments before treating either mechanism as a reusable design principle.


## 15. Efficiency-first governing principle — highest priority
**Efficiency is the first design question, not a later optimisation phase.** The target is an assistant with extremely fast, useful responses and broad capability on legacy Android hardware around 4 GB RAM / 64 GB storage, without making ordinary phone use feel slower, hotter or less reliable.

Every proposed capability, data structure, learning rule, model mechanism, runtime and agent action must be evaluated against its total resource cost:
- quality and task success at a fixed difficulty;
- time to first useful result, streaming stalls and end-to-end latency;
- incremental idle RAM, peak RAM/PSS and memory bandwidth;
- installed model/runtime/index/cache bytes and update size;
- CPU/GPU/NPU work, data movement and energy per successful task;
- temperature rise, sustained throttling, battery drain and UI jank;
- cold-start, warm-start, capability-switch and recovery costs.

A tiny or sparse model is not automatically efficient. Count the complete computation, retained state, routing, preprocessing, runtime and output quality. A fast incorrect answer is not efficient. A model that is fast once but overheats or degrades the phone during repeated use is not efficient.

The permanent target is a small baseline footprint even on powerful devices. Extra hardware may improve response time or quality inside explicit resource ceilings; it must not automatically expand model size, specialist residency, cache capacity or background activity.

**Research order:** (1) establish resource-aware measurements and target-device baselines; (2) test foundational mechanisms such as reuse, bounded memory, data movement, conditional computation and learning cost; (3) compare original randomly initialised model mechanisms under matched quality and resource budgets; (4) only then make architecture decisions. Keep negative results. Do not adopt a mechanism from a synthetic microbenchmark without representative end-to-end evidence.

Current bounded-cache experiment is a host-only synthetic probe. It tests capacity, LRU eviction, version invalidation and output equivalence; CI and Android performance remain unverified. It is not a product cache decision.


## 16. 2026-12-07 — Bounded reuse and structured sparse-gradient execution
- Bounded LRU cache experiment is implemented with capacity limits, LRU eviction, source-version invalidation and output-equivalence checks. CI run **47859060577** passed after correcting a test that referenced a nonexistent result field.
- Added a structured sparse-gradient experiment comparing dense SGD, element-wise top-k and fixed-block gradient computation. The structured method calculates only selected gradient tiles; element top-k remains a dense-gradient control.
- Dense forward/residual work remains in every method. Block selection is seeded random, not learned. Host timings on small tensors are distorted by Python overhead; operation counts are proxies, not energy or physical memory measurements.
- New tests check structured gradient-compute reduction and deterministic output under a fixed seed. A CI benchmark step reports validation error, computed-gradient fraction, update-write fraction and elapsed time across target densities, update fractions and seeds.
- CI run **47860488297** passed all tests and the full structured sparse-gradient benchmark. A subsequent cleanup run **47860534194** also passed.
- **Next task:** inspect CI metrics, then compare at least two tiny from-scratch sequence-learning mechanisms on the same synthetic sequence tasks with matched parameter counts, training steps/data exposure and held-out splits. Record learning curves, generalisation, compute, peak memory and inference cost. Do not select an architecture based on one toy task.


## 17. 2026-12-07 — First sequence-mechanism comparison
- Implemented two from-scratch tiny mechanisms with exactly 178 trainable parameters: a tanh recurrent state update and single-head local-window content attention.
- Controlled synthetic tasks: local XOR and running parity. Same minibatches, data exposure, optimiser and updates per seed; train sequence length 24, evaluation lengths 24 and 64.
- Initial 180-step, three-seed CI run **47860981571** passed. Recurrent state reached 100% accuracy on local XOR; local attention reached ~76%. Both remained near chance on running parity at length 64 (~52%).
- This is an undertrained/limited pilot, not evidence that recurrent computation cannot learn parity. The experiment budget was increased to 600 steps; CI run **47861279339** passed. Recurrent state reached 100% held-out accuracy on both tasks at lengths 24 and 64. Local-window attention reached ~97–99% on local XOR but ~51% on running parity. In this specific CPU implementation, attention training was about twice as fast. This is a trade-off, not a universal winner.
- Next: inspect the 600-step results and learning curves. If parity remains unsolved, test a curriculum and alternative state parameterisations; preserve the local-window attention control and extend task generators before drawing conclusions. No architecture is selected.


## 18. Next sequence research handoff
The 600-update matched-parameter sequence study now covers local XOR, running parity and delayed-copy tasks at offsets 4 and 12. Corrected active-region evaluation shows plain recurrence solves 4-step recall but reaches only 0.6445 active accuracy at length 64 for 12-step recall; the local eight-token attention control is at chance on the 12-step active region. CI run **47866777597** passed the corrected four-task benchmark. No architecture selection.

A gated recurrent state mechanism with exactly 178 parameters was compared against plain recurrence and local attention on all four tasks, three seeds and 600 updates. CI run **47868290125** passed. The gate matched parity and short-delay recall but was slower and worse on twelve-step recall; reject it as a preferred candidate and retain it as a negative control.

The dense masked local-attention computation has been replaced by a vectorised indexed-window implementation; dense-reference equivalence tests passed in CI run **47869250475**. The analytical MAC estimate at length 64 falls from 304,896 to 16,128, but host training time was about 1.0–1.04 s versus about 0.42 s for dense attention in a separate earlier run. This is not a controlled timing comparison and does not establish an efficiency gain.

The same-process forward comparison completed in CI run **47869868258**: dense masked attention median 0.674 ms / p95 0.726 ms; vectorised local window median 0.762 ms / p95 0.794 ms at batch 32, length 64. The local kernel is about 13% slower at the median despite ~18.9× fewer estimated MACs. Keep dense attention as the current PyTorch CPU control; the local kernel is not an efficiency win on this host.

The first randomly initialised byte-level next-token baseline is now implemented in `training/models/byte_context_mlp.py`, with an end-to-end smoke experiment and CI tests. CI run **47870210897** has passed its training-engine tests and 300-step baseline smoke step; the full workflow is still running. Next: inspect the baseline metrics, then measure data efficiency, checkpoint size and CPU inference/memory. Treat it as a reference control, not the chosen architecture.


## 19. First from-scratch byte-model baseline — 2026-12-07
- Added `training/models/ByteContextMLP`, a 27,072-parameter fixed-context byte predictor initialised from random weights.
- Added an end-to-end smoke experiment using only an original synthetic repeated-sentence corpus. It must demonstrate held-out loss reduction, checkpoint save/reload and exact CPU inference-output equality.
- Added unit tests and a CI training step at 300 updates. CI run **47870210897** is pending at handoff time.
- This is a reference baseline to prove the first actual model can be trained through our pipeline. It is not a selected architecture, a capable language model or evidence of broad intelligence. Do not inflate claims from the synthetic corpus.
- Next after CI: inspect the baseline metrics. If loss reduction and checkpoint round-trip pass, establish a reproducible small-corpus benchmark with held-out generated sentence combinations and report data efficiency, model size, inference latency and memory. Then compare alternative original mechanisms under the same task and resource budget. Continue to protect production main.


## 20. Byte baseline validation and next generalisation test — 2026-12-07
- Full CI run **47870210897** completed successfully. The 300-step byte baseline reduced synthetic held-out cross-entropy from 5.56870 to 0.019677; parameter bytes 108,288; checkpoint bytes 344,021; checkpoint reload exact. Corpus: 87,360 bytes of original repeated synthetic sentences. These results prove a working training/checkpoint pipeline, not useful general language capability.
- Corrected a validation-method flaw: the engine previously sampled different held-out byte windows before and after training. It now snapshots and restores the evaluation sampler so the loss delta is measured on identical windows. A unit test captures both sampler states and asserts equality.
- Added a compositional generalisation diagnostic with disjoint combinations (409 training / 103 held-out) across shared subject, verb and object vocabularies. It runs on the same original randomly initialised byte model with a 32-byte context and reports held-out loss without assuming it must improve.
- CI run **47873239816** is validating this work. Check the latest branch run and inspect its logs before interpreting results.
- Next: inspect generalisation results. If the model fails to generalise, analyse per-position/per-byte errors and compare against simple statistical baselines; do not conceal failure by changing the split. Then benchmark inference latency, peak memory and training throughput under repeatable conditions. Keep the architecture unselected and production main untouched.


## 21. Compositional generalisation and inference measurement
- CI run **47873239816** passed end-to-end. The compositional test used 409 training combinations and 103 held-out subject–verb–object combinations, with shared component vocabulary. At 500 updates, validation cross-entropy moved **5.59812 → 0.39910**. This is encouraging recombination on a controlled synthetic grammar only; do not describe it as natural-language understanding.
- Recurrent/local attention sequence benchmark still shows a task-dependent trade-off. In this run, the 178-parameter recurrent control reached 100% on parity at length 64; local-window attention was about 51.39%. The gate matched parity but took roughly 2.3 s versus 1.33 s recurrent in this run.
- The same-process attention-kernel comparison varied across CI hosts: this run measured dense median 0.482 ms versus local 0.725 ms (local ~50% slower); prior run 47869868258 measured 0.674 versus 0.762 ms (~13% slower). Treat timing as host/runtime sensitive; local kernel is not accepted as an efficiency improvement.
- Added a repeatable CPU inference probe at context lengths 16 and 32: warmup, 500 single-example forward calls, median/p95 latency, parameter bytes and Linux process RSS deltas. CI run **47874085103** will provide initial host measurements. It is explicitly not an Android-device measurement.


## 22. First CPU inference/memory probe — 2026-12-07
- CI run **47874085103** passed the full workflow. Single-example forward latency on hosted Linux CPU: context 16 median 0.02675 ms / p95 0.04932 ms; context 32 median 0.02741 ms / p95 0.02995 ms, each after 100 warmups and 500 timed calls.
- FP32 parameter storage: 108,288 bytes at context 16; 141,568 bytes at context 32. Linux process RSS rose ~8.2 MiB after model construction and ~30.5 MiB after inference; the latter includes runtime/allocator overhead and is not model-only memory. These are host microbenchmarks, not phone performance claims.
- Added exact held-out next-byte accuracy to the compositional generalisation report so cross-entropy is not the only measure. Updated CI run **47874396726** is queued.
- Next: inspect accuracy and benchmark stability, then introduce a stronger non-repetitive, multi-pattern synthetic corpus and a simple n-gram/statistical control. Continue to keep the fixed-context MLP as a baseline only.
