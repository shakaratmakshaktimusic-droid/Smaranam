import json
import tempfile
import unittest
from pathlib import Path

from spiritual.knowledge_store import KnowledgeStore, read_jsonl


def record(pid="p1", teacher="Teacher A", text="Krishna remembrance and devotion.", ops=None):
    return {
        "passage_id": pid, "source_id": "SYNTHETIC-1", "teacher": teacher,
        "work_title": "Synthetic fixture", "text": text, "locator": "fixture:1",
        "language": "en", "source_url": "https://example.invalid/source",
        "permitted_operations": ops or ["view", "index"],
    }


class KnowledgeStoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = str(Path(self.tmp.name) / "knowledge.sqlite3")
        self.catalogue = Path(self.tmp.name) / "catalogue.json"
        self.catalogue.write_text(json.dumps({"records": [{
            "source_id": "SYNTHETIC-1",
            "permitted_operations": ["view", "index"],
        }]}), encoding="utf-8")
        self.store = KnowledgeStore(self.db, self.catalogue)

    def tearDown(self):
        self.store.close()
        self.tmp.cleanup()

    def test_ingest_search_and_citation_survive_reopen(self):
        self.store.ingest([record()])
        result = self.store.search("Krishna remembrance")
        self.assertEqual(result[0]["passage_id"], "p1")
        self.assertEqual(result[0]["citation"]["teacher"], "Teacher A")
        self.assertEqual(result[0]["citation"]["locator"], "fixture:1")
        self.store.close()
        with KnowledgeStore(self.db, self.catalogue) as reopened:
            self.assertEqual(reopened.stats()["passage_count"], 1)
            self.assertEqual(reopened.search("devotion")[0]["passage_id"], "p1")

    def test_teacher_filter_separates_speakers(self):
        self.store.ingest([
            record("a", "Teacher A"),
            record("b", "Teacher B"),
        ])
        self.assertEqual(
            [x["passage_id"] for x in self.store.search("Krishna devotion", teacher="Teacher B")],
            ["b"],
        )

    def test_rejects_unapproved_indexing_without_partial_write(self):
        with self.assertRaisesRegex(ValueError, "not explicitly cleared"):
            self.store.ingest([record("ok"), record("blocked", ops=["view"])])
        self.assertEqual(self.store.stats()["passage_count"], 0)

    def test_rejects_source_not_cleared_by_catalogue(self):
        self.catalogue.write_text(json.dumps({"records": [{
            "source_id": "SYNTHETIC-1", "permitted_operations": ["view"]
        }]}), encoding="utf-8")
        self.store.close()
        self.store = KnowledgeStore(self.db, self.catalogue)
        with self.assertRaisesRegex(ValueError, "not cleared"):
            self.store.ingest([record()])
        self.assertEqual(self.store.stats()["passage_count"], 0)

    def test_rejects_unknown_source_id(self):
        item = record()
        item["source_id"] = "NOT-IN-CATALOGUE"
        with self.assertRaisesRegex(ValueError, "unknown source ID"):
            self.store.ingest([item])

    def test_updates_existing_passage_without_duplicate(self):
        self.store.ingest([record(text="Krishna remembrance.")])
        self.store.ingest([record(text="Krishna remembrance and service.")])
        self.assertEqual(self.store.stats()["passage_count"], 1)
        self.assertEqual(self.store.search("service")[0]["text"], "Krishna remembrance and service.")

    def test_duplicate_ids_in_one_batch_rejected(self):
        with self.assertRaisesRegex(ValueError, "Duplicate passage_id"):
            self.store.ingest([record(), record()])

    def test_query_is_treated_as_terms_not_fts_syntax(self):
        self.store.ingest([record()])
        self.assertEqual(self.store.search('" OR *'), [])

    def test_jsonl_reader_reports_bad_line(self):
        path = Path(self.tmp.name) / "bad.jsonl"
        path.write_text('{"valid": true}\nnot-json\n', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "line 2"):
            read_jsonl(path)


if __name__ == "__main__":
    unittest.main()
