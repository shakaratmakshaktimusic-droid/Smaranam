import json
import tempfile
import unittest
from pathlib import Path

from spiritual.knowledge_store import KnowledgeStore
from spiritual.runtime_assistant import grounded_runtime_response
from spiritual.runtime_protocol import InferenceResult, RuntimeDescriptor


class FakeRuntime:
    def __init__(self, network_access=False):
        self.descriptor = RuntimeDescriptor(
            runtime_id="fake.cpu", model_id="synthetic-model",
            artifact_path="/tmp/model.bin", artifact_sha256="b" * 64,
            licence_id="synthetic-fixture", supported_tasks=("text-generation",),
            max_context_tokens=512, max_output_tokens=64,
            max_resident_memory_bytes=1024 * 1024,
            network_access=network_access,
        )
        self.calls = []

    def generate(self, request, *, on_token=None, cancellation=None):
        self.calls.append(request)
        return InferenceResult(
            request_id=request.request_id, text="The evidence supports remembrance. [1]",
            prompt_tokens=80, generated_tokens=8, latency_ms=18.0,
            peak_memory_bytes=2048, finish_reason="stop",
        )


class GroundedRuntimeAssistantTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        catalogue = Path(self.tmp.name) / "catalogue.json"
        catalogue.write_text(json.dumps({"records": [{
            "source_id": "SYNTHETIC", "permitted_operations": ["view", "index"]
        }]}), encoding="utf-8")
        self.store = KnowledgeStore(Path(self.tmp.name) / "knowledge.sqlite3", catalogue)
        self.store.ingest([{
            "passage_id": "passage-1", "source_id": "SYNTHETIC",
            "teacher": "Synthetic Teacher", "work_title": "Synthetic Work",
            "text": "Krishna remembrance is discussed in this synthetic passage.",
            "locator": "fixture:1", "permitted_operations": ["view", "index"],
        }])

    def tearDown(self):
        self.store.close()
        self.tmp.cleanup()

    def test_generates_through_runtime_and_returns_attribution_and_metrics(self):
        runtime = FakeRuntime()
        result = grounded_runtime_response(
            self.store, runtime, "Krishna remembrance",
            request_id="grounded-1", max_output_tokens=32, context_tokens=128,
        )
        self.assertEqual(result["status"], "answered")
        self.assertEqual(result["citations"][0]["teacher"], "Synthetic Teacher")
        self.assertEqual(result["inference"]["runtime_id"], "fake.cpu")
        self.assertEqual(runtime.calls[0].task, "text-generation")
        self.assertIn("Teacher: Synthetic Teacher", runtime.calls[0].user_prompt)

    def test_no_evidence_does_not_invoke_runtime(self):
        runtime = FakeRuntime()
        result = grounded_runtime_response(
            self.store, runtime, "unrelated astronomical machinery",
            request_id="grounded-2", max_output_tokens=32, context_tokens=128,
        )
        self.assertEqual(result["status"], "insufficient_evidence")
        self.assertEqual(runtime.calls, [])

    def test_runtime_network_policy_is_rejected(self):
        runtime = FakeRuntime(network_access=True)
        with self.assertRaisesRegex(ValueError, "Network-enabled"):
            grounded_runtime_response(
                self.store, runtime, "Krishna remembrance",
                request_id="grounded-3", max_output_tokens=32, context_tokens=128,
            )

    def test_over_budget_request_is_rejected_before_runtime_call(self):
        runtime = FakeRuntime()
        with self.assertRaisesRegex(ValueError, "context tokens"):
            grounded_runtime_response(
                self.store, runtime, "Krishna remembrance",
                request_id="grounded-4", max_output_tokens=32, context_tokens=1024,
            )
        self.assertEqual(runtime.calls, [])


if __name__ == "__main__":
    unittest.main()
