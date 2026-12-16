# Universal AI status — 2026-12-16

## Direction

Use a staged, local-first Android assistant. Deliver a useful limited application before attempting the full universal agent. Keep this project isolated from the existing Krishna Smaranam protection app and keep work on `research/universal-on-device-intelligence`; do not modify `main` or merge without approval.

## Implemented in the Android prototype

- Separate Gradle application module: `:universal-ai`, application ID `com.smaranam.universalai`.
- No cloud inference or conversation upload. The app has INTERNET permission solely for user-initiated HTTPS update checks.
- Bundled version-1 knowledge pack with 22 starter entries.
- On-device lexical retrieval with source attribution and a low-confidence abstention response.
- User-triggered knowledge update download, host/path allowlisting, SHA-256 check, JSON/schema validation, size limit, and backup/replace activation.
- Robolectric tests for known answers, source return and unknown-question abstention.
- Android CI builds and uploads a separate debug APK artifact.

## Important limits

- This is a retrieval-based Q&A app, not a generative language model yet.
- The starter knowledge base is small and must be reviewed/expanded; citations are source labels, not live source verification.
- SHA-256 is currently fetched from the same GitHub repository as the update. It detects transfer/corruption errors but is not an independent cryptographic publisher signature.
- No model-weight update is available yet because no project-owned conversational model has passed Android conversion and device validation.
- No voice or Android agent actions are included yet.
- Physical-device RAM, latency, battery and thermal behaviour are not yet measured.

## First APK milestone — 2026-12-16

- Dedicated Universal AI CI run **49836844888** completed successfully.
- `:universal-ai:testDebugUnitTest` and `:universal-ai:assembleDebug` both passed.
- APK artifact uploaded as `universal-ai-prototype-debug-apk` (9,567,339-byte APK).
- Build source commit: `5f5d80592ab444884a72c883e0ca68a7a1cf26da`.
- The manifest SHA-256 was recomputed from the exact published knowledge-pack bytes and matched.
- This confirms a CI-built debug APK and passing unit-test task, not physical-device performance or broad language-model capability.

## Next gates

1. Install and exercise the APK on a real Android device; record crashes, answer quality and update behaviour.
2. Add a separately pinned signing key for production knowledge updates.
3. Expand reviewed knowledge coverage and regression questions with clear source rights.
4. Train a compact project-owned model on permitted material; evaluate real conversational quality and held-out generalisation.
5. Complete LiteRT conversion/parity and add model update support only after runtime/device gates pass.
6. Measure RAM, latency, storage, thermal behaviour and battery on the target 4 GB Android device before claiming it is efficient.
