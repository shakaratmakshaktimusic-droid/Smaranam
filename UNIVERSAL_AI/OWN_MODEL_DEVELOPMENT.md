# Own Model Development Roadmap

**Decision:** Smaranam's long-term intelligence is to be developed as our own model family and system. Existing models and papers are research references, not automatic product dependencies or a preselected final model.

## 1. What "our own AI" means

We will own and develop:
- the system architecture and task protocol;
- the language-model architecture and its training/evaluation recipe;
- the tokenizer and text/data pipeline where practical;
- memory, retrieval, routing, safety, provenance and tool-use systems;
- modality interfaces and the specialist encoders/decoders we develop;
- deployment, quantization, scheduling and upgrade mechanisms;
- model checkpoints and release lineage for models we train.

An architecture diagram or wrapper around someone else's checkpoint is not, by itself, our own trained model. We will label every component honestly as **ours**, **adapted**, **third-party**, or **research-only**.

## 2. How existing work may be used

Use research and existing models to:
- understand successful design patterns and failure modes;
- compare architectural ideas and mobile execution strategies;
- test tokenization, attention, memory and training hypotheses;
- optionally act as a teacher for carefully controlled distillation experiments, only when licence and data rules permit.

Do not:
- declare a third-party checkpoint to be our own model;
- silently make a third-party model a permanent dependency;
- copy proprietary weights or training data;
- ignore licence restrictions;
- assume a paper's speed or quality results transfer to our phones.

Every experiment must record source, licence, data provenance, modifications and whether the artifact may be redistributed.

## 3. Staged model-development path

### Stage A — Define the model before training
1. Specify target tasks, languages, quality floors and safety requirements.
2. Define a compact architecture hypothesis: embedding/token sharing, depth/width, attention and feed-forward layout, context strategy, normalization and output heads.
3. Design the tokenizer/data pipeline and model I/O contract.
4. Set fixed T0 resource ceilings before selecting architecture sizes.
5. Write reproducible training, evaluation and export specifications.

### Stage B — Tiny from-scratch proof
1. Build a small decoder-only language model implementation from first principles or well-understood open technical specifications.
2. Train it from random initialization on a small, legally usable dataset.
3. Verify loss reduction, next-token learning, checkpoint save/load, deterministic evaluation and inference.
4. Measure model bytes, peak RAM, CPU latency and energy proxy.
5. Treat this as an engineering proof, not as a capable assistant.

This stage can be started with modest compute, but its quality and scale will be limited. It validates our pipeline and design assumptions, not the final ambition.

### Stage C — Improve the owned model
1. Expand data quantity and quality only when compute and licence permit.
2. Train tokenizer/model variants with controlled experiments.
3. Evaluate architecture changes against the same held-out test set.
4. Explore knowledge distillation only as an optional accelerator, recording teacher provenance and legal rights.
5. Use pruning, quantization, low-rank methods and hardware-aware architecture search to meet measured phone budgets.
6. Never increase model size automatically because a phone has more RAM.

### Stage D — Build a useful assistant model
1. Add instruction following, multilingual coverage, tool planning and calibrated uncertainty.
2. Add retrieval-grounded factual and scriptural knowledge rather than trying to memorize every source in model weights.
3. Evaluate hallucination, citation fidelity, harmful instruction handling and tool-call correctness.
4. Build a compact shared semantic interface for modality-specific components.
5. Release only when real tasks pass quality, privacy, resource and reliability gates.

### Stage E — Multimodal family
Develop or adapt distinct compact encoders/decoders for vision, audio, video, speech and image generation as needed. Share representations, task protocol, memory and control logic where beneficial, but do not force all modalities into one inefficient network merely for architectural purity.

## 4. Compute reality and responsible choices

Training a competitive general-purpose foundation model from scratch requires far more data, compute, experimentation and evaluation than this project currently has available. We will not pretend otherwise.

That does **not** mean abandoning ownership. We can:
- implement and train small models from scratch now;
- validate architecture and data pipelines with controlled experiments;
- build our own training and evaluation infrastructure;
- progressively improve model quality as lawful data and compute become available;
- use third-party research as inspiration and optional teachers, not as a disguised final product.

The first scratch model is a proof of learning and engineering. It must not be advertised as a high-capability assistant.

## 5. Model selection policy

We are not choosing an existing model as the final Smaranam brain.

Any third-party checkpoint used in a temporary experiment must be:
- isolated behind our stable contracts;
- optional and replaceable;
- licence-cleared;
- compared with our own baseline;
- prevented from accessing private data or network services outside explicit policy;
- excluded from product releases unless separately approved.

Our own model architecture and trained checkpoints remain the long-term target. A third-party model may inform or teach an experiment; it does not decide our architecture for us.

## 6. Evidence required for each milestone

