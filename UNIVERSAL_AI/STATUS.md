# Universal AI status — 2026-12-16

## Direction

Use a staged, local-first Android assistant. Deliver a useful limited application before attempting the full universal agent. Keep this project isolated from the existing Krishna Smaranam protection app and keep work on `research/universal-on-device-intelligence`; do not modify `main` or merge without approval.

## Implemented in the Android prototype

- Separate Gradle application module: `:universal-ai`, application ID `com.smaranam.universalai`.
- No cloud inference or conversation upload. The app has INTERNET permission solely for user-initiated HTTPS update checks.
- Bundled version-1 knowledge pack with 21 starter entries.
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

## Next gates

1. Get a clean CI test/build and inspect the APK artifact.
2. Validate update manifest hash against the exact published pack bytes.
3. Add a separately pinned signing key for production updates.
4. Expand reviewed knowledge coverage and add regression questions.
5. Train a compact own model on permitted material; test real conversational quality and held-out generalisation.
6. Complete LiteRT conversion/parity and add model update support only after runtime/device gates pass.
7. Test on the target 4 GB Android device before claiming it is efficient.
