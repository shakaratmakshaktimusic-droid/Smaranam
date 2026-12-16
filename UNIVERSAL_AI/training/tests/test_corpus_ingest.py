import json
import tempfile
import unittest
from pathlib import Path
from training.corpus_ingest import load_local_corpus

class CorpusIngestTests(unittest.TestCase):
    def _fixture(self, root: Path, rights="public_domain", verified=True):
        docs = []
        for index in range(12):
            name = f"doc-{index}.txt"
            (root / name).write_text(f"Unique source document number {index}. " * 12, encoding="utf-8")
            docs.append({"id": f"stable-document-{index}", "path": name, "rights": rights,
                         "rights_verified": verified, "permitted_operations": ["view", "store", "train"], "source": f"Source catalogue record {index}"})
        manifest = root / "manifest.json"
        manifest.write_text(json.dumps({"version": 1, "documents": docs}), encoding="utf-8")
        return manifest

    def test_ingests_verified_documents_and_reports_split(self):
        with tempfile.TemporaryDirectory() as directory:
            splits, metadata = load_local_corpus(self._fixture(Path(directory)))
            self.assertGreater(metadata["train_document_count"], 0)
            self.assertGreater(metadata["validation_document_count"], 0)
            self.assertEqual(metadata["accepted_document_count"], 12)
            self.assertEqual(splits.byte_count, metadata["byte_count"])
            self.assertEqual(metadata["network_access"], "none")

    def test_rejects_unknown_or_unverified_rights(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                load_local_corpus(self._fixture(Path(directory), rights="unknown", verified=False))

    def test_rejects_documents_without_explicit_training_permission(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest = self._fixture(root)
            data = json.loads(manifest.read_text())
            data["documents"][0]["permitted_operations"] = ["view", "store"]
            manifest.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, "not explicitly cleared for model training"):
                load_local_corpus(manifest)

    def test_rejects_path_traversal(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest = self._fixture(root)
            data = json.loads(manifest.read_text())
            data["documents"][0]["path"] = "../outside.txt"
            manifest.write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                load_local_corpus(manifest)

    def test_rejects_duplicate_document_ids(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest = self._fixture(root)
            data = json.loads(manifest.read_text())
            data["documents"][1]["id"] = data["documents"][0]["id"]
            manifest.write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                load_local_corpus(manifest)

    def test_rejects_empty_split(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                load_local_corpus(self._fixture(Path(directory)), validation_fraction=0.000001)

if __name__ == "__main__":
    unittest.main()
