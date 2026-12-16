import unittest

from spiritual.retrieval import search_passages


def passage(pid, teacher, text, operations=None):
    return {
        "passage_id": pid,
        "source_id": "SP-SYNTHETIC-001",
        "teacher": teacher,
        "work_title": "Synthetic evaluation text",
        "text": text,
        "locator": f"synthetic:{pid}",
        "permitted_operations": operations or ["view", "index"],
    }


class SpiritualRetrievalTests(unittest.TestCase):
    def test_returns_ranked_passage_with_citation(self):
        docs = [
            passage("a", "Teacher A", "Krishna consciousness means remembering Krishna."),
            passage("b", "Teacher B", "A synthetic passage about gardening and plants."),
        ]
        results = search_passages(docs, "remembering Krishna")
        self.assertEqual(results[0]["passage_id"], "a")
        self.assertEqual(results[0]["citation"]["teacher"], "Teacher A")
        self.assertEqual(results[0]["citation"]["locator"], "synthetic:a")

    def test_teacher_filter_keeps_sources_separate(self):
        docs = [
            passage("a", "Teacher A", "Krishna remembrance and devotion."),
            passage("b", "Teacher B", "Krishna remembrance and devotion."),
        ]
        results = search_passages(docs, "Krishna devotion", teacher="Teacher B")
        self.assertEqual([item["passage_id"] for item in results], ["b"])

    def test_rejects_passages_without_index_permission(self):
        docs = [passage("a", "Teacher A", "Krishna remembrance.", ["view"])]
        with self.assertRaisesRegex(ValueError, "not explicitly cleared"):
            search_passages(docs, "Krishna")

    def test_rejects_empty_query_and_invalid_limit(self):
        with self.assertRaises(ValueError):
            search_passages([], " ")
        with self.assertRaises(ValueError):
            search_passages([], "Krishna", limit=0)

    def test_empty_match_returns_no_results(self):
        docs = [passage("a", "Teacher A", "Synthetic passage about trees.")]
        self.assertEqual(search_passages(docs, "Krishna"), [])


if __name__ == "__main__":
    unittest.main()
