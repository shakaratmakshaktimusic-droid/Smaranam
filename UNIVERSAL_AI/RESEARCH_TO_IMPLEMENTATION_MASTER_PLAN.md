# Research-to-Implementation Master Plan
## First-principles investigation of a radically resource-efficient intelligence system

**Document status:** Research-backed programme specification, version 1.0  
**Prepared:** 7 December 2026  
**Repository:** `shakaratmakshaktimusic-droid/Smaranam`  
**Branch:** `research/universal-on-device-intelligence`  
**Authority:** This document supersedes earlier architecture-selection suggestions and conflicting compute-feasibility wording. It does not claim that a final architecture has been discovered.

---

# 0. Instructions for the next ChatGPT session

Read this document before proposing architecture, code, model choices or milestones. Then read:

1. [PROJECT_MASTER.md](PROJECT_MASTER.md)
2. [CANONICAL_DECISIONS_AND_HANDOFF.md](CANONICAL_DECISIONS_AND_HANDOFF.md)
3. [STATUS.md](STATUS.md)
4. [FIRST_PRINCIPLES_INTELLIGENCE_RESEARCH.md](FIRST_PRINCIPLES_INTELLIGENCE_RESEARCH.md)
5. [RESOURCE_FEASIBILITY.md](RESOURCE_FEASIBILITY.md), while respecting the correction in Section 2.4 below.

**Do not restart the discussion from generic AI features. Do not present another quick architecture guess. Do not select a conventional model family as the default.** The task is to discover a practical computational method through critical research and repeated experiments.

The user prefers short chat updates. Put substantial reasoning, evidence, decisions and progress in durable project files. Do not claim background work between sessions. Each session should finish a bounded task and commit the result.

---

# 1. The mission

Discover and build an original intelligence system with unusually high useful capability per unit of total resource consumption, designed from the beginning for local operation on constrained Android devices.

The ambition is not to compress an existing large AI into a smaller package. The ambition is to investigate whether the underlying computational foundations of learning, representation, memory, reasoning, perception, planning and action can be redesigned to deliver substantially more capability from very little computation, memory, energy, storage and time.

The eventual system should support language, reasoning, learning, memory, multimodal perception, generation and permission-aware Android action. It should be privacy-preserving and offline-first. The system is intended to become the intelligence foundation of Smaranam, but the existing application must remain protected until a validated integration is approved.

The project must develop its own model architecture and weights from random initialisation. Existing papers, mathematical frameworks, algorithms and implementations may be studied critically as scientific knowledge. Third-party pretrained checkpoints are not the foundation, and teacher-model distillation is not allowed unless the user explicitly approves a change.

**The architecture is unknown. The method is unknown. Discovering them is the work.**

# 2. Controlling constraints and decisions

## 2.1 What is fixed

- High capability with extremely low practical resource use is the central objective.
- Design for constrained Android first, including a legacy class around 4 GB RAM / 64 GB storage and older CPU hardware.
- The user's Vivo T4x (8 GB RAM / 128 GB) is an eventual physical test target, not a device we can currently benchmark remotely.
- Local/offline operation is the default. Private data must not silently leave the device.
- No hidden cloud inference or API-key dependency.
- The model family and trained weights are to be developed by this project from random initialisation.
- No pretrained checkpoint is to become the foundation. No teacher/distillation route without explicit approval.
- No architecture family is selected in advance.
- The system must ultimately cover far more than a chatbot.
- The Gaudiya Vaishnava knowledge/reasoning domain remains an important application and a priority knowledge milestone, but it must not dictate the core intelligence architecture.
- Research, evaluation and negative results must be preserved. No novelty claims without prior-art review and reproducible evidence.

## 2.2 What is not fixed

All of the following are research questions, not decisions:

- neural, symbolic, dynamical, probabilistic, algorithmic, evolutionary, neuromorphic or hybrid computation;
- local versus global learning rules;
- gradient-based versus non-gradient learning;
- discrete versus continuous representations;
- distributed versus sparse versus compositional representations;
- recurrent, iterative, equilibrium, event-driven or feed-forward processing;
- parameter memory versus episodic, semantic, procedural or external memory;
- prediction, reconstruction, contrastive, reward, causal or program-induction objectives;
- one unified model versus multiple specialised mechanisms;
- whether a learned model should perform a task at all, rather than an exact algorithm or deterministic procedure.

## 2.3 Resource reality

Currently available development resources include ChatGPT research/coding assistance, GitHub repository tools, hosted CI subject to quota, public literature and eventual access to Android devices for user-run testing. There is no dedicated GPU cluster or established large-scale training budget. The user does not have a computer/GPU available as a development workstation.

This allows serious theoretical work, literature analysis, software architecture, small CPU experiments, synthetic-data experiments, unit tests and some tiny from-scratch learning prototypes. It does **not** justify promising frontier-scale training or full general intelligence from current compute.

The project must distinguish:
- experiments that can run on CPU/CI now;
- experiments requiring a physical Android test;
- experiments requiring a GPU or external research compute;
- theoretical questions that cannot be settled by the current environment.

If a promising hypothesis requires more compute, first create a small falsifiable experiment. If it still requires larger compute, record the exact reason, expected information gain, minimum hardware requirement and alternatives. Do not silently substitute a pretrained checkpoint.

## 2.4 Corrections to earlier project documents

