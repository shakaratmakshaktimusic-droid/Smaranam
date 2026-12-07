# First Model Architecture Experiments

This document defines experiments for **our own architecture**. It does not select an existing checkpoint.

## Objective

Find the smallest architecture that learns useful language behaviour while meeting fixed mobile constraints. Optimize measured quality and actual device latency, not parameter count alone.

## Baseline hypothesis (to test, not assume)

Start with a conventional decoder-only transformer because it is well understood and gives us a clear correctness baseline. Implement every component ourselves or from transparent, licence-compatible technical specifications:
- token embedding and output projection, with tied weights as an experiment;
- pre-normalization (RMSNorm vs LayerNorm);
- rotary positional encoding (RoPE) or a tested alternative;
- grouped-query attention vs multi-head attention;
- SwiGLU vs simpler feed-forward block;
- residual pathways and stable initialization;
- autoregressive next-token objective.

This is a starting control, not the final architecture.

## Controlled experiments

Change one major variable at a time and keep data, token budget, seed set, optimizer and evaluation constant.

| Experiment | Variants | What we measure |
|---|---|---|
| Depth/width | shallow-wide vs deeper-narrow at comparable parameter count | validation quality, CPU latency, activation RAM |
| Attention | MHA vs GQA; full attention vs structured attention skipping | quality by context length, prefill/decode latency |
| Feed-forward | SwiGLU vs GELU/GeLU variants | quality, compute, memory traffic |
| Embeddings | tied vs untied input/output weights | quality, artifact size |
| Normalization | RMSNorm vs LayerNorm | training stability, latency |
| Context strategy | bounded context + retrieval vs larger KV cache | task quality, peak RAM, TTFT |
| Tokenizer | byte/character baseline vs compact learned subword tokenizer | fertility, multilingual coverage, embedding size |
| Quantization | FP32/FP16 baseline then INT8/INT4 where supported | quality loss, artifact size, real device speed |
| Training recipe | optimizer, schedule, warm-up and data mixture | convergence, repeatability, held-out quality |

Do not combine many changes into one experiment. Record negative results.

## Model size and resource policy

- Begin with a tiny proof model whose size is selected from the available training environment and memory budget, not guessed from marketing claims.
- Keep T0 ceilings fixed before scaling any experiment.
- Compare full model artifact size, peak activations, KV cache, runtime overhead and Android process memory.
- A smaller parameter count is not automatically faster; memory access, kernels, context and operator support matter.
- Do not grow the model because a stronger phone can hold it. Better hardware may be used to run the same model faster and to run bounded experiments.

## Training data and tokenizer

- Start with a small, legally usable, documented corpus for pipeline validation.
- Preserve source licence, provenance, language, filtering and deduplication metadata.
- Create train/validation/test splits before training; keep evaluation data isolated.
- Do not ingest private user conversations, app data or personal files into training.
- Do not claim broad multilingual ability from a tiny corpus.
- Build tokenizer tests for language coverage, script handling, code, numbers, punctuation and adversarial/obfuscated text.

## Minimum proof of learning

The first run is successful only if:
1. training loss decreases reproducibly;
2. held-out loss improves over an untrained/random baseline;
3. checkpoint save/load reproduces outputs within defined numeric tolerance;
4. inference runs without training dependencies;
5. resource measurements are recorded;
6. the result is explicitly labelled a tiny research prototype, not a capable assistant.

## Research inspiration

MobileLLM-Flash demonstrates why architecture choices should be measured against actual mobile latency and quality rather than proxy FLOPs alone. Its own method inherits weights from a pretrained backbone, so we will borrow the evaluation discipline, not claim it as a from-scratch recipe. Source: https://aclanthology.org/2026.acl-industry.51.pdf

## Go/no-go

Do not proceed to larger training until the tiny proof is reproducible, dataset licensing is clear, held-out evaluation is valid, and measured training/inference costs are understood. If local compute is inadequate, retain the same model specification and move the training job to an explicitly approved lawful compute environment; do not silently switch to a third-party product checkpoint.
