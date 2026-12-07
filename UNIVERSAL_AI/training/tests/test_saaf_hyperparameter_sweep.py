import unittest
from training.saaf_hyperparameter_sweep import run

class SAAFHyperparameterSweepTests(unittest.TestCase):
    def test_configurations_share_data_and_update_budget(self):
        result = run(steps=2)
        self.assertEqual(result["status"], "synthetic_hyperparameter_diagnostic_not_general_language_evidence")
        self.assertEqual(len(result["results"]), 4)
        self.assertEqual({item["steps"] for item in result["results"]}, {2})
        self.assertEqual({item["corpus_sha256"] for item in result["results"]}, {result["corpus_sha256"]})
        self.assertEqual({item["width"] for item in result["results"]}, {16, 32})
        self.assertGreater(min(item["full_window_validation"]["cross_entropy"] for item in result["results"]), 0)

if __name__ == "__main__":
    unittest.main()