Earlier documents contain suggestions to reuse pretrained open checkpoints or optionally distil from teacher models. Those suggestions are superseded by the controlling user decision in this document.

Existing models may be read about as prior art and used to understand published results. Their weights must not be treated as the project's foundation, and their outputs must not become teacher targets for training unless the user explicitly changes the rule.

Older candidate matrices and architecture blueprints are historical research material only. They do not constrain the search. Do not let an existing diagram or code prototype bias the research toward a conventional neural architecture.

---

# 3. Define efficiency as a whole-lifetime objective

A model can have few parameters and still be expensive. It may repeatedly recompute, move data, reload weights, search large memories, update too many parameters or run too many iterative steps. Optimising one metric can merely move the cost elsewhere.

Measure at least these costs:

| Cost | What must be counted |
|---|---|
| Acquisition / learning | Data volume, training steps, arithmetic, peak RAM, energy and elapsed time needed to acquire a capability |
| Updating / writing | Number and size of persistent changes, update traffic, validation, consolidation and rollback |
| Inference / reading | Compute, memory reads, operations, time-to-first-useful-result and end-to-end latency |
| Working memory | Activations, recurrent state, temporary buffers, search frontier and context |
| Persistent memory | Weights, episodic records, semantic structures, procedures, indexes, caches and provenance |
| Data movement | CPU/RAM/storage/GPU/NPU transfers, copies, bandwidth and cache misses where measurable |
| Coordination | Routing, synchronisation, communication, orchestration and module activation |
| Repeated work | Recomputation that could have been avoided, cache misses, duplicated processing and unnecessary model calls |
| Recovery | Error detection, correction, rollback, replay and relearning |
| User-facing cost | Battery, heat, throttling, background work, foreground jank and perceived delay |

The target is a quality–resource Pareto frontier, not a single parameter-count score.

**Important physical qualification:** literal zero-cost computation is impossible. Landauer's principle gives a lower bound for irreversible bit erasure, but it is not a direct estimate of the energy used by a phone or neural network. Use physical limits to understand impossibility, not to manufacture marketing numbers. See Bormashenko (2024), https://doi.org/10.3390/e26050423.

---

# 4. Research synthesis: what the evidence currently says

This is a critical synthesis of the initial research pass, not an exhaustive survey. Primary sources should be read in full before any method is promoted.

## 4.1 Algorithmic information, compression and induction

### What is worth studying
- Shannon information and source coding;
- Kolmogorov complexity and algorithmic information theory;
- Solomonoff induction and universal prediction;
- Levin's time-bounded complexity;
- minimum description length (MDL) and minimum message length;
- rate-distortion theory and sufficient statistics;
- compression as model discovery and abstraction formation;
- the relation between representational simplicity, generalisation and computational cost.

### Why it matters
A capable learner should discover reusable regularities rather than memorise every observation independently. MDL provides a formal model-selection principle that trades model complexity against how well the model describes data. This gives us a way to investigate compact representations and abstraction discovery.

### Critical limitations
- Shortest description is not necessarily cheapest to compute. Kolmogorov complexity is uncomputable in general; time-bounded variants are relevant but introduce new choices.
- Solomonoff induction is a theoretical universal predictor, not a practical mobile algorithm. AIXI/Solomonoff formulations are incomputable in their general forms.
- Compression can erase rare, important distinctions. A short representation may be insufficient for exact reasoning, provenance, safety or out-of-distribution tasks.
- MDL is a principle for model selection, not a complete learning architecture or a guarantee of intelligence.

### Research implications
Test whether the system can discover reusable abstractions and compress experience while preserving task-relevant information. Measure both description length and the compute required to encode, decode, retrieve and use the representation.

Key sources:
- Teemu Roos, *Minimum Description Length Principle* (2016): https://doi.org/10.1007/978-1-4899-7502-7_894-1
- Leike & Hutter, *On the Computability of AIXI* (UAI 2015): https://proceedings.mlr.press/r13/leike15a.html
- Sterkenburg & Grünwald, *The No-Free-Lunch Theorems of Supervised Learning* (2021): https://doi.org/10.1007/s11229-021-03233-1
- Goldblum et al., *The No Free Lunch Theorem, Kolmogorov Complexity, and the Role of Inductive Biases in Machine Learning* (ICML 2024): https://proceedings.mlr.press/v235/goldblum24a.html

## 4.2 Resource-rational computation and memory reuse

### What is worth studying
- resource-rational analysis;
- value of computation and metareasoning;
- memoization and computational reuse;
- amortised inference;
- associative and content-addressable memory;
- working memory versus long-term memory;
- episodic, semantic and procedural memory;
- caching, consolidation, eviction and recomputation;
- bounded search and anytime algorithms.

### Why it matters
An intelligent system need not recompute everything from scratch. It may store compact results, reuse learned procedures, cache expensive intermediate results, and allocate more computation only when the expected benefit justifies it.

Dasgupta and Gershman review evidence that memory can support computational reuse in mental arithmetic, imagery, planning and probabilistic inference. Resource-rational analysis formalises the idea that a cognitive mechanism should trade off answer quality against limited computation.

### Critical limitations
- Storing a result costs space, write energy, lookup time and maintenance.
- Stale or context-mismatched cached results can be worse than recomputation.
- A cache can improve repeated tasks while doing little for novel tasks.
- A memory hierarchy can become the system's dominant bottleneck if retrieval and coordination are poorly designed.

