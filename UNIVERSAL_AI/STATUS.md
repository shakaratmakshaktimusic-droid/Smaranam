# Universal On-Device Intelligence — Project Dashboard

**Current phase:** P0 — Spiritual source acquisition, provenance and rights-cleared knowledge corpus first; model research continues in parallel  
**Current status:** Three own-model candidates implemented; matched-budget quality comparison and isolated CPU inference benchmark are under CI  
**Last updated:** 2026-12-07  
**Development branch:** `research/universal-on-device-intelligence`

## North-star
A genuinely capable, unified, privacy-preserving, offline-capable on-device intelligence system that can perceive, reason, remember, learn safely, generate, and act across Android—designed around resource-constrained hardware and governed by Gaudiya Vaishnava principles.

**This is not a chatbot-only deliverable.** Read [PROJECT_MASTER.md](PROJECT_MASTER.md) before making changes.

## Non-negotiable constraints
- Offline-first; private user content remains on device.
- T0 legacy Android target around 4 GB RAM / 64 GB storage.
- Full multimodal scope: text, image, audio, video, live interaction, image generation/editing.
- Android-wide agentic operation within explicit platform permissions and safety boundaries.
- Governed memory and continual learning; no untrusted automatic weight/policy changes.
- Gaudiya Vaishnava alignment with verifiable source provenance.
- Measure quality, RAM, storage, latency, energy, thermal behaviour, privacy and reliability.
- Do not repeat Smaranam Enhanced: no chatbot façade, bloat, false claims or unverified features.
- Keep existing Smaranam app/main branch intact until a reviewed integration is justified.

## Completed
- [x] Recovered and consolidated the long-term project vision and constraints.
- [x] Verified GitHub access to the Smaranam repository.
- [x] Confirmed the repository has active application history; did not treat it as empty.
- [x] Created isolated branch `research/universal-on-device-intelligence`.
- [x] Established master vision, research plan, benchmark protocol, and this dashboard.
- [x] Recorded initial on-device LLM, efficient multimodal, continual-learning, LiteRT and Android platform findings.
- [x] Documented Android AccessibilityService, MediaProjection, foreground-service and background-execution boundaries.
- [x] Added first candidate matrix for language models, multimodal pathways, runtimes and architecture hypotheses.
- [x] Implemented controlled mechanism pilots: exact-result reuse versus recomputation; sparse/top-k versus dense updates; bounded LRU reuse with version invalidation; structured sparse-gradient tile computation. Synthetic results and limitations are recorded.

## In progress — P0
- [ ] Catalogue Vedabase/BBT works and purports by edition and verse; obtain explicit permissions for storage, indexing, transformation and training.
- [ ] Catalogue Amarendra Prabhu's verified classes, articles and archive recordings; preserve his attribution and relationship to HH Radha Govinda Dasa Goswami Maharaj.
- [ ] Catalogue Srila Gour Govinda Swami's Taptajivanam/Ananda Sambada audio, video, books and transcripts with recording-level provenance.
- [ ] Catalogue HH Radha Govind Das Goswami Maharaj's verified lectures with video IDs and timestamp-level references.
- [ ] Expand to other Vaishnava teachers one lineage/source collection at a time; do not flatten traditions.
- [ ] Build the first rights-reviewed source manifest and a source-aware retrieval prototype before any spiritual-corpus model training.
- [ ] Verify rights and authoritative editions for scripture text, every purport, Prabhupada archives and recorded material before ingestion.
- [ ] Build a compact verse–translation–purport source catalogue and staged lexical/concept retrieval prototype.
- [ ] Benchmark retrieval latency, RAM, index size, context size, attribution accuracy and battery cost before adding semantic/vector search.

- [ ] Build the first-priority Gaudiya Vaishnava spiritual knowledge corpus with authenticated Prabhupada sources, scriptures, lineage-aware Vaishnava materials and citation/provenance tests.
- [ ] Catalogue Premanand Maharaj's teachings separately in their Radhavallabh Sampradaya context; preserve comparisons without conflating traditions.
- [ ] Expand prior-art survey across efficient language, multimodal, audio/video, generation, agentic Android and continual learning.
- [ ] Build candidate architecture/runtime comparison matrix.
- [ ] Establish device-tier resource budgets using measured baselines.
- [ ] Define datasets, licensing and held-out evaluation suites.
- [ ] Produce architecture hypotheses and decision record with explicit evidence/trade-offs.
- [x] Create reproducible benchmark harness plan, validator, unit tests and CI workflow. Bounded-cache CI run 47859060577 passed; structured sparse-gradient workflow runs are being verified.

## Decisions
- Existing Smaranam application code is protected; universal-AI work lives in a dedicated branch and `UNIVERSAL_AI/` directory.
- No cloud inference integration by default. Gemini/Firebase AI is not to be integrated without explicit approval and verified configuration.
- No architecture/model/runtime is selected yet. Candidate technologies must be compared experimentally.
- Model-weight learning is not the default mechanism for day-to-day knowledge updates; retrieval and structured memory are evaluated separately.
- Android-wide operation must respect explicit user permission, MediaProjection consent, Android lifecycle and background-execution limits. The agent must never imply unrestricted system control.

## Risks / open research questions
- A complete high-quality multimodal system plus image generation on 4 GB RAM may exceed feasible compute, memory and energy budgets. Quantify per capability and define tiered graceful degradation without deleting the goal.
- Android-wide automation is constrained by platform security, permissions, app sandboxing and protected UI surfaces.
- Speech model footprint may be large even for relatively compact models; measure installed artifact size, not only parameter count.
- Training a competitive foundation model from scratch is not assumed feasible with current resources. The controlling direction is our own randomly initialised model and trained weights; third-party checkpoints are research references only unless the user separately approves an exception.
- World-first novelty is unproven; prior art and patent review required before any such claim.

## Lessons / guardrails
- Never call a chatbot a universal assistant.
- Never claim a feature is complete without evidence.
- Never add models/dependencies without resource accounting.
- Never silently upload prompts, screen contents, images, audio, memory or other personal data.
- Never replace existing app functionality with a mock or incomplete rewrite.
- Fix security, privacy, data-loss and build blockers immediately; group ordinary bug fixing into structured stabilization without abandoning continuous testing.

## Latest session handoff
**Next task:** Verify the matched MLP-versus-GRU CPU inference/generation run; then acquire only rights-cleared public-domain or project-authored documents and run the document-separated training pipeline. Build the Android inference prototype after a portable runtime is selected by evidence. No architecture is selected. Physical-device metrics remain pending.

## Session log
### 2026-12-07 — Foundation and first research scan
- Created the persistent project documentation on an isolated branch.
- Repository history showed the latest main commit was an Android CI workflow commit on 2026-12-06; repository is not empty. Main branch left untouched.
- Added [RESEARCH_LOG_2026-12-07.md](RESEARCH_LOG_2026-12-07.md) with cited literature and preliminary hypotheses.
- Added [ANDROID_PLATFORM_CONSTRAINTS.md](ANDROID_PLATFORM_CONSTRAINTS.md) with official Android permission and lifecycle constraints.
- Added [CANDIDATE_MATRIX.md](CANDIDATE_MATRIX.md) to compare model/runtime/architecture options without prematurely selecting a winner.
- No model architecture or runtime selected; no capability claimed implemented.


### 2026-12-07 — Unified architecture research
- Confirmed prior art for multimodal unification: Perceiver, ImageBind, OneLLM and Emu3. The field has already demonstrated shared latent representations and unified perception/generation; unification itself is not a novelty claim.
- Added `UNIFIED_ARCHITECTURE_BLUEPRINT.md` with shared system substrate, semantic workspace, conditional modality specialists, common reasoning core and specialized generation decoders.
- Added falsifiable A/B/C comparison: independent pipelines vs shared-core modular system vs native unified model.
- Key open question is now explicit: can the shared-core modular design improve the complete quality/resource frontier on constrained Android hardware?
- No architecture selected, model implemented, or device benchmark claimed.

## Updated handoff
**Next task:** Build the architecture-neutral benchmark result schema and minimal automated harness, then define identical multi-task traces and quality floors for A/B/C. Continue model/runtime/license verification in parallel. Do not choose a final architecture until the ablation evidence exists.


### 2026-12-07 — Resource feasibility assessment
- Added [RESOURCE_FEASIBILITY.md](RESOURCE_FEASIBILITY.md) assessing current research, GitHub/CI, open-model and Android-device resources.
- Decision: GO for shared architecture/software development and staged open-model experiments; NO-GO for frontier-scale pretraining or guarantees of full capability on every 4 GB legacy device.
- Explicitly separated CI/host evidence from physical Android evidence.
- Next: implement architecture-neutral benchmark schema and validation harness, then establish a compact text baseline. No model/device performance has been claimed.


### 2026-12-07 — On-device image-generation research
- Added [ON_DEVICE_IMAGE_GENERATION.md](ON_DEVICE_IMAGE_GENERATION.md).
- Verified prior-art evidence that mobile-native text-to-image is possible on premium phones: MobileDiffusion (520M parameters, reported ~0.5 s for 512px on premium devices) and SnapGen (372M parameters, reported ~1.4 s for 1024px on a mobile device). These are published results, not our own reproductions and not proof of 4 GB legacy-phone feasibility.
- Added quantization/distillation, latent generation, conditional loading, thermal scheduling and energy-per-accepted-image measurement strategy.
- No generator integrated, model selected or phone benchmark claimed.


