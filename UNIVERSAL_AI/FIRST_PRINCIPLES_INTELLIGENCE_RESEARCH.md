# First-Principles Intelligence Research Programme

**Date opened:** 2026-12-07  
**Status:** Open research programme; no architecture selected  
**Scope:** Fundamental computational principles for highly capable intelligence under severe storage, memory, compute, energy, latency and thermal constraints.

## 1. Why this programme exists

The project is not to shrink a conventional AI design by default. It is to discover, through research and falsifiable experiments, whether a different computational foundation can deliver much greater useful capability per unit of total lifetime resource cost.

No current architecture family is privileged. Transformers, recurrent/state-space systems, spiking systems, hyperdimensional/vector-symbolic systems, neuromorphic approaches, symbolic systems, world-model approaches, memory-centric designs, hybrid systems and entirely new combinations are hypotheses or sources of ideas—not predetermined answers.

The research must not assume that biological intelligence is directly reproducible in software, that brain-inspired systems are automatically efficient, that compression automatically creates intelligence, or that a smaller parameter count means lower total cost.

## 2. Research question

What computational mechanisms are sufficient for a system to acquire reusable representations, learn from limited experience, retain and revise knowledge, reason causally, plan, perceive, communicate and act—and how can those mechanisms be implemented with exceptionally low total resource cost on ordinary mobile hardware?

The target is not a paper claim or a toy benchmark. The target is a reproducible working system with measured capability and resource use on constrained Android devices.

## 3. Define efficiency correctly

Evaluate total lifetime cost, not model size alone:

- **Acquisition cost:** compute, energy, data and time to learn.
- **Update/write cost:** cost of modifying learned state and preserving prior capability.
- **Inference/read cost:** compute and energy to use what is already learned.
- **Memory cost:** model state, working state, persistent memory, indexes, caches and metadata.
- **Movement cost:** data transfer between CPU, GPU, NPU, RAM, storage and modules.
- **Coordination cost:** routing, synchronisation, orchestration and module activation.
- **Recovery cost:** error detection, correction, rollback and relearning.
- **Interaction cost:** end-to-end latency, foreground jank, battery, heat and background overhead.

Report quality-resource Pareto frontiers. A system that is tiny but incapable, fast but unreliable, or efficient only because it omits necessary work is not a success.

## 4. Foundational research domains

Research across disciplines rather than treating contemporary language-model papers as the whole field.

### A. Information, compression and representation
Study Shannon information theory, algorithmic information, minimum description length, rate-distortion, information bottleneck, sufficient statistics, compositional representations and the limits of compressibility. Ask what information is reusable, what can be discarded, and when compression destroys distinctions needed for reasoning.

### B. Learning mechanisms and plasticity
Study local learning rules, credit assignment, sparse updates, metaplasticity, online learning, continual learning, consolidation, replay, interference, stability-plasticity trade-offs and sample efficiency. Separate the cost of learning from the cost of inference. Measure whether updates can be sparse, local, reversible and safely consolidated.

### C. Memory as computation
Study working memory, persistent state, associative memory, attractor dynamics, episodic/semantic/procedural distinctions, memoization, amortized inference, caching, external memory and computational reuse. Ask what should be recomputed, cached, compressed, generalised or discarded.

### D. Reasoning, causality and planning
Study causal inference, counterfactual reasoning, program induction, search, constraint solving, probabilistic inference, model-based planning, hierarchical control, compositionality and verification. Compare learned approximate computation with exact deterministic procedures where appropriate.

### E. Perception, action and developmental learning
Study active perception, sensorimotor learning, embodied cognition, developmental learning, self-supervised learning from interaction, curiosity/information gain and learning from sparse feedback. Do not assume text prediction is the universal substrate for every capability.

### F. Dynamical systems and alternative computation
Study recurrent dynamics, state-space systems, attractor networks, reservoir computing, spiking/event-driven computation, hyperdimensional/vector-symbolic computation, cellular automata, analog/in-memory computation, neuromorphic systems and hybrid symbolic-neural systems. Evaluate actual implementation overhead, not conceptual elegance.