### Research implications
Measure recompute-versus-store decisions explicitly. The system should estimate whether reuse is beneficial, retain only useful reusable state, and invalidate or revise it safely.

Key sources:
- Dasgupta & Gershman, *Memory as a Computational Resource* (2021): https://doi.org/10.1016/j.tics.2020.12.008
- Lieder & Griffiths, *Resource-rational analysis: Understanding human cognition as the optimal use of limited computational resources* (2019): https://pubmed.ncbi.nlm.nih.gov/30714890/
- Lieder & Griffiths, *Rational Use of Cognitive Resources* (2015): https://doi.org/10.1111/tops.12142

## 4.3 Learning mechanisms and credit assignment

### What is worth studying
- backpropagation and its computational graph requirements;
- predictive coding and inference learning;
- equilibrium propagation and energy-based learning;
- Hebbian and competitive plasticity;
- feedback alignment and target propagation;
- Forward-Forward;
- local learning and three-factor rules;
- online learning and incremental updates;
- sparse parameter updates and write-efficient learning;
- meta-learning and fast adaptation.

### What the evidence currently says
Predictive coding offers local update mechanisms and flexible graph structures. Some formulations approach or reproduce backpropagation updates under specific assumptions. That is scientifically interesting, but it does not establish a general efficiency advantage.

The original Forward-Forward paper explicitly describes preliminary investigations on small problems. It reports that the method was somewhat slower and did not generalise quite as well on several toy problems, and that backpropagation reduced training error more quickly. It is not evidence that simply replacing backpropagation yields a superior general intelligence system.

Competitive plasticity research (van Rossum & Pache, 2024) proposes restricting which synapses are persistently updated and batching transient changes before consolidation. It reports potential savings in an abstract update-energy model. However, the experiment focuses on feed-forward MNIST/Fashion-MNIST classification, and its energy model deliberately ignores transmission and global costs. It is not a physical measurement of an Android device or a proof of broad continual learning.

### Critical limitations
- Locality does not automatically mean lower total compute. Iterative inference, equilibrium convergence and extra forward phases can cost more than a backward pass.
- A method can reduce writes while requiring more activations or repeated computation.
- Theoretical equivalence to backpropagation in a limit does not establish faster practical training.
- Toy classification results do not establish language, reasoning, multimodal or lifelong learning.
- Non-gradient methods can suffer from noisy credit assignment or poor scaling.

### Research implications
Compare learning mechanisms on the same small tasks, same random initialisation protocol, same data and quality target. Count compute, memory, update writes, convergence time and retention. Do not select a learning rule based on biological plausibility alone.

Key sources:
- Millidge et al., *Predictive Coding: Towards a Future of Deep Learning beyond Backpropagation?* (IJCAI 2022): https://ijcai.org/proceedings/2022/774
- Scellier & Bengio, *Equilibrium Propagation* (2017): https://pmc.ncbi.nlm.nih.gov/articles/PMC5415673/
- Hinton, *The Forward-Forward Algorithm: Some Preliminary Investigations* (2022): https://www.cs.toronto.edu/~hinton/absps/FFXfinal.pdf
- van Rossum & Pache, *Competitive plasticity to reduce the energetic costs of learning* (PLOS Computational Biology 2024): https://doi.org/10.1371/journal.pcbi.1012553
- Pache & van Rossum, *Energetically efficient learning in neuronal networks* (2023): https://doi.org/10.1016/j.conb.2023.102779
- Cesa-Bianchi & Orabona, *Online Learning Algorithms* (2021): https://doi.org/10.1146/annurev-statistics-040620-035329

## 4.4 Continual learning and memory consolidation

### What is worth studying
- catastrophic forgetting and interference;
- replay, generative replay and experience selection;
- synaptic/parameter consolidation;
- modular expansion versus fixed-capacity adaptation;
- fast temporary state versus slow durable state;
- sparse updates, protected parameters and reversible updates;
- online regret and non-stationary environments;
- memory compression and deletion policies.

### Why it matters
The desired system should learn new things without losing old capabilities, and should not need to retain every raw example forever. This is a fundamental research problem, not merely a storage-format issue.

### Critical limitations
- Continual learning remains an open problem. A method that retains one task may fail when tasks overlap or distributions shift.
- Protecting old parameters can block learning new concepts.
- Replay requires retained data or generated substitutes and can create privacy, storage and fidelity issues.
- Parameter consolidation can reduce forgetting but may not create genuinely compositional knowledge.

### Research implications
Use sequential task streams. Measure retention, adaptation speed, interference, persistent bytes, number of writes, recovery and rollback. Explicitly compare parameter learning with external memory and hybrid approaches.

Key sources:
- Kirkpatrick et al., *Overcoming catastrophic forgetting in neural networks* (PNAS 2017): https://doi.org/10.1073/pnas.1611835114
- Yang et al., *Continual learning: A systematic literature review* (Neural Networks 2026): https://doi.org/10.1016/j.neunet.2025.108226
- Cesa-Bianchi & Orabona (online learning): https://doi.org/10.1146/annurev-statistics-040620-035329

## 4.5 Hyperdimensional computing and vector-symbolic architectures