### 2026-12-07 — Speed and negligible-overhead objective
- User clarified the central goal: very high capability with extremely low resource use and fast, ChatGPT-like perceived responsiveness; ordinary phone use should not be impaired.
- Added [PERFORMANCE_EFFICIENCY_CHARTER.md](PERFORMANCE_EFFICIENCY_CHARTER.md) and elevated responsiveness/resource efficiency into the master vision and benchmark protocol.
- Research references include MELT mobile benchmarking, EdgeLLM speculative decoding, CoordGen hardware scheduling, MNN-AECS adaptive core selection, SnapGen and NanoFLUX mobile image generation.
- Important engineering clarification: literal zero resource use is impossible; target is practically imperceptible idle overhead and low incremental cost while meeting quality, latency and thermal gates.
- Next: implement benchmark result schema with TTFT, inter-token latency, end-to-end latency, idle/peak memory, energy, thermal, UI jank and task-quality fields before model selection.


### 2026-12-07 — Performance/resource doctrine confirmed
- User clarified the central objective: very high capabilities with negligible practical resource use; responsiveness must feel immediate, not merely "eventually works locally".
- Updated the master vision with a non-negotiable performance and resource-efficiency doctrine.
- Updated benchmark protocol to measure time-to-first-useful-output, cold/warm and end-to-end latency, idle/peak RAM, storage, energy, temperature, foreground jank, and capability-switch overhead.
- Speed, quality and resource footprint must be accepted together. No model-size-only claims and no hiding load/preprocessing/decoder costs.


### 2026-12-07 — Research: how to achieve high speed with very low resource use
- Added [LOW_RESOURCE_HIGH_SPEED_RESEARCH.md](LOW_RESOURCE_HIGH_SPEED_RESEARCH.md), a practical synthesis of model, memory, runtime, scheduler, thermal and multimodal optimisation.
- Reviewed 2026 on-device LLM survey, MELT mobile benchmarking, mzCache (MobiCom 2026), TierKV preprint (2026), current LiteRT CompiledModel documentation, SnapGen and SnapGen++.
- Key conclusion: the dominant opportunity is whole-system co-design. Model compression alone is insufficient; memory bandwidth, cache/residency, accelerator kernels, preprocessing/data movement and thermal behaviour determine user-visible speed.
- Proposed fast path + deep path, deterministic tools, conditional specialist loading, adaptive compute and device-aware scheduling.
- Next: build measurement schema/harness and begin runtime/model baseline. No performance claims for our own system.



### 2026-12-07 — First-principles architecture and benchmark implementation
- Added `ARCHITECTURE_FROM_FIRST_PRINCIPLES.md`: compares native compact architecture families (deep-and-thin/shared embeddings/GQA, recurrent/state-space/hybrid, conditional depth, experts, latent bottlenecks and retrieval-backed memory) as hypotheses, not selected winners.
- Added machine-readable `benchmarks/result.schema.json` and a standard-library-only `validate_results.py` with unit tests. The record captures model/checkpoint identity, runtime/backend, device tier, workload, quality, privacy, latency, memory, energy, thermal and foreground-jank metrics. Missing measurements require explicit notes; synthetic/host/emulator/physical evidence are distinguished.
- Added GitHub Actions workflow `.github/workflows/universal-ai-benchmarks.yml` to run the validator unit tests on relevant changes.
- A first local validator test run exposed an incorrect test expectation (the physical-device fixture fails on missing RAM, not device identity); corrected the assertion. CI execution is pending; do not claim the GitHub workflow passed until its run is observed.
- No model weights were trained or downloaded. No physical Android performance was measured. No architecture/runtime winner selected. Production/main remains untouched.

**Next execution task:** verify the CI run, add a clearly synthetic example record and schema validation in CI, then identify reproducible compact checkpoints and licenses for controlled baseline comparison. Keep all paper-reported figures separate from our own measurements.

- Benchmark harness GitHub Actions run **47846275356** completed successfully; its `validate-harness` job and all steps, including `python -m unittest -v`, passed. This validates the harness tests only, not model performance.
- Verified official MobileLLM-R1 repository details: 140M/360M/950M text models, shared embeddings and substantial reported reasoning results. Its published training recipe requires large multi-GPU resources, and its official FAIR Noncommercial Research License blocks assuming product redistribution/use. Recorded it as research-only evidence, not a product model choice.


### 2026-12-07 — Permanent lightweight architecture and upgradeability rule
- User clarified that the system must not become resource-hungry when more hardware is available. Extra resources may improve speed/precision/quality within fixed budgets, but must not trigger larger default models or greater baseline residency.
- Elevated **permanently lightweight by design** to a hard architecture invariant in `PROJECT_MASTER.md`.
- Added stable, versioned contracts and a side-by-side validation/rollback process to `UNIFIED_ARCHITECTURE_BLUEPRINT.md`. Replaceable boundaries cover task protocol, model execution, tokenizer, modality I/O, memory, runtime, Android tools and policy/provenance.
- Reviewed 2026 MobileMoE research. It is a promising conditional-compute candidate, but active parameters hide total expert-bank storage; the S model card reports 272M active / 1.3B total and about 0.68 GB INT4 weights. It is recorded as an experiment candidate, not selected. T0 full-system memory must be measured.
- No larger model or expert bank has been selected or downloaded. No device performance claims made.


### 2026-12-07 — Stable contract implementation
- Additional research reviewed: MobileLLM-Flash (ACL Industry 2026) supports hardware-in-the-loop latency-guided model design with standard mobile runtime compatibility; MoSE (ICML 2026) explores nested-width experts. MoSE is not selected because this project forbids automatic model/resource expansion. These are recorded as research options only.
- Added stable contract documentation covering requests/results, model execution, tokenizers, modality processors, memory, runtime, Android actions and policy/provenance.
- Added a versioned module manifest schema declaring artifact identity, licence, compatibility, permissions, privacy and hard resource ceilings.
- Added upgrade acceptance tests covering behaviour, privacy, resource limits, rollback and compatibility.
- Added CI coverage for contract schema syntax. A first validation pass caught malformed JSON in the manifest schema; it was corrected and syntax tests were added. CI rerun pending.
- The initial schema checks are structural JSON parsing tests, not full JSON Schema Draft 2020-12 semantic validation. Full schema validator integration remains a follow-up.
- No model implementation, weights, or device benchmark has been claimed.


### 2026-12-07 — Request/result contracts and CI validation
- Added versioned JSON contracts for task requests and results, so model/runtime replacements can communicate without changing app-facing behaviour.
- Added contract-schema syntax tests to the existing GitHub Actions job. CI run **47847105773** passed after the first contract-schema implementation.
- Subsequent work added explicit request/result schemas and expanded tests; the module-manifest schema was checked and a missing object closure corrected. A fresh CI run for the latest commit is pending.
- JSON syntax checks are not full semantic JSON Schema validation; that is still required before relying on manifests for installation/security decisions.
- Current work remains architecture and engineering preparation. No model has been trained, selected for production, or physically benchmarked.


### 2026-12-07 — Clarified own-model direction
- User correctly clarified that existing models are inspiration/research references, not the intended final model selection.
- Added `OWN_MODEL_DEVELOPMENT.md`: staged path for designing and training our own model family, beginning with a tiny from-scratch proof and progressing through data, training, evaluation, mobile optimisation and multimodal components.
- Updated the master vision and candidate matrix to explicitly prohibit treating a third-party checkpoint as the final Smaranam brain.
- Compute reality is stated honestly: a tiny model can validate our pipeline now, but competitive general-purpose foundation training is beyond currently established compute/data resources. No false claim that the final model already exists.
- MobileLLM-Flash is useful as a research-method example: it jointly searches architecture/attention under measured mobile latency and uses inherited pretrained weights, so it is not itself a from-scratch training recipe. Its published speedups are paper results, not our device results. Source: https://aclanthology.org/2026.acl-industry.51.pdf


### 2026-12-07 — Corrected development direction: build our own model
- User clarified that the aim is original model/architecture development, not selecting an existing checkpoint and optimising it. This is now the controlling project rule.
- Updated OWN_MODEL_DEVELOPMENT.md: default path is random initialisation and training our own weights; no pretrained checkpoint is the foundation; teacher/distillation is not in the core path.
- Updated CANDIDATE_MATRIX.md: third-party models are prior-art references only; the first baseline is our own tiny from-scratch model. Runtime technologies are separate execution tools, not model choices.
- Added ORIGINAL_ARCHITECTURE_EXPLORATION.md with research ideas from gated linear attention, Titans, Mobile-O and Reminisce translated into experiments. None is selected or copied wholesale.
- Research suggests useful hypotheses: combine bounded precise short-term context with efficient recurrent state and explicit retrieval; investigate coarse-to-fine memory; test shared multimodal representations while retaining conditional modality pathways. These are hypotheses only.
- Next implementation target: a tiny byte-level next-token learner from random initialisation, followed by matched-budget architecture ablations. This validates our own training pipeline before attempting useful capability.
- Honest constraint: from-scratch training of a genuinely capable general-purpose model requires much more lawful data and accelerator compute than has yet been established. We will build and measure progressively and never describe a toy proof as the finished assistant.


### 2026-12-07 — Canonical project memory and workspace
- Created CANONICAL_DECISIONS_AND_HANDOFF.md as the durable project memory covering the complete vision, own-from-scratch model rule, permanent lightweight constraint, privacy, spiritual grounding, research method, development stages, working location and reporting rules.
- Linked the canonical record from PROJECT_MASTER.md.
- Current work location remains this repository's isolated research branch under UNIVERSAL_AI/. Nothing in this phase is being integrated into production Android app code; main remains protected.


### 2026-12-07 — Explicit anti-drift and training memory
- Canonical handoff now contains an explicit instruction never to drift back into selecting/integrating third-party pretrained models as the project's foundation.
- Recorded the agreed training sequence: inventory real compute, build our own reproducible training engine, train a tiny random-initialised proof, validate held-out learning/checkpoints/inference, then conduct matched-budget original architecture experiments and scale only when resources allow.
- Clarified GitHub stores code and records; actual training requires a separate available compute environment. Android is the deployment target, not necessarily the training machine.


