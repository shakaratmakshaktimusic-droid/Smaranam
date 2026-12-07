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
