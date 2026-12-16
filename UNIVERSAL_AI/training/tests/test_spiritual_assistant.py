import tempfile
import unittest
from pathlib import Path
import json

from spiritual.assistant import grounded_response
from spiritual.knowledge_store import KnowledgeStore


class GroundedAssistantTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = str(Path(self.tmp.name) / "assistant.sqlite3")
        self.catalogue = Path(self.tmp.name) / "catalogue.json"
        self.catalogue.write_text(json.dumps({"records": [{
            "source_id": "SYNTHETIC-1", "permitted_operations": ["view", "index"]
        }]}), encoding="utf-8")
        self.store = KnowledgeStore(self.db, self.catalogue)
        self.store.ingest([{
            "passage_id": "p1", "source_id": "SYNTHETIC-1",
            "teacher": "Teacher A", "work_title": "Synthetic text",
            "text": "Krishna remembrance and devotional service.",
            "locator": "fixture:1", "permitted_operations": ["view", "index"],
        }])

    def tearDown(self):
        self.store.close()
        self.tmp.cleanup()

    def test_calls_injected_local_generator_with_grounded_context(self):
        seen = {}
        def fake_model(system, prompt):
            seen["system"] = system
            seen["prompt"] = prompt
            return "The passage discusses Krishna remembrance. [1]"
        result = grounded_response(self.store, "Krishna remembrance", fake_model)
        self.assertEqual(result["status"], "answered")
        self.assertEqual(result["citations"][0]["teacher"], "Teacher A")
        self.assertIn("Teacher: Teacher A", seen["prompt"])
        self.assertIn("Keep each teacher's statements distinct", seen["system"])

    def test_does_not_call_model_without_retrieved_evidence(self):
        called = []
        def fake_model(system, prompt):
            called.append(True)
            return "unsupported"
        result = grounded_response(self.store, "quantum spacecraft", fake_model)
        self.assertEqual(result["status"], "insufficient_evidence")
        self.assertEqual(called, [])

    def test_does_not_call_model_when_context_budget_excludes_all_sources(self):
        called = []
        result = grounded_response(
            self.store, "Krishna remembrance",
            lambda system, prompt: called.append(True) or "answer",
            max_context_characters=5,
        )
        self.assertEqual(result["status"], "insufficient_evidence")
        self.assertEqual(called, [])

    def test_requires_callable_model_adapter(self):
        with self.assertRaises(TypeError):
            grounded_response(self.store, "Krishna", None)


if __name__ == "__main__":
    unittest.main()
