import math
import unittest

from training.generalization_experiment import _partition, run


class GeneralizationExperimentTests(unittest.TestCase):
    def test_partitions_are_disjoint_and_cover_all_combinations(self):
        train, heldout, train_count, heldout_count = _partition()
        self.assertEqual(train_count, 409)
        self.assertEqual(heldout_count, 103)
        self.assertNotEqual(train, heldout)
        self.assertGreater(len(train), 0)
        self.assertGreater(len(heldout), 0)

    def test_heldout_run_reports_finite_metrics_and_reproducible_dimensions(self):
        result = run(steps=40)
        self.assertEqual(result["train_combinations"], 409)
        self.assertEqual(result["heldout_combinations"], 103)
        self.assertEqual(result["parameter_count"], 35392)
        self.assertTrue(math.isfinite(result["initial_validation_loss"]))
        self.assertTrue(math.isfinite(result["final_validation_loss"]))
        self.assertEqual(result["context_length"], 32)
        self.assertGreaterEqual(result["heldout_next_byte_accuracy"], 0.0)
        self.assertLessEqual(result["heldout_next_byte_accuracy"], 1.0)
        self.assertGreater(result["full_window_model_metrics"]["cross_entropy"], 0.0)
        self.assertEqual(set(result["ngram_controls"]), {"2", "4", "8"})
        for baseline in result["ngram_controls"].values():
            self.assertGreater(baseline["evaluated_bytes"], 0)
            self.assertGreaterEqual(baseline["accuracy"], 0.0)
            self.assertLessEqual(baseline["accuracy"], 1.0)


if __name__ == "__main__":
    unittest.main()
