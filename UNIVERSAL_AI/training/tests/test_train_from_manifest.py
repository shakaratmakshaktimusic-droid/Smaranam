import json
import tempfile
import unittest
from pathlib import Path
from training.train_from_manifest import run

class TrainFromManifestTests(unittest.TestCase):
    def test_trains_and_evaluates_on_document_heldout_split(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            entries = []
            for index in range(16):
                filename = f"doc-{index}.txt"
                (root / filename).write_text((f"Document {index} contains a distinct phrase. " * 30), encoding="utf-8")
                entries.append({"id": f"stable-document-{index}", "path": filename,
                                "rights": "project_authored", "rights_verified": True,
                                "permitted_operations": ["view", "store", "train"],
                                "source": "Original test fixture written for this unit test"})
            manifest = root / "manifest.json"
            manifest.write_text(json.dumps({"version": 1, "documents": entries}), encoding="utf-8")
            checkpoint = root / "trained.pt"
            result = run(manifest, checkpoint, steps=3, context_length=8, seed=41)
            self.assertTrue(checkpoint.is_file())
            self.assertEqual(result["model"], "ByteGRULanguageModel")
            self.assertGreater(result["full_document_holdout"]["evaluated_bytes"], 0)
            self.assertGreater(result["corpus"]["train_document_count"], 0)
            self.assertGreater(result["corpus"]["validation_document_count"], 0)

if __name__ == "__main__":
    unittest.main()
