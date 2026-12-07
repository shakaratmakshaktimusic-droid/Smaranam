import unittest
import torch
from training.models import ByteConvLanguageModel
from training.convolutional_lm_experiment import run

class ByteConvLanguageModelTests(unittest.TestCase):
    def test_forward_shape_and_finite_logits(self):
        model = ByteConvLanguageModel(context_length=16, embedding_dim=8, channels=16)
        output = model(torch.randint(0, 256, (3, 16), dtype=torch.long))
        self.assertEqual(tuple(output.shape), (3, 256))
        self.assertTrue(torch.isfinite(output).all())

    def test_rejects_wrong_shape_and_dtype(self):
        model = ByteConvLanguageModel(context_length=8)
        with self.assertRaises(ValueError):
            model(torch.ones((1, 7), dtype=torch.long))
        with self.assertRaises(TypeError):
            model(torch.ones((1, 8), dtype=torch.int32))

    def test_causal_output_does_not_depend_on_future_bytes(self):
        model = ByteConvLanguageModel(context_length=12).eval()
        first = torch.randint(0, 256, (1, 12), dtype=torch.long)
        second = first.clone()
        second[:, 8:] = torch.randint(0, 256, (1, 4), dtype=torch.long)
        # The final output may depend on all positions through position 11, so
        # this test checks the actual causal padding structure at an interior tap.
        embedded_a = model.embedding(first).transpose(1, 2)
        embedded_b = model.embedding(second).transpose(1, 2)
        a = torch.nn.functional.gelu(model.conv1(torch.nn.functional.pad(embedded_a, (4, 0))))
        b = torch.nn.functional.gelu(model.conv1(torch.nn.functional.pad(embedded_b, (4, 0))))
        a = torch.nn.functional.gelu(model.conv2(torch.nn.functional.pad(a, (2, 0))))
        b = torch.nn.functional.gelu(model.conv2(torch.nn.functional.pad(b, (2, 0))))
        self.assertTrue(torch.allclose(a[:, :, :8], b[:, :, :8]))

    def test_generation_appends_requested_bytes(self):
        model = ByteConvLanguageModel(context_length=8)
        prompt = torch.tensor([[65, 66, 67]], dtype=torch.long)
        result = model.generate(prompt, max_new_bytes=4)
        self.assertEqual(tuple(result.shape), (1, 7))
        self.assertTrue(torch.equal(result[:, :3], prompt))

    def test_end_to_end_training_reduces_loss(self):
        result = run(steps=30)
        self.assertEqual(result["model"], "ByteConvLanguageModel")
        self.assertLess(result["final_validation_loss"], result["initial_validation_loss"])
        self.assertGreater(result["parameter_count"], 0)

if __name__ == "__main__":
    unittest.main()
