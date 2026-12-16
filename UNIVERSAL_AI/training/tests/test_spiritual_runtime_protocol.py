import unittest

from spiritual.runtime_protocol import (
    CancellationToken, InferenceRequest, InferenceResult, RuntimeDescriptor,
    run_local_inference, validate_descriptor, validate_request, validate_result,
)


def descriptor(**overrides):
    values = dict(
        runtime_id="test.cpu", model_id="tiny-own-model",
        artifact_path="/data/local/model.bin", artifact_sha256="a" * 64,
        licence_id="project-authored", supported_tasks=("text-generation",),
        max_context_tokens=1024, max_output_tokens=128,
        max_resident_memory_bytes=64 * 1024 * 1024,
        network_access=False, supports_streaming=True,
    )
    values.update(overrides)
    return RuntimeDescriptor(**values)


def request(**overrides):
    values = dict(
        request_id="req-1", task="text-generation",
        system_prompt="Be grounded.", user_prompt="Explain the evidence.",
        max_output_tokens=32, context_tokens=128,
    )
    values.update(overrides)
    return InferenceRequest(**values)


class FakeRuntime:
    def __init__(self, desc=None, result=None):
        self._descriptor = desc or descriptor()
        self._result = result
        self.calls = 0

    @property
    def descriptor(self):
        return self._descriptor

    def generate(self, req, *, on_token=None, cancellation=None):
        self.calls += 1
        if on_token:
            on_token("Grounded ")
            on_token("answer.")
        return self._result or InferenceResult(
            request_id=req.request_id, text="Grounded answer.",
            prompt_tokens=40, generated_tokens=4, latency_ms=12.5,
            peak_memory_bytes=1024, finish_reason="stop",
        )


class RuntimeProtocolTests(unittest.TestCase):
    def test_accepts_bounded_offline_descriptor(self):
        validate_descriptor(descriptor())

    def test_rejects_network_enabled_runtime(self):
        with self.assertRaisesRegex(ValueError, "Network-enabled"):
            validate_descriptor(descriptor(network_access=True))

    def test_rejects_remote_model_artifact(self):
        with self.assertRaisesRegex(ValueError, "local"):
            validate_descriptor(descriptor(artifact_path="https://example.invalid/model"))

    def test_rejects_zero_memory_budget(self):
        with self.assertRaises(ValueError):
            validate_descriptor(descriptor(max_resident_memory_bytes=0))

    def test_rejects_malformed_artifact_hash(self):
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            validate_descriptor(descriptor(artifact_sha256="not-a-hash"))

    def test_rejects_unsupported_task(self):
        with self.assertRaisesRegex(ValueError, "Unsupported task"):
            validate_request(request(task="image-generation"), descriptor())

    def test_rejects_context_or_output_over_budget(self):
        with self.assertRaises(ValueError):
            validate_request(request(context_tokens=2048), descriptor())
        with self.assertRaises(ValueError):
            validate_request(request(max_output_tokens=129), descriptor())

    def test_rejects_streaming_when_backend_does_not_support_it(self):
        runtime = FakeRuntime(descriptor(supports_streaming=False))
        with self.assertRaisesRegex(ValueError, "does not support"):
            run_local_inference(runtime, request(), on_token=lambda token: None)
        self.assertEqual(runtime.calls, 0)

    def test_cooperative_cancellation_before_call(self):
        runtime = FakeRuntime()
        token = CancellationToken()
        token.cancel()
        with self.assertRaisesRegex(RuntimeError, "cancelled"):
            run_local_inference(runtime, request(), cancellation=token)
        self.assertEqual(runtime.calls, 0)

    def test_streaming_and_result_measurements(self):
        runtime = FakeRuntime()
        tokens = []
        result = run_local_inference(runtime, request(), on_token=tokens.append)
        self.assertEqual("".join(tokens), result.text)
        self.assertEqual(result.request_id, "req-1")

    def test_rejects_non_finite_latency(self):
        desc = descriptor()
        req = request()
        result = InferenceResult(
            request_id=req.request_id, text="answer", prompt_tokens=10,
            generated_tokens=2, latency_ms=float("nan"),
            peak_memory_bytes=100, finish_reason="stop",
        )
        with self.assertRaisesRegex(ValueError, "latency_ms"):
            validate_result(result, req, desc)

    def test_rejects_non_finite_temperature(self):
        with self.assertRaisesRegex(ValueError, "temperature"):
            validate_request(request(temperature=float("nan")), descriptor())

    def test_rejects_result_memory_overrun(self):
        desc = descriptor()
        req = request()
        result = InferenceResult(
            request_id=req.request_id, text="answer", prompt_tokens=10,
            generated_tokens=2, latency_ms=1.0,
            peak_memory_bytes=desc.max_resident_memory_bytes + 1,
            finish_reason="stop",
        )
        with self.assertRaisesRegex(ValueError, "memory"):
            validate_result(result, req, desc)

    def test_rejects_mismatched_request_id(self):
        runtime = FakeRuntime(result=InferenceResult(
            request_id="wrong", text="answer", prompt_tokens=10,
            generated_tokens=2, latency_ms=1.0, peak_memory_bytes=100,
            finish_reason="stop",
        ))
        with self.assertRaisesRegex(ValueError, "request_id"):
            run_local_inference(runtime, request())


if __name__ == "__main__":
    unittest.main()
