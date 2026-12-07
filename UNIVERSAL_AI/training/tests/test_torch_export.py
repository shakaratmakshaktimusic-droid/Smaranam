import unittest
import torch
from training.models import ByteGRULanguageModel

class TorchExportCompatibilityTests(unittest.TestCase):
    def test_gru_model_exports_and_preserves_logits(self):
        torch.manual_seed(71)
        model = ByteGRULanguageModel(context_length=16, embedding_dim=8, hidden_dim=16).eval()
        sample = torch.randint(0, 256, (1, 16), dtype=torch.long)
        with torch.inference_mode():
            expected = model(sample)
        exported = torch.export.export(model, (sample,))
        with torch.inference_mode():
            actual = exported.module()(sample)
        self.assertEqual(tuple(actual.shape), (1, 256))
        self.assertTrue(torch.allclose(expected, actual, atol=1e-5, rtol=1e-5))

if __name__ == "__main__":
    unittest.main()
