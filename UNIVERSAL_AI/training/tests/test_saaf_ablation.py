import unittest
from training.saaf_ablation_experiment import run

class SAAFAblationTests(unittest.TestCase):
    def test_ablation_variants_share_data_and_training_budget(self):
        result = run(steps=2)
        self.assertEqual(result["status"], "controlled_synthetic_ablation_not_general_intelligence_evidence")
        self.assertEqual(len(result["results"]), 4)
        self.assertEqual({item["variant"] for item in result["results"]},
                         {"fullsaaf", "without_associative_memory", "without_novelty_gate", "without_read_gate"})
        for item in result["results"]:
            self.assertEqual(item["steps"], 2)
            self.assertEqual(item["corpus_sha256"], result["corpus_sha256"])
            self.assertGreater(item["full_window_validation"]["evaluated_bytes"], 0)
            self.assertEqual(item["learning_rate"], 0.005)

if __name__ == "__main__":
    unittest.main()
