import unittest
import torch
from training.models import ByteGRULanguageModel, ByteConvLanguageModel

class TorchExportCompatibilityTests(unittest.TestCase):
    def _assert_export_parity(self, model, sample):
        model.eval()
        with torch.inference_mode():
            expected = model(sample)
        exported = torch.export.export(model, (sample,))
        with torch.inference_mode():
            actual = exported.module()(sample)
        self.assertEqual(tuple(actual.shape), (1, 256))
        self.assertTrue(torch.allclose(expected, actual, atol=1e-5, rtol=1e-5))

    def test_gru_model_exports_and_preserves_logits(self):
        torch.manual_seed(71)
        self._assert_export_parity(
            ByteGRULanguageModel(context_length=16, embedding_dim=8, hidden_dim=16),
            torch.randint(0, 256, (1, 16), dtype=torch.long),
        )

    def test_causal_convolution_model_exports_and_preserves_logits(self):
        torch.manual_seed(73)
        self._assert_export_parity(
            ByteConvLanguageModel(context_length=16, embedding_dim=8, channels=16),
            torch.randint(0, 256, (1, 16), dtype=torch.long),
        )

if __name__ == "__main__":
    unittest.main()