### 2026-12-07 — First training infrastructure implemented
- Implemented an architecture-agnostic byte-level next-token training engine under UNIVERSAL_AI/training/. It accepts our own torch.nn.Module; it does not load, download or select a pretrained model.
- Added deterministic byte-corpus splitting with SHA-256 fingerprinting, batch sampling, held-out evaluation, AdamW optimisation, gradient clipping and atomic resumable checkpoints.
- Added a test-only toy fixture (explicitly NOT a selected architecture) to verify learning, held-out loss reduction, checkpoint save/reload and data reproducibility.
- Ran the tests in the available execution environment with PyTorch 2.10.0+cpu: 3 tests passed in 3.370 seconds. This is a host-side engineering test, not a user's-device benchmark or useful-model training run.
- Added CPU-only PyTorch dependency declaration and GitHub Actions steps to run the training tests. CI result for the newest commit is pending.
- Added compute inventory, dataset-card template and controlled experiment protocol. No real training corpus or user's hardware has been assumed.
- Next: verify CI, harden the training harness (including resumable RNG state and run-metadata integrity), then inventory available training hardware before any larger run. Architecture selection remains open.


### 2026-12-07 — Training engine hardening
- Added checkpointed train/evaluation sampler RNG states and resume support. Resume now checks that the corpus fingerprint and key training settings match before continuing; it refuses unsafe mismatches.
- Added a resume test that continues a saved 20-step run to step 35. Local test suite now passes 4/4 tests with PyTorch 2.10.0+cpu.
- The engine remains architecture-agnostic; its test fixture is not an architecture choice. The current next-byte interface is a small pipeline proof and may be extended after controlled architecture research.

- Verified the repository's actual package layout with the same CI working directory. Corrected the workflow to run tests from `UNIVERSAL_AI/`, where the `training` package resolves correctly; a fresh CI run will validate this correction.


### 2026-12-07 — Compute plan corrected to user's actual resources
- User reminded us that no laptop, desktop or separate GPU is available. Available resources are ChatGPT/tools/plugins, GitHub and the Vivo T4x phone (previously described as 8 GB RAM / 128 GB storage). This is now recorded; do not ask again as if unknown.
- Added COMPUTE_STRATEGY.md: use ChatGPT for research/code, GitHub for source/history, GitHub-hosted CPU Actions runners for bounded tiny from-scratch training/experiments, and Vivo T4x as eventual inference/thermal target. No paid compute, GPU access or private data upload is assumed.
- GitHub's current documentation states standard public-repository Linux runners have 4 CPU / 16 GB RAM / 14 GB SSD and are free/unlimited for public repos; private repo usage is quota/charge based. Exact repository visibility and remaining Actions allowance must be checked before scaling. This is CPU compute, not a GPU cluster.
- The latest Actions training test run is being monitored. It exposed an API mismatch in RNG checkpoint persistence; corrected the checkpoint save/load interface. A new run must confirm the fix before claiming CI success.


### 2026-12-07 — AI-directed cloud training proposal adopted for investigation
- User proposed cloud-based, AI-directed development/training: provide instructions, let AI systems plan and implement experiments, execute them in cloud resources, analyse results and iteratively improve our own model. Adopted as a core workflow direction.
- Clarified the distinction: agents automate research/code/experiment orchestration; numerical training on data still updates our own randomly initialised weights. Prompt instructions alone are not training.
- Added AI_DIRECTED_CLOUD_TRAINING_LOOP.md with planner/builder/reviewer/executor/analyst/archivist/gatekeeper roles, cloud resource tiers, safety controls, artifact/experiment records and implementation sequence.
- Research confirms free Colab may offer GPU/TPU but availability and limits are dynamic and not guaranteed; GitHub standard runners are CPU. Therefore opportunistic Colab acceleration may be tested if available, but cannot be treated as reliable guaranteed compute. No paid account or billing without user approval.
- Next work: first fix and verify training CI, then build a structured experiment specification and bounded cloud job runner. Keep own-model-from-scratch and permanent-lightweight decisions unchanged.


### 2026-12-07 — Training CI verified; AI-directed experiment specifications started
- GitHub Actions run 47850532425 completed successfully after fixing checkpoint persistence. The benchmark validator and all four from-scratch training engine tests passed on GitHub-hosted CPU. This is CI infrastructure validation, not evidence of a capable model.
- Added the first bounded experiment specification schema, strict Python validator, example tiny-model experiment and tests. AI-generated experiment requests are limited to a reviewed entrypoint allowlist, bounded runtime/steps/RAM/disk, approved metrics, no network access and mandatory human approval.
- Expanded CI to test these experiment specifications. A general autonomous job executor is deliberately not enabled yet; it requires sandboxing, timeout enforcement and artifact integrity controls first.
- Next: add a deterministic toy experiment entrypoint and bounded runner, then have the planner create a spec, validator approve it, GitHub Actions execute it, and analyst summarize the result. Free GPU/TPU sessions remain optional experiments only.


### 2026-12-07 — Spiritual foundation established as first-priority knowledge layer
- User clarified that the assistant should first learn Gaudiya Vaishnava principles and teachings, especially Srila Prabhupada's authenticated works, scriptures, ISKCON materials, other Vaishnava acharyas and relevant recorded teachings.
- Added [SPIRITUAL_FOUNDATION_AND_KNOWLEDGE_CORPUS.md](SPIRITUAL_FOUNDATION_AND_KNOWLEDGE_CORPUS.md), covering source hierarchy, provenance, video/audio rights, lineage distinctions, retrieval-first reasoning and acceptance criteria.
- Added the spiritual-foundation requirement to the canonical handoff and master vision.
- Premanand Maharaj's teachings will be included respectfully but attributed to the Radhavallabh Sampradaya context, not automatically merged with ISKCON/Prabhupada's presentation of Gaudiya siddhanta.
- This is a documented plan only: no corpus has yet been bulk-acquired or ingested, and no spiritual model training is claimed.
- Next: build a source register and begin with verifiable primary texts and Prabhupada's authenticated works; then add recorded teachings with timestamp-level citations and rights checks.

### 2026-12-07 — Efficiency-first spiritual knowledge milestone
- Expanded the spiritual foundation specification with an efficiency-first, purport-aware design: compact canonical records; cold archive vs active index; staged exact/lexical, concept-graph and optional semantic retrieval; selective context expansion; bounded cache; incremental packs; and no continuous background indexing.
- Explicitly requires complete Prabhupada purports to remain retrievable and linked to their exact verse and edition. Paragraph indexing may improve precision, but must not remove surrounding context or change meaning.
- Added `spiritual/SOURCE_REGISTER.md` with source leads for BBT publications, Bhaktivedanta Archives documents/audio, Vedabase, ISKCON materials and Bhajan Marg. Every source remains rights-pending until item-specific permissions are verified; no bulk acquisition or training is authorised by the register.
- Added `spiritual/source-record.schema.json` to preserve author/speaker, tradition, edition, locator, distinct verse/translation/purport/commentary segments, provenance, rights and verification status.
- Research inspiration reviewed: MobileRAG (partitioned on-device retrieval and selective content reduction), EdgeVDB (compact embedded retrieval), MiniRFANN (disk-resident compressed search), and Google AI Edge on-device RAG. None is selected as a dependency; reported results are not our own benchmarks.
- No corpus has yet been acquired or indexed. No rights clearance, model training or phone benchmark is claimed.
- Next implementation: create schema validation tests and a tiny synthetic scripture-like fixture (no copyrighted text) to prove verse/purport linking, exact source retrieval, staged retrieval and resource measurement before adding real source material.



### 2026-12-07 — First-principles research programme reopened
- User clarified that the central unknown is not the goal or efficiency target, but the method: the underlying way intelligence is represented, learned, remembered, reasoned and computed must be researched from the foundations rather than derived from conventional AI templates.
- Added [FIRST_PRINCIPLES_INTELLIGENCE_RESEARCH.md](FIRST_PRINCIPLES_INTELLIGENCE_RESEARCH.md), defining cross-disciplinary research domains, falsifiable hypotheses, a staged experimental method, total-lifetime resource accounting, mandatory counterexamples and architecture-selection gates.
- The programme explicitly does not select a Transformer, SSM, spiking, neuromorphic, hyperdimensional, symbolic, biological or hybrid design in advance.
- Initial literature scan identified computational reuse/memory, learning/update energy, alternative representations and hardware overhead as important lines of inquiry. These are research leads, not conclusions.
- Important caution: brain-inspired/event-driven designs are not automatically efficient on conventional mobile hardware; implementation memory, routing and event-processing overhead must be measured.
- No architecture decision, new model, training result or physical-device performance claim has been made.
- Next: build a primary-source research matrix and mechanism-level experiments that can falsify candidate principles before integrating them.


### 2026-12-07 — Research-to-implementation master plan created
- Completed a deeper cross-disciplinary research pass covering algorithmic information/MDL and computability, resource-rational cognition and computational reuse, local learning/credit assignment, continual learning, HDC/VSA, spiking/neuromorphic and reservoir computation, causal/world models, program induction/neural algorithmic reasoning, and mobile hardware/data movement.
- Critical negative findings preserved: Forward-Forward's original paper reports slower learning and weaker performance on several tested toy problems; predictive coding's theoretical/locality advantages do not establish an end-to-end efficiency win; SNN sparsity estimates can overstate actual hardware energy gains; AIXI/Solomonoff universal induction is not directly computable.
- Added [RESEARCH_TO_IMPLEMENTATION_MASTER_PLAN.md](RESEARCH_TO_IMPLEMENTATION_MASTER_PLAN.md), a 50 KB implementation and ChatGPT handoff document with evidence synthesis, constraints, falsifiable hypotheses, mechanism experiments, benchmark design, decision gates and next work packages.
- Explicitly corrected older pretrained-checkpoint/teacher-distillation suggestions: no pretrained weights as project foundation and no teacher/distillation without explicit user approval. Prior architecture matrices are research history, not design constraints.
- No final architecture selected, no model trained, and no physical Android benchmark performed.
- Next: create a source-by-source evidence matrix and identify the first two highest-information, low-cost mechanism experiments before implementation.


