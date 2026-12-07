import unittest
from reuse_vs_recompute import make_workload, run_once
from sparse_vs_dense_updates import Settings, run_one

class MechanismExperimentTests(unittest.TestCase):
    def test_reuse_workload_is_seeded_and_outputs_match(self):
        first = make_workload(100, 0.2, 7)
        self.assertEqual(first, make_workload(100, 0.2, 7))
        cached, plain = run_once(first, True), run_once(first, False)
        self.assertEqual(cached["cache_hits"], 80)
        self.assertEqual(cached["cache_misses"], 20)
        self.assertAlmostEqual(cached["checksum"], plain["checksum"], places=10)

    def test_sparse_updates_count_selected_parameter_writes(self):
        settings = Settings(dimension=8, train_examples=64, validation_examples=32,
            steps=5, batch_size=8, learning_rate=0.05, update_fractions=(1.0,), seeds=(3,))
        dense = run_one(3, 0.2, 1.0, settings)
        sparse = run_one(3, 0.2, 0.25, settings)
        self.assertEqual(dense["observed_write_fraction"], 1.0)
        self.assertEqual(sparse["observed_write_fraction"], 0.25)
        self.assertEqual(dense["parameter_count"], sparse["parameter_count"])

if __name__ == "__main__": unittest.main()
