# Universal AI status — 2026-12-16

## Direction

Use a staged, local-first Android assistant. Deliver a useful limited application before attempting the full universal agent. Keep this project isolated from the existing Krishna Smaranam protection app and keep work on `research/universal-on-device-intelligence`; do not modify `main` or merge without approval.

## Implemented in the Android prototype

- Separate Gradle application module: `:universal-ai`, application ID `com.smaranam.universalai`.
- No cloud inference or conversation upload. The app has INTERNET permission solely for user-initiated HTTPS update checks.
- Bundled version-1 knowledge pack with 22 starter entries.
- On-device lexical retrieval with source attribution and a low-confidence abstention response.
- Retrieval scoring now gives title matches a separate weight and abstains when the top two results are too close, rather than choosing arbitrarily by list order.
- User-triggered knowledge update download, host/path allowlisting, SHA-256 check, JSON/schema validation, size limit, and backup/replace activation.
- Robolectric regression tests cover known answers, source return, unknown-question abstention, paraphrase retrieval, and ambiguous generic queries.
- Android CI builds and uploads a separate debug APK artifact after the tests pass.

## Important limits

- This is a retrieval-based Q&A app, not a generative language model yet.
- The starter knowledge base is small and must be reviewed/expanded; citations are source labels, not live source verification.
- SHA-256 is currently fetched from the same GitHub repository as the update. It detects transfer/corruption errors but is not an independent cryptographic publisher signature.
- No model-weight update is available yet because no project-owned conversational model has passed Android conversion and device validation.
- No voice or Android agent actions are included yet.
- Physical-device RAM, latency, battery and thermal behaviour are not yet measured.
- The current CI artifact is a debug APK. Reliable in-app APK installation updates require a persistent signing certificate shared by every build; CI must not generate a different signing key on each run. A protected signing key must be configured before enabling APK self-update. Android will always ask the user to approve installation.

## First APK milestone — 2026-12-16

- Dedicated Universal AI CI run **49836844888** completed successfully for the initial prototype.
- Follow-up CI run **49838047790** completed successfully after retrieval and test improvements.
- `:universal-ai:testDebugUnitTest` and `:universal-ai:assembleDebug` passed in the follow-up run.
- Follow-up APK artifact: `universal-ai-prototype-debug-apk`, artifact ID `17018307139`, APK size 9,567,339 bytes.
- Follow-up source commit: `294b93b14c336cbd3474b59907cf1eb62163d6f8`.
- Follow-up APK SHA-256: `88a9e6ffbec78ba9826fca0dbda88971bde1af9ce0cb5f6d7779194779a8e724`.
- This confirms a CI-built debug APK and passing unit-test task, not physical-device performance or broad language-model capability.

## Next gates

1. Install and exercise the APK on a real Android device; record crashes, answer quality and update behaviour.
2. Configure a protected, persistent APK signing key and release publishing before enabling in-app APK updates.
3. Expand reviewed knowledge coverage and regression questions with clear source rights.
4. Train a compact project-owned model on permitted material; evaluate real conversational quality and held-out generalisation.
5. Complete LiteRT conversion/parity and add model update support only after runtime/device gates pass.
6. Measure RAM, latency, storage, thermal behaviour and battery on the target 4 GB Android device before claiming it is efficient.

## Persistent release-signing preparation — 2026-12-16

- Gradle now supports a release APK signed with a persistent keystore supplied at build time; no signing key or password is stored in the repository.
- CI accepts four protected GitHub Actions secrets: `UNIVERSAL_AI_KEYSTORE_BASE64`, `UNIVERSAL_AI_STORE_PASSWORD`, `UNIVERSAL_AI_KEY_ALIAS`, and `UNIVERSAL_AI_KEY_PASSWORD`.
- When all four secrets are configured, CI decodes the keystore only into the ephemeral runner, builds the release APK, and uploads it as a separate artifact. Without them, CI continues to build/test and upload only the debug APK; no unsigned release is presented as an update.
- These changes are committed on the research branch. The GitHub connector has not yet returned a workflow run for the latest workflow commit, so this signing-ready CI change is not yet validated by a fresh run.
- The user must configure the four secrets in repository Settings → Secrets and variables → Actions before persistent-signed upgrades can be produced. Never commit the keystore itself.
