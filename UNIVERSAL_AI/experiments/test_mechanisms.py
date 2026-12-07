import unittest
from reuse_vs_recompute import make_workload, run_once
from sparse_vs_dense_updates import Settings, run_one
from bounded_cache_reuse import BoundedLRU, make_trace, run_trace
from structured_sparse_updates import Settings as StructuredSettings, run_one as run_structured
from sequence_mechanism_comparison import (Settings as SequenceSettings, RecurrentStateModel, GatedRecurrentStateModel, LocalWindowAttentionModel, make_batch, make_targets, parameter_count, estimate_forward_macs, compare_attention_kernel_latency)


class MechanismExperimentTests(unittest.TestCase):
    def test_sequence_mechanisms_have_exactly_matched_parameter_counts(self):
        recurrent = RecurrentStateModel()
        gated = GatedRecurrentStateModel(hidden=8)
        attention = LocalWindowAttentionModel(width=6, window=8)
        self.assertEqual(parameter_count(recurrent), 178)
        self.assertEqual(parameter_count(gated), 178)
        self.assertEqual(parameter_count(attention), 178)

    def test_gated_recurrent_model_preserves_sequence_shape(self):
        torch = __import__("torch")
        model = GatedRecurrentStateModel(hidden=8)
        output = model(torch.randint(0, 2, (3, 17)))
        self.assertEqual(tuple(output.shape), (3, 17, 2))
        self.assertTrue(torch.isfinite(output).all())

    def test_sliding_window_attention_matches_dense_reference(self):
        torch = __import__("torch")
        torch.manual_seed(123)
        model = LocalWindowAttentionModel(width=6, window=8)
        model.eval()
        for length in (1, 7, 8, 9, 17, 64):
            bits = torch.randint(0, 2, (3, length))
            with torch.no_grad():
                dense = model.forward_dense_reference(bits)
                local = model.forward_local_window(bits)
            self.assertTrue(torch.allclose(dense, local, atol=1e-6, rtol=1e-6),
                msg=f"dense/local mismatch at length {length}")

    def test_inference_macs_reflect_local_window_scaling(self):
        length, window = 64, 8
        self.assertEqual(estimate_forward_macs("recurrent_state", length), 154 * length)
        self.assertEqual(estimate_forward_macs("gated_recurrent_state", length), 160 * length)
        self.assertEqual(estimate_forward_macs("local_window_attention", length, window),
                         156 * length + 12 * length * window)
        self.assertLess(estimate_forward_macs("local_window_attention", length, window),
                        156 * length + 72 * length * length)

    def test_attention_kernel_latency_comparison_reports_both_paths(self):
        result = compare_attention_kernel_latency(length=12, batch_size=2, repeats=3)
        self.assertEqual(result["length"], 12)
        self.assertGreater(result["dense_reference"]["median_seconds"], 0)
        self.assertGreater(result["local_window"]["median_seconds"], 0)

    def test_sequence_task_generators_are_deterministic_and_well_shaped(self):
        a = make_batch(4, 12, "running_parity", __import__("torch").Generator().manual_seed(91))
        b = make_batch(4, 12, "running_parity", __import__("torch").Generator().manual_seed(91))
        self.assertTrue(__import__("torch").equal(a[0], b[0]))
        self.assertTrue(__import__("torch").equal(a[1], b[1]))
        self.assertEqual(tuple(a[0].shape), (4, 12))

    def test_delayed_copy_tasks_preserve_exact_offset(self):
        torch = __import__("torch")
        bits = torch.tensor([[1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0]])
        short = make_targets(bits, "delayed_copy_4")
        long = make_targets(bits, "delayed_copy_12")
        self.assertTrue(torch.equal(short[:, 4:], bits[:, :-4]))
        self.assertTrue(torch.equal(long[:, 12:], bits[:, :-12]))
        self.assertEqual(int(long[:, :12].sum()), 0)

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

    def test_structured_blocks_compute_only_selected_gradient_tiles(self):
        settings = StructuredSettings(dimension=8, train_examples=64, validation_examples=32,
            steps=4, batch_size=8, learning_rate=0.05, update_fractions=(0.25,),
            seeds=(5,), block_size=2)
        result = run_structured(5, 0.2, 0.25, "structured_blocks", settings)
        self.assertLess(result["gradient_compute_fraction"], 1.0)
        self.assertEqual(result["gradient_elements_computed"], result["parameter_update_writes"])
        self.assertTrue(result["validation_mse"] >= 0.0)

    def test_structured_blocks_are_seed_reproducible(self):
        settings = StructuredSettings(dimension=8, train_examples=64, validation_examples=32,
            steps=4, batch_size=8, learning_rate=0.05, update_fractions=(0.25,),
            seeds=(5,), block_size=2)
        a = run_structured(5, 0.2, 0.25, "structured_blocks", settings)
        b = run_structured(5, 0.2, 0.25, "structured_blocks", settings)
        self.assertAlmostEqual(a["validation_mse"], b["validation_mse"], places=12)
        self.assertEqual(a["gradient_elements_computed"], b["gradient_elements_computed"])

    def test_bounded_cache_never_exceeds_capacity_and_evicts_lru(self):
        cache = BoundedLRU(capacity=2)
        cache.get_or_compute(1)
        cache.get_or_compute(2)
        cache.get_or_compute(1)  # key 1 becomes most recently used
        cache.get_or_compute(3)  # key 2 must be evicted
        self.assertEqual(len(cache._items), 2)
        self.assertEqual(cache.evictions, 1)
        self.assertIn((0, 1), cache._items)
        self.assertIn((0, 3), cache._items)
        self.assertNotIn((0, 2), cache._items)

    def test_version_change_invalidates_old_results(self):
        cache = BoundedLRU(capacity=4)
        old = cache.get_or_compute(7)
        cache.set_version(1)
        new = cache.get_or_compute(7)
        self.assertNotEqual(old, new)
        self.assertEqual(cache.invalidations, 1)
        self.assertEqual(cache.hits, 0)
        self.assertEqual(len(cache._items), 1)

    def test_capacity_zero_is_recompute_only(self):
        cache = BoundedLRU(capacity=0)
        first = cache.get_or_compute(4)
        second = cache.get_or_compute(4)
        self.assertEqual(first, second)
        self.assertEqual(cache.hits, 0)
        self.assertEqual(cache.misses, 2)
        self.assertEqual(len(cache._items), 0)

    def test_trace_cache_outputs_match_uncached(self):
        trace = make_trace(120, 32, version_every=30)
        plain = run_trace(trace, 0)
        bounded = run_trace(trace, 8)
        self.assertAlmostEqual(plain["checksum"], bounded["checksum"], places=10)
        self.assertLessEqual(bounded["final_entries"], 8)


if __name__ == "__main__":
    unittest.main()