Every training run records:
- code revision and full configuration;
- dataset names, versions, licences and provenance;
- tokenizer and architecture version;
- random seed, optimizer, schedule, precision and hardware;
- training tokens/steps, loss curves and checkpoint hashes;
- held-out language/reasoning/instruction benchmarks;
- memorization, contamination and privacy checks;
- exported artifact size and runtime compatibility;
- cold/warm latency, peak RAM, energy and thermal results on named devices.

No model is called successful merely because training loss falls or the APK compiles.

## 7. Immediate next engineering deliverable

Before training, create a minimal reproducible model specification and training harness, then a tiny from-scratch run. Do not download or select a large model. Do not spend time tuning deployment runtimes for a model architecture that has not yet been justified.


## 8. Non-negotiable ownership clarification (2026-12-07)

The user clarified that the project is intended to create something genuinely new, not choose an existing model and optimise it. This is the controlling interpretation:

- **No existing pretrained checkpoint is the default foundation or product brain.**
- **No existing model family is preselected.** Transformer, recurrent/state-space, gated linear attention, hybrid memory, sparse routing and other ideas are research ingredients to investigate, not decisions.
- The default development path is random initialisation and training our own weights. A teacher/distillation experiment is not part of the core plan and must not be introduced without a separate explicit decision.
- Existing papers may contribute equations, algorithms, architectural insights, benchmark methods and failure analysis. Reimplementing an idea is not the same as copying weights.
- Every design must be evaluated against the same quality, memory, latency, energy, thermal and privacy tests.
- A novel architecture is not automatically better. We must show measurable improvements and preserve capabilities.
- We must not claim that an architecture is unprecedented without a serious prior-art and patent/publication search. Our ambition is original contribution, not unsupported novelty claims.

## 9. Architecture discovery before architecture selection

Do not pick a named architecture now. Build a controlled research matrix of independently testable design choices:

1. **Sequence processing:** local/windowed attention, recurrent/state-space updates, gated linear attention, chunked hybrids and new combinations.
2. **Memory:** short-lived working state, explicit retrieval memory, compressed recurrent state and optional learned memory; test interference, privacy and forgetting.
3. **Representation:** byte/character/subword tokenization and shared semantic representations; compare sequence length, multilingual behaviour and embedding-table cost.
4. **Compute allocation:** dense baseline, structured conditional computation and early exit; measure true total storage and actual latency, not theoretical active FLOPs alone.
5. **Feed-forward computation:** dense gated blocks, low-rank factorisation, structured sparsity and other compact alternatives.
6. **Depth/width/parameter sharing:** compare deep-thin, shallow-wide, shared-block and recurrently reused blocks under equal parameter and compute budgets.
7. **Multimodal bridge:** shared typed semantic workspace with compact input/output adapters; test whether shared representations improve transfer without forcing every modality through an inefficient universal encoder.
8. **Learning objective:** next-token prediction, denoising/contrastive auxiliary objectives, task mixtures and curriculum; isolate each objective's effect.

Each experiment changes one principal factor at a time, uses fixed training data/splits and compute budgets, saves exact configuration and seed, and reports both capability and resource results. Keep a Pareto frontier rather than selecting by a single score.

## 10. From-scratch milestone gates

- **P0 — Reproducible tiny learner:** random initialisation, synthetic or legally usable tiny corpus, falling train loss, held-out loss better than an untrained baseline, deterministic checkpoint reload, CPU inference. This only proves the pipeline learns.
- **P1 — Architecture ablations:** compare sequence/memory/block choices at equal parameter count and equal training compute. Reject choices that only win by consuming more resources.
- **P2 — Small language capability:** train on a documented, legally usable corpus; measure next-token loss, basic language behaviour, multilingual coverage and memorisation.
- **P3 — Instruction and reasoning:** introduce task data and evaluation; distinguish learned reasoning from retrieval and tool execution; test calibration and failure cases.
- **P4 — Mobile export:** export our own trained checkpoint; compare runtimes and quantisation without changing the model's ownership or relying on third-party weights.
- **P5 — Multimodal extensions:** add modality-specific training paths and shared representation tests after the language/memory foundation has reliable metrics.

A gate cannot be skipped because a demo looks convincing. No milestone is called complete without reproducible evidence.

## 11. Training resource honesty

The user's existing compute and the actual training budget must be inventoried before promising model scale. A tiny model can be trained and validated with modest compute; a broadly capable multilingual reasoning foundation model from scratch requires large, high-quality lawful datasets and substantial accelerator time. If those resources are unavailable, progress must be reported as an engineering proof or limited research model, never dressed up as the final universal assistant.


## Controlling correction — 2026-12-07

This earlier roadmap's suggestions to use pretrained checkpoints as baselines and optional teacher-model distillation are superseded. The user's current requirement is an original project-owned learning system with model weights trained from random initialisation. Do not distil from or train against third-party pretrained model outputs unless the user explicitly approves a change.

Existing model papers and architectures may be examined as scientific prior art, including their failures and limitations. They are not the prescribed blueprint. The architecture and learning mechanism must first emerge from the research and falsifiable mechanism experiments in RESEARCH_TO_IMPLEMENTATION_MASTER_PLAN.md.
