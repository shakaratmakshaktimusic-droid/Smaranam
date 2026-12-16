# Local Inference Runtime Contract

**Status:** Interface specification and Python reference validator; no concrete Android backend is implemented.

## Purpose

Provide one replaceable boundary between retrieval/agent logic and locally executed model weights. The contract is designed for CPU-only development first and later Android backends (for example, a measured LiteRT/NNAPI or CPU implementation). It does not select a runtime or model architecture.

## Required properties

- Model artifacts are local files with recorded identity, hash and licence.
- A runtime declaring network access is rejected by the reference validator.
- Each request names a task and declares bounded context/output-token budgets.
- The runtime reports prompt/generated tokens, latency and peak resident memory.
- Streaming is capability-declared; callers can cooperatively cancel work.
- Unsupported tasks, over-budget requests, mismatched request IDs and reported memory overruns fail closed.
- The caller owns policy, retrieval, citations and Android permission checks; the model runtime does not gain Android privileges.

## Python reference interface

The spiritual.runtime_protocol module defines RuntimeDescriptor, InferenceRequest, InferenceResult, LocalInferenceRuntime, CancellationToken and run_local_inference. The reference wrapper validates inputs and backend-reported results before returning them.

A concrete backend must additionally:
1. Verify the artifact hash before loading weights.
2. Enforce actual memory and token limits during execution, not merely report them.
3. Keep prompt, generated text, model state and logs on device.
4. Avoid sockets, telemetry and cloud fallbacks.
5. Release model memory on cancellation or capability switching.
6. Implement bounded token streaming without blocking Android's UI thread.
7. Measure cold/warm latency, peak RSS/PSS, energy, thermal state and foreground jank on physical devices.

The network_access: false property is a declared contract property, not a sandbox or proof that a backend cannot access the network. Android integration must enforce the no-network rule at the application/package and runtime boundary.

## Current integration state

The spiritual retrieval adapter currently accepts a simple injected callable. This protocol is the next, more explicit runtime boundary; adapting the retrieval adapter to it is a separate integration step. No model weights are loaded by this module, and no Android inference engine, voice pipeline, multimodal model or agent action executor is claimed complete.