### 2026-12-07 — Modern AI limitations and efficient learning research added
- Added Section 14 to the master plan: systematic failure analysis of modern AI, with limitations covering hallucination, reasoning/generalisation, memorisation, data efficiency, continual learning, context, retrieval, calibration, causality, multilingual/multimodal alignment, security, benchmark contamination and evaluation.
- Added research-backed learning principles: task-aware data selection, adaptive curricula, verified synthetic tasks, compositional learning, learning-progress allocation, retention, sparse updates and early detection of memorisation.
- Added experiments E9–E14 for data value, memorisation vs rule discovery, verified self-generated learning, continual learning under bounded memory, calibration/abstention and contamination-resistant evaluation.
- Important qualification: proprietary ChatGPT/Gemini training details are not fully public; do not invent internal details. Study public evidence and independently reproduce observed failure modes.
- Key research warning: intuitively "high-quality" dataset filtering can hurt; model-aware selection showed gains in its evaluated settings. Curriculum-learning results are task-specific. Grokking shows training loss can precede generalisation. Public benchmarks may be contaminated.
- No learning method or architecture selected. All proposed methods remain hypotheses requiring equal-budget ablations.


### 2026-12-07 — First mechanism experiment pilots
- Added reproducible CPU probes for exact-result memoization versus recomputation and top-k sparse versus dense parameter updates.
- Reuse probe: observed 2.20× and 10.12× median speedups at 50% and 90% cache-hit rates in a deterministic synthetic workload; no benefit at zero hits. Cache object-size estimates were recorded.
- Sparse-update probe: on a 10%-sparse synthetic linear target, 10% updates retained similar validation MSE while reducing counted update writes by about 90%; quality degraded as target density increased. No consistent elapsed-time gain appeared because gradients remained dense and top-k selection added overhead.
- Added unit tests and raw machine-readable summary. These are host-only synthetic mechanism results, not AI capability or Android performance evidence.
- Next: test bounded cache eviction and more realistic structured sparse updates; then compare tiny from-scratch sequence mechanisms under identical task and resource budgets.


### 2026-12-07 — Efficiency-first bounded reuse experiment
- Added `experiments/bounded_cache_reuse.py`: capacity-limited LRU cache with explicit source-version invalidation, stable/hot-set, over-capacity and changing-version traces.
- Added correctness tests for zero-capacity recomputation, capacity bounds, LRU eviction, stale-version invalidation and cached/uncached output equivalence.
- Added `experiments/BOUNDED_CACHE_EXPERIMENT.md` with reproduction steps and evidence limits.
- The experiment reports hit rate, evictions, invalidations, payload-byte estimates and elapsed time. It does not claim model speedup, physical RAM savings, energy savings or Android performance.
- GitHub Actions run triggered by the branch push; the dedicated benchmark workflow result has not yet been verified.
- Efficiency is now the first gate for every architecture/mechanism candidate: capability quality must be evaluated jointly with latency, memory, storage, energy, thermal impact and foreground responsiveness. No feature or model gets a pass from capability alone.

## Updated handoff
**Next task:** verify the new CI run; then design a structured sparse-update experiment that avoids computing a full dense gradient, compare it with dense and element-wise top-k updates at matched quality and total compute. After that, compare at least two tiny randomly initialised sequence-learning mechanisms on identical held-out tasks and fixed resource budgets. No architecture is selected; no physical-device performance is claimed.


### 2026-12-07 — Bounded reuse verification and structured sparse-gradient study
- Bounded-cache implementation and correctness tests were added: fixed entry capacity, LRU eviction, source-version invalidation, recomputation-only mode and cached/uncached checksum equivalence.
- The first CI attempt exposed a test assertion referencing a field not returned by the trace runner. The assertion was corrected to compare checksums directly. CI run **47859060577** then completed successfully.
- Added `experiments/structured_sparse_updates.py` to compare dense SGD, element-wise top-k updates, and sampled structured-block updates. Unlike element top-k, the block method computes only selected gradient tiles, so it directly tests whether gradient work can be reduced.
- All methods still use dense forward prediction/residual calculation. Structured tile selection is random and fixed-block; it is not a learned or generally intelligent selection policy.
- Added correctness tests for reduced gradient element counts and deterministic seeded behaviour, plus a CI benchmark step that prints validation MSE, gradient-compute fraction, write fraction and host time for each condition.
- The structured sparse-gradient benchmark is synthetic CPU evidence only. CI run 47860488297 completed successfully, including the full benchmark. It cannot establish end-to-end speed, energy savings, Android efficiency or general learning ability.
- No architecture is selected. Next compare original sequence-learning mechanisms under identical tasks, random initialisation, matched parameter/compute budgets and held-out evaluation.


### CI verification update — 2026-12-07
- CI run **47860488297** passed all validator, training-engine, mechanism tests and the complete structured sparse-gradient benchmark.
- A later cleanup run **47860534194** also passed after changing the benchmark script to write results without dumping the full JSON to the log.
- Structured sparse-gradient negative findings and the measured quality/runtime trade-offs are documented in `experiments/STRUCTURED_SPARSE_EXPERIMENT.md`.


### 2026-12-07 — Sequence mechanism comparison started
- Added a from-random-initialisation comparison between a compact recurrent state update and a fixed-window attention mechanism.
- Both contain exactly 178 trainable parameters and share data exposure, optimiser, batch size and update count per seed.
- Tasks: local XOR and running parity; train length 24, evaluate lengths 24 and 64.
- Initial 180-step CI run **47860981571** passed. Recurrent state reached 100% local-XOR accuracy; local attention reached about 76%. Neither learned running parity (about 52% at length 64).
- The result is inconclusive for long-range state learning. Increased the matched training budget to 600 updates; rerun **47861279339** is pending.
- Do not interpret the toy results as a model architecture selection or evidence of language/reasoning capability.


### Sequence mechanism CI result — 2026-12-07
- CI run **47861279339** passed the complete workflow, including the 600-step sequence comparison.
- At 178 parameters per model, the recurrent state mechanism reached 100% held-out accuracy on both local XOR and running parity at lengths 24 and 64.
- Local-window attention reached 97.36% / 98.96% on local XOR but 53.87% / 51.39% on running parity. Its eight-token window cannot access the full prefix needed for parity.
- Median training time was about 1.0 s recurrent versus 0.51 s local attention on GitHub CPU. This is an implementation-specific host timing, not Android efficiency evidence.
- Keep both as research controls: recurrence preserved long-range state; local attention was faster and strong on local structure. Extend task families, noise, delayed dependencies and seeds before any architecture decision.


### 2026-12-07 — Corrected delayed-recall results and gated-state experiment
- Expanded the sequence suite to local XOR, running parity, delayed copy at 4 steps and delayed copy at 12 steps.
- Corrected evaluation to exclude undefined zero-prefix targets from delayed-copy active accuracy. CI run **47866777597** passed all validator, training, mechanism, sparse-gradient and four-task sequence benchmark steps.
- Active delayed-copy accuracy at length 64: plain recurrent state 1.0000 for delay 4 and 0.6445 for delay 12; local attention 0.9953 for delay 4 and 0.4989 for delay 12. The long-delay recurrent result is not robust enough to claim reliable recall.
- Added a gated recurrent state model with 8 hidden units and exactly 178 parameters, matching the 11-unit plain recurrent model and local attention. Added shape/finite-output and parameter-count tests.
- Three-mechanism, four-task, three-seed CI run **47868290125** passed. The gated cell did not improve long-delay recall and trained substantially slower than plain recurrence; it is retained as a negative control, not a preferred mechanism. Next: implement and test a true sliding-window attention kernel against the dense masked reference. No architecture decision is made.


### 2026-12-07 — Sliding-window attention implementation
- Added a vectorised indexed-window attention kernel and retained the dense masked implementation as a reference.
- Added output-equivalence tests at lengths 1, 7, 8, 9, 17 and 64. Added an analytical MAC estimate for the actual fixed-width gather implementation.
- CI run **47869250475** passed all benchmark validator, training-engine, mechanism, structured sparse-gradient and sequence benchmark steps.
- At length 64, estimated MACs fall from 304,896 (dense masked) to 16,128 (local window). This is a mathematical estimate, not measured energy or latency.
- Host training time for local attention was about 1.0–1.04 s per task/seed, versus about 0.42 s for dense attention in a prior run. Because these are separate CI runs, this is only a warning signal, not a controlled A/B. The local kernel is not yet accepted as faster.
- Next: perform same-process dense-versus-local forward/training timing, then move focus to the first real from-scratch byte-level language-model baseline. No architecture selection.


### 2026-12-07 — First own-model training baseline implemented
- Added `training.models.ByteContextMLP`: a 27,072-parameter fixed-context byte predictor with random initialisation and no pretrained weights.
- Added `training.smoke_experiment` to train on a tiny original synthetic corpus, verify held-out loss reduction, save/reload the checkpoint, and check exact CPU inference-output equality.
- Added model and end-to-end smoke tests, plus a CI step that runs a 300-update training proof. This is a reference baseline only, not the chosen architecture or a capable general-purpose language model.
- Commit **428f65c51f58ee8aa6e905ed2a4884ff66e7b2ab**; CI run **47870210897** is in progress.
- Same-process dense-versus-local attention timing completed in CI run **47869868258**: at batch 32 / length 64, dense median was 0.674 ms and local median 0.762 ms. The local kernel was about 13% slower despite ~18.9× fewer estimated MACs, so it is not accepted as an efficiency win. The byte-model baseline CI run **47870210897** has passed its training tests and 300-step smoke step; the full workflow is still running.


