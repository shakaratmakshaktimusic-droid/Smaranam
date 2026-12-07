# First-Principles Compact Intelligence Architecture Research

**Status:** Research specification; no architecture selected or model implemented  
**Date:** 2026-12-07  
**Target:** High capability per parameter, per byte moved, per joule and per millisecond on Android, with T0 legacy devices treated as a first-class constraint.

## 1. Core research position

Do not begin with a large model and assume post-training compression will make it suitable. Begin with explicit device budgets and search for an architecture whose native operating point is small, memory-local and computationally economical.

This does not mean rejecting pretrained teachers or all existing model families. Strong teacher models can provide supervision; existing compact checkpoints provide baselines. The target deployed student should be designed and trained for the constrained operating point from the beginning.

The project must distinguish:
- Model-intrinsic efficiency: parameters, activations, attention/KV state, arithmetic and bytes moved.
- System efficiency: runtime kernels, memory mapping, accelerator support, scheduling, caching and lifecycle.
- Task efficiency: using deterministic code, retrieval or tools instead of invoking a generative model when that is sufficient.

All three are necessary. None alone is the solution.

## 2. What prior art already demonstrates

- MobileLLM (ICML 2024) studied sub-billion-parameter models for mobile use and found architecture choices important; its design uses deep-and-thin layers, embedding sharing and grouped-query attention. This is strong evidence that architecture—not just compression—can improve small-model quality. It is a baseline to study, not proof that its exact design is optimal for this project. https://proceedings.mlr.press/v235/liu24ce.html
- The 2026 on-device LLM survey identifies memory capacity and bandwidth, KV-cache behavior, quantization, distillation and runtime/kernel co-design as coupled determinants of real performance. https://doi.org/10.1007/s10462-026-11538-1
- Efficient multimodal research shows that shared representations and compact modality encoders are possible, but a shared embedding does not automatically provide shared reasoning or efficient generation. https://doi.org/10.1007/s44267-025-00099-6
- SlimLM demonstrates mobile-oriented document assistants across 125M–1B parameter variants on a Galaxy S24. Its domain focus and newer phone evidence do not establish broad general intelligence or legacy-device feasibility. https://aclanthology.org/2025.acl-demo.42/

## 3. Architecture families to compare, not prematurely choose

| Candidate | Potential advantage | Main risk / falsifiable question |
|---|---|---|
| Deep-and-thin decoder with shared embeddings and GQA | Lower embedding duplication and KV state; architecture tuned for sub-billion scale | Does depth hurt sequential latency or training stability on target kernels? |
| Recurrent/state-space or hybrid attention model | Potentially lower long-context state and linear-time sequence processing | Does quality, retrieval precision or parallel hardware utilization fall? |
| Conditional-depth / early-exit network | Easy requests can use fewer layers or steps | Can confidence predict when early exit is safe without hard-query quality collapse? |
| Fine-grained conditional experts | More total stored knowledge/capacity than active compute per token | Routing, expert memory residency and bandwidth may erase theoretical savings |
| Latent bottleneck / compressed semantic workspace | Bound multimodal input and cross-modal context size | Does compression discard details needed for spatial, temporal or exact reasoning? |
| Small recurrent memory plus retrieval/tool substrate | Persistent facts need not occupy a huge attention context | Retrieval errors, stale memory and multi-hop reasoning may become bottlenecks |
| Hybrid compact neural core + deterministic execution | Avoid neural inference for exact, structured or reversible operations | Tool selection and error recovery must be reliable |

## 4. Design constraints to place before model design

For each hardware tier, define a budget vector before selecting layer counts or model width:

B = (installed_bytes, idle_incremental_RAM, peak_PSS, TTFT, decode_latency, energy_per_task, thermal_delta, foreground_jank, quality_floor)

T0 is the 4 GB / older-SoC target. Reserve substantial RAM for Android and foreground apps; do not assume the full advertised RAM belongs to the model. Actual limits must be measured on physical devices. T1/T2 are higher tiers, not excuses to abandon T0.

The first experiments should measure model-only and end-to-end costs separately:
- parameter and artifact size;
- resident weights, activation peak and KV state;
- bytes read/written per token where instrumentation permits;
- prefill and decode latency separately;
- cold start, warm start and model-switch cost;
- energy and thermal behavior over sustained use;
- quality on held-out language, reasoning, multilingual and tool-use tasks.

