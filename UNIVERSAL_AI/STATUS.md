# Universal AI status — 2026-12-16

## Direction

Build an original, project-owned AI model from random initial weights. Do not use another company's pretrained model as the assistant's foundation. Keep the separate Android app isolated from Krishna Smaranam and work only on `research/universal-on-device-intelligence`; do not modify `main` or merge without approval.

## Android application status

- Separate Gradle application module: `:universal-ai`, application ID `com.smaranam.universalai`.
- The app currently provides offline, source-labelled retrieval from a small local knowledge pack.
- User-triggered knowledge update download retains HTTPS host/path allowlisting, SHA-256 validation, JSON/schema validation, size limits, and backup/replace activation.
- Android CI builds a separate debug APK after unit tests pass.
- The app does not currently contain a generative model. It must not claim that retrieval is generative AI.

## Project-owned model foundation — 2026-12-16

- Added `UNIVERSAL_AI/model/model.py`: an original decoder-only causal Transformer, randomly initialised, with tied token/output embeddings, causal self-attention, residual blocks, layer normalisation and GELU feed-forward layers.
- Added a reversible UTF-8 byte tokenizer with 259 IDs (PAD, BOS, EOS, and 256 byte values). This is intentionally simple for the first training milestone; a more efficient subword tokenizer is a later design gate.
- Initial small configuration: 4 Transformer blocks, width 128, 4 attention heads, 256-token context. Configuration is adjustable for experiments.
- Added `train.py`: local JSONL corpus ingestion, next-token training, AdamW optimisation, gradient clipping, reproducible seed and local checkpoint output. Checkpoints record `pretrained_weights: false`.
- Added a small original seed corpus strictly for smoke testing. It is not enough data to create a capable assistant and must not be represented as one.
- Added unit tests for Unicode tokenizer round-trip, model output/loss, causal masking and context limits.
- Added a separate GitHub Actions Python test job using CPU PyTorch. The next CI run must pass both the Python model tests and Android build/tests.
- Removed LiteRT-LM, the Qwen3 model downloader/manifest and the third-party model chat integration from the Android app. No third-party model weights are part of this direction.

## Current limitations and honest status

- This is the first model architecture and training pipeline, not yet a trained useful assistant.
- The seed corpus is only a smoke-test corpus. Build a rights-cleared, carefully reviewed dataset with provenance, balanced coverage and held-out evaluation before serious training.
- The current byte tokenizer is inefficient for multilingual text because one visible character can occupy several byte tokens.
- A trained checkpoint is not yet loadable by Android. We still need a stable export format, a small native inference engine, numerical parity tests, and real-device validation.
- No claims yet about reasoning ability, factual reliability, Gaudiya Vaishnava alignment, or 4 GB device performance.
- Training on CPU is possible for tiny experiments but large-scale training will require more compute. The first objective is to validate the complete end-to-end process at a small scale, not pretend a tiny smoke-test run is a mature assistant.
- Training material must be original or licensed for the intended use. Do not scrape copyrighted books, scripture translations, lectures, or teacher content without appropriate rights and provenance.
- The current knowledge pack is retrieval-only; it remains a separate grounded source while the model is developed.

## Next engineering gates

1. Pass Python unit tests and Android build/tests on CI.
2. Run a tiny from-scratch training smoke test and inspect the checkpoint metadata and reproducibility.
3. Design a provenance-aware training corpus and held-out evaluation suite.
4. Improve tokenizer efficiency and test small model configurations against memory and quality targets.
5. Define a stable checkpoint export format and implement native Android inference without an external pretrained model runtime.
6. Measure RAM, latency, storage, thermal behaviour and battery on the target 4 GB Android device before claiming efficiency.
7. Add voice and Android agent actions only after the local model and permission boundaries are reliable.

## APK signing

- Gradle supports a persistent release APK signed with a keystore supplied at build time; no signing key or password is stored in the repository.
- CI only produces a persistently signed release when the configured protected GitHub Actions secrets are available. Otherwise it uploads a debug APK only.
- A debug APK is suitable for testing, not as a seamless update to a differently signed installed package. Android package updates require a consistent signing identity and user approval.
