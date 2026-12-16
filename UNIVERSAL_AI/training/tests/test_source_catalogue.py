import json
import tempfile
import unittest
from pathlib import Path

from spiritual.source_catalogue import load_catalogue, validate_catalogue


def record(**overrides):
    value = {
        "source_id": "SP-TEST",
        "teacher": "Test teacher",
        "collection": "Test collection",
        "tradition": "Test tradition",
        "source_class": "test_fixture",
        "url": "https://example.org/source",
        "attribution_status": "synthetic test fixture",
        "rights_status": "metadata_link_only",
        "permitted_operations": ["view"],
        "training_cleared": False,
        "notes": "Synthetic metadata only; no source text.",
    }
    value.update(overrides)
    return value


class SourceCatalogueTests(unittest.TestCase):
    def test_accepts_metadata_only_record(self):
        result = validate_catalogue({
            "catalogue_version": 1, "reviewed_at": "2026-12-16",
            "records": [record()],
        })
        self.assertEqual(result["records"][0]["rights_status"], "metadata_link_only")

    def test_rejects_duplicate_source_ids(self):
        with self.assertRaisesRegex(ValueError, "unique"):
            validate_catalogue({
                "catalogue_version": 1, "reviewed_at": "2026-12-16",
                "records": [record(), record()],
            })

    def test_rejects_train_operation_without_clearance(self):
        with self.assertRaisesRegex(ValueError, "training_cleared is false"):
            validate_catalogue({
                "catalogue_version": 1, "reviewed_at": "2026-12-16",
                "records": [record(permitted_operations=["view", "train"])],
            })

    def test_requires_train_operation_and_approved_rights_when_cleared(self):
        with self.assertRaisesRegex(ValueError, "lacks explicit training rights"):
            validate_catalogue({
                "catalogue_version": 1, "reviewed_at": "2026-12-16",
                "records": [record(training_cleared=True, permitted_operations=["view"])],
            })

    def test_rejects_non_http_source_url(self):
        with self.assertRaisesRegex(ValueError, "HTTP"):
            validate_catalogue({
                "catalogue_version": 1, "reviewed_at": "2026-12-16",
                "records": [record(url="file:///etc/passwd")],
            })

    def test_loads_repository_catalogue(self):
        path = Path(__file__).parents[2] / "spiritual" / "source-catalogue.json"
        loaded = load_catalogue(path)
        self.assertGreaterEqual(len(loaded["records"]), 8)
        self.assertTrue(all(not item["training_cleared"] for item in loaded["records"]))


if __name__ == "__main__":
    unittest.main()
