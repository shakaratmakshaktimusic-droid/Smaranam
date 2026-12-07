import unittest

import torch

from training.models import ByteContextMLP
from training.smoke_experiment import run


class ByteContextModelTests(unittest.TestCase):
    def test_model_shape_parameter_count_and_random_initialisation(self):
        torch.manual_seed(3)
        model = ByteContextMLP(context_length=16, embedding_dim=8, hidden_dim=64)
        output = model(torch.randint(0, 256, (4, 16)))
        self.assertEqual(tuple(output.shape), (4, 256))
        self.assertEqual(sum(p.numel() for p in model.parameters()), 27072)
        self.assertTrue(torch.isfinite(output).all())

    def test_model_rejects_wrong_context_length(self):
        model = ByteContextMLP(context_length=16)
        with self.assertRaises(ValueError):
            model(torch.zeros((2, 15), dtype=torch.long))

    def test_end_to_end_scratch_training_and_checkpoint_reload(self):
        result = run(steps=120)
        self.assertLess(result["final_validation_loss"], result["initial_validation_loss"])
        self.assertEqual(result["parameter_count"], 27072)
        self.assertTrue(result["checkpoint_reload_exact"])
        self.assertEqual(result["cpu_inference_output_shape"], [1, 256])
        self.assertGreater(result["checkpoint_bytes"], 0)


if __name__ == "__main__":
    unittest.main()
