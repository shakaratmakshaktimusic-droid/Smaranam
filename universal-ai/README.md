# Universal AI Android prototype

A separate Android application module. It does not replace or modify the existing Smaranam protection app.

## What works in this first usable stage

- Offline, on-device question answering over a bundled, source-attributed knowledge pack.
- Retrieval returns an explicit answer and source, or says when the local pack does not contain a reliable answer.
- A manual update control downloads a new knowledge pack over HTTPS, checks its SHA-256 digest, validates the schema, and atomically activates it while preserving a backup.
- The question itself is never sent to the update server. Network access is used only when the user taps **Check for updates**.
- The app requests no microphone, accessibility, overlay, or other agent permissions.

## Honest limitations

This is a small retrieval assistant, **not yet a generative language model**. It answers questions represented in its knowledge pack; it cannot reason broadly or write arbitrary new explanations. The initial pack is a starter collection, not an authoritative encyclopedia. Source labels identify the material to verify; they do not replace checking the original source.

The update manifest and pack currently use HTTPS plus a SHA-256 digest. Because the digest is served by the same repository as the pack, this is an integrity check against accidental corruption, not an independent publisher signature. Before general release, updates must also be signed with a separately pinned public key, and rollback protection must be strengthened.

## Build

`./gradlew :universal-ai:testDebugUnitTest :universal-ai:assembleDebug`

APK:

`universal-ai/build/outputs/apk/debug/universal-ai-debug.apk`

## Next stages

1. Expand and review the knowledge corpus with source provenance and rights records.
2. Train a compact project-owned language model on permitted data; evaluate held-out quality rather than synthetic benchmark accuracy alone.
3. Convert the model to a supported Android runtime, prove numerical parity, then add verified model-artifact updates.
4. Integrate model generation with retrieval, citations, bounded memory and cancellation.
5. Add on-device voice input/output.
6. Add permission-controlled Android actions with confirmation for sensitive operations.
7. Measure latency, peak PSS, storage, thermals and battery on a physical low-end device.
