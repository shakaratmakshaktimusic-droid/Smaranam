# Universal AI Android prototype

This is a separate Android application module. It does not modify or replace the existing Smaranam protection app.

## Privacy and current scope

- The manifest intentionally declares no INTERNET permission.
- No Firebase AI, Gemini API, cloud inference, account sign-in or analytics is included.
- Model discovery fails closed. The UI never claims that a local model is ready when it has not passed validation.
- The first screen is an installable application foundation, **not yet the usable AI prototype**. Chat remains disabled until a verified on-device model runtime is integrated.

## Build

`./gradlew :universal-ai:assembleDebug`

Expected output:

`universal-ai/build/outputs/apk/debug/universal-ai-debug.apk`

## First-prototype gates still open

1. Select and license-check a model architecture and tokenizer suitable for the 4 GB RAM tier.
2. Convert the project-owned checkpoint to a supported mobile format and prove numerical parity.
3. Implement tokenizer, streaming generation, cancellation and memory-bounded inference.
4. Connect the grounded local knowledge retrieval adapter with source citations.
5. Add persistent local conversation history and model lifecycle controls.
6. Run unit/instrumentation tests and build the APK.
7. Measure cold/warm latency, peak PSS, storage, thermal behaviour and battery on a physical low-end device.

Do not bundle a model until these gates pass. The synthetic byte-level benchmark models are not conversational models.