## 5. Experimental sequence

### Experiment A — Establish credible compact baselines
Run at least two genuinely mobile-oriented compact checkpoints with identical prompts, tokenizer settings, context limits, decoding policy and datasets. Include a MobileLLM-family candidate and a second independently designed compact family. Record model/license/checkpoint hashes and artifact sizes. Do not compare paper numbers from different devices as if they were controlled measurements.

### Experiment B — Architecture ablations
Where reproducible code/checkpoints permit, compare:
1. embedding sharing on/off;
2. GQA/MQA vs standard multi-head attention;
3. deep-thin vs wider-shallower shape at comparable parameter count;
4. recurrent/state-space/hybrid alternative;
5. fixed depth vs confidence-calibrated adaptive depth;
6. dense vs conditional experts only when the runtime can execute the sparse path efficiently.

Change one major variable at a time, then test interactions.

### Experiment C — Memory-first context design
Compare full KV cache, grouped-query attention, quantized KV, bounded rolling context, retrieval-backed memory and compressed semantic summaries. Measure quality loss and total latency, not just cache bytes.

### Experiment D — Training feasibility
First reproduce/deploy existing public checkpoints. Only then train small controlled experiments from scratch or distil from teachers if compute and data budgets are available. Keep teacher outputs, training corpus licensing, filtering, provenance and contamination checks documented. No claim of broad capability from tiny toy training.

### Experiment E — Shared multimodal foundation
Start with a compact text reasoning core. Add one modality at a time using small encoders and a typed semantic interface. Test whether sharing reduces total installed bytes and peak RAM without degrading modality-specific tasks. Retain specialist decoders when generation objectives differ.

## 6. Go/no-go gates

An architecture advances only if it:
- meets the minimum quality floor on held-out tasks;
- improves at least one primary resource metric without unacceptable regressions elsewhere;
- does not create hidden network dependencies or leak user data;
- has a reproducible checkpoint, license, tokenizer, runtime and conversion path;
- can be benchmarked under the same workload as alternatives;
- passes adversarial, multilingual and regression tests.

A smaller model that loses essential reasoning is not a win. A faster model that heats the device or freezes foreground apps is not a win. A model with low parameter count but high memory traffic is not automatically efficient.

## 7. Current decision

**No winning architecture selected.** The evidence supports investigating native compact architectures, especially deep-and-thin/shared-embedding/GQA designs and memory-first sequence/context approaches. It does not yet justify inventing a wholly new neural architecture before reproducing baselines and defining training/evaluation resources.

The first implementation-ready output is the benchmark schema and validator in benchmarks/. Physical Android evidence remains pending.

## 8. Verified compact reasoning candidate: MobileLLM-R1 (research-only baseline)

The official MobileLLM-R1 repository reports:
- 140M, 360M and 950M variants, all text-in/text-out.
- Shared token embeddings; 4K base and 32K post-trained context variants.
- The 140M / 360M / 950M architectures use 15 / 15 / 22 layers respectively.
- Its published benchmark table reports substantial gains for the 360M and 950M reasoning variants over several similarly sized compact baselines on MATH500 and GSM8K. These are the authors' reported results, not independently reproduced measurements by this project.
- Its published training recipe is large: pretraining phases use 16 nodes × 8 GPUs and multi-trillion-token data; mid-training and SFT also use substantial GPU resources. This is not a realistic training recipe for our current resources.
- **License blocker:** the official repository's LICENSE is the FAIR Noncommercial Research License. It expressly restricts use of the materials and outputs to noncommercial research uses. Therefore do not ship these weights, derivatives or their outputs in a distributed/commercial Smaranam product unless a suitable separate permission/license is obtained. Use only as a research reference/baseline after reviewing the terms.

Sources:
- Official repository and model architecture/training/results: https://github.com/facebookresearch/MobileLLM-R1
- Official license: https://github.com/facebookresearch/MobileLLM-R1/blob/main/LICENSE

### Decision
MobileLLM-R1 is valuable evidence that carefully designed sub-billion models can have meaningful reasoning ability, and its 140M/360M variants deserve technical study. It is **not** preselected as our model and is **not** approved for product integration. Its training recipe also reinforces why we should not promise to pretrain a competitive foundation model from scratch with current resources.

## 9. Candidate selection rule