### What is worth studying
- hyperdimensional computing (HDC);
- vector-symbolic architectures (VSA);
- binding, bundling, permutation and similarity operations;
- holographic reduced representations;
- tensor-product representations;
- binary and sparse distributed representations;
- compositional representations and analogical reasoning;
- associative memory and knowledge-graph encoding.

### Why it matters
HDC/VSA is a family of representational and computational frameworks distinct from ordinary dense neural-network processing. It combines distributed representations with algebraic operations for representing structured relationships.

### Critical limitations
- High-dimensional vectors can be large; dimension and precision determine memory and compute cost.
- Similarity search and binding/unbinding can become expensive at scale.
- Noise, capacity, retrieval fidelity and compositional depth must be measured.
- HDC's successes in classification or structured knowledge tasks do not prove it can replace general language understanding or broad reasoning.

### Research implications
Build small from-scratch vector-symbolic experiments for relational memory, compositional binding, analogical retrieval and incremental update. Compare binary, sparse and low-precision forms. Measure collisions, retrieval accuracy, bytes, operations and update cost.

Key sources:
- Kleyko et al., *A Survey on Hyperdimensional Computing aka Vector Symbolic Architectures, Part I* (ACM Computing Surveys 2022): https://research.ibm.com/publications/a-survey-on-hyperdimensional-computing-aka-vector-symbolic-architectures-part-i-models-and-data-transformations
- Kleyko et al., *Part II: Applications, Cognitive Models, and Challenges* (2023): https://doi.org/10.1145/3558000
- IEEE CIS Task Force on HDC/VSA: https://cis.taskforce.ieee.org/hdcvsa/

## 4.6 Spiking, neuromorphic, reservoir and physical computation

### What is worth studying
- spiking neural networks (SNNs);
- event-driven computation;
- spike-timing-dependent plasticity;
- reservoir computing and dynamical systems;
- neuromorphic processors;
- in-memory and analog computation;
- cellular automata and local-rule systems;
- physical reservoir computing and sensor-compute co-location.

### Why it matters
These paradigms challenge the assumption that intelligence must be implemented as dense digital matrix multiplication on conventional processors. They may be relevant to low-power perception, temporal processing and future hardware.

### Critical limitations
- SNN energy claims can be based on operation counts or sparsity rather than full measured hardware energy.
- Repeated time steps, event routing, neuron state, data movement and conversion overhead can erase theoretical gains.
- Dedicated neuromorphic hardware is not a capability we can assume exists in the user's phone.
- Analog in-memory computing faces precision, device variation, noise, endurance and peripheral-circuit overhead.
- Reservoir computing often leaves the reservoir fixed and trains only a readout; this can be useful for temporal tasks but does not automatically provide broad learning or general reasoning.
- Cellular automata can be computationally universal in theory; that does not show that a compact learner can discover useful general-purpose rules efficiently.

### Research implications
Study these as independent mechanisms and possible future hardware pathways. First test software-realistic versions on ordinary CPU. Do not claim energy savings from theoretical spike counts. Hardware-specific advantages require hardware-specific measurement.

Key sources:
- Bhattacharjee et al., *Are SNNs Truly Energy-efficient? — A Hardware Perspective* (2024): https://arxiv.org/abs/2309.03388
- *Optimizing event-based neural networks on digital neuromorphic architecture* (2024): https://pmc.ncbi.nlm.nih.gov/articles/PMC11007209/
- Jang & Han, *A review of memristive reservoir computing for temporal data processing and sensing* (2024): https://doi.org/10.1002/inc2.12013
- Rasch et al., *Fast and robust analog in-memory deep neural network training* (Nature Communications 2024): https://doi.org/10.1038/s41467-024-51221-z
- Bormashenko, *Landauer Bound in the Context of Minimal Physical Principles* (2024): https://doi.org/10.3390/e26050423

## 4.7 Causal learning, world models and planning

### What is worth studying
- causal representation learning;
- intervention-based identification;
- counterfactuals and causal graphs;
- predictive coding and latent dynamics;
- world models and model-based planning;
- hierarchical planning and bounded search;
- uncertainty-aware action selection;
- active perception and value of information.

### Why it matters
A system that can predict consequences, distinguish correlation from cause, and plan actions may generalise better than one that only maps inputs to outputs.

### Critical limitations
- Causal structure is not generally identifiable from passive observations alone without assumptions or interventions.
- Learned world models can make errors that compound during long imagined rollouts.
- Planning over a learned model can exploit model errors.
- Search and simulation can be computationally expensive.
- A predictive model is not automatically a grounded understanding of the world.

### Research implications
Start with controlled causal environments where ground truth is known. Test intervention recovery, counterfactual accuracy, long-horizon prediction error and planning quality per unit compute. Compare model-based planning with direct policies and exact algorithms.

Key sources:
- Varici et al., *General Identifiability and Achievability for Causal Representation Learning* (AISTATS 2024): https://proceedings.mlr.press/v238/varici24a.html
- Hafner et al., *Dreamer* family (research starting point; inspect each version and benchmark separately): https://danijar.com/project/dreamer/
- Lieder & Griffiths, resource-rational analysis: https://pubmed.ncbi.nlm.nih.gov/30714890/

## 4.8 Program induction and neural algorithmic reasoning

### What is worth studying
- program synthesis and induction;
- algorithm learning and execution;
- compositional generalisation;
- reusable subroutines;
- neural algorithmic reasoning;
- exact algorithmic tools combined with learned representations;
- formal verification and constraint solving.

