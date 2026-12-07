# AI-Directed Cloud Training and Research Loop

**Decision:** adopt AI-assisted, cloud-executed research and training as a core development method. The AI agents help design, implement, run and analyse experiments; the trained model's own weights are still learned by numerical optimisation from data. Instructions alone do not magically create learned weights.

## 1. Intended workflow

1. User gives a high-level instruction or research goal.
2. A research planner breaks it into falsifiable hypotheses and bounded tasks.
3. A coding agent inspects the project, writes or modifies experiment code and adds tests.
4. A reviewer agent checks mathematical correctness, data provenance, licensing, privacy, resource limits and whether the experiment answers the hypothesis.
5. A cloud execution worker runs approved jobs on available compute.
6. The worker records logs, metrics, checkpoints and exact code/data/config hashes.
7. An analysis agent compares results against baselines and prior experiments, identifies failures and proposes the next experiment.
8. A gatekeeper checks tests, resource ceilings, quality floors and policy requirements.
9. Only a validated result is merged into the research line; architecture changes remain reversible.
10. The user receives a plain-language summary with evidence and next steps.

This is a closed-loop AI research workflow, not a claim of fully autonomous scientific truth. Human approval remains required for spending, external account creation, private-data uploads, destructive changes, production integration and major irreversible decisions.

## 2. Separation of roles

- **Planner:** turns goals into hypotheses, tasks and acceptance criteria.
- **Builder:** writes the experiment and training code.
- **Reviewer:** independently audits implementation, maths, data/licence/privacy and safety.
- **Executor:** runs fixed jobs in a sandboxed cloud worker.
- **Analyst:** interprets metrics and compares controlled experiments.
- **Archivist:** writes reproducible experiment records and updates project memory.
- **Gatekeeper:** rejects runs that violate budgets, provenance rules or test/quality requirements.

Initially these roles may be performed by ChatGPT across separate review steps and deterministic scripts; do not pretend there are independent agents if the same model is doing all roles. Independent review should be a genuinely separate pass, preferably with different prompts or tools, and critical results should also be checked by deterministic tests.

## 3. Training is still numerical learning

For our own randomly initialised model:
- AI agents design the architecture and training recipe.
- A dataset pipeline provides permitted training examples.
- A training process computes predictions and loss.
- Backpropagation/optimisation updates our model's own weights.
- Evaluation tests generalisation on held-out examples.
- The AI research agents inspect the evidence and decide what experiment to try next.

The research agent's instructions modify the code and experiment plan; they do not replace gradient-based learning. The system must never report "trained" merely because code was generated or a notebook executed.

## 4. Cloud execution strategy with current resources

Confirmed available: ChatGPT/tools, GitHub repository and GitHub Actions, plus the user's Vivo T4x (8 GB RAM / 128 GB storage). No personal computer, dedicated GPU or separate training budget is available.

- Use GitHub Actions hosted CPU runners for deterministic tests and tightly bounded small experiments.
- GitHub standard public-repository Linux runners currently list 4 CPU, 16 GB RAM and 14 GB SSD; public standard runners are free/unlimited. Private repositories use included minutes and then charges. Verify repository visibility and account billing/usage before increasing workloads.
- Free Google Colab can offer GPU/TPU access, but availability and limits are dynamic, not guaranteed; sessions time out. It is a candidate for opportunistic experiments only, never the assumed continuous training backbone.
- Do not assume a free GPU service, stable session, persistent disk or guaranteed capacity.
- Check current service terms and account availability before use. No paid services, account creation, billing activation or private-data upload without user approval.
- Cloud workers should be ephemeral, least-privilege, network-restricted where possible, and receive only the dataset and source files needed for that run.
- Checkpoint frequently to approved artifact storage; never depend on a live notebook session surviving.
- Start with CPU proofs; use a free accelerator only when actually available and suitable.

## 5. Compute and experiment tiers

**Tier A — always feasible:** linting, unit tests, data validation, small synthetic learning proofs, architecture simulations and small CPU ablations.

**Tier B — opportunistic accelerator:** short experiments on a genuinely available free GPU/TPU session, with automatic checkpointing and strict time limits.

**Tier C — substantial pretraining:** only if lawful data, reliable accelerator capacity, storage and compute time become available. Estimate resource needs before execution. If not available, do not disguise a small experiment as large-scale training.

## 6. Strict safeguards

- No unapproved spending or external account creation.
- No private or sensitive data uploaded to cloud workers without explicit permission.
- Dataset cards and licence checks are mandatory.
- Every run records commit SHA, config, seed, data hash, environment, duration, resource use, metrics and checkpoint hash.
- Time, CPU, RAM, disk and network limits are enforced per job.
- No unbounded autonomous loops. Every run has a stop condition, maximum duration and retry limit.
- Candidate code runs in isolated branches/workspaces; never directly edits production/main.
- No self-modifying production code. The agent may propose changes; tests and review gates decide whether they can enter the research branch.
- Failed experiments are retained as evidence, not silently erased.
- The research agent cannot declare its own success; acceptance requires independent evaluation and reproducibility.

## 7. First implementation sequence

1. Fix and verify the existing training harness and CI end-to-end.
2. Add a structured experiment specification format (goal, hypothesis, model code entry point, dataset card, seed, budgets, metrics, timeout, acceptance).
3. Add a job runner that validates the specification, executes a bounded job and emits a machine-readable result.
4. Add an experiment ledger and artifact retention policy.
5. Add planner/builder/reviewer/analyst prompt contracts and deterministic gate checks.
6. Run a tiny random-initialised model experiment through the complete loop.
7. Only after the loop is reproducible, test opportunistic free GPU/TPU availability and short runs.
8. Keep developing original model architectures; existing models remain research references only.

## 8. Honest boundaries

AI-assisted research can accelerate coding, literature review, experiment selection and analysis. It cannot manufacture compute, data rights, or reliable conclusions. Free cloud GPU access is not guaranteed. The quality of an original general-purpose model will depend on the scale and quality of lawful training data, architecture, optimisation and actual compute. Progress must be measured and reported honestly.
