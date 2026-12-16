import unittest

from spiritual.context import build_grounded_context


def result(teacher="Teacher A", text="Krishna remembrance."):
    return {
        "text": text,
        "citation": {
            "source_id": "SYNTHETIC-1", "teacher": teacher,
            "work_title": "Synthetic work", "locator": "fixture:1",
        },
    }


class GroundedContextTests(unittest.TestCase):
    def test_formats_attributed_evidence_and_citations(self):
        built = build_grounded_context([result()])
        self.assertIn("Teacher: Teacher A", built["context"])
        self.assertIn("[1]", built["context"])
        self.assertEqual(built["citations"][0]["locator"], "fixture:1")
        self.assertIn("Keep each teacher's statements distinct", built["system_instructions"])

    def test_preserves_distinct_speakers(self):
        built = build_grounded_context([result("Teacher A"), result("Teacher B")])
        self.assertIn("Teacher: Teacher A", built["context"])
        self.assertIn("Teacher: Teacher B", built["context"])
        self.assertEqual([c["teacher"] for c in built["citations"]], ["Teacher A", "Teacher B"])

    def test_enforces_context_budget(self):
        built = build_grounded_context([result(text="x" * 1000)], max_characters=100)
        self.assertLessEqual(built["character_count"], 100)

    def test_reported_character_count_matches_formatted_context(self):
        built = build_grounded_context([result("Teacher A"), result("Teacher B")])
        self.assertEqual(built["character_count"], len(built["context"]))
        self.assertEqual(built["included_passage_count"], len(built["citations"]))

    def test_tiny_budget_returns_no_partial_citation(self):
        built = build_grounded_context([result()], max_characters=5)
        self.assertEqual(built["context"], "")
        self.assertEqual(built["citations"], [])

    def test_rejects_missing_provenance(self):
        with self.assertRaisesRegex(ValueError, "Citation is missing"):
            build_grounded_context([{"text": "text", "citation": {"teacher": "T"}}])

    def test_rejects_invalid_budget(self):
        with self.assertRaises(ValueError):
            build_grounded_context([], max_characters=0)


if __name__ == "__main__":
    unittest.main()