Do not select solely by benchmark leaderboard or parameter count. Every candidate must pass:
1. License and redistribution review for weights, code, tokenizer, datasets and teacher-generated data.
2. Checkpoint provenance and reproducible hash.
3. Runtime conversion and operator coverage on Android.
4. Same-device measurement of peak PSS, cold/warm start, TTFT, decode latency, energy and sustained thermal behavior.
5. Held-out task quality, multilingual robustness, tool-use reliability and refusal/uncertainty behavior.
6. Foreground app responsiveness under realistic multitasking.

A model can be excellent research evidence yet unusable in the final product because of license, memory, runtime or quality constraints.


## 10. New 2026 research: MobileMoE and the danger of confusing active compute with total footprint

MobileMoE (2026) is directly relevant to our goal. Its authors report sub-billion active parameter variants (0.3–0.9B active) with 1.3–5.3B total parameters, using fine-grained routed experts plus shared experts. They report 2–4× fewer inference FLOPs than dense mobile baselines on their evaluated benchmarks and provide smartphone profiling. The MobileMoE-S model card reports 272M active / 1.3B total parameters and an INT4 weight footprint of approximately 0.68 GB.

Sources:
- Paper/preprint: https://arxiv.org/abs/2605.27358
- Official model card: https://huggingface.co/facebook/MobileMoE-S-SFT

**Interpretation for our design:**
- Conditional computation can improve capability per active FLOP, so it deserves a controlled experiment.
- Active parameters are not the same as total stored weights. The entire expert bank still consumes storage and may create loading, caching and memory pressure.
- A 0.68 GB INT4 weight footprint is not negligible on a 4 GB legacy phone once Android, KV cache, activations, runtime, modality models and foreground apps are included.
- Therefore, MoE is a candidate mechanism, not the architecture decision. Prefer a small total footprint and shared compact components; only use experts if their full resident/streamed cost beats a dense alternative on actual T0/T1 devices.
- Do not let a stronger device silently load a larger expert bank. The same fixed lightweight design and budgets apply across tiers.

This research strengthens the requirement to measure both active compute and total footprint. It does not justify making the system larger.


## 11. Further 2026 research: latency-guided mobile design and nested experts

### MobileLLM-Flash (ACL Industry 2026)
The paper describes hardware-in-the-loop architecture search under mobile latency constraints, targeting near-real-time response and broad hardware compatibility. It emphasizes models deployable without custom kernels and compatible with standard mobile runtimes such as ExecuTorch.

**Project implication:** do not select a model from parameter count or desktop FLOPs alone. Search and benchmark with actual mobile latency constraints, and prefer architectures that map to standard runtime operators rather than requiring fragile custom kernels. Reproduce the paper's methodology where possible; do not assume its reported result transfers to our target devices.

Source: https://aclanthology.org/2026.acl-industry.51.pdf

### MoSE: Mixture of Slimmable Experts (ICML 2026)
MoSE explores experts that can execute at nested widths, allowing more continuous compute-quality trade-offs than selecting whole experts alone.

**Project implication:** interesting research for future fixed-budget optimization, but we must not use hardware availability as a reason to expand model width or resource consumption. If ever tested, select one declared deployment width/budget per release and keep that fixed; no automatic runtime growth. Also verify total parameter storage and actual phone latency.

Source: https://proceedings.mlr.press/v306/tastan26a.html

### Research conclusion
Three ideas now merit controlled comparisons:
1. Native compact dense baseline (MobileLLM-style architecture principles).
2. Moderate-sparsity shared/fine-grained experts (MobileMoE), only if total storage and memory residency fit strict limits.
3. Hardware-in-the-loop latency-guided architecture search (MobileLLM-Flash methodology), constrained to standard mobile runtime support.

MoSE is a later optional experiment, not part of the initial architecture. The project does not need a dynamically expanding or hardware-scaled model.


## Controlling correction — 2026-12-07

This document is retained as historical research material, not a design constraint. Its earlier suggestions to begin with compact pretrained checkpoints or use conventional model families as architecture baselines are superseded. The user requires the core model and weights to be developed from random initialisation, without teacher distillation unless explicitly approved.

Do not treat the candidate families listed here as an exhaustive search or presumed starting blueprint. The controlling programme is RESEARCH_TO_IMPLEMENTATION_MASTER_PLAN.md: investigate computational mechanisms across disciplines, isolate them in small experiments, and select no architecture until repeated evidence supports it.
