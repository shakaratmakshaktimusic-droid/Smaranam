# Smaranam Modular Capability Architecture

Status: Initial architecture specification and hardware-admission prototype.
Branch: feature/modular-capability-runtime.

## Product model

Smaranam is one user-facing intelligence system, not a collection of unrelated assistants. The lightweight core owns the shared task/context protocol, project-owned language/reasoning model and training lineage, persistent memory, retrieval, privacy policy, permission broker, scheduler and capability registry.

Optional modules provide specialised perception or action. They must not create duplicate assistant identities, independent persistent memories, or hidden network paths.

## Optional modules and provisional hardware targets

| Module | Purpose | Initial target |
|---|---|---|
| Voice I/O | Speech recognition, speech output and streaming | 4 GB+ after benchmark |
| Image understanding | Compact quantised image/screenshot understanding | 4 GB+ after benchmark; larger variants scale up |
| Video understanding | Sparse-frame, sequential clip/event understanding | 4 GB+ for short/offline sampled clips; real-time/high-resolution variants need stronger devices |
| Android agent | Plan and execute user-approved Android actions | 4 GB+ for compact task planning and deterministic tools; complex models scale up |
| Image generation | Local image creation and editing research | 8 GB+ after benchmark |
| Learning tools | Controlled feedback, evaluation and model updates | Core-managed, opt-in |

These are provisional admission floors, not promises. RAM alone does not determine capability. CPU, NPU/GPU, memory class, current free RAM, storage, thermal behaviour and Android version matter. A capable compact CPU/GPU fallback is mandatory; an NPU is an accelerator, never a prerequisite for core vision.

## Install and activation semantics

Each capability has three persistent states:
1. Not installed — no module package/model payload is present.
2. Installed but disabled — code and optional weights are present but not loaded or scheduled.
3. Enabled and eligible — the user enabled it and current device/resource/benchmark checks pass.

A fourth runtime state is temporary: suspended. Memory pressure, thermal state, permission revocation or task completion unloads the module.

The user can disable or uninstall any optional capability without disabling the core. Module updates are versioned and rollback-capable. The core remains useful when every optional module is absent.

## Packaging direction

Use a stable module contract and package boundary rather than compiling all specialist weights into the base APK.

Evaluate:
- Separate signed Android module APKs for independently installable capabilities. The core discovers installed modules and communicates through narrowly scoped, signature-protected IPC. Verify package identity, signer digest, module ID, protocol version and declared permissions before binding.
- On-demand model packs for weights too large or frequently updated to bundle. Downloads must be explicit, integrity-checked, and have licence/provenance recorded. Downloading a model must not imply cloud inference or private-content upload.

Android Play Dynamic Feature Delivery may be evaluated for Google Play distribution, but cannot be the only install path because standalone APK distribution and offline installation are project requirements.

Do not ship one APK per model if one signed module package can safely host several compatible variants. Do not duplicate the core model/runtime across modules.

## Shared interfaces

All modules receive typed, minimal task requests and return typed results with:
- module ID and version;
- input provenance and modality;
- result payload reference;
- confidence/calibration and explicit UNCERTAIN state where applicable;
- latency/resource telemetry without private content;
- cancellation and timeout support.

Modules never receive broad accessibility trees, notification content or screen capture by default. The Android agent uses a separate permission broker and explicit action confirmation. A model's free-form output never directly executes an action.

## Hardware and runtime policy

- 4 GB: first-class target for the compact core, compact quantised image understanding, basic voice, a lightweight Android agent, and short clips analysed sequentially with sparse frames when benchmarks pass. Do not promise continuous real-time video or high-resolution multi-frame analysis.
- 6 GB: higher-quality/larger vision models, richer agent planning and denser/longer sampled video, subject to measured tests.
- 8 GB+: larger vision models, longer/more detailed temporal video analysis, and more demanding generation experiments after measured tests. This is a quality/speed upgrade, not an exclusive feature unlock.
- Higher RAM never automatically selects a larger model or keeps more specialists resident.
- Heavy specialists are serialised by default; only one heavy vision/video/generation workload runs at a time unless concurrent benchmarks prove safe.
- Modules load just in time, reuse shared buffers/context, and unload on idle, memory pressure or thermal warning.
- A 512 MB free-memory safety reserve is an initial software guard only; calibrate against real Android process PSS and device tests.
- Admission uses actual memory headroom and Android app memory class, not total advertised RAM alone.

## Security and privacy

- Offline/local inference is the default and product requirement.
- No hidden cloud AI, Firebase AI, Gemini API or telemetry containing user content.
- Verify module package signatures and protocol compatibility.
- Apply least privilege; optional modules request permissions only when enabled.
- Require explicit confirmation for consequential Android actions.
- Treat app content, webpages, OCR, notifications and media as untrusted input; defend against prompt injection.
- Keep sensitive memory local, inspectable and deletable; model updates must not silently rewrite protected memory or weights.
- Disable/uninstall must stop services, revoke bindings and release resources.

## Current implementation

The first pure-Kotlin capability planner is in app/src/main/java/com/example/ai/modules/CapabilityPlanner.kt. AndroidDeviceResourceProbe.kt reads total/available RAM, Android app memory class, low-RAM classification and available storage without loading a model. CapabilityPreferencesStore.kt persists explicit optional-module choices locally; the shared language core cannot be disabled.

It provides a capability catalog, provisional hardware floors, explicit installed/enabled/benchmark-passed inputs, RAM/app-memory/storage/current-headroom admission, user-disable precedence and a heavy-module mutual-exclusion guard.

It does not yet install APKs, bind services, load models, inspect thermal state, or prove device compatibility. Those require later implementation and Android/device validation. The local preference store and resource probe are foundations only; no settings UI is wired yet.

## Acceptance gates

1. Core starts and operates with all optional modules absent.
2. Every optional module can be installed, disabled, enabled, suspended and removed independently.
3. Invalid signer, incompatible protocol or missing permission fails closed.
4. No optional model is loaded merely because it is installed.
5. Memory pressure and thermal state suspend/unload heavy modules.
6. No two heavy modules run concurrently by default.
7. Module failure does not crash or corrupt core memory.
8. Offline tests confirm no inference network dependency or private-content egress.
9. Physical tests cover 4 GB, 6 GB and 8 GB device classes with PSS, latency, battery, heat and quality metrics.
10. Core and modules have reproducible builds, tests, model provenance, versioning and rollback.

## Next steps

1. Validate the pure planner with unit tests and Android CI.
2. Benchmark a 4 GB Dimensity 6300-class CPU/GPU-only device and a Dimensity 7300/NPU-equipped device using the same compact vision and sampled-video tasks; publish latency, peak PSS, energy, thermal and accuracy results.
2. Add persistent user capability preferences and device diagnostics.
3. Define the signed module manifest and IPC request/result schemas.
4. Prototype one lightweight voice or image module behind the interface.
5. Implement package discovery and signature verification.
6. Build the first from-scratch language model to a reproducible evaluation gate. Do not represent SAAF's synthetic associative-recall result as a language model.
7. Integrate vision, video and Android action modules only after core contracts and resource benchmarks pass.