### 2026-12-07 — Baseline validation and generalisation work
- CI run **47870210897** completed successfully: all 5 benchmark-validator tests, 12 training/experiment-spec tests, 15 mechanism tests, the sparse-gradient benchmark and the matched-budget sequence benchmark passed.
- The 300-step ByteContextMLP smoke run reduced validation cross-entropy from **5.56870** to **0.019677** on the original repeated-sentence synthetic corpus. It used 27,072 parameters (108,288 FP32 parameter bytes); checkpoint size was 344,021 bytes; exact checkpoint reload and CPU output-shape checks passed. This is pipeline proof only.
- Audit found that before/after validation losses were sampled from different random validation windows. The training engine now restores the evaluation sampler state before the second measurement, so both losses use exactly the same held-out windows. A regression test checks this invariant.
- Added a disjoint compositional split: 409 training and 103 held-out subject–verb–object combinations; all individual components occur in both partitions. This tests recombination beyond repeated sentence memorisation, while remaining a synthetic diagnostic.
- Latest CI run **47873239816** is validating the compositional experiment and fixed-window evaluation. Physical Android performance remains unmeasured. No architecture is selected.


### Compositional generalisation result — CI run 47873239816
- Full benchmark workflow passed, including the held-out composition run, all unit tests, structured sparse-gradient benchmark and sequence comparison.
- On 409 training and 103 unseen subject–verb–object combinations (all component words represented in both partitions), ByteContextMLP validation cross-entropy fell from **5.59812** to **0.39910** over 500 updates.
- This is evidence of non-trivial recombination in a controlled templated corpus, but not natural-language understanding, robust reasoning or broad generalisation. The model has a 32-byte fixed context and 35,392 parameters.
- The training engine's before/after validation measurement now reuses identical sampled validation windows; a regression test verifies the sampler state is identical.
- Added training/inference_benchmark.py to measure batch-1 CPU latency, p95, throughput proxy, parameter bytes and process RSS deltas at context lengths 16 and 32. CI run **47874085103** is pending.


### CPU inference and memory baseline — CI run 47874085103
- Full workflow passed, including inference probes, model/training tests, mechanism tests, sparse-gradient benchmark and sequence benchmark.
- Single-example ByteContextMLP CPU forward: context 16, 27,072 parameters, median **0.02675 ms**, p95 **0.04932 ms**; context 32, 35,392 parameters, median **0.02741 ms**, p95 **0.02995 ms**. These are hosted Linux CI measurements, not Android estimates.
- Linux process RSS increased about **8.2 MiB** immediately after model construction, but about **30.5 MiB** after inference; this includes PyTorch/runtime/allocator effects and must not be attributed to model weights alone. Parameter storage itself is 108,288 bytes (context 16) and 141,568 bytes (context 32) in FP32.
- Added held-out next-byte accuracy reporting to the compositional experiment. The updated run **47874396726** is queued; use it to report this additional quality metric.


### 2026-12-07 — First recurrent language-model candidate started
- Implemented `training/models/byte_gru_lm.py`: a compact, randomly initialised byte-level GRU language model. It consumes a byte context, maintains recurrent hidden state across that context, predicts the next byte and supports autoregressive generation.
- Added an end-to-end experiment using the same 409/103 compositional split as the MLP baseline, with checkpoint save/reload equality and a generation smoke check.
- Added model shape, generation and training tests. CI run **47888893690** is installing the CPU PyTorch dependency; model tests and the 800-step training experiment have not run yet.
- Commit **00baf94df9c5e7973b1366d0392ec6cc63d7933a**. This is the first actual recurrent language-model candidate, not a selected final architecture. Next compare it against the MLP baseline on the same held-out task, parameter/compute budget, generation quality, CPU latency and memory.


### 2026-12-07 — First recurrent model verified; matched efficiency benchmark added
- CI run **47888893690** completed successfully. All model/training tests passed, including GRU forward shape, autoregressive generation, invalid-temperature handling, end-to-end training and exact checkpoint reload.
- The randomly initialised 36,480-parameter ByteGRULanguageModel completed 800 updates on the 409/103 synthetic compositional split. Validation loss fell from **5.57516** to **0.37492**; full-window held-out cross-entropy was **0.34663**, with next-byte accuracy **89.77%**.
- The matched MLP experiment reached validation loss **0.39910** with 35,392 parameters. The GRU's modest numerical advantage is not enough to establish a meaningful capability win; task is synthetic and the training configurations are not yet fully matched. Neither model is selected.
- Replaced the MLP-only microbenchmark with a same-process, one-thread, batch-one comparison of MLP and GRU at context 32. It measures forward median/p95 and 32-byte autoregressive generation median/p95 and throughput proxy. Model parameter storage is reported separately from runtime RAM.
- Updated CI to run this comparison. New workflow result will be inspected before accepting any efficiency claim.
- Host measurements are not Android measurements. No Android runtime, low-end device latency, PSS, energy or thermal result has been established.
- Next: verify the matched benchmark, then move beyond synthetic templated text to a licensed, document-separated corpus and evaluate held-out language modelling. Build an Android inference prototype only after selecting a portable runtime based on measured model compatibility and device-tier constraints.


### 2026-12-07 — Batched implementation package (12 work items)
1. Replaced the single-model CPU probe with a matched MLP/GRU batch-one forward and autoregressive generation benchmark.
2. Added median and p95 forward latency reporting.
3. Added median and p95 32-byte generation latency and generated-bytes/second.
4. Reported model-only FP32 parameter storage separately from runtime RAM.
5. Added model byte-ID dtype and 0–255 range validation.
6. Added generation validation for non-finite temperatures, invalid byte IDs and invalid generation lengths.
7. Documented the current left-zero-padding convention and its limitation (byte zero is also a valid byte; a dedicated BOS convention remains future work).
8. Added whole-document train/validation splitting with a corpus fingerprint.
9. Added an offline local corpus manifest loader with explicit rights/provenance attestation.
10. Added path-traversal, duplicate-ID, invalid UTF-8, document-count, per-file and total-byte safeguards.
11. Added stable SHA-256 document-ID partitioning so complete documents are held out rather than randomly splitting neighbouring text windows.
12. Added a from-scratch GRU training CLI for locally supplied corpora, with full-window held-out cross-entropy and accuracy.
13. Added unit tests for corpus ingestion, document partitioning, model input validation, benchmark output and end-to-end manifest training.
14. Added a manifest schema and corpus usage/rights instructions. No third-party text has been added or ingested.
- CI now checks the two corpus CLI interfaces in addition to discovering and running all training tests.
- This package is committed to the isolated research branch. Tests on the new package are pending the new CI run; no Android-device performance is claimed.
- Rights labels are an explicit human attestation, not automated legal verification. Only add source material after checking the exact edition/translation and applicable rights.


### 2026-12-07 — Follow-up efficiency and runtime-memory hardening
- Removed per-forward tensor range reductions from the GRU hot path. They forced scalar synchronisation on accelerator devices; the embedding performs its native bounds check instead. Explicit prompt validation remains at generation boundaries.
- Kept dtype validation in the forward contract and added tests for non-integer inputs, out-of-range indices, invalid prompts and non-finite sampling temperatures.
- Extended the matched model benchmark with process RSS before construction, after construction and after inference, plus peak RSS. These are explicitly labelled host-process/runtime measurements, not model-only RAM or Android PSS.
- Added an efficiency regression guard: do not add repeated host/device synchronisation or tensor scans to the inference hot path without measured justification.
- This is a separate follow-up package; its CI result is pending.


### 2026-12-07 — Android runtime compatibility audit
- Inspected the actual Android project rather than assuming a new runtime is needed: the app already targets minSdk 24 and declares LiteRT 2.3.0, using the Kotlin CompiledModel API with CPU execution in its visual pipeline.
- Existing app assets include three vision models totalling **11,519,463 bytes (~11.52 MB decimal)**. These are existing visual-protection models, not the new language model; no APK asset or app dependency was changed.
- A local PyTorch 2.10.0+cpu smoke test successfully captured a small GRU with torch.export. This does not prove LiteRT conversion.
- Official LiteRT Torch documentation describes PyTorch conversion as Beta and its separate GenAI authoring API as Alpha. The converter package is not installed in this environment; no GRU .tflite file or Android performance claim is made.
- Added ANDROID_LITERT_DEPLOYMENT.md with conversion, parity, compatibility, device benchmark and APK-size acceptance gates. Added a CI test for torch.export graph capture and output parity.
- Decision: do not add a second inference runtime, upgrade LiteRT, or bundle a language model until converter and physical-device tests establish a net quality/resource benefit.


### 2026-12-07 — First model comparison and third candidate started
- The complete benchmark workflow for commit **4c18694a9053a4e98da34ea00f4d68e997de8871** passed, including all 30 then-current training tests, corpus CLI checks, both training experiments, the MLP/GRU benchmark, all mechanism tests and sequence benchmarks.
- Same-process hosted Linux CPU comparison at context 32 (batch one) showed MLP median forward **0.0319 ms** and 32-byte generation **1.44 ms**; GRU median forward **0.393 ms** and generation **13.06 ms**. GRU was roughly 12.3× slower for forward and 9.1× slower for this generation probe despite a similar parameter count. These are one-run host diagnostics, not Android results; repeated measurements and the hot-path validation removal are being rechecked.
- This is an important negative result: the GRU is not accepted as the efficient default merely because its synthetic validation loss was slightly lower.
- Added a third randomly initialised candidate, ByteConvLanguageModel, using two causal temporal convolution layers. Added shape, causality, generation and training tests; the shared benchmark now compares MLP, GRU and causal convolution under one protocol.
- CI now trains the convolution candidate and benchmarks all three models. No architecture selected.


