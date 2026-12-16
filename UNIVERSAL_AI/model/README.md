# Universal AI — project-owned model

This directory contains the first from-scratch model implementation. It does not load pretrained weights, call a hosted model, or depend on another company's inference runtime.

## V1 architecture

- Byte-level UTF-8 tokenizer: 259 IDs (PAD, BOS, EOS, and 256 byte values).
- Decoder-only causal Transformer, initial configuration: 4 layers, 4 attention heads, 128 hidden dimensions, 256-token context.
- Random weight initialisation; next-token cross-entropy training with AdamW.
- Training corpus is local JSONL. Each line has a `text` field.
- Checkpoints are created locally and are not committed to Git.

## Run locally

Python 3.10+ and PyTorch 2.x:

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r UNIVERSAL_AI/model/requirements.txt
python UNIVERSAL_AI/model/train.py --data UNIVERSAL_AI/model/data/seed_corpus.jsonl --steps 1000 --output /tmp/universal-ai-v1.pt
```

For a quick smoke test use `--steps 2 --batch-size 2`.

## Important

The seed corpus is only a smoke-test corpus, not sufficient to produce a useful assistant. It contains original short educational and project-purpose text. Expand it only with material we have permission to use, with provenance and quality checks. Never scrape copyrighted books or teacher content without rights.

V1 is a research training foundation, not yet the Android inference runtime. The next engineering gate is deterministic checkpoint export plus a small native Android inference implementation and parity tests. Do not claim useful language ability until held-out evaluation demonstrates it.
