# Android inference deployment path — evidence and gates

## Existing app foundation (verified in this repository)

- Android app minimum SDK is 24; target SDK is 36.
- The app already declares the LiteRT dependency litert:2.3.0 and uses the CompiledModel Kotlin API with CPU execution in its visual-classification pipeline.
- Existing bundled vision assets are not the new language model:
  - BlazeFace: 229,746 bytes
  - Explicit-content classifier: 5,855,200 bytes
  - Scene-context classifier: 5,434,517 bytes
  - Combined: 11,519,463 bytes (~11.52 MB decimal), before APK compression.
- These are existing production app assets. Do not add another model or upgrade the LiteRT dependency as part of the research experiment without an isolated compatibility/size review.

## Candidate conversion path

Google's official LiteRT Torch converter converts PyTorch modules to .tflite through litert_torch.convert(model.eval(), sample_inputs) and edge_model.export(...). The project already uses LiteRT's Android CompiledModel API. The converter is documented as Beta; the separate Torch Generative API is Alpha. References:
- https://developers.google.com/edge/litert/conversion/pytorch/overview
- https://github.com/google-ai-edge/litert-torch
- https://developers.google.com/edge/litert/android

The first recurrent model is a compact GRU, not a Transformer LLM. Do not assume it is supported merely because generic PyTorch conversion exists. The GRU must pass all of these gates:

1. torch.export succeeds at a fixed, explicit input shape.
2. LiteRT Torch conversion succeeds without custom ops or hidden runtime dependencies.
3. Converted CPU output matches PyTorch output within a declared tolerance on random and real held-out inputs.
4. Model file size, load time, warm/cold latency, generation throughput and process memory are recorded.
5. Android CompiledModel loads and runs on API 24+ with CPU fallback.
6. T0 physical-device tests record app baseline versus model-loaded and active inference PSS, latency, energy/thermal impact and UI responsiveness.
7. No model is bundled into the production APK until all gates pass and its incremental footprint is approved.

## Current evidence and limitations

- A local torch.export smoke check on PyTorch 2.10.0+cpu succeeded for a small nn.GRU graph. This establishes only that PyTorch's exporter can capture the tested GRU structure; it does not establish LiteRT conversion or Android runtime compatibility.
- litert-torch is not installed in the current research environment. No .tflite GRU export has been produced or claimed.
- The current Android app's LiteRT dependency is 2.3.0. Current LiteRT documentation lists newer releases; do not upgrade blindly because the existing app uses CompiledModel and already-shipped vision models.
- If GRU conversion fails or produces inefficient execution, compare a project-owned explicit-gate recurrent cell or a different small model family. Do not silently replace the model or accept an unverified export.

## Efficiency rule

The Android app must load the language model only on demand, run it off the UI thread, reuse buffers, release idle model resources, and retain a CPU fallback. No extra cloud service, Firebase AI, pretrained weights or API key is introduced by this deployment path.