### 2026-12-07 — Recurrent hot-path recheck and isolated memory measurement
- CI run **47891022372** passed the full workflow through the mechanism and sequence benchmark steps; the 31 training tests passed, including corpus-ingestion and GRU input-validation coverage.
- After removing per-forward tensor range reductions, the same-process CPU probe still showed the GRU slower than MLP: MLP forward **0.0506 ms**, generation **2.57 ms**; GRU forward **0.4575 ms**, generation **15.43 ms**. The GRU remains a research candidate, not the default.
- Audit of RSS results found that sequential models in one Python process contaminate each other's allocator baseline. Reworked the benchmark to launch one fresh Python process per candidate so each RSS delta is measured from a clean interpreter/runtime baseline.
- This improves memory-measurement isolation but does not make Linux RSS an Android PSS measurement. The new benchmark result is pending CI.


### 2026-12-07 — Optional real LiteRT conversion probe prepared
- Added a manual-only GitHub Actions workflow using isolated litert-torch 0.10.0. It converts the GRU and causal-convolution models, checks numerical output parity against PyTorch, and publishes short-lived .tflite artifacts for inspection.
- Added a standalone conversion script; the converter is not added to the normal training requirements or Android app dependencies.
- Updated the Android deployment note with converter version, beta status, compatibility gates and the no-APK-bundling rule.
- The workflow is manual-only and has not yet been run. No LiteRT model export or Android runtime success is claimed.


### 2026-12-07 — Causal-convolution candidate passed CI
- CI run **47891631089** completed successfully with **37 training tests**, including causal-padding invariance, generation, and end-to-end convolution-model training; all benchmark-validator and mechanism tests passed.
- The causal-convolution candidate trained for 800 updates on the same 409/103 held-out synthetic combinations. It used **18,240 parameters** (72,960 FP32 bytes), reached full-window validation cross-entropy **0.25555** and next-byte accuracy **90.71%**.
- The GRU reached full-window cross-entropy **0.34663** and accuracy **89.77%** at 36,480 parameters. The convolution candidate is smaller and better on this synthetic diagnostic, but quality is not yet a fair architecture ranking because training configs and update budgets differ from the original MLP experiment.
- The one-run CPU inference comparison at context 32: MLP **0.0181 ms** forward / **0.804 ms** per 32 generated bytes; GRU **0.2238 ms** / **7.407 ms**; causal convolution **0.0392 ms** / **1.499 ms**. MLP was fastest; convolution was intermediate; GRU was slowest. Hosted Linux only, not Android.
- Added a controlled three-model comparison experiment to give MLP, GRU and convolution identical corpus bytes, context, batch size, AdamW learning rate, seed and update count. This is the next quality decision gate.


### 2026-12-07 — Isolated-process model benchmark passed
- CI run **47891776097** completed successfully, including **37 training tests**, model training, three-candidate CPU benchmark, mechanism tests and the sequence benchmark.
- One fresh Python process per model at context 32 / batch one measured:
  - MLP (35,392 parameters): forward **0.0511 ms**; 32-byte greedy generation **2.60 ms**; FP32 weights **141,568 bytes**.
  - GRU (36,480 parameters): forward **0.4743 ms**; generation **15.91 ms**; FP32 weights **145,920 bytes**.
  - Causal convolution (18,240 parameters): forward **0.1335 ms**; generation **5.24 ms**; FP32 weights **72,960 bytes**.
- On this hosted CPU run, convolution used about half the MLP parameter storage and was faster than GRU, but was still about 2.6× slower than MLP in forward and 2.0× slower in generation. GRU was about 9.3× slower in forward and 6.1× slower in generation than MLP.
- Process RSS deltas after model construction were ~8.4 MiB for all three; after inference they were ~28.5–35.6 MiB. These include the Python/PyTorch runtime and allocator; they are not model-only RAM or Android PSS.
- Results are hosted Linux diagnostics only. No Android speed, RAM, battery, thermal or NPU result is claimed.
- A matched-budget experiment now trains all three on the same corpus split, context, batch, optimiser, learning rate, random seed and update count. Its CI result is pending before quality ranking.


## 2026-12-08 — Original Smaranam architecture started

The previous MLP, GRU and causal-convolution candidates are now explicitly treated as reference controls only. The project has started its first original architecture: **Smaranam Adaptive Associative Field (SAAF) v0.1**.

### Ten-plus implementation tasks completed in this batch
1. Defined the SAAF computational state: predictive state vector plus a per-window bank of associative memory cells.
2. Defined learned event codes for raw byte inputs, without importing pretrained embeddings or weights.
3. Defined trainable associative address keys for memory-cell selection.
4. Implemented content-addressed memory reads using the model's own address field.
5. Implemented a novelty signal from event-versus-recall residual magnitude.
6. Implemented novelty-gated memory writes with learned write strength.
7. Implemented a predictive state update with learned retention and state/read/write fields.
8. Implemented next-byte prediction directly from the resulting field state.
9. Added a from-random-initialisation training experiment using the existing project training engine.
10. Added tests for output shape, finite values, input contracts and context-local memory reset.
11. Added tests proving separate batch examples do not share transient memory state.
12. Added explicit parameter-count and FP32 storage reporting.
13. Added a formal architecture document with equations, scope and next research gates.
14. Integrated SAAF into the candidate inference benchmark.
15. Integrated SAAF into the equal-budget multi-model quality comparison.
16. Added a CI training step for the original architecture and extended the CI tests.

**Important:** SAAF is an original project-defined architecture and code implementation, not a claim of globally unprecedented mathematics. Its current memory resets per context window; it is not yet persistent long-term memory or continual learning. No natural-language intelligence, reasoning, Android speed or low-end-device suitability is claimed before measured tests.


### 2026-12-08 — SAAF streaming state and ablation controls
- Refined SAAF to a compact default width of 32 and 8 memory cells: **19,716 trainable parameters / 78,864 FP32 weight bytes**. This is model-weight storage only, not runtime RAM.
- Added an explicit stream state object and one-event step API. Inference can now carry predictive state and associative memory forward without reprocessing the entire input prompt.
- Added a streaming generation path which consumes the prompt once and then updates state one generated byte at a time.
- Added independent per-stream memory tests, sequential-step versus full-window parity tests, streaming generation tests, and gradient-flow coverage.
- Added operational ablation switches for associative memory and novelty gating, plus a three-variant ablation experiment on an identical synthetic split and training budget.
- Added a SAAF torch.export parity test and CI steps for the original model and ablations.
- The matched comparison now includes SAAF against the three baseline controls. The quality and inference runs are pending; no result is being assumed.


### 2026-12-08 — Streaming generation and bounded-memory prototype
- SAAF now exposes an explicit one-byte state transition API and carries its associative memory across a stream. The generation method consumes the prompt once, then advances state incrementally.
- Added full-window versus repeated-step numerical parity tests and independent batch-memory isolation tests.
- Added a separate bounded vector-only long-term memory prototype: fixed capacity, similarity merges, confidence decay, age-aware replacement, state_dict persistence and explicit clearing. It stores no raw text and is not yet wired into SAAF inference or weight updates.
- Added tests for memory capacity, merges, replacement, decay, clearing, validation and persistence.
- Extended the CPU benchmark to measure SAAF's streaming generation separately from its repeated-window baseline.
- The long-term memory module is a prototype only. Consent, encryption at rest, user deletion/export, poisoning resistance and privacy tests are required before it can hold user data.


### 2026-12-08 — First complete SAAF CI run: passed, quality gate not passed
- Full workflow **47893859551** completed successfully. It ran **51 unit tests**, trained the original SAAF, completed the equal-budget four-model comparison, completed three SAAF memory ablations, and passed the inference and mechanism benchmarks.
- SAAF used **19,716 parameters** (78,864 FP32 weight bytes). At 200 updates on the synthetic compositional task, validation loss moved from **5.5365 to 2.9406**; full held-out-window cross-entropy was **2.8960** with **14.15%** next-byte accuracy.
- Equal-budget 300-update comparison on identical synthetic bytes:
  - MLP control: held-out cross-entropy **0.6674**, accuracy **80.00%**.
  - GRU control: **1.1261**, accuracy **70.55%**.
  - Causal-convolution control: **0.5319**, accuracy **81.60%**.
  - SAAF v0.1: **2.4631**, accuracy **40.07%**.
- The first ablation run did not show a benefit from associative recall yet: full SAAF cross-entropy **2.8568**, no-associative-memory **2.7452**, and no-novelty-gate **2.8554**. This is a negative result; the memory mechanism needs redesign or stronger evidence.
- Hosted CPU timing at context 32: MLP **0.0508 ms** forward / **2.59 ms** for 32 generated bytes; GRU **0.4652 / 15.74 ms**; causal convolution **0.1363 / 5.29 ms**; SAAF **3.77 / 121.24 ms**. This SAAF measurement was before the latest intermediate-output-projection optimisation. Hosted CPU only; not Android.
- Decision: SAAF is the original architecture under development, but it is **not yet competitive** on this diagnostic. Do not select it as the default or claim it is efficient. Next: improve the core update rule, run multi-seed comparisons, then test on real rights-cleared text and physical Android hardware.
- The latest implementation now skips output projections at intermediate context steps, reuses cached address keys across streaming steps, and reports streaming-generation timing separately. Its new CI run is pending.


### 2026-12-08 — SAAF optimisation and hyperparameter study
- First complete SAAF experiment confirms the architecture learns the synthetic task but substantially trails the reference controls. It remains an experimental candidate.
- Reduced avoidable per-token work: address-key normalisation is cached in the stream state, novelty uses a squared residual statistic, memory writes use a delta form, and output projection is skipped for intermediate input events during training/forward evaluation.
- Added an explicit SAAF streaming benchmark to separate incremental state generation from repeated-window generation.
- Added a controlled width/memory-capacity/learning-rate sweep (width 16 or 32; 4 or 8 slots; learning rate 0.002 or 0.005) with identical data split, seed and update count.
- The optimisation and sweep are awaiting CI evidence. No improvement is claimed until the new workflow completes.