### Why it matters
Many tasks do not require a large generative model. Sorting, arithmetic, graph search, file parsing and many Android operations are better solved by exact procedures. The research question is how a compact learner can discover, select, compose and execute reusable procedures.

### Critical limitations
- A learned algorithm executor may fail when input size or structure differs from training.
- Intermediate supervision can be costly or unavailable.
- Generalisation to unseen combinations remains difficult.
- Exact program search can be combinatorially expensive.

### Research implications
Build tasks that require generalisation to larger inputs, unseen combinations and altered conditions. Compare learned algorithmic execution with exact deterministic code. A good intelligence system should know when not to use a neural model.

Key sources:
- Veličković et al., *The CLRS Algorithmic Reasoning Benchmark* (ICML 2022): https://proceedings.mlr.press/v162/velickovic22a.html
- Ibarz et al., *A Generalist Neural Algorithmic Learner* (LoG 2022): https://proceedings.mlr.press/v198/ibarz22a.html
- Georgiev et al., *Deep Equilibrium Algorithmic Reasoning* (NeurIPS 2024): https://proceedings.neurips.cc/paper_files/paper/2024/hash/3b1675de6b49cc00084374213f8c38ae-Abstract-Conference.html
- Lake & Baroni, *Human-like systematic generalization through a meta-learning neural network* (Nature 2023): https://doi.org/10.1038/s41586-023-06668-3

## 4.9 Mobile systems and actual hardware cost

### What is worth studying
- memory bandwidth and data movement;
- cache hierarchy and locality;
- fixed-point and low-precision arithmetic;
- CPU/GPU/NPU execution paths;
- kernel support and operator fusion;
- model residency and cold-start cost;
- Android memory pressure and thermal throttling;
- asynchronous execution and foreground responsiveness;
- end-to-end mobile benchmark methodology.

### Why it matters
A mathematically efficient algorithm can be slow on a real phone if it causes irregular memory access, unsupported kernels, excessive state movement or repeated loading.

MELT is an important reference because it measures actual on-device model execution across devices and runtimes. It reports heterogeneous device performance, memory-bound inference, quantisation quality trade-offs and thermal concerns.

Key source:
- *MELTing Point: Mobile Evaluation of Language Transformers* (MobiCom 2024): https://doi.org/10.1145/3636534.3690668
- *Empowering Edge Intelligence: A Comprehensive Survey on On-Device AI Models* (ACM Computing Surveys 2025): https://doi.org/10.1145/3724420
- Rome et al., *How fast are algorithms reducing the demands on memory?* (2025): https://arxiv.org/abs/2511.22084

---

# 5. Cross-field conclusions: what we can responsibly infer

These are working conclusions from the reviewed evidence, not architecture selections.

1. **There is no free universal shortcut.** Any learner must exploit assumptions/regularities about its task environment. We must identify useful inductive biases and test their transfer.
2. **Computation and memory are coupled.** Storing, retrieving, moving and updating information can cost more than arithmetic.
3. **Learning itself has a cost.** We must measure persistent writes and adaptation, not just inference.
4. **Memory can reduce repeated computation**, but storage and lookup have costs and failure modes.
5. **Biological inspiration is not an efficiency guarantee.** A brain-like algorithm implemented on a conventional phone may be slower or more expensive.
6. **Local learning is not automatically cheaper than backpropagation.** Iteration and convergence must be included.
7. **Sparse activity is only useful when the hardware can exploit sparsity efficiently.**
8. **Exact procedures are often better than learned approximations** for structured deterministic tasks.
9. **Causal/world models may support planning and data efficiency**, but model errors and planning costs are central risks.
10. **A hybrid system may be useful**, but modularity introduces routing and coordination overhead; it must beat simpler alternatives.
11. **General-purpose capability is not proven by a collection of narrow benchmark wins.** We need transfer, compositionality, retention and robustness.
12. **AIXI/Solomonoff-style theoretical universality is not directly implementable under finite resources.** Practical bounded approximations need explicit assumptions and limits.

---

# 6. The central research hypotheses

Each hypothesis must have a disconfirming experiment. No hypothesis is a design decision.

| ID | Hypothesis | What would falsify it |
|---|---|---|
| H1 | Selective computational reuse can improve lifetime efficiency more than parameter compression alone. | Lookup, cache maintenance and storage costs exceed recomputation on representative workloads. |
| H2 | A learner can acquire useful concepts with sparse, gated, low-write updates. | It needs nearly dense updates or loses too much accuracy, transfer or retention. |
| H3 | Temporary learning state followed by selective consolidation reduces persistent update cost. | Consolidation overhead, forgetting or delayed learning outweighs write savings. |
| H4 | Compositional symbolic/vector representations can encode reusable relationships compactly. | Required dimensions, collision rates, binding operations or retrieval costs grow too quickly. |
| H5 | Iterative/equilibrium computation can reuse state and avoid expensive deep sequential processing. | Convergence takes too many steps, becomes unstable or costs more than a direct computation. |
| H6 | Causal and predictive models can improve sample efficiency and planning. | Prediction error compounds or planning costs exceed the benefit over direct policies/exact tools. |
| H7 | A compact general procedure learner can discover and reuse algorithms across tasks. | It only memorises task patterns or fails on larger/unseen input structures. |
| H8 | Adaptive computation can allocate effort according to uncertainty and task difficulty. | Routing/estimation overhead is too high or easy exits harm difficult cases. |
| H9 | A heterogeneous set of mechanisms can outperform a monolithic learner. | Coordination, duplicated representations and integration overhead erase quality/resource gains. |
| H10 | A representation objective based on predictive sufficiency and compactness can improve transfer. | It discards details needed for exact, rare, causal or safety-critical tasks. |
| H11 | Hardware-aware locality can produce greater real efficiency than abstract operation-count reduction. | Actual phone measurements show no benefit after data movement and kernel overhead. |
| H12 | A small core can learn when to invoke deterministic procedures, memory, search or specialised computation. | Selection errors or orchestration cost reduce end-to-end task success. |

