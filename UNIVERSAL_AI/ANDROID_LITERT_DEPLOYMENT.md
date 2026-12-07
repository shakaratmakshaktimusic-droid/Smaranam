# Android inference deployment path — evidence and gates

## Existing app foundation (verified in this repository)

- Android app minimum SDK is 24; target SDK is 36.
- The app already declares LiteRT 2.3.0 and uses the Kotlin CompiledModel API with CPU execution in its visual-classification pipeline.
- Existing bundled vision assets total 11,519,463 bytes (~11.52 MB decimal): BlazeFace 229,746 bytes, explicit-content classifier 5,855,200 bytes, and scene-context classifier 5,434,517 bytes. These are existing visual-protection models, not the new language model.
- No APK asset or app dependency has been changed. Do not add another model or upgrade LiteRT as part of the research experiment without an isolated compatibility/size review.

## Candidate conversion path

Google's official LiteRT Torch converter converts PyTorch modules to .tflite through litert_torch.convert(model.eval(), sample_inputs) and edge_model.export(...). The PyTorch converter is Beta; the separate Torch Generative API is Alpha. Current stable package release observed for this work is litert-torch 0.10.0.
- https://developers.google.com/edge/litert/conversion/pytorch/overview
- https://github.com/google-ai-edge/litert-torch
- https://pypi.org/project/litert-torch/0.10.0/
- https://developers.google.com/edge/litert/android

A manual-only GitHub Actions workflow and conversion probe are provided. The converter is deliberately excluded from the normal training requirements and Android APK. The workflow attempts conversion of the GRU and causal-convolution candidates and checks numerical parity before publishing temporary artifacts.

## Acceptance gates

1. torch.export succeeds at a fixed, explicit input shape.
2. LiteRT Torch conversion succeeds without custom ops or hidden runtime dependencies.
3. Converted CPU output matches PyTorch output within tolerance on random and held-out inputs.
4. Model file size, load time, warm/cold latency, generation throughput and process memory are recorded.
5. Android CompiledModel loads and runs on API 24+ with CPU fallback.
6. T0 physical-device tests record app baseline versus model-loaded and active inference PSS, latency, energy/thermal impact and UI responsiveness.
7. No model is bundled into the production APK until all gates pass and its incremental footprint is approved.

## Current evidence and limitations

- A local PyTorch 2.10.0+cpu smoke check and CI test successfully captured the GRU with torch.export and preserved output parity. This does not establish LiteRT conversion.
- The LiteRT conversion workflow is manual-only. No .tflite GRU export or Android performance claim is made until that workflow succeeds and a device test follows.
- The current app's LiteRT dependency is 2.3.0. Do not upgrade blindly: the existing app uses CompiledModel and already-shipped vision models.
- If GRU conversion fails or produces inefficient execution, compare a project-owned explicit-gate recurrent cell or another compact model family. Do not silently replace the model or accept an unverified export.

## Efficiency rule

Load the language model only on demand, run it off the UI thread, reuse buffers, release idle model resources, and retain a CPU fallback. No cloud service, Firebase AI, pretrained weights or API key is introduced by this deployment path.