### 2026-12-08 — Algorithmic associative-recall task added
- Added a new evaluation where each episode contains randomly generated key/value bindings and a query key; the target is the value bound to that key.
- Mappings change every episode, so a model cannot solve the task by memorising a fixed lookup table.
- Evaluates full SAAF, the same SAAF with associative memory disabled, and a small MLP reference control on 2,048 held-out random episodes.
- This is a direct test of whether SAAF's associative-memory mechanism is useful, distinct from the templated byte-language task. It does not test natural-language understanding.
- The new experiment and regression test are wired into CI; results are pending.


### 2026-12-08 — Optimised SAAF v0.1 benchmark run passed
- CI run **47895080479** completed successfully with **59 training tests** plus benchmark/mechanism suites.
- The original SAAF trained, passed the matched four-model comparison, passed memory ablations, and passed its PyTorch export/parity test.
- On the same 300-update synthetic comparison, SAAF held-out cross-entropy improved from **2.4631 to 2.2841** and accuracy was **39.82%**. It still trails MLP (**0.6674 / 80.00%**) and causal convolution (**0.5319 / 81.60%**) substantially.
- SAAF memory ablation remained negative: full memory **2.8493 / 20.85%**, no associative memory **2.7452 / 28.06%**, no novelty gate **2.8554 / 20.62%**. Associative memory is not yet justified by this language-task result.
- Optimised hosted CPU timing at context 32: SAAF forward **1.596 ms**, repeated-window 32-byte generation **51.67 ms**, and stateful streaming 32-byte generation **2.298 ms**. MLP reference was **0.0271 ms** forward and **1.373 ms** generation. Streaming avoids the repeated-window penalty, but SAAF's forward path remains much slower. Linux host only, not Android.
- The model's streaming state now caches normalised address keys once per stream; forward training skips intermediate output projections; the memory residual uses a squared statistic.
- Decision remains: keep SAAF as the original research architecture, not the selected efficient production model. The next experiment directly tests random key/value recall to determine whether associative memory has a genuine algorithmic benefit.


### 2026-12-08 — SAAF learning-rate sweep result
- CI completed the four-configuration sweep at 400 updates per configuration on the same synthetic split:
  - Width 16 / 4 slots / LR 0.002: held-out CE **2.8079**, accuracy **21.78%**.
  - Width 16 / 4 slots / LR 0.005: CE **2.0800**, accuracy **41.75%**.
  - Width 32 / 8 slots / LR 0.002: CE **2.2677**, accuracy **40.82%**.
  - Width 32 / 8 slots / LR 0.005: CE **1.1395**, accuracy **63.99%**.
- The best tested configuration is width 32, 8 slots, LR 0.005. This is a promising tuning improvement on the synthetic compositional task, not evidence of natural-language ability.
- Updated the dedicated SAAF training and ablation experiments to use LR 0.005. Reference controls retain their own tested learning rates in matched comparisons; equal update counts, data, batch and context remain fixed.
- The next direct test evaluates whether SAAF memory can retrieve random key/value associations rather than relying on byte-language loss alone.


### 2026-12-08 — v0.1 failed direct associative recall; v0.2 redesign started
- CI run **47895633525** completed successfully with **61 training tests**, the four-model benchmark, SAAF ablations, width/LR sweep, random key/value recall experiment, inference benchmark and mechanism suites.
- The direct random key/value task exposed a decisive failure in SAAF v0.1: full-memory SAAF achieved **6.25%** held-out accuracy; the no-memory SAAF also achieved **6.25%**; the MLP reference control achieved **33.25%**. SAAF v0.1 did not learn the associative task.
- This invalidates the claim that v0.1's associative-memory mechanism is useful. The architecture is being redesigned rather than treating the earlier synthetic language metrics as proof of memory capability.
- SAAF v0.2 replaces the previous single value bank with explicit dynamic key slots, value slots and occupancy. Each event stores a previous-event -> current-event association; retrieval uses content similarity against stored keys. Reads happen before writes so a query can recall earlier associations.
- Added tests that verify the model writes a key/value association, retrieves it on a later matching event, preserves stream state across save/resume, and exports with numerical parity. New CI is pending.


### 2026-12-08 — Architecture-versioned checkpoint safety
- Added architecture-version metadata to model checkpoints.
- Resume now rejects a mismatched architecture version before loading model weights or optimizer state. This prevents old SAAF v0.1 checkpoints from being silently resumed under the v0.2 memory equations.
- Added tests for version metadata round-trip and mismatch rejection; generic unversioned model checkpoints retain compatibility.


### 2026-12-08 — SAAF v0.2 passes random associative recall
- Full workflow **47896845014** completed successfully: **62 training tests** plus baseline training, four-model comparison, SAAF ablations, width/LR sweep, key/value recall, inference benchmark and mechanism benchmarks.
- The new random-episode task used four key/value pairs per episode, a fresh random mapping each episode, and 2,048 held-out episodes:
  - **SAAF v0.2 with memory: 100.00% accuracy**, cross-entropy **0.00297**.
  - Same SAAF with associative memory disabled: **6.25%**, cross-entropy **2.7861** (chance).
  - MLP reference control: **33.25%**, cross-entropy **1.8033**.
- This is direct evidence that the dynamic key/value memory solves this specific associative recall task. It is not natural-language reasoning evidence.
- On the separate synthetic compositional byte-language comparison (300 updates, same corpus and context), SAAF v0.2 reached held-out CE **1.3241 / 60.29% accuracy**. MLP was **0.6674 / 80.00%** and causal convolution **0.5319 / 81.60%**. SAAF remains behind on that task.
- Language-task ablation still favours disabling memory (full SAAF CE **2.0269 / 45.00%**; no memory **1.7725 / 49.91%**; no novelty gate **1.8697 / 46.85%**). The memory is useful for explicit key/value recall but currently interferes with byte-language prediction; this needs a routing/gating solution.
- Best width/LR sweep: width 32, 8 slots, LR 0.005 achieved CE **1.1623 / 64.04%** after 400 updates. Width 16, 4 slots, LR 0.005 reached **1.6793 / 52.77%**. Default remains width 32 / 8 slots.
- Hosted CPU cost at context 32: SAAF forward **6.31 ms** and stateful 32-byte generation **8.45 ms**; MLP forward **0.0518 ms** and generation **2.62 ms**. SAAF is still too slow for the low-end target without major runtime optimisation. Linux host only, not Android.
- SAAF is now versioned **v0.2** with explicit dynamic key/value memory. Checkpoints record architecture version; resume rejects incompatible model versions. Version-safety tests are running in the next CI job.


### 2026-12-08 — SAAF v0.3 confidence-gated retrieval
- v0.2 proved useful on random key/value recall but still showed memory interference on byte-language prediction.
- Added a learned read-confidence gate based on best content-match score plus occupancy. This lets the model suppress weak/irrelevant retrieval while retaining strong associative recall.
- Added a separate read-gate ablation to both the memory-recall task and language-task ablation suite.
- Bumped architecture version to SAAF-v0.3; the checkpoint version guard will prevent v0.2 state from loading as v0.3.
- CI and direct recall results are pending. No improvement is assumed.


### 2026-12-08 — SAAF v0.3 CI and read-gate results
- Full workflow **47898438465** completed successfully with **64 training tests**, including checkpoint architecture-version guards, SAAF stream tests, model export parity, memory ablations and random associative recall.
- v0.3 retained **100.00%** accuracy on 2,048 random key/value episodes (CE **0.00297**). Disabling the associative memory fell to **6.25%**; disabling only the read gate remained at **100.00%**; the MLP control remained **33.25%**. The key/value memory is the essential component for this task; the read gate is not required for this narrow task.
- On the separate byte-language ablation (200 updates), full v0.3 CE was **1.8213 / 48.89%**; no associative memory **1.7725 / 49.91%**; no novelty gate **1.8822 / 46.40%**; no read gate **2.0269 / 45.00%**. The read gate reduced interference compared with removing it, but memory still slightly trails the no-memory language baseline.
- Four-model matched comparison at 300 updates: SAAF v0.3 **1.4037 / 57.15%**, MLP **0.6674 / 80.00%**, GRU **1.1261 / 70.55%**, causal convolution **0.5319 / 81.60%**. SAAF is not yet the best general byte predictor.
- Width/LR sweep best tested configuration remained width 32 / 8 slots / LR 0.005, CE **1.1687 / 63.52%** at 400 updates.
- Hosted CPU context-32 timing: SAAF forward **4.049 ms**, streaming 32-byte generation **5.572 ms**. MLP forward **0.0281 ms**. SAAF remains too slow for low-end Android until its inference path is substantially optimised. These are host-only figures.
- Decision: retain SAAF v0.3 as the original research architecture because it demonstrates algorithmic associative recall. Next focus is reducing memory-read/write compute and improving byte-language integration without sacrificing key/value recall. No Android APK integration or device performance claim.


### 2026-12-16 — SAAF inference cost profiling added
- Added `training/saaf_compute_profile.py` and wired it into the Universal AI benchmark workflow.
- The experiment compares full SAAF inference with the same randomly initialised model's associative-memory-disabled ablation, measuring forward latency, single-step latency, full-context streaming latency and explicit recurrent-state tensor bytes.
- The experiment is designed to isolate the cost attributable to associative memory before changing the architecture. Results are pending; no speedup or Android performance claim is made.
- The GitHub connector confirmed the source commit and file. A matching Actions run has not yet appeared, so execution remains unverified.