---

# 7. Experimental programme

## Stage 0 — Freeze requirements and remove contradictions

**Purpose:** ensure every future session and tool uses the correct research constraints.

Tasks:
1. Read all canonical project files.
2. Mark older model-selection and pretrained-checkpoint suggestions as superseded.
3. Ensure no architecture is privileged.
4. Freeze the resource accounting definitions in Section 3.
5. Create a research-source register with evidence type, peer-review status, publication date, assumptions, limitations, licence and exact claim supported.

Acceptance:
- One source of truth.
- No conflict about from-scratch/random initialisation.
- No hidden teacher/distillation assumption.
- No architecture selection.

## Stage 1 — Build a rigorous research map

**Purpose:** understand the scientific landscape before implementation.

Research work packages:
- R1: information theory, algorithmic information, MDL, compression and computational complexity;
- R2: memory, amortised computation, resource-rational analysis and caching;
- R3: local learning, predictive coding, equilibrium propagation, Forward-Forward and competitive plasticity;
- R4: continual learning, consolidation, replay, sparse updates and online learning;
- R5: HDC/VSA and compositional representations;
- R6: spiking, neuromorphic, reservoir, cellular and physical computing;
- R7: causal representation, world models, active perception and planning;
- R8: program induction, algorithmic reasoning, symbolic computation and formal methods;
- R9: mobile hardware, memory traffic, runtime behaviour and energy measurement.

For each paper:
1. Prefer original peer-reviewed papers and primary experimental sources.
2. Read the method, not only the abstract.
3. Extract the actual equations/algorithm.
4. Record dataset, task, scale, hardware, baselines and metrics.
5. Identify assumptions and limitations.
6. Find independent replications or contradictory results.
7. Record what would be needed to reproduce it on our available resources.
8. Label evidence as theoretical, simulation, software benchmark, physical hardware or review.
9. Do not compare results across incompatible hardware/workloads as if they were controlled.

Acceptance:
- Research matrix with at least the foundational sources and a clear gap map.
- No claim that one candidate is best.
- Explicit unresolved questions and next searches.

## Stage 2 — Build the experimental measurement harness

**Purpose:** make all future ideas falsifiable and comparable.

Start with Python standard library and existing repository CI. Add dependencies only when a clear experiment requires them.

The harness must record:
- code revision, seed and configuration;
- task/dataset generation method and version;
- train/validation/test separation;
- initialisation and model/state size;
- number of learned parameters or state elements;
- training steps and update counts;
- CPU time and wall time;
- peak process memory where measurable;
- persistent storage bytes and writes;
- number of operations/iterations where instrumentable;
- inference latency, repeated-query latency and cache hit rate;
- quality, calibration and error categories;
- retention and forgetting after sequential learning;
- experiment environment and evidence type.

For Android, later add:
- cold/warm start and time to first useful result;
- process RSS/PSS and peak memory;
- battery/power measurements with method and uncertainty;
- temperature and throttling;
- UI jank and background interference;
- exact device, Android version and runtime.

Do not label CPU time or operation count as measured energy. Energy proxies must be labelled proxies. Phone battery percentage alone is too coarse to support precise joule claims.

Acceptance:
- reproducible CPU tests;
- results saved as machine-readable JSON;
- schema validation and CI;
- explicit distinction between synthetic, host, emulator and physical-device evidence.

## Stage 3 — Mechanism-isolating experiments

Do not create a complete assistant yet. Build tiny, transparent experiments.

### E1. Learn versus store versus recompute
Task: repeated arithmetic, graph/path queries, sequence patterns and structured transformations.
Compare:
- recompute every time;
- exact memoization;
- compressed result cache;
- learned amortised predictor;
- retrieval from external memory.

Measure: quality, latency, memory, writes, cache hit/miss, invalidation cost and break-even repetition count.

### E2. Sparse and gated learning
Task: small classification and relational learning with random initialisation.
Compare:
- dense gradient updates;
- thresholded updates;
- competitive/path-restricted plasticity;
- sparse random updates;
- local Hebbian/three-factor rules where defined.

Measure: convergence, quality, total update count, write volume, compute and retention.

### E3. Temporary state and consolidation
Task: sequential streams with recurring and conflicting concepts.
Compare:
- immediate persistent update;
- temporary fast state with periodic consolidation;
- replay-based consolidation;
- no consolidation baseline.

Measure: adaptation delay, retention, forgetting, writes, state size and recovery.

### E4. Compositional representation
Task: encode entities, relations, role/filler bindings, sequences and nested structures.
Compare:
- symbolic structures;
- binary HDC/VSA;
- sparse HDC/VSA;
- low-precision distributed vectors;
- learned compact representations from random initialisation.

