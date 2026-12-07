import unittest
import torch
from training.memory import SAAFLongTermMemory

class SAAFLongTermMemoryTests(unittest.TestCase):
    def test_insert_and_recall_vector_without_raw_text(self):
        memory = SAAFLongTermMemory(capacity=4, width=8)
        key = torch.nn.functional.normalize(torch.randn(1, 8), dim=-1)
        value = torch.randn(1, 8)
        report = memory.observe(key, value)
        recalled, scores = memory.recall(key, top_k=2)
        self.assertEqual(report["inserted"], 1)
        self.assertTrue(memory.occupied[0])
        self.assertTrue(torch.allclose(recalled[0, 0], value[0]))
        self.assertGreater(float(scores[0, 0]), 0)

    def test_similar_observation_merges_instead_of_growing(self):
        memory = SAAFLongTermMemory(capacity=4, width=8, merge_threshold=0.8)
        key = torch.nn.functional.normalize(torch.randn(1, 8), dim=-1)
        memory.observe(key, torch.ones_like(key))
        report = memory.observe(key, torch.full_like(key, 3.0))
        self.assertEqual(report["merged"], 1)
        self.assertEqual(int(memory.occupied.sum()), 1)
        self.assertEqual(int(memory.observations[0]), 2)
        self.assertTrue(torch.allclose(memory.values[0], torch.tensor([2.0] * 8)))

    def test_capacity_is_bounded_and_replacement_occurs(self):
        memory = SAAFLongTermMemory(capacity=2, width=8, merge_threshold=1.0)
        keys = torch.eye(8)[:3]
        report = memory.observe(keys[:2], torch.ones(2, 8))
        self.assertEqual(report["occupied"], 2)
        report = memory.observe(keys[2:3], torch.full((1, 8), 2.0))
        self.assertEqual(report["replaced"], 1)
        self.assertEqual(int(memory.occupied.sum()), 2)

    def test_time_decay_and_clear(self):
        memory = SAAFLongTermMemory(capacity=2, width=4, confidence_decay=0.5)
        key = torch.tensor([[1.0, 0.0, 0.0, 0.0]])
        memory.observe(key, key)
        memory.advance_time(2)
        self.assertAlmostEqual(float(memory.confidence[0]), 0.25, places=6)
        memory.clear()
        self.assertEqual(int(memory.occupied.sum()), 0)
        self.assertEqual(float(memory.keys.abs().sum()), 0.0)

    def test_rejects_bad_shapes_and_nonfinite_values(self):
        memory = SAAFLongTermMemory(capacity=2, width=4)
        with self.assertRaises(ValueError):
            memory.observe(torch.ones(1, 3), torch.ones(1, 3))
        with self.assertRaises(ValueError):
            memory.observe(torch.tensor([[float("nan"), 0.0, 0.0, 0.0]]), torch.zeros(1, 4))

    def test_replacement_prefers_low_confidence_slot(self):
        memory = SAAFLongTermMemory(capacity=2, width=4, merge_threshold=1.0)
        keys = torch.eye(4)[:2]
        memory.observe(keys, torch.ones(2, 4), torch.tensor([0.1, 0.9]))
        report = memory.observe(torch.eye(4)[2:3], torch.full((1, 4), 3.0))
        self.assertEqual(report["replaced"], 1)
        self.assertTrue(torch.equal(memory.keys[1], keys[1]))
        self.assertTrue(torch.equal(memory.keys[0], torch.eye(4)[2]))

    def test_state_dict_roundtrip(self):
        memory = SAAFLongTermMemory(capacity=3, width=4)
        key = torch.tensor([[1.0, 0.0, 0.0, 0.0]])
        memory.observe(key, key * 2)
        restored = SAAFLongTermMemory(capacity=3, width=4)
        restored.load_state_dict(memory.state_dict())
        self.assertTrue(torch.equal(restored.keys, memory.keys))
        self.assertTrue(torch.equal(restored.values, memory.values))
        self.assertTrue(torch.equal(restored.occupied, memory.occupied))

if __name__ == "__main__":
    unittest.main()