### G. Hardware, operating systems and physical limits
Study memory hierarchy, data movement, cache locality, integer/fixed-point arithmetic, SIMD, mobile CPU/GPU/NPU scheduling, quantisation, sparse kernels, thermal throttling, power states, Android process lifecycle and storage I/O. Co-design algorithms for hardware that actually exists on target phones.

### H. Cognitive architectures and systems integration
Study functional decomposition, global workspaces, blackboard systems, modular cognition, event-driven orchestration, control loops, tool use, fault containment and safe autonomy. Compare monolithic, modular and hybrid systems using identical end-to-end workloads.

## 5. Initial evidence—not conclusions

The first literature scan suggests several research leads:

1. Biological learning has costs beyond inference. A 2023 review argues that learning and memory formation consume meaningful energy and surveys more energy-efficient plasticity rules. This supports measuring update cost independently.  
   Pache & van Rossum, *Energetically efficient learning in neuronal networks* (2023): https://doi.org/10.1016/j.conb.2023.102779

2. Memory can reduce computation by reusing prior results rather than recomputing them.  
   *Memory as a Computational Resource* (Trends in Cognitive Sciences, 2021): https://doi.org/10.1016/j.tics.2020.12.008

3. Hyperdimensional/vector-symbolic computing offers a different representation and operation family, but its real-world scaling and limitations require careful testing.  
   ACM Computing Surveys, *A Survey on Hyperdimensional Computing aka Vector Symbolic Architectures*, Parts I and II: https://doi.org/10.1145/3538531 and https://doi.org/10.1145/3558000

4. Brain-inspired computing spans neuromorphic, hyperdimensional, reservoir and in-memory approaches, but comparing efficiency is difficult and requires normalised workloads and metrics.  
   *Brain-inspired computing systems: a systematic literature review* (2024): https://doi.org/10.1140/epjb/s10051-024-00703-6

5. Neuromorphic/event-driven designs are not automatically efficient. Published benchmarking reports major gaps from biological efficiency, while later work identifies memory and event-processing overheads in practical implementations.  
   https://doi.org/10.3389/fnins.2022.873935  
   https://pmc.ncbi.nlm.nih.gov/articles/PMC11007209/

6. Minimum-description-length and information-bottleneck ideas offer formal tools for studying compact representations and generalisation, but compression alone is not a guarantee of learnability or intelligence.  
   https://proceedings.mlr.press/v115/wu20b.html  
   https://proceedings.neurips.cc/paper_files/paper/2023/hash/054e9f9a286671ababa3213d6e59c1c2-Abstract-Conference.html

7. Human cognitive systems can reuse summaries of previous inferences, suggesting selective amortisation rather than retaining every intermediate computation.  
   https://pubmed.ncbi.nlm.nih.gov/29793110/

These sources are starting points, not proof that any one mechanism should be adopted. Every important result must be read in full where accessible, its assumptions and limitations extracted, and its claims independently checked against primary studies.

## 6. Hypotheses to test (not architecture decisions)

- H1: Reducing redundant computation through selective reuse may yield greater end-to-end efficiency than reducing parameter count alone.
- H2: Learning cost can be reduced by selective, gated and sparse updates without unacceptable loss of adaptability.
- H3: A compact persistent state plus external episodic/semantic memory may outperform storing every learned detail in model parameters for some task families.
- H4: A system that separates exact procedures, learned approximations and uncertainty-aware search may solve many tasks with less compute than a single general-purpose generator.
- H5: Conditional computation is beneficial only when routing and data-movement overhead are lower than the computation it avoids.
- H6: Event-driven or sparse activity is beneficial only at sufficiently high sparsity and with suitable hardware/runtime support.
- H7: Compositional representations may improve systematic generalisation and reuse, but their construction and binding costs must be counted.
- H8: Hardware-aware co-design from the beginning may produce larger practical gains than post-training compression.
- H9: A small number of learned reusable abstractions may explain many observations, but overly aggressive compression risks erasing rare, safety-critical or tradition-specific distinctions.
- H10: The best system may be heterogeneous: different computational mechanisms for perception, memory, reasoning, generation and control, coordinated through a small common protocol. This must be compared against simpler alternatives.

## 7. Experimental method

