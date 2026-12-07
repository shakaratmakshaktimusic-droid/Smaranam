import unittest
import torch
from training.models import ByteGRULanguageModel
from training.recurrent_lm_experiment import run

class ByteGRULanguageModelTests(unittest.TestCase):
    def test_forward_shape_and_finite_logits(self):
        model = ByteGRULanguageModel(context_length=12, embedding_dim=8, hidden_dim=24)
        logits = model(torch.randint(0, 256, (3, 12)))
        self.assertEqual(tuple(logits.shape), (3, 256))
        self.assertTrue(torch.isfinite(logits).all())

    def test_forward_rejects_non_long_ids(self):
        model = ByteGRULanguageModel(context_length=4, embedding_dim=8, hidden_dim=16)
        with self.assertRaises(TypeError):
            model(torch.ones((1, 4), dtype=torch.int32))

    def test_embedding_rejects_out_of_range_bytes(self):
        model = ByteGRULanguageModel(context_length=4, embedding_dim=8, hidden_dim=16)
        with self.assertRaises((IndexError, RuntimeError)):
            model(torch.tensor([[0, 1, 256, 3]], dtype=torch.long))

    def test_autoregressive_generation_appends_requested_bytes(self):
        model = ByteGRULanguageModel(context_length=8, embedding_dim=8, hidden_dim=16)
        prompt = torch.tensor([[65, 66, 67]], dtype=torch.long)
        result = model.generate(prompt, max_new_bytes=5)
        self.assertEqual(tuple(result.shape), (1, 8))
        self.assertTrue(torch.equal(result[:, :3], prompt))

    def test_generation_rejects_invalid_temperature_and_tokens(self):
        model = ByteGRULanguageModel(context_length=8, embedding_dim=8, hidden_dim=16)
        with self.assertRaises(ValueError):
            model.generate(torch.ones((1, 3), dtype=torch.long), temperature=-1)
        with self.assertRaises(ValueError):
            model.generate(torch.ones((1, 3), dtype=torch.long), temperature=float("nan"))
        with self.assertRaises(ValueError):
            model.generate(torch.tensor([[0, 1, 999]], dtype=torch.long))
        with self.assertRaises(ValueError):
            model.generate(torch.ones((1, 3), dtype=torch.long), max_new_bytes=-1)

    def test_end_to_end_recurrent_training_checkpoint_and_generation(self):
        result = run(steps=30)
        self.assertEqual(result["model"], "ByteGRULanguageModel")
        self.assertTrue(result["checkpoint_reload_exact"])
        self.assertEqual(result["generation_probe_bytes"], 12)
        self.assertGreaterEqual(result["full_window_validation"]["accuracy"], 0)
        self.assertGreater(result["parameter_count"], 0)

if __name__ == "__main__":
    unittest.main()