Measure: retrieval accuracy, binding/unbinding error, collision rate, capacity, memory bytes, operations and compositional depth.

### E5. Iterative and dynamical computation
Task: associative recall, constraint satisfaction, denoising, small graph problems.
Compare:
- direct feed-forward computation;
- recurrent state update;
- fixed-point/equilibrium solver;
- reservoir/readout approach;
- exact algorithm baseline.

Measure: convergence steps, stability, energy proxy, peak state, quality and cold/warm latency.

### E6. Causal model and planning
Task: synthetic environments with known causal graphs and controllable interventions.
Compare:
- correlation-only predictor;
- causal graph learner;
- learned latent dynamics;
- exact model-based planner;
- direct policy and bounded search.

Measure: causal recovery, intervention prediction, counterfactual accuracy, long-horizon error and task reward per compute.

### E7. Algorithm discovery and execution
Task: sorting, searching, shortest paths, dynamic programming and arithmetic; train only from random initialisation or explicit algorithmic supervision, not pretrained teachers.
Compare:
- exact algorithm;
- program/template search;
- small learned executor;
- hybrid procedure selector plus executor.

Test larger input sizes and unseen compositions. CLRS can inform benchmark design, but our own small controlled tasks should make the assumptions transparent.

### E8. Adaptive computation and control
Task: mixed simple/hard requests with known difficulty.
Compare:
- fixed compute;
- confidence-based early exit;
- value-of-computation allocation;
- exact fast path plus learned deep path;
- no routing baseline.

Measure total task cost and quality, including the routing overhead.

## Stage 4 — Replicate and challenge promising mechanisms

For each candidate that passes initial tests:
- repeat with multiple seeds;
- vary data order and task difficulty;
- test distribution shifts and compositional novelty;
- measure worst cases, not only averages;
- reproduce with an independent implementation where practical;
- compare against a simple non-learning baseline;
- search for a smaller explanation of the observed gain;
- record negative results.

A single successful toy task is not sufficient. Require a coherent family of tasks and a credible explanation of why the gain should transfer.

## Stage 5 — Architecture synthesis

Only after Stage 4:
1. Identify mechanisms with independently replicated benefits.
2. Estimate their combined memory, compute, update and coordination costs.
3. Construct the smallest integrated prototype.
4. Compare at least two system designs: the simplest winning mechanism and the proposed combination.
5. Test whether shared state and representations actually reduce total cost.
6. Retain replaceable boundaries so failed hypotheses can be removed without rewriting everything.
7. Record why every component exists and what measured result justifies it.

Possible outcome: one novel mechanism, a hybrid, a compact neural core with deterministic computation, or a result that the current resource target is not yet feasible. Do not force a hybrid just because the vision has many capabilities.

## Stage 6 — From-scratch learning prototype

Once a computational foundation has passed mechanism-level tests:
- specify the model/state representation mathematically;
- define the learning objective and update rule;
- implement from random initialisation;
- create lawful, documented synthetic and real datasets;
- train on available CPU only at first;
- save checkpoints and full experiment metadata;
- test learning, retention, generalisation and inference independently;
- profile memory, writes and latency;
- state honestly what the prototype can and cannot do.

This prototype is a proof of the chosen learning mechanism, not yet the universal assistant.

## Stage 7 — Expand capability and knowledge

Only after a stable learning foundation:
- language and multilingual semantics;
- general reasoning and algorithmic execution;
- memory and governed continual learning;
- Gaudiya Vaishnava source-grounded knowledge as an early high-priority domain;
- vision and image understanding;
- audio and speech;
- temporal/video understanding;
- generation and editing;
- planning and Android agentic execution.

Do not assume one representation or one learning rule will necessarily be optimal for every modality. Share components only when measurements justify it.

For the spiritual knowledge system, preserve source provenance, full purports, edition context, tradition distinctions and rights review. Retrieval and a verified knowledge base may be more appropriate for updating factual/scriptural knowledge than rewriting model weights.

## Stage 8 — Android and constrained-device validation

Before calling the system lightweight:
- establish baseline phone behaviour without the AI;
- measure idle overhead and active task overhead;
- test with Android and foreground apps under realistic memory pressure;
- measure model loading, memory residency, cold/warm latency and thermal throttling;
- test CPU-only fallback;
- test offline operation and cancellation;
- test data flow and permissions;
- validate on the 4 GB legacy target if a physical device becomes available;
- validate on the Vivo T4x only when the user can run the build and report or capture measurements.

A desktop/CI result is not an Android result.

---

# 8. Benchmark design: prove capability, not just efficiency

Create a benchmark suite that isolates distinct intelligence properties. Do not reduce intelligence to one score.