### Stage 1 — Build a question map
For each research domain, record:
- precise problem and operational definition;
- strongest primary sources and independent replications;
- assumptions, boundary conditions and known failure modes;
- competing explanations;
- mathematical or algorithmic mechanism;
- what can be implemented on ordinary Android hardware;
- what measurement would falsify the idea.

### Stage 2 — Create minimal competing experiments
Do not build a large integrated architecture first. Implement the smallest experiment that isolates one mechanism. Use synthetic tasks initially, then controlled real-world datasets with fixed splits and documented licences.

### Stage 3 — Compare under equal constraints
All candidates receive the same data, task definitions, quality floors, training allowance and target hardware conditions. Include simple deterministic baselines and conventional baselines as measurement controls, not as architectural templates.

### Stage 4 — Test transfer and composition
A candidate must demonstrate more than one narrow benchmark. Test unseen combinations, distribution shifts, multi-step tasks, retention after updates, robustness, and composition with other capabilities.

### Stage 5 — Measure the whole system
Capture:
- capability and error profile;
- training/acquisition compute and energy;
- update cost and retention/forgetting;
- cold/warm latency and time-to-first-useful-result;
- peak/steady RAM and memory traffic where measurable;
- model, index, cache, APK and update storage;
- CPU/GPU/NPU utilisation, energy, temperature and throttling;
- data movement, routing, orchestration and idle overhead;
- reproducibility and variance.

### Stage 6 — Replicate and challenge
Repeat promising experiments with different seeds, data orders and workloads. Attempt to reproduce results independently. Actively search for counterexamples and negative results. No architecture is promoted based on one favourable run.

### Stage 7 — Select only after evidence
Choose mechanisms by measured contribution to the total quality/resource frontier, implementation feasibility, maintainability, privacy, safety and compatibility with constrained Android hardware. Record rejected alternatives and why they lost.

## 8. Mandatory falsification questions

For every proposal:
1. What exactly is cheaper, and what hidden cost may have moved elsewhere?
2. Does it improve useful capability or merely a proxy metric?
3. Does it still work when the task is unfamiliar?
4. Does learning one thing damage earlier capabilities?
5. Does it require more persistent data than claimed?
6. Is the apparent gain caused by a favourable dataset, hardware, batch size or implementation?
7. Does it remain beneficial on a low-end Android CPU without specialised hardware?
8. Is the gain larger than measurement noise?
9. Can a simpler algorithm achieve the same result?
10. What result would make us abandon this hypothesis?

## 9. Research governance

- No architecture is selected in advance.
- No pretrained checkpoint is adopted as the project's foundation or final model. Existing systems and papers may be studied as research references and controls; project-owned model weights must be trained from random initialisation unless the user separately approves a change.
- Do not claim novelty without a documented prior-art and, where appropriate, patent search.
- Do not confuse biological inspiration with biological equivalence or efficiency.
- Do not treat a survey abstract, press release, preprint or benchmark headline as sufficient evidence.
- Record negative results, failed reproductions and uncertainty.
- Keep code experiments isolated from the production Smaranam app.
- Do not claim physical-device performance until measured on the actual device.
- Keep the spiritual knowledge corpus and Android agent as important applications, but do not let either prematurely determine the core intelligence mechanism.

## 10. Immediate work packages

1. Create a research taxonomy and bibliography with primary-source links, source quality, date, assumptions and limitations.
2. Read foundational work in information theory, MDL, computational memory, local plasticity, causal learning, dynamical systems and alternative computing.
3. Build a mechanism-level comparison matrix—not a model shopping list.
4. Define common toy tasks that isolate compression, one-shot adaptation, continual learning, memory reuse, causal reasoning, planning and compositional generalisation.
5. Implement a tiny reproducible experiment harness with CPU/RAM/time/storage measurement and explicit limits.
6. Run at least two competing implementations per research question where practical; retain baselines and negative results.
7. Produce an evidence-based architecture decision only after repeated experiments show a practical winner or a justified hybrid.

## 11. Definition of a successful research milestone

A milestone is successful only when it produces a durable artefact: a verified literature synthesis, a reproducible experiment, a benchmark result, a tested implementation, or a decision supported by evidence. Reading lists and architecture diagrams alone do not count as proof.

**Current conclusion:** research remains open. The only defensible decision today is to withhold architecture selection and investigate the computational foundations and their practical costs systematically.