### 2026-12-16 — User confirms spiritual-source-first priority
- User explicitly prioritised Vedabase and teachings/lectures of Srila Prabhupada, Amarendra Prabhu, Srila Gour Govinda Swami Maharaj, HH Radha Govind Das Goswami Maharaj and other Vaishnavas as the first knowledge/training source families.
- Expanded spiritual/SOURCE_REGISTER.md with source leads and distinct provenance for these collections; updated the corpus plan with a rights-gated acquisition and training sequence.
- Verified source discovery leads: Vedabase states its content is used with BBT International permission and all rights reserved; Taptajivanam describes its Gour Govinda Swami archive; Ananda Sambada documents archive stewardship; ISKCON Boston links Amarendra Dasa's archive and describes his disciplic relationship; Radha Govind Das Goswami Maharaj's channel provides a discovery catalogue.
- No protected content has been copied or used to train weights. No source grants blanket training rights by being public or downloadable. Next gate is explicit item/collection permission, followed by a source-aware retrieval corpus and document-separated training data.

### 2026-12-16 — Source catalogue validator and CI fixture repair
- Added a machine-readable metadata-only catalogue for Vedabase, Prabhupada's Mayapur lectures, Amarendra Dasa, Gour Govinda Swami, Radha Govind Das Goswami Maharaj and additional teacher-specific archive leads.
- Added a catalogue schema and a standard-library Python validator. It rejects duplicate source IDs, malformed source URLs, missing attribution metadata and inconsistent training-rights declarations.
- All currently catalogued records are explicitly metadata/link-only, allow view only, and have `training_cleared=false`. No source text, audio or video was copied.
- Diagnosed the latest failed Universal AI CI run: the new corpus training-permission gate correctly rejected an older synthetic unit-test manifest that omitted `permitted_operations`. Updated that test fixture to explicitly mark its own project-authored synthetic text as train-permitted.
- The CI run triggered by the fixture repair is still running; the source-catalogue validator was added after that run started, so it still needs a CI run that includes the newest commit. No passing result is claimed yet.


### 2026-12-16 — Offline spiritual retrieval prototype
- Added `spiritual/retrieval.py`: a local-only BM25 retrieval function over caller-supplied passage records. It performs no network access and preserves source ID, teacher, work title and exact locator in every result citation.
- Retrieval refuses records unless their metadata explicitly permits both `view` and `index`; teacher filtering keeps different speakers' material separate.
- Added synthetic-only tests for ranking, citation provenance, teacher separation, permission rejection, invalid inputs and no-match behaviour. No copyrighted source material was added.
- Universal AI workflow run **49808052564** was triggered by the retrieval test commit. Its benchmark validator, training/specification tests, byte-model candidates, SAAF experiments, ablations, sweeps and inference/profile steps have all completed successfully; the job's final status is still being polled.
- Android release workflow **49808052847** failed on this commit. This is not an APK build success; Android build failure still needs separate diagnosis.


### 2026-12-16 — Persistent local spiritual knowledge index
- Added `spiritual/knowledge_store.py`: SQLite persistence plus FTS5 full-text search, local JSONL ingestion, exact teacher filtering, upsert-by-passage-ID, index statistics and deterministic result ordering.
- Search results retain source ID, speaker, work title, locator, language, source URL and SHA-256 of indexed passage text. No network access or remote fetch is performed.
- Index ingestion validates the complete batch before writing and requires explicit `view` + `index` permissions. This does not grant or imply model-training permission.
- Added seven synthetic-only tests covering persistence across reopen, attribution, teacher separation, permission rejection without partial writes, updates, duplicate IDs, query handling and malformed JSONL.
- Added `spiritual/KNOWLEDGE_INDEX.md` with local JSONL format and CLI usage. The source catalogue remains metadata-only; no teacher material has been downloaded or indexed.
- CI workflow now includes the spiritual Python path for push and pull-request events and checks the knowledge-store CLI. The new run must finish before the implementation is called CI-verified.
- This component is not yet wired to a generative model or Android app.


### 2026-12-16 — Catalogue-enforced indexing and grounded model context
- Hardened `KnowledgeStore`: every imported passage must reference a known source ID in the selected source catalogue, and both the passage and authoritative catalogue must permit `view` and `index`. A passage cannot grant itself indexing rights. The checked-in real-source catalogue remains view-only, so imports are correctly blocked until explicit rights review.
- Added tests for unknown source IDs and source-catalogue denial, in addition to persistence and FTS behaviour.
- Added `spiritual/context.py`, a bounded context formatter that preserves speaker/work/locator citations and instructs a downstream local model not to merge teachers or invent unsupported claims. Added five synthetic tests.
- No inference engine has been called and no Android integration is claimed. The context adapter is ready for a local inference interface.
- Universal AI workflow run **49810519322** is executing the source-catalogue permission tests. The context adapter tests were committed after that run started and need a subsequent CI run.


### 2026-12-16 — CI failure diagnosed and test corrected
- Workflow **49810519322** ran 85 unit tests; 84 passed and one permission-gate test failed because the test edited its source-catalogue file after the store had already loaded an in-memory permission snapshot.
- The implementation intentionally snapshots catalogue permissions at store initialisation. Corrected the test to reopen the store after changing the catalogue, so it tests the intended security boundary rather than mutating a file behind a live instance.
- Fix commit: `9b28c619acd43e7e8ef79523059d9c38d88b7864`. A new CI result is still required. The model-context adapter's tests were added separately and also await CI.


### 2026-12-16 — Retrieval-to-local-model bridge
- Added `spiritual/assistant.py`: an injectable local-generator adapter that retrieves evidence, builds bounded attributed context, calls the supplied local inference function, and returns a citation list with the answer.
- The adapter refuses to call the model when no indexed evidence matches or the context budget cannot include any complete citation header. It does not load weights or make network calls.
- Added four synthetic tests for local generator invocation, source attribution, no-evidence refusal, context-budget refusal and adapter validation.
- This creates a clean integration boundary, but the Android/on-device model runtime still needs to implement the generator callable. No cloud inference is used.


### 2026-12-16 — Permission gate regression fixed and revalidated
- Follow-up Universal AI run **49810709600** (run #127, commit `9b28c619...`) passed the full 85-test unit-test step, including persistent SQLite/FTS retrieval and source-catalogue permission enforcement. The benchmark/training stages then continued successfully through SAAF training; matched-model comparisons and remaining benchmark stages were still running at last check.
- Run **49810897260** (run #130, commit `b9eb1e6570...`) includes the new grounded local-model adapter and its tests; the unit-test step is currently executing.


### 2026-12-16 — Portable local inference boundary
- Universal AI workflow **49810897260** completed successfully: all 21 workflow steps passed, including the full unit-test suite, from-scratch byte-model training, recurrent and causal-convolution candidates, SAAF training, matched-budget comparisons, associative-memory experiments, inference/generation comparison, and compute/memory profiling. This is CI-host evidence, not physical Android-device evidence.
- Added `spiritual/runtime_protocol.py`: a backend-neutral contract for local model identity, artifact path/hash/licence, supported tasks, context/output budgets, declared network policy, streaming, cooperative cancellation and measured inference results.
- The reference wrapper rejects remote artifact URLs, network-enabled descriptors, unsupported tasks, over-budget requests, unsupported streaming, pre-cancelled work, mismatched request IDs and reported memory overruns.
- Added 11 synthetic protocol tests and `spiritual/LOCAL_RUNTIME_CONTRACT.md`. The network-disabled descriptor is a declaration, not a sandbox; a concrete Android backend must enforce isolation and actual resource ceilings.
- The new runtime protocol has been committed to the research branch; its CI run is pending. No concrete Android inference backend, model loading, voice pipeline or multimodal runtime is complete.


### 2026-12-16 — End-to-end retrieval/runtime wiring
- Added `spiritual/runtime_assistant.py`: retrieves source-attributed passages, constructs bounded evidence context, sends a typed request through the validated local runtime interface, and returns citations plus runtime/model identity and inference measurements.
- The bridge refuses to invoke the runtime when retrieval finds no evidence or the context budget cannot fit a complete citation. Runtime policy and request-budget validation happen before model execution.
- Added four synthetic integration tests for attributed generation, no-evidence refusal, network-enabled runtime rejection and over-budget request rejection. Universal AI run **49828994612** passed the complete unit-test/specification step containing this integration suite; the broader training/benchmark job was still progressing at last poll.
- Hardened runtime metadata and numeric validation: model artifact path must be absolute/local, SHA-256 must be a 64-character hexadecimal digest, and temperature/latency must be finite values. Added tests for malformed hashes and non-finite metrics.
- Latest hardening CI run **49829096576** was queued at last check; its result is not yet claimed.
- Android release workflow continues to fail separately. No APK or Android inference backend is claimed built.


### 2026-12-16 — Own-model experiment decision recorded
- Added [OWN_MODEL_RESULTS_2026-12-16.md](experiments/OWN_MODEL_RESULTS_2026-12-16.md), recording the completed matched-budget, associative-recall and host inference evidence from run **49810897260**.
- Decision: advance the causal-convolution model as the current synthetic sequence baseline; retain SAAF as an associative-memory research line, not the sole language-model core. SAAF achieved 100% on the specific random key-value recall diagnostic but only 57.15% in the matched synthetic byte-sequence comparison and took 77.46 ms for 32 generated bytes in the host microbenchmark.
- Next model experiment: profile SAAF's repeated state-transition/inference overhead, then test a compact causal sequence core with conditional associative memory under matched parameter/compute budgets. Do not generalise synthetic results to natural language or Android hardware.
- Runtime protocol hardening CI run **49829096576** has passed its full unit-test/specification step, including the new runtime integration tests and malformed-hash/non-finite-metric checks; the remaining benchmark stages were still running at last check.


### 2026-12-16 — SAAF generation allocation reduction
- Updated SAAF token generation to allocate the output tensor once and write generated bytes into preallocated positions, instead of repeatedly concatenating/copying the entire generated prefix.
- Added regression tests proving the new path produces exactly the same tokens as the previous concatenation loop and handles zero-token generation.
- Universal AI run **49829586615** passed the full unit-test/specification step containing the new generation-equivalence tests. Its model-training and benchmark stages are still running; no speedup is claimed until the updated inference benchmark finishes.