| Capability | Initial controlled task | Required generalisation |
|---|---|---|
| Pattern discovery | Synthetic sequences and transformations | Longer sequences and changed generators |
| Compression/abstraction | Repeated structures with latent rules | New combinations and noise |
| Associative memory | Store/retrieve key–relation–value structures | Interference, partial cues and scale |
| One-shot adaptation | New task from a few examples | Transfer to related but unseen tasks |
| Continual learning | Sequential non-stationary task stream | Retain old skills while learning new ones |
| Compositionality | Combine known primitives into new structures | Held-out combinations and deeper nesting |
| Causal reasoning | Synthetic structural causal models | Interventions and counterfactuals |
| Planning | Small deterministic environments | Longer horizons and changing constraints |
| Algorithmic reasoning | Sorting, search, graphs, dynamic programming | Larger inputs and unseen compositions |
| Multimodal grounding | Start later with paired synthetic/curated data | Cross-modal transfer and temporal tasks |
| Tool/agent execution | Sandboxed deterministic tool environment | Multi-step tasks, errors and recovery |
| Uncertainty | Ambiguous and out-of-distribution examples | Calibrated abstention and safe escalation |

Benchmark governance:
- Keep test generators and held-out seeds separate from development.
- Avoid training/test leakage through generated templates.
- Include adversarial and near-miss cases.
- Record task difficulty and exact acceptance conditions.
- Use human evaluation only when objective metrics are insufficient.
- Never compare our results to unrelated paper numbers without reproducing the same setup.

---

# 9. Decision gates

Do not progress because a milestone date has arrived.

## Gate A — Scientific plausibility
The method has a precise mechanism, assumptions, known limits and a falsifiable prediction.

## Gate B — Reproducibility
The result repeats across seeds and independent test cases.

## Gate C — Capability
The method solves a useful family of tasks and generalises beyond memorised examples.

## Gate D — Efficiency
The improvement remains after counting all memory, compute, writes, routing, data movement, energy proxies and failure costs.

## Gate E — Integration
The method composes with other capabilities without unacceptable coordination cost.

## Gate F — Mobile feasibility
It runs on named physical Android hardware within measured quality, latency, memory, thermal, energy and privacy constraints.

## Gate G — Governance
Learning, knowledge updates, permissions, data provenance, rollback and user control are validated.

A candidate that fails a gate is revised, isolated or rejected. Do not hide failures.

---

# 10. Immediate work order

The next session should not begin by implementing an AI architecture.

**Work Package 1 — Research source matrix**
- Consolidate the sources in this document and the first-principles research document.
- Add primary papers for each research family, not only surveys.
- Record exact methods, task scale, baselines, hardware, limitations and reproducibility.
- Identify contradictory or negative results.
- Mark sources that need full-text inspection.

**Work Package 2 — Research gaps**
- Identify the most consequential unknowns for a software implementation on an ordinary mobile CPU.
- Separate ideas requiring specialised hardware from those testable in software now.
- Prioritise experiments by expected information gain, cost and relevance to the user's resource target.

**Work Package 3 — Experimental harness audit**
- Inspect existing training and benchmark infrastructure.
- Keep only architecture-neutral tools that genuinely help.
- Ensure random initialisation, seed control, checkpointing and resource measurement.
- Do not start model training until the experiment question is precise.

**Work Package 4 — First two mechanism experiments**
Select the two experiments with the highest expected information gain and lowest implementation cost. A likely pair to evaluate is (a) computational reuse versus recomputation and (b) sparse/gated learning versus dense updates. These are provisional priorities, not preselected winners.

Each work package must leave a committed artifact, tests or measurable result.

---

# 11. What must not happen

- Do not jump to a Transformer, SSM, RNN, spiking network, HDC, neuromorphic system, symbolic engine or hybrid as the answer.
- Do not assume brain-inspired equals efficient.
- Do not assume fewer parameters means less total resource use.
- Do not assume sparse activity saves energy without compatible hardware.
- Do not assume local learning is faster or more accurate than backpropagation.
- Do not assume compression preserves all useful knowledge.
- Do not assume a world model is accurate enough for long-horizon planning.
- Do not use an uncomputable theoretical ideal as an implementable recipe.
- Do not train on third-party pretrained model outputs or distil a teacher without explicit approval.
- Do not claim that a toy model is a capable assistant.
- Do not claim that a paper result is our result.
- Do not claim Android performance without a physical-device test.
- Do not create more architecture diagrams instead of testing mechanisms.
- Do not add features or dependencies before their computational value is demonstrated.
- Do not let the project drift into a generic chatbot roadmap.

---

# 12. Session handoff template

At the end of every work session, update the dashboard and append a short entry containing:

- **Research question / work package**
- **Sources inspected** (primary source links)
- **Hypothesis**
- **Experiment or analysis performed**
- **Results and exact environment**
- **What failed or remains uncertain**
- **Resource cost**
- **Decision** (accept provisionally / reject / revise / insufficient evidence)
- **Next bounded task**
- **Commit SHA**

Never say “research complete” when only a search result or abstract was read. Use explicit evidence labels: search result, abstract, full paper, reproduced code, local experiment, CI experiment, physical-device experiment.

---

# 13. Final position

The correct next step is not to invent another architecture. It is to build a disciplined process capable of discovering one.

The most promising leads currently involve the interaction between compact representation, computational reuse, selective learning, continual adaptation, causal/world modelling, compositional algorithm execution and hardware-aware data movement. None has yet demonstrated the full desired result, and several attractive approaches have important negative findings.

The project should move quickly through small experiments, but slowly in its claims. If a hypothesis is weak, reject it early. If it survives repeated tests, invest more. If several mechanisms combine well, prove that the combined system is better than its parts.

**The success criterion is not resemblance to existing AI. It is a demonstrably useful intelligence system with a substantially better capability-to-resource frontier, built from our own learning system and validated under real constraints.**

