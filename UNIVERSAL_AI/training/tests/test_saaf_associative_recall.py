import unittest
from training.saaf_associative_recall import run

class SAAFAssociativeRecallTests(unittest.TestCase):
    def test_random_episode_task_evaluates_memory_and_control_models(self):
        result = run(steps=2, pairs=3, seed=17)
        self.assertEqual(result["status"], "algorithmic_memory_diagnostic_not_language_understanding")
        self.assertEqual(len(result["results"]), 4)
        self.assertEqual({item["candidate"] for item in result["results"]},
                         {"SAAF_full_memory", "SAAF_without_memory", "SAAF_without_read_gate", "MLP_reference_control"})
        for item in result["results"]:
            self.assertGreater(item["parameter_count"], 0)
            self.assertEqual(item["validation"]["episodes"], 2048)
            self.assertGreaterEqual(item["validation"]["accuracy"], 0)
            self.assertLessEqual(item["validation"]["accuracy"], 1)
            if item["candidate"].startswith("SAAF_"):
                self.assertEqual(item["learning_rate"], 0.005)
            else:
                self.assertEqual(item["learning_rate"], 0.003)

if __name__ == "__main__":
    unittest.main()
