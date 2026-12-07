import unittest
from training.matched_model_comparison import run

class MatchedModelComparisonTests(unittest.TestCase):
    def test_all_candidates_receive_identical_training_budget_and_split(self):
        result = run(steps=2)
        self.assertEqual(result["status"], "controlled_synthetic_comparison_not_natural_language_evidence")
        self.assertEqual(len(result["results"]), 4)
        self.assertEqual({item["model"] for item in result["results"]},
                         {"ByteContextMLP", "ByteGRULanguageModel", "ByteConvLanguageModel",
                          "SmaranamAdaptiveAssociativeField"})
        for item in result["results"]:
            self.assertEqual(item["steps"], 2)
            self.assertEqual(item["corpus_sha256"], result["corpus_sha256"])
            self.assertGreater(item["parameter_count"], 0)
            self.assertGreater(item["full_window_validation"]["accuracy"], 0)
            expected_lr = 0.005 if item["model"] == "SmaranamAdaptiveAssociativeField" else 0.002
            self.assertEqual(item["learning_rate"], expected_lr)

if __name__ == "__main__":
    unittest.main()
